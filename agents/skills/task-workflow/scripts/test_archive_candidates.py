import json
import os
import sqlite3
import subprocess
import tempfile
import unittest
from pathlib import Path


class ArchiveCandidates(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.db = sqlite3.connect(self.home / "state_5.sqlite")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE threads (id, agent_path, rollout_path, archived);
            CREATE TABLE thread_spawn_edges (parent_thread_id, child_thread_id, status);
        """)
        self.thread("root", None, "old", "previous", "compact", "current", running=True)

    def thread(self, name, parent, *turns, running=False, archived=False, error=None):
        path = self.home / name
        self.db.execute(
            "INSERT INTO threads VALUES (?,?,?,?)", (name, name, str(path), archived)
        )
        if parent:
            self.db.execute(
                "INSERT INTO thread_spawn_edges VALUES (?,?,'open')", (parent, name)
            )
        if not turns:
            return
        with path.open("w") as log:

            def record(kind, **payload):
                print(json.dumps({"type": kind, "payload": payload}), file=log)

            record("session_meta", id=name)
            for index, root in enumerate(turns):
                turn = {"turn_id": f"{name}-{index}", "root_turn_id": root}
                attribution = {} if root == "compact" else {"turn_trigger": "user"}
                record(
                    "event_msg",
                    type="task_started",
                    turn_attribution=attribution,
                    **turn,
                )
                if running and index == len(turns) - 1:
                    break
                record("token_usage_record", thread_id=name, **turn)
                record("event_msg", type="task_complete", error=error, **turn)

    def candidates(self, parent="root"):
        self.db.commit()
        output = subprocess.check_output(
            [Path(__file__).with_name("archive-candidates.py")],
            env=dict(os.environ, CODEX_HOME=str(self.home), CODEX_THREAD_ID=parent),
        )
        return [json.loads(line) for line in output.splitlines()]

    def test_last_use_is_relative_to_root_even_under_a_nested_parent(self):
        self.thread("parent", "root", "old")
        self.thread("old_child", "parent", "old")
        self.thread("grandchild", "old_child", "old")
        self.thread("recent", "parent", "previous")
        self.thread("reused", "parent", "old", "current")
        self.thread("archived", "parent", "old", archived=True)
        self.assertEqual(
            self.candidates("parent"),
            [
                {
                    "id": "old_child",
                    "agent": "old_child",
                    "last_root_turn_id": "old",
                    "status": "task_complete",
                    "children": [
                        {
                            "id": "grandchild",
                            "agent": "grandchild",
                            "last_root_turn_id": "old",
                            "status": "task_complete",
                        }
                    ],
                }
            ],
        )

    def test_resumed_root_inherits_only_the_referenced_prefix(self):
        root = self.home / "root"
        lines = root.read_bytes().splitlines(keepends=True)
        original = self.home / "sessions/2026/12/18/rollout-first-root.jsonl"
        original.parent.mkdir(parents=True)
        root.rename(original)

        meta = json.loads(lines[0])
        meta["payload"]["history_base"] = {
            "thread_id": "root",
            "end_byte_offset": len(b"".join(lines[:4])),
        }
        # The resumed log has two more requests. The discarded future in the
        # original file is unrelated to this branch and must not count.
        self.thread("branch", None, "next", "last")
        branch = (self.home / "branch").read_bytes().splitlines(keepends=True)
        root.write_bytes(json.dumps(meta).encode() + b"\n" + b"".join(branch[1:]))
        self.thread("inherited", "root", "old")
        self.thread("discarded", "root", "previous")
        self.assertEqual([item["id"] for item in self.candidates()], ["inherited"])

    def test_unresolved_descendants_protect_ancestors(self):
        for name in ("active", "missing", "recent", "partial", "failed"):
            self.thread(name, "root", "old")
        self.thread("running", "active", "old", "old", running=True)
        self.thread("error", "failed", "old", error={"message": "permission revoked"})
        self.thread("no_log", "missing")
        self.thread("used", "recent", "previous")
        self.thread("middle", "partial", "old", archived=True)
        self.thread("pending", "middle", "old", running=True)
        self.assertEqual(self.candidates(), [])
