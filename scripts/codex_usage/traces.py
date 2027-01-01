import re
from collections import Counter, defaultdict

from .commands import (
    changed_paths,
    checks_for_paths,
    failure_signature,
    followup_commands,
)
from .logs import event_time, inferred_role, session_events, subagent
from .usage import request_cost, summarize

TRACE_MODES = {
    "output_waste": "count exec text characters, results of at least 12000 characters and truncation markers",
    "edit_followups": "classify edits by later command text in the same or next exec (shell exit 0). "
    "Match common checks and reads or diffs that name edited paths. Categories may overlap. "
    "Matches do not confirm coverage or success.",
    "retry_loops": "count consecutive matching command failures with identical diagnostics as review candidates",
    "compactions": "summarize direct compaction usage and available duration",
}


def output_counts(output):
    text = output if isinstance(output, str) else "".join(block.get("text", "") for block in output)
    if text.startswith(("Script completed", "Script running", "Script failed")):
        text = text.split("Output:\n", 1)[-1]
    size = len(text)
    truncated = re.search(
        r"Warning: truncated output \(original token count:|\d+ (?:tokens|chars|characters) truncated",
        text,
    )
    return {
        "exec_results": 1,
        "characters": size,
        "at_least_12000": int(size >= 12000),
        "large_characters": size if size >= 12000 else 0,
        "truncated": int(bool(truncated)),
    }


def trace_events(path, start, end, warnings, args):
    thread = turn = batch = previous_failure = pending = None
    role = fallback = None
    own_turns = set()
    role_hints = {}
    rows = []
    responses = {}
    edits = []
    previous_edits = []
    for event in session_events(path, end, warnings):
        if event is None:
            turn = batch = previous_failure = pending = None
            continue
        payload = event["payload"]
        kind = event["type"]
        item_type = payload.get("type")
        timestamp = event_time(event)
        if kind == "session_meta" and thread is None:
            thread = payload["id"]
            agent = subagent(payload)
            role = None if agent.get("thread_spawn") else "unknown" if agent else "main"
            fallback = agent.get("thread_spawn", {}).get("agent_role") or "unknown"
        if not thread:
            continue
        if (kind == "token_usage_record" or item_type == "item_completed") and payload.get(
            "thread_id"
        ) == thread:
            own_turns.add(payload.get("turn_id"))
        if kind == "event_msg" and item_type in ("task_started", "task_complete", "turn_aborted"):
            turn = payload.get("turn_id") if item_type == "task_started" else None
            batch = previous_failure = pending = None
            edits = []
            previous_edits = []
        elif (
            args.compactions and kind == "token_usage_record" and payload.get("thread_id") == thread
        ):
            if payload.get("response_id"):
                responses[payload["response_id"]] = payload
        elif args.compactions and kind == "compacted":
            response = payload.get("compaction_response_id")
            pending = None
            if start <= timestamp < end:
                if not response:
                    warnings["compacted records without response ID excluded"] += 1
                    continue
                usage = responses.get(response)
                if usage and turn and usage["turn_id"] != turn:
                    usage = None
                pending = {"usage": usage, "duration_ms": None, "timestamp": timestamp}
                rows.append(("compactions", response, pending))
        elif (
            turn
            and kind == "response_item"
            and item_type == "custom_tool_call"
            and payload.get("name") == "exec"
        ):
            if (
                not role
                and turn not in role_hints
                and (hint := inferred_role(payload.get("input", "")))
            ):
                role_hints[turn] = hint
            batch = payload.get("call_id")
            previous_edits, edits = edits, []
            for _, counts in previous_edits:
                counts["has_next_batch"] = 1
        elif (
            turn
            and kind == "response_item"
            and item_type == "custom_tool_call_output"
            and batch
            and payload.get("call_id") == batch
        ):
            if args.output_waste and start <= timestamp < end:
                output = payload.get("output")
                if output is None:
                    warnings["exec results without output excluded"] += 1
                else:
                    rows.append(("output_waste", (turn, batch), output_counts(output)))
            batch = None
        elif (
            kind == "event_msg"
            and item_type == "item_completed"
            and payload.get("thread_id", thread) == thread
        ):
            item = payload["item"]
            if item["type"] == "ContextCompaction" and pending:
                begin = payload.get("started_at_ms")
                finish = payload.get("completed_at_ms")
                if (
                    begin is not None
                    and finish is not None
                    and begin <= round(pending["timestamp"] * 1000) <= finish
                    and payload.get("turn_id") == turn
                ):
                    pending["duration_ms"] = finish - begin
                pending = None
            if not turn or payload.get("turn_id", turn) != turn:
                continue
            key = (thread, turn, item.get("id") or event["timestamp"])
            if item["type"] == "FileChange" and item.get("status") == "completed":
                previous_failure = None
                if args.edit_followups and start <= timestamp < end:
                    paths = changed_paths(item)
                    counts = {
                        "edits": 1,
                        "in_exec": int(bool(batch)),
                        "same_batch": 0,
                        "has_next_batch": 0,
                        "next_batch": 0,
                        "next_read": 0,
                        "next_diff": 0,
                        "next_verify": 0,
                    }
                    if batch:
                        edits.append((paths, counts))
                    rows.append(("edit_followups", key, counts))
            elif item["type"] == "CommandExecution":
                if args.retry_loops:
                    failure = failure_signature(item)
                    if failure and start <= timestamp < end:
                        rows.append(
                            (
                                "retry_loops",
                                key,
                                {
                                    "failures_with_diagnostics": 1,
                                    "repeat_candidates": int(failure == previous_failure),
                                },
                            )
                        )
                    previous_failure = failure
                if batch and args.edit_followups and (edits or previous_edits):
                    parts = followup_commands(item)
                    for paths, counts in edits:
                        if checks_for_paths(parts, paths):
                            counts["same_batch"] = 1
                    for paths, counts in previous_edits:
                        for check in checks_for_paths(parts, paths):
                            counts["next_" + check] = 1
                            counts["next_batch"] = 1
    if not role:
        role = next(
            (hint for key, hint in role_hints.items() if not own_turns or key in own_turns),
            fallback,
        )
    return role, rows, own_turns


