import hashlib
import os
from collections import defaultdict
from datetime import datetime

from .commands import changed_paths, command_parts, local_path
from .logs import event_time, parent_thread, response_record, session_events
from .usage import first_response, percentage, request_cost, summarize

RECHECK_FIELDS = ("workspace", "model", "parent_thread_id", "child_thread_id")


def recheck_turns(path, end, warnings):
    thread = parent = turn = batch = None
    cwd = None
    for event in session_events(path, end, warnings):
        if event is None:
            batch = None
            continue
        payload = event["payload"]
        kind = event["type"]
        item_type = payload.get("type")
        if kind == "session_meta" and not thread:
            thread = payload["id"]
            cwd = local_path(payload.get("cwd"))
            parent = parent_thread(payload)
        if not thread:
            continue
        if kind == "event_msg" and item_type == "task_started":
            if turn:
                yield turn
            batch = None
            turn = {
                "thread": thread,
                "parent": parent,
                "id": payload.get("turn_id"),
                "start": event_time(event),
                "finish": None,
                "requests": [],
                "edits": {},
                "successful": {},
                "batches": {},
                "cwd": cwd,
            }
            if turn["start"] >= end:
                return
        if not turn or payload.get("thread_id", thread) != thread:
            continue
        if payload.get("turn_id", turn["id"]) != turn["id"]:
            continue
        if kind == "turn_context":
            turn["cwd"] = local_path(payload.get("cwd")) or cwd
        elif kind == "event_msg" and item_type in {"task_complete", "turn_aborted"}:
            turn["finish"] = event_time(event)
            yield turn
            turn = batch = None
        elif (
            kind == "response_item"
            and item_type == "custom_tool_call"
            and payload.get("name") == "exec"
        ):
            batch = {
                "id": payload.get("call_id"),
                "responses": set(),
                "mixed": False,
                "commands": [],
            }
        elif kind == "response_item" and item_type == "custom_tool_call_output" and batch:
            if batch["commands"]:
                if (
                    payload.get("call_id") == batch["id"]
                    and batch["id"]
                    and len(batch["responses"]) == 1
                    and None not in batch["responses"]
                ):
                    (response,) = batch["responses"]
                    turn["batches"][response] = batch
                else:
                    warnings["command batches without a unique response excluded"] += 1
            batch = None
        elif kind == "token_usage_record" and payload.get("thread_id") == thread:
            timestamp = event_time(event)
            turn["requests"].append((timestamp, response_record(payload)))
            if batch:
                batch["responses"].add(payload.get("response_id"))
        elif kind == "event_msg" and item_type == "item_completed":
            item = payload["item"]
            if item["type"] not in {"CommandExecution", "FileChange"}:
                if batch and item["type"] not in {"Reasoning", "AgentMessage"}:
                    batch["mixed"] = True
                continue
            timestamp = event_time(event)
            if item["type"] == "FileChange":
                if batch:
                    batch["mixed"] = True
                if item.get("status") != "completed":
                    continue
                for name in changed_paths(item):
                    target = os.path.normpath(os.path.join(turn["cwd"] or "", name))
                    turn["edits"].setdefault(target, timestamp)
            else:
                started = payload.get("started_at_ms")
                started = started / 1000 if started is not None else timestamp
                parts = command_parts(item)
                if not parts and batch:
                    batch["mixed"] = True
                for action, signature, paths, success in parts:
                    if action and success:
                        turn["successful"].setdefault(signature, timestamp)
                    if batch:
                        batch["commands"].append((started, action, signature, paths))
    if turn:
        yield turn


def collect_turns(paths, older, start, end, warnings):
    turns = {}
    earliest = start
    for path in paths:
        for turn in recheck_turns(path, end, warnings):
            if not turn["requests"]:
                continue
            key = turn["thread"], turn["id"]
            if any(start <= t < end for t, _ in turn["requests"]):
                earliest = min(earliest, turn["start"])
            if key not in turns or len(turn["requests"]) > len(turns[key]["requests"]):
                turns[key] = turn
    if earliest < start:
        for modified, path in older:
            if modified >= earliest:
                for turn in recheck_turns(path, end, warnings):
                    if turn["parent"] and turn["requests"]:
                        turns.setdefault((turn["thread"], turn["id"]), turn)
    return turns.values()


