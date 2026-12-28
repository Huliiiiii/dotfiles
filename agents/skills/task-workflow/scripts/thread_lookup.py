"""Resolve Codex thread IDs and direct child names in the local state database."""

import argparse
import json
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


def run(description, summarize, *, select_turn=False):
    parser = argparse.ArgumentParser(description=description)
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
    if select_turn:
        parser.add_argument("--turn", help="inspect one turn ID for a single thread")
    args = parser.parse_args()
    targets = args.targets or [current]
    if select_turn and args.turn and len(targets) != 1:
        parser.error("--turn requires a single thread")
    if not args.targets and not current:
        parser.error("provide a thread ID outside Codex")

    home = Path(os.getenv("CODEX_HOME", "~/.codex")).expanduser()
    path = (home / "state_5.sqlite").resolve()
    failed = False
    try:
        db = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)
        db.row_factory = sqlite3.Row
        for target in targets:
            try:
                thread = find_thread(db, target, args.parent)
                result = summarize(home, thread, getattr(args, "turn", None))
                print(json.dumps(result))
            except (ValueError, OSError) as error:
                print(f"{target}: {error}", file=sys.stderr)
                failed = True
    except sqlite3.Error as error:
        parser.error(f"{path}: {error}")
    return int(failed)
