import json
import os
import sqlite3
import subprocess
import tempfile
import unittest
from pathlib import Path


class ThreadStatus(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.env = dict(os.environ, CODEX_HOME=str(self.home), CODEX_THREAD_ID="root")
        self.path = self.home / "archived_sessions/rollout-2026-child.jsonl"
        self.path.parent.mkdir()
        with sqlite3.connect(self.home / "state_5.sqlite") as db:
            db.executescript("""
                CREATE TABLE threads (id, agent_path, model, rollout_path);
                CREATE TABLE thread_spawn_edges (parent_thread_id, child_thread_id);
                INSERT INTO threads VALUES ('root', NULL, 'other', NULL);
                INSERT INTO thread_spawn_edges VALUES ('root', 'child');
            """)
            db.execute(
                "INSERT INTO threads VALUES ('child', '/root/editor', 'new', ?)",
                (str(self.path),),
            )
        self.logs = sqlite3.connect(self.home / "logs_2.sqlite", isolation_level=None)
        self.addCleanup(self.logs.close)
        self.logs.execute(
            "CREATE TABLE logs (thread_id, ts, ts_nanos, target, feedback_log_body)"
        )
        self.record("session_meta", id="child")
        self.record("event_msg", type="task_started", turn_id="first", started_at=10)

    def record(self, kind, **payload):
        record = {"timestamp": "2026-12-28T08:32:58Z", "type": kind, "payload": payload}
        with self.path.open("a") as log:
            print(json.dumps(record), file=log)

    def status(self, *args):
        output = subprocess.check_output(
            [Path(__file__).with_name("thread-status.py"), *args], env=self.env
        )
        return json.loads(output)

    def test_retries_count_rows_for_the_requested_thread_and_turn(self):
        self.record("event_msg", type="task_complete", turn_id="first", completed_at=20)
        self.record("event_msg", type="task_started", turn_id="second", started_at=20)
        self.logs.executemany(
            "INSERT INTO logs VALUES (?, ?, 123000000, 'codex_core::responses_retry', ?)",
            [
                ("child", 12, "turn{turn.id=first}: retrying turn_id=first"),
                ("child", 14, 'waiting to retry turn_id="first"'),
                ("child", 19, "turn.id=first-other"),
                ("child", 20, "turn_id=second root_turn_id=first"),
                ("root", 20, "turn_id=first"),
            ],
        )
        self.logs.execute(
            "INSERT INTO logs VALUES ('child', 18, 0, 'other', 'turn.id=first')"
        )
        status = self.status("editor", "--turn", "first")
        self.assertEqual(
            status["retries"], {"count": 2, "last_at": "1970-01-01T00:00:14.123Z"}
        )
        self.assertEqual(self.status("child")["retries"]["count"], 1)

    def test_missing_or_expired_logs_leave_retry_count_unknown(self):
        self.assertIsNone(self.status("editor")["retries"])
        self.logs.execute("INSERT INTO logs VALUES ('child', 11, 0, 'other', '')")
        self.assertIsNone(self.status("editor")["retries"])
        self.logs.execute("INSERT INTO logs VALUES ('child', 9, 0, 'other', '')")
        self.assertEqual(self.status("editor")["retries"]["count"], 0)
        self.logs.close()
        (self.home / "logs_2.sqlite").unlink()
        self.assertIsNone(self.status("editor")["retries"])
        self.assertFalse((self.home / "logs_2.sqlite").exists())

    def test_interrupted_turn_can_be_inspected_after_resume(self):
        self.record("turn_context", turn_id="first", model="original", effort="high")
        self.record("event_msg", type="turn_aborted", turn_id="first", completed_at=17)
        original = self.home / "sessions/2026/12/28/rollout-first-child.jsonl"
        original.parent.mkdir(parents=True)
        self.path.rename(original)
        self.record(
            "session_meta",
            id="child",
            history_base={"thread_id": "child", "end_byte_offset": 0},
        )
        self.record("event_msg", type="task_started", turn_id="second", started_at=24)
        self.env["CODEX_THREAD_ID"] = "child"

        status = self.status("--turn", "first")
        self.assertEqual(status["model"], "original")
        self.assertEqual(status["reasoning_effort"], "high")
        self.assertEqual(status["last_activity"]["type"], "turn_aborted")
        self.assertEqual(self.status()["turn_id"], "second")

    def test_tool_failure_and_later_success_are_both_visible(self):
        self.record(
            "event_msg",
            type="item_completed",
            item={
                "type": "CommandExecution",
                "status": "completed",
                "exit_code": 0,
                "command": "secret",
                "aggregated_output": "Traceback (most recent call last):\nFileNotFoundError: secret",
            },
        )
        self.record(
            "event_msg",
            type="item_completed",
            item={
                "type": "CommandExecution",
                "status": "completed",
                "exit_code": 0,
            },
        )
        self.record(
            "event_msg",
            type="token_count",
            info={"last_token_usage": {"input_tokens": 42}},
        )
        self.record("event_msg", type="task_complete", turn_id="first", completed_at=17)
        self.record("event_msg", type="task_started", turn_id="second", started_at=18)
        with self.path.open("ab") as log:
            log.write(b'{"payload":')

        status = self.status("editor", "--turn", "first")
        self.assertEqual(status["last_input_tokens"], 42)
        self.assertEqual(status["last_tool_error"]["exception"], "FileNotFoundError")
        self.assertEqual(status["last_tool"]["exit_code"], 0)
        self.assertNotIn("exception", status["last_tool"])
        self.assertNotIn("secret", json.dumps(status))
        latest = self.status("editor")
        self.assertIsNone(latest["last_tool_error"])
        self.assertIsNone(latest["last_input_tokens"])
        self.assertEqual(latest["blocker"], "unknown")

    def test_only_matching_command_resolves_a_recorded_approval_wait(self):
        self.record("event_msg", type="exec_approval_request", call_id="pending")
        self.record("event_msg", type="exec_approval_request", call_id="other")
        self.record(
            "event_msg",
            type="item_completed",
            item={
                "type": "CommandExecution",
                "id": "other",
                "status": "completed",
                "exit_code": 0,
            },
        )
        self.assertEqual(self.status("editor")["blocker"], "waiting_for_approval")
        self.record(
            "event_msg",
            type="item_completed",
            item={
                "type": "CommandExecution",
                "id": "pending",
                "status": "failed",
                "exit_code": 2,
            },
        )
        status = self.status("editor")
        self.assertEqual(status["blocker"], "unknown")
        self.assertEqual(status["last_tool_error"]["exit_code"], 2)

    def test_context_still_reports_the_latest_input_across_turns(self):
        self.record(
            "event_msg",
            type="token_count",
            info={
                "last_token_usage": {"input_tokens": 77, "cached_input_tokens": 46},
                "model_context_window": 8192,
            },
        )
        self.record("event_msg", type="task_started", turn_id="second", started_at=18)
        output = subprocess.check_output(
            [
                Path(__file__).with_name("thread-context.py"),
                "--parent",
                "root",
                "editor",
            ],
            env=self.env,
        )
        self.assertEqual(
            json.loads(output),
            {
                "thread_id": "child",
                "agent": "/root/editor",
                "model": "new",
                "timestamp": "2026-12-28T08:32:58Z",
                "last_input_tokens": 77,
                "cached_input_tokens": 46,
                "context_window": 8192,
            },
        )


if __name__ == "__main__":
    unittest.main()
