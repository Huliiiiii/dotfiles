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


class ParentRechecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        (self.home / "sessions").mkdir()
        self.logs = {}
        self.start("parent")
        self.start("worker", "parent")

    def event(self, thread, kind, second=0, **payload):
        self.logs.setdefault(thread, []).append(
            {"timestamp": f"2026-01-01T00:00:{second:02d}Z", "type": kind, "payload": payload}
        )

    def start(self, thread, parent=None, turn="t"):
        if thread not in self.logs:
            source = {"subagent": {"thread_spawn": {"parent_thread_id": parent}}}
            self.event(thread, "session_meta", id=thread, source=source, cwd="/work")
        self.event(thread, "event_msg", type="task_started", turn_id=turn)

    def usage(self, thread, second, key, turn="t", root="r", model="gpt-6.3-astra"):
        self.event(
            thread,
            "token_usage_record",
            second,
            thread_id=thread,
            turn_id=turn,
            root_turn_id=root,
            model=model,
            response_id=key,
            usage={
                "input_tokens": 11000,
                "cached_input_tokens": 1000,
                "output_tokens": 1000,
                "total_tokens": 12000,
            },
        )

    def action(self, thread, second, **item):
        self.event(thread, "event_msg", second, type="item_completed", thread_id=thread, item=item)

    def command(self, thread, second, command, code=0, cwd="file:///work"):
        self.action(
            thread,
            second,
            type="CommandExecution",
            cwd=cwd,
            command=["bash", "-lc", command],
            exit_code=code,
        )

    def request(self, thread, second, key, command, *, usage_first=False, **kwargs):
        self.event(
            thread, "response_item", second, type="custom_tool_call", name="exec", call_id=key
        )
        if usage_first:
            self.usage(thread, second, key, **kwargs)
        self.command(thread, second, command)
        if not usage_first:
            self.usage(thread, second, key, **kwargs)
        self.event(thread, "response_item", second, type="custom_tool_call_output", call_id=key)

    def report(self, *args):
        for thread, events in self.logs.items():
            path = self.home / "sessions" / (thread + ".jsonl")
            path.write_text("".join(json.dumps(event) + "\n" for event in events))
        archive = self.home / "archived_sessions"
        archive.mkdir()
        for thread in ("parent", "worker"):
            path = self.home / "sessions" / (thread + ".jsonl")
            (archive / (thread + ".jsonl.zst")).write_bytes(zstd.compress(path.read_bytes()))
            if thread == "worker":
                path.unlink()
        return json.loads(
            subprocess.check_output(
                [
                    sys.executable,
                    "-B",
                    Path(__file__).with_name("codex-usage"),
                    "--codex-home",
                    self.home,
                    "--parent-rechecks",
                    "--json",
                    "--start",
                    "2026-01-01T00:00:10Z",
                    "--end",
                    "2026-01-01T00:00:40Z",
                    *args,
                ]
            )
        )

    def test_request_cost_is_counted_once_across_children_and_categories(self):
        for thread in ("worker", "other"):
            if thread == "other":
                self.start(thread, "parent")
            self.usage(thread, 2, thread)
            self.action(thread, 3, type="FileChange", status="completed", changes={"src/x": {}})
            self.event(thread, "event_msg", 15, type="task_complete", turn_id="t")
        self.request("parent", 9, "outside", "cat src/x")
        self.request("parent", 10, "diff", "git diff -- src/{x,y}; sed -n '1p;4p' ./src/x")
        self.request("parent", 16, "mixed", "cd src && cat x; pwd", usage_first=True)
        self.usage("parent", 18, "text")
        self.request("parent", 40, "end", "cat src/x")
        result = self.report()
        self.assertEqual([row["requests"] for row in result["rows"]], [2, 2])
        total = result["total"]
        self.assertEqual(total["parent_requests"], 3)
        self.assertAlmostEqual(total["request_pct"], 200 / 3)
        self.assertEqual((total["candidate_only"], total["mixed"]), (1, 1))
        self.assertEqual(
            (total["uncached"], total["cached"], total["output"], total["total"]),
            (20000, 2000, 2000, 24000),
        )
        self.assertAlmostEqual(total["standard_credits"], 6.02)
        self.assertAlmostEqual(total["adjusted_api_usd"], 6.02 / 75)
        self.assertEqual(
            [(row["purpose"], row["total"]) for row in result["by_purpose"]],
            [("candidate_only", 12000), ("mixed", 12000)],
        )
        diff, mixed = result["candidates"]
        self.assertEqual((diff["response_id"], mixed["response_id"]), ("diff", "mixed"))
        self.assertCountEqual(
            [(h["category"], h["before_completion"]) for h in diff["matches"]],
            [("read_after_edit", True), ("diff_after_edit", True)] * 2,
        )
        self.assertFalse(mixed["matches"][0]["before_completion"])
        self.assertNotIn("/work", json.dumps(result))

    def test_nested_followup_repeats_only_successful_checks_and_identical_searches(self):
        self.start("nested", "worker")
        self.usage("nested", 3, "initial")
        self.command("nested", 4, "cargo test", 1)
        self.command("nested", 5, "cargo check", cwd="/other")
        self.event("nested", "event_msg", 6, type="task_complete", turn_id="t")
        self.start("nested", "worker", turn="again")
        self.usage("nested", 11, "nested", turn="again")
        self.command("nested", 12, "cargo clippy")
        self.command("nested", 13, "rg 'private phrase' src")
        self.command("nested", 15, "pytest")
        self.request("parent", 17, "indirect", "pytest")
        self.request("worker", 10, "early", "cargo clippy")
        self.request("worker", 14, "failed", "cargo test")
        self.request("worker", 15, "elsewhere", "cargo check")
        self.request(
            "worker", 16, "matched", 'cargo clippy; rg "private phrase" src', model="unknown"
        )
        self.request("worker", 17, "different", 'rg "private phrase" tests')
        result = self.report("--group-by", "model")
        self.assertEqual([row["response_id"] for row in result["candidates"]], ["matched"])
        self.assertCountEqual(
            [hit["category"] for hit in result["candidates"][0]["matches"]],
            ["repeat_verify", "repeat_read"],
        )
        self.assertIsNone(result["total"]["adjusted_api_usd"])
        self.assertEqual(result["total"]["unpriced"], 1)
        self.assertNotIn("private phrase", json.dumps(result))

    def test_unattributed_commands_inherited_usage_and_other_roots_are_excluded(self):
        self.usage("worker", 1, "worker")
        self.command("worker", 2, "cargo check")
        self.command("parent", 11, "cargo check")
        self.usage("parent", 12, "adjacent")
        self.event(
            "parent", "response_item", 13, type="custom_tool_call", name="exec", call_id="broken"
        )
        self.command("parent", 13, "cargo check")
        self.usage("parent", 14, "first")
        self.usage("parent", 15, "second")
        self.event("parent", "response_item", 16, type="custom_tool_call_output", call_id="broken")
        self.start("parent", turn="next")
        self.request("parent", 17, "unrelated", "cargo check", turn="next", root="new")
        self.logs["worker"].extend(self.logs["parent"][1:])
        result = self.report()
        self.assertEqual(result["candidates"], [])
        self.assertEqual(result["total"]["parent_requests"], 3)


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
