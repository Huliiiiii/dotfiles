import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compression import zstd


class HandoffCandidates(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        sessions = self.home / "sessions"
        sessions.mkdir()
        self.parent = sessions / "parent.jsonl"
        self.child = sessions / "child.jsonl"
        self.record(self.parent, "session_meta", id="parent")
        self.record(
            self.child,
            "session_meta",
            id="child",
            source={"subagent": {"thread_spawn": {"parent_thread_id": "parent"}}},
        )
        for turn, model in [("p1", "A"), ("p2", "B")]:
            self.record(
                self.parent, "token_usage_record", thread_id="parent", turn_id=turn, model=model
            )

    def record(self, path, kind, *, at="00:00", **payload):
        event = {"timestamp": f"2026-01-01T{at}Z", "type": kind, "payload": payload}
        with path.open("a") as log:
            print(json.dumps(event), file=log)

    def start(self, turn, parent="p1"):
        self.record(
            self.child,
            "event_msg",
            type="task_started",
            turn_id=turn,
            turn_attribution={"parent_turn_id": parent},
        )

    def complete(self, turn, at="00:01"):
        self.record(self.child, "token_usage_record", thread_id="child", turn_id=turn, model="A")
        self.record(self.child, "event_msg", type="task_complete", turn_id=turn, at=at)

    def candidates(self):
        output = subprocess.check_output(
            [
                sys.executable,
                "-B",
                Path(__file__).with_name("codex-usage"),
                "--codex-home",
                self.home,
                "--handoffs",
                "--json",
                "--start",
                "2026-01-01T00:01Z",
                "--end",
                "2026-01-01T00:02Z",
            ]
        )
        return json.loads(output)["rows"]

    def test_limits_use_the_direct_parent_turn_and_the_whole_child_turn(self):
        for turn, parent, batches in [
            ("a", "p1", 4),
            ("b", "p1", 5),
            ("c", "p2", 2),
            ("d", "p2", 3),
        ]:
            self.start(turn, parent)
            for i in range(batches):
                self.record(
                    self.child,
                    "response_item",
                    type="custom_tool_call",
                    name="exec",
                    call_id=str(i),
                    input="await tools.exec_command({cmd:'pwd; ls'})",
                )
                self.record(
                    self.child, "response_item", type="custom_tool_call_output", call_id=str(i)
                )
            self.complete(turn)
        self.start("e")
        self.record(self.child, "response_item", type="function_call", name="spawn_agent")
        self.complete("e")
        self.start("f")
        self.complete("f", at="00:02")

        self.assertCountEqual(
            [
                (r["turn_id"], r["handoff"], r["exec_batches"], r["delegated"])
                for r in self.candidates()
            ],
            [("a", "spawn", 4, False), ("e", "followup", 0, True), ("c", "followup", 2, False)],
        )

    def test_missing_or_ambiguous_evidence_does_not_count_as_zero_calls(self):
        self.start("missing", "unknown")
        self.complete("missing")
        self.start("inherited")
        self.record(
            self.child, "token_usage_record", thread_id="parent", turn_id="inherited", model="A"
        )
        self.record(self.child, "event_msg", type="task_complete", turn_id="inherited", at="00:01")
        self.start("ambiguous")
        self.record(
            self.child, "token_usage_record", thread_id="child", turn_id="ambiguous", model="B"
        )
        self.complete("ambiguous")
        self.start("damaged")
        self.record(self.child, "response_item", type="custom_tool_call_output", call_id="orphan")
        self.complete("damaged")
        self.start("missing-call")
        self.record(
            self.child, "event_msg", type="item_completed", item={"type": "CommandExecution"}
        )
        self.complete("missing-call")
        self.start("unfinished")
        self.record(
            self.child, "token_usage_record", thread_id="child", turn_id="unfinished", model="A"
        )

        self.assertEqual(self.candidates(), [])


class TraceReports(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.log = self.home / "sessions" / "child.jsonl"
        self.log.parent.mkdir()
        self.record(
            "session_meta",
            id="child",
            source={"subagent": {"thread_spawn": {"parent_thread_id": "root"}}},
        )
        self.record("event_msg", type="task_started", turn_id="t")
        self.sequence = 0

    def record(self, kind, at="00:01", **payload):
        event = {"timestamp": f"2026-01-01T{at}Z", "type": kind, "payload": payload}
        with self.log.open("a") as log:
            print(json.dumps(event), file=log)

    def report(self, *args):
        return json.loads(
            subprocess.check_output(
                [
                    sys.executable,
                    "-B",
                    Path(__file__).with_name("codex-usage"),
                    "--codex-home",
                    self.home,
                    "--start",
                    "2026-01-01T00:01Z",
                    "--end",
                    "2026-01-01T00:02Z",
                    "--json",
                    *args,
                ]
            )
        )

    def call(self, key):
        self.record(
            "response_item",
            type="custom_tool_call",
            name="exec",
            call_id=key,
            input="roles/coder.md",
        )

    def completed(self, kind, **fields):
        self.sequence += 1
        self.record(
            "event_msg",
            type="item_completed",
            thread_id="child",
            turn_id="t",
            item={"type": kind, "id": str(self.sequence), **fields},
        )

    def command(self, script, code=0, output="", cwd="file:///work"):
        self.completed(
            "CommandExecution",
            command=["bash", "-lc", script],
            cwd=cwd,
            exit_code=code,
            aggregated_output=output,
        )

    def test_combined_reports_deduplicate_archives_and_match_paths_within_adjacent_batches(self):
        self.call("a")
        self.command("cat x")
        self.completed("FileChange", status="completed", changes={"/work/x": {}})
        self.command("cat other/x")
        self.record(
            "response_item",
            type="custom_tool_call_output",
            call_id="a",
            output=[{"text": "你" * 11999}, {"text": "好"}],
        )
        self.call("b")
        self.command("git diff -- ./x")
        self.completed("FileChange", status="failed", changes={"/work/x": {}})
        self.completed("FileChange", status="completed", changes={"/work/y": {}})
        self.command("cat y")
        marker = "…20 tokens truncated…"
        self.record("response_item", type="custom_tool_call_output", call_id="b", output=marker)
        self.call("c")
        self.command("cat x; cargo check")
        self.record(
            "response_item",
            type="custom_tool_call_output",
            call_id="c",
            at="00:02",
            output="excluded",
        )

        archive = self.home / "archived_sessions"
        archive.mkdir()
        (archive / "copy.jsonl.zst").write_bytes(zstd.compress(self.log.read_bytes()))

        result = self.report("--edit-followups", "--output-waste")
        self.assertEqual(
            result["output_waste"]["rows"],
            [
                {
                    "role": "coder",
                    "exec_results": 2,
                    "characters": 12000 + len(marker),
                    "at_least_12000": 1,
                    "large_characters": 12000,
                    "truncated": 1,
                }
            ],
        )
        self.assertEqual(
            result["edit_followups"]["total"],
            {
                "edits": 2,
                "in_exec": 2,
                "same_batch": 1,
                "has_next_batch": 2,
                "next_batch": 2,
                "next_read": 0,
                "next_diff": 1,
                "next_verify": 1,
            },
        )

    def test_inherited_exec_uses_original_role_and_counts_only_the_tool_body(self):
        self.call("a")
        body = "Output:\n" + "x" * 11991
        self.record(
            "response_item",
            type="custom_tool_call_output",
            call_id="a",
            output=[{"text": "Script completed\nWall time: 1 second\nOutput:\n"}, {"text": body}],
        )
        self.log = self.log.with_name("root.jsonl")
        self.record("session_meta", id="root")
        self.record("event_msg", type="task_started", turn_id="t")
        self.record("token_usage_record", thread_id="root", turn_id="t")
        self.call("a")
        self.record(
            "response_item",
            type="custom_tool_call_output",
            call_id="a",
            output="Script completed\nOutput:\n" + body,
        )
        raw = "custom Output:\n50 characters truncated"
        warning = "Warning: truncated output (original token count: 1000)"
        for key, output in [
            ("b", raw),
            ("c", "Script running with cell ID 2\nOutput:\n" + warning),
            ("d", "Script failed\nOutput:\n12 chars truncated"),
        ]:
            self.call(key)
            self.record("response_item", type="custom_tool_call_output", call_id=key, output=output)
        report = self.report("--output-waste")
        self.assertEqual(
            report["output_waste"]["rows"],
            [
                {
                    "role": "main",
                    "exec_results": 4,
                    "characters": 11999 + len(raw) + len(warning) + len("12 chars truncated"),
                    "at_least_12000": 0,
                    "large_characters": 0,
                    "truncated": 3,
                }
            ],
        )

    def test_repeat_requires_consecutive_identical_failures_in_one_turn_without_edits(self):
        self.command("rg pattern", 1, "partial")
        self.command("rg pattern", 1, "partial")
        self.command("cargo check", 1, "a")
        self.command("cargo check", 1, "a")
        self.command("cargo check", 1, "b")
        self.command("cargo check", 2, "b")
        self.command("cargo check", 2, "b", "file:///other")
        self.command("cargo test", 2, "b", "file:///other")
        self.completed("FileChange", status="completed", changes={"/work/y": {}})
        self.command("cargo test", 2, "b", "file:///other")
        self.record("event_msg", type="task_started", turn_id="t")
        self.command("cargo test", 2, "b", "file:///other")
        report = self.report("--retry-loops")["retry_loops"]
        self.assertEqual(
            report["candidates"], [{"thread_id": "child", "turn_id": "t", "item_id": "4"}]
        )
        self.assertEqual(
            report["total"],
            {"failures_with_diagnostics": 8, "repeat_candidates": 1},
        )

    def test_compactions_use_matching_direct_usage_and_report_missing_evidence(self):
        for key, model in [
            ("a", "gpt-6.3-astra"),
            ("b", "gpt-6.2-astra"),
            ("other", "gpt-6.2-astra"),
        ]:
            self.record(
                "token_usage_record",
                thread_id="child",
                root_turn_id="r",
                turn_id="t",
                response_id=key,
                model=model,
                usage={
                    "input_tokens": 10000,
                    "cached_input_tokens": 0,
                    "output_tokens": 1000,
                    "total_tokens": 11000,
                },
            )
        self.record("compacted", compaction_response_id="a")
        self.record(
            "event_msg",
            type="item_completed",
            thread_id="child",
            turn_id="t",
            item={"type": "ContextCompaction"},
            started_at_ms=1767225659000,
            completed_at_ms=1767225660000,
        )
        for key in ("a", "b", "missing", None):
            self.record("compacted", compaction_response_id=key)
        result = self.report("--compactions")["compactions"]["total"]
        self.assertEqual(
            result,
            {
                "compactions": 3,
                "missing_usage": 1,
                "missing_duration": 2,
                "duration_ms": 1000,
                "threads": 1,
                "turns": 1,
                "requests": 2,
                "uncached": 20000,
                "cached": 0,
                "output": 2000,
                "total": 22000,
                "standard_credits": 6,
                "adjusted_credits": 4,
                "unpriced": 0,
            },
        )
        self.assertEqual(self.report()["total"]["standard_credits"], 9)
        self.assertEqual(self.report("--delegation")["total"]["adjusted_credits"], 7)
        self.assertEqual(self.report("--reuse")["total"]["turns"], 1)
