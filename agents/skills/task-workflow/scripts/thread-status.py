#!/usr/bin/env -S python3 -B
"""Show recorded activity and retry evidence for one turn per Codex thread."""

import builtins
import json
import mmap
import os
import re
import sqlite3
import sys
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from thread_lookup import run


def turn_records(home, thread_id, path, turn, limit=None):
    with open(path, "rb") as file:
        if not os.fstat(file.fileno()).st_size:
            raise ValueError("empty rollout")
        with mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as log:
            end = len(log) if limit is None else limit
            # Search for the selected start before decoding large tool outputs.
            pos = end if turn is None else log.rfind(turn.encode(), 0, end)
            while (pos := log.rfind(b'"task_started"', 0, max(0, pos))) >= 0:
                start = log.rfind(b"\n", 0, pos) + 1
                log.seek(start)
                line = log.readline()
                if not line.endswith(b"\n"):
                    continue
                record = json.loads(line)
                event = record["payload"]
                if record["type"] != "event_msg" or event.get("type") != "task_started":
                    continue
                if turn and event.get("turn_id") != turn:
                    continue

                yield record
                while log.tell() < end:
                    line = log.readline()
                    if not line.endswith(b"\n"):
                        break
                    record = json.loads(line)
                    if (
                        record["type"] == "event_msg"
                        and record["payload"]["type"] == "task_started"
                    ):
                        break
                    yield record
                return

            # Default to the inherited prefix on resume. An explicit ID can also
            # identify the interrupted turn that triggered the resume.
            log.seek(0)
            base = json.loads(log.readline())["payload"].get("history_base")
            if limit is None and base and base["thread_id"] == thread_id:
                originals = (home / "sessions").glob(
                    f"*/*/*/rollout-*-{thread_id}.jsonl"
                )
                for original in originals:
                    if original != Path(path):
                        limit = None if turn else base["end_byte_offset"]
                        yield from turn_records(home, thread_id, original, turn, limit)
                        return
    if turn:
        raise ValueError("turn not found in thread")


def retries(home, thread_id, turn_id, start, end):
    if not turn_id or start is None:
        return None
    path = (home / "logs_2.sqlite").resolve()
    try:
        with closing(sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)) as db:
            query = """
                SELECT ts, ts_nanos, feedback_log_body FROM logs
                WHERE thread_id = ? AND target = 'codex_core::responses_retry'
                  AND ts >= ? AND ts <= ?
                ORDER BY ts DESC, ts_nanos DESC
            """
            count = 0
            latest = None
            for ts, nanos, body in db.execute(
                query, (thread_id, start, end or 2**63 - 1)
            ):
                # Tracing spans and messages may both identify the same turn.
                ids = re.findall(r'\bturn[._]id="?([\w-]+)', body or "")
                if turn_id in ids:
                    count += 1
                    if latest is None:
                        time = datetime.fromtimestamp(ts, UTC)
                        latest = f"{time:%Y-%m-%dT%H:%M:%S}.{nanos // 1_000_000:03}Z"
            if (
                not count
                and not db.execute(
                    "SELECT 1 FROM logs WHERE thread_id = ? AND ts <= ? LIMIT 1",
                    (thread_id, start),
                ).fetchone()
            ):
                return None
    except sqlite3.Error:
        return None
    return {"count": count, "last_at": latest}


def tool_result(item, timestamp):
    result = {"at": timestamp, "type": item["type"], "status": item.get("status")}
    code = item.get("exit_code")
    if code is not None:
        result["exit_code"] = code
    # A pipeline can exit successfully after a Python subprocess failed.
    output = item.get("aggregated_output") or ""
    _, traceback, detail = output.rpartition("Traceback (most recent call last):")
    if traceback:
        error = re.search(r"^([A-Za-z]+(?:Error|Exception)):", detail, re.MULTILINE)
        if error and hasattr(builtins, error[1]):
            result["exception"] = error[1]
    return result


def status(home, thread, turn):
    thread_id = thread["id"]
    result = {
        "thread_id": thread_id,
        "agent": thread["agent_path"],
        "turn_id": None,
        "model": None,
        "reasoning_effort": None,
        "last_input_tokens": None,
        "last_activity": None,
        "last_tool": None,
        "last_tool_error": None,
        "blocker": "unknown",
    }
    start = end = None
    pending = {}
    for record in turn_records(home, thread_id, thread["rollout_path"], turn):
        kind = record["type"]
        payload = record["payload"]
        timestamp = record.get("timestamp")
        if kind == "event_msg" and payload["type"] == "task_started":
            result["turn_id"] = payload.get("turn_id")
            start = payload.get("started_at")
        if payload.get("turn_id", result["turn_id"]) != result["turn_id"]:
            continue
        if payload.get("thread_id", thread_id) != thread_id:
            continue
        if kind == "turn_context":
            result["model"] = payload.get("model")
            result["reasoning_effort"] = payload.get("effort")
        elif kind == "token_usage_record":
            result["last_input_tokens"] = payload["usage"].get("input_tokens")
        elif kind == "response_item" and payload.get("type") in (
            "function_call",
            "custom_tool_call",
            "function_call_output",
            "custom_tool_call_output",
        ):
            result["last_activity"] = {"at": timestamp, "type": payload["type"]}
        elif kind == "event_msg":
            event = payload["type"]
            if event == "token_count":
                usage = (payload.get("info") or {}).get("last_token_usage")
                if usage:
                    result["last_input_tokens"] = usage.get("input_tokens")
                continue
            if event == "item_completed":
                item = payload["item"]
                event = item["type"]
                if event in (
                    "CommandExecution",
                    "FileChange",
                    "McpToolCall",
                    "CollabAgentToolCall",
                ):
                    tool = tool_result(item, timestamp)
                    result["last_tool"] = tool
                    if (
                        tool.get("exit_code")
                        or tool.get("exception")
                        or tool["status"] in ("failed", "declined")
                    ):
                        result["last_tool_error"] = tool
                    pending.pop(item.get("id"), None)
            if event in (
                "exec_approval_request",
                "apply_patch_approval_request",
                "request_permissions",
            ):
                pending[payload.get("call_id")] = "waiting_for_approval"
            elif event in ("request_user_input", "blocked"):
                pending[payload.get("call_id")] = event
            elif event in ("approval_response", "user_input_response"):
                pending.pop(payload.get("call_id"), None)
            result["last_activity"] = {"at": timestamp, "type": event}
            if event in ("task_complete", "turn_aborted"):
                end = payload.get("completed_at")
                pending.clear()
                break

    if pending:
        result["blocker"] = next(reversed(pending.values()))
    result["retries"] = retries(home, thread_id, result["turn_id"], start, end)
    return result


if __name__ == "__main__":
    sys.exit(run(__doc__, status, select_turn=True))
