#!/usr/bin/env python3
"""Show the latest recorded input size for selected local Codex threads."""

import argparse
import json
import mmap
import os
import sqlite3
import sys
from pathlib import Path


def find_thread(db, target, parent):
    thread = db.execute(
        "SELECT id, agent_path, model, rollout_path FROM threads WHERE id = ?",
        (target,),
    ).fetchone()
    if thread:
        return thread
    if not parent:
        raise ValueError("use a full thread ID or specify --parent for child names")

    children = db.execute(
        """
        SELECT child.id, child.agent_path, child.model, child.rollout_path
        FROM thread_spawn_edges AS edge
        JOIN threads AS child ON child.id = edge.child_thread_id
        JOIN threads AS parent ON parent.id = edge.parent_thread_id
        WHERE parent.id = ?
          AND child.agent_path IN (?, coalesce(parent.agent_path, '/root') || '/' || ?)
        """,
        (parent, target, target),
    ).fetchall()
    if not children:
        raise ValueError("thread not found under the specified parent")
    if len(children) > 1:
        ids = ", ".join(row["id"] for row in children)
        raise ValueError(f"ambiguous child name, use a thread ID from {ids}")
    return children[0]


def last_input(path):
    with open(path, "rb") as file:
        if not os.fstat(file.fileno()).st_size:
            raise ValueError("empty rollout")
        with mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as log:
            end = len(log)
            while (pos := log.rfind(b'"token_count"', 0, end)) >= 0:
                start = log.rfind(b"\n", 0, pos) + 1
                end = start
                log.seek(start)
                line = log.readline()
                try:
                    event = json.loads(line)
                except (json.JSONDecodeError, UnicodeDecodeError):
                    if line.endswith(b"\n"):
                        raise
                    continue
                payload = event["payload"]
                if event["type"] != "event_msg" or payload.get("type") != "token_count":
                    continue
                info = payload.get("info")
                if info and info.get("last_token_usage"):
                    usage = info["last_token_usage"]
                    return {
                        "timestamp": event["timestamp"],
                        "last_input_tokens": usage["input_tokens"],
                        "cached_input_tokens": usage["cached_input_tokens"],
                        "context_window": info.get("model_context_window"),
                    }
    raise ValueError("no recorded input usage")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    current = os.getenv("CODEX_THREAD_ID")
    parser.add_argument(
        "targets",
        nargs="*",
        help="thread IDs or direct child names (default: current thread)",
    )
    parser.add_argument(
        "--parent",
        default=current,
        help="parent thread ID for child names (default: CODEX_THREAD_ID)",
    )
    args = parser.parse_args()
    if not args.targets and not current:
        parser.error("provide a thread ID outside Codex")

    home = Path(os.getenv("CODEX_HOME", "~/.codex")).expanduser()
    path = (home / "state_5.sqlite").resolve()
    failed = False
    try:
        db = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)
        db.row_factory = sqlite3.Row
        for target in args.targets or [current]:
            try:
                thread = find_thread(db, target, args.parent)
                result = {
                    "thread_id": thread["id"],
                    "agent": thread["agent_path"],
                    "model": thread["model"],
                }
                result.update(last_input(thread["rollout_path"]))
                print(json.dumps(result))
            except (ValueError, OSError) as error:
                print(f"{target}: {error}", file=sys.stderr)
                failed = True
    except sqlite3.Error as error:
        parser.error(f"{path}: {error}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