def command_matches(command, workers):
    began, kind, signature, paths = command
    if not kind:
        return
    for child in workers:
        active = child["finish"] is None or began < child["finish"]
        if kind in {"read", "diff"} and any(
            child["edits"].get(path, began) < began for path in paths
        ):
            yield child["thread"], child["id"], kind + "_after_edit", active
        if child["successful"].get(signature, began) < began:
            category = "repeat_verify" if kind == "verify" else "repeat_read"
            yield child["thread"], child["id"], category, active


def recheck_candidate(batch, workers):
    hits = set()
    mixed = batch["mixed"]
    for command in batch["commands"]:
        matches = list(command_matches(command, workers))
        mixed |= not matches
        hits.update(matches)
    if hits:
        return {
            "mixed": mixed,
            "matches": [
                {
                    "child_thread_id": child,
                    "child_turn_id": task,
                    "category": category,
                    "before_completion": active,
                }
                for child, task, category, active in sorted(hits)
            ],
        }


def recheck_totals(records, candidates):
    selected = [records[key] for key in candidates]
    total = sum(record["usage"]["total_tokens"] for record in records.values())
    mixed = sum(row["mixed"] for row in candidates.values())
    usage = summarize(selected, api_usd=True)
    return {
        "parent_requests": len(records),
        "request_pct": percentage(len(selected), len(records)),
        "parent_tokens": total,
        "token_pct": percentage(usage["total"], total),
        "candidate_only": len(selected) - mixed,
        "mixed": mixed,
        **usage,
    }


def parent_rechecks(paths, older, start, end, warnings, fields, zone):
    turns = collect_turns(paths, older, start, end, warnings)
    children = defaultdict(list)
    for turn in turns:
        roots = {r.get("root_turn_id") for _, r in turn["requests"]}
        if len(roots) == 1 and turn["parent"] and (root := roots.pop()):
            children[turn["parent"], root].append(turn)

    parents = {}
    candidates = {}
    groups = defaultdict(dict)
    seen = set()
    for turn in turns:
        thread = turn["thread"]
        workspace = turn["cwd"]
        if workspace:
            workspace = hashlib.sha256(workspace.encode()).hexdigest()[:12]
        for timestamp, record in turn["requests"]:
            if not start <= timestamp < end:
                continue
            root = record.get("root_turn_id")
            workers = children.get((thread, root))
            if not workers or not first_response(record, seen, warnings, required=True):
                continue
            response = record["response_id"]
            parents[response] = record
            dimensions = {
                "workspace": workspace,
                "model": record["model"],
                "parent_thread_id": thread,
            }
            for worker in workers:
                group = {**dimensions, "child_thread_id": worker["thread"]}
                groups[tuple(group[key] for key in fields)][response] = record
            batch = turn["batches"].get(response)
            if batch and (candidate := recheck_candidate(batch, workers)):
                record["_cost"] = request_cost(record)
                candidates[response] = {
                    "timestamp": datetime.fromtimestamp(timestamp, zone).isoformat(),
                    "response_id": response,
                    "root_turn_id": root,
                    "turn_id": turn["id"],
                    **dimensions,
                    **candidate,
                    **summarize([record], api_usd=True),
                }

    rows = []
    for key, records in groups.items():
        group = dict(zip(fields, key))
        selected = {
            response: candidates[response]
            for response in records
            if response in candidates
            and (
                "child_thread_id" not in group
                or any(
                    hit["child_thread_id"] == group["child_thread_id"]
                    for hit in candidates[response]["matches"]
                )
            )
        }
        rows.append({**group, **recheck_totals(records, selected)})
    by_purpose = []
    for mixed in (False, True):
        selected = [parents[key] for key, row in candidates.items() if row["mixed"] == mixed]
        if selected:
            by_purpose.append(
                {
                    "purpose": "mixed" if mixed else "candidate_only",
                    **summarize(selected, api_usd=True),
                }
            )
    return {
        "by_purpose": by_purpose,
        "rows": sorted(rows, key=lambda row: row["total"], reverse=True),
        "total": recheck_totals(parents, candidates),
        "candidates": sorted(candidates.values(), key=lambda row: row["timestamp"]),
    }