def trace_totals(name, rows):
    if name == "compactions":
        usage = [row["usage"] for row in rows if row["usage"]]
        durations = [row["duration_ms"] for row in rows if row["duration_ms"] is not None]
        return {
            "compactions": len(rows),
            "missing_usage": len(rows) - len(usage),
            "missing_duration": len(rows) - len(durations),
            "duration_ms": sum(durations) if durations else None,
            **summarize(usage),
        }
    total = Counter()
    for row in rows:
        total.update(row)
    return total


def trace_report(paths, start, end, warnings, args):
    sections = {name: {} for name in TRACE_MODES if getattr(args, name)}
    unconfirmed = set()
    for path in paths:
        role, rows, own_turns = trace_events(path, start, end, warnings, args)
        for name, key, counts in rows:
            if key in sections[name]:
                warnings[f"duplicate {name} records ignored"] += 1
                if name != "output_waste" or key not in unconfirmed or key[0] not in own_turns:
                    continue
                unconfirmed.remove(key)
            elif name == "output_waste" and key[0] not in own_turns:
                unconfirmed.add(key)
            sections[name][key] = (role, counts)

    result = {}
    for name, events in sections.items():
        groups = defaultdict(list)
        for role, counts in events.values():
            if name == "compactions" and (record := counts["usage"]):
                record["_cost"] = request_cost(record)
            groups[role].append(counts)

        result[name] = {
            "rows": [
                {"role": role, **trace_totals(name, rows)} for role, rows in sorted(groups.items())
            ],
            "total": trace_totals(name, [counts for _, counts in events.values()]),
        }
        if name == "retry_loops":
            result[name]["candidates"] = [
                {"thread_id": thread, "turn_id": turn, "item_id": item_id}
                for (thread, turn, item_id), (_, counts) in events.items()
                if counts["repeat_candidates"]
            ]
    return result
