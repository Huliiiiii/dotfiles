#!/usr/bin/env python3
"""List completed child trees for review. Never archive a thread."""

import argparse
import json
import mmap
import os
import sqlite3
from pathlib import Path


def metadata(log, thread_id):
    meta = json.loads(log.readline())
    if meta["type"] != "session_meta" or meta["payload"]["id"] != thread_id:
        raise ValueError("rollout identity mismatch")
    return meta["payload"]


def root_turns(home, root, path, end=None):
    with open(path, "rb") as log:
        base = metadata(log, root).get("history_base")
        if base and base["thread_id"] == root and end is None:
            # A resumed rollout can refer to a prefix of the original session.
            files = (home / "sessions").glob(f"*/*/*/rollout-*-{root}.jsonl")
            for original in files:
                if original != Path(path):
                    yield from root_turns(home, root, original, base["end_byte_offset"])

        while end is None or log.tell() < end:
            line = log.readline()
            if not line:
                break
            if b'"task_started"' not in line:
                continue
            record = json.loads(line)
            event = record["payload"]
            if record["type"] != "event_msg" or event["type"] != "task_started":
                continue
            # Standalone context compactions also start tasks.
            if event.get("turn_attribution", {}).get("turn_trigger") in (
                "user",
                "composer",
            ):
                yield event["root_turn_id"]


def old_root_turns(db, home, parent):
    root = parent
    while edge := db.execute(
        "SELECT parent_thread_id FROM thread_spawn_edges WHERE child_thread_id = ?",
        (root,),
    ).fetchone():
        root = edge[0]

    row = db.execute(
        "SELECT rollout_path FROM threads WHERE id = ?", (root,)
    ).fetchone()
    if not row:
        raise ValueError("root thread not found")

    # The current turn may have started without recording usage yet.
    turns = list(root_turns(home, root, row[0]))
    newest_first = list(dict.fromkeys(turn for turn in reversed(turns) if turn))
    return set(newest_first[2:])


def latest_events(thread):
    with open(thread["rollout_path"], "rb") as file:
        metadata(file, thread["id"])
        with mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as log:
            end = len(log)
            first = file.tell()
            while end > first:
                start = log.rfind(b"\n", 0, end - 1) + 1
                record = json.loads(log[start:end])
                end = start
                kind = record["type"]
                payload = record["payload"]
                if kind == "event_msg":
                    kind = payload["type"]
                yield kind, payload


def completed_turn(thread, old_turns):
    completed = None
    used = False
    for kind, event in latest_events(thread):
        if (
            kind in ("turn_aborted", "inter_agent_communication_metadata")
            and not completed
        ):
            return None
        if kind not in ("task_started", "task_complete", "token_usage_record"):
            continue

        turn = event["turn_id"], event["root_turn_id"]
        if not completed:
            if kind != "task_complete" or event.get("error") is not None:
                return None
            if not turn[0] or turn[1] not in old_turns:
                return None
            completed = turn
        elif turn != completed:
            return None
        elif kind == "token_usage_record":
            if event["thread_id"] != thread["id"]:
                return None
            used = True
        elif kind == "task_started":
            return turn[1] if used else None
    return None


def children(db, parent):
    return db.execute(
        """
        SELECT edge.status, child.id, child.agent_path, child.archived, child.rollout_path
        FROM thread_spawn_edges AS edge
        LEFT JOIN threads AS child ON child.id = edge.child_thread_id
        WHERE edge.parent_thread_id = ?
        ORDER BY edge.child_thread_id
        """,
        (parent,),
    )


def has_unarchived_descendant(db, thread_id):
    return any(
        not child["archived"] or has_unarchived_descendant(db, child["id"])
        for child in children(db, thread_id)
    )


def candidate(db, thread, old_turns):
    if thread["archived"] or not thread["agent_path"] or thread["status"] != "open":
        return None
    try:
        turn = completed_turn(thread, old_turns)
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if not turn:
        return None

    descendants = []
    for child in children(db, thread["id"]):
        if child["archived"]:
            # A partially archived branch cannot be reviewed as a complete tree.
            if has_unarchived_descendant(db, child["id"]):
                return None
            continue
        subtree = candidate(db, child, old_turns)
        if not subtree:
            return None
        descendants.append(subtree)

    result = {
        "id": thread["id"],
        "agent": thread["agent_path"],
        "last_root_turn_id": turn,
        "status": "task_complete",
    }
    if descendants:
        result["children"] = descendants
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", default=os.getenv("CODEX_THREAD_ID"))
    args = parser.parse_args()
    if not args.parent:
        parser.error("specify --parent outside Codex")

    home = Path(os.getenv("CODEX_HOME", "~/.codex")).expanduser()
    path = (home / "state_5.sqlite").resolve()
    try:
        db = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)
        db.row_factory = sqlite3.Row
        db.execute("BEGIN")
        old_turns = old_root_turns(db, home, args.parent)
        if old_turns:
            for thread in children(db, args.parent):
                if tree := candidate(db, thread, old_turns):
                    print(json.dumps(tree, separators=(",", ":")))
    except (sqlite3.Error, OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
