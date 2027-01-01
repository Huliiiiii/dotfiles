from collections import defaultdict

from .logs import event_time, parent_thread, session_events


def completed_handoffs(path, start, end, warnings, models):
    thread = parent = turn = None
    first_task = True
    for event in session_events(path, end, warnings):
        if event is None:
            # A damaged line could be a missing exec or a turn boundary.
            turn = None
            continue
        payload = event["payload"]
        kind = event["type"]
        if kind == "session_meta" and not thread:
            thread = payload["id"]
            parent = parent_thread(payload)
            continue
        if kind == "token_usage_record" and thread and payload.get("thread_id") == thread:
            # Parent requests can precede the window. Ignore inherited responses.
            response_turn = payload.get("turn_id")
            models[thread, response_turn].add(payload.get("model") or None)
            if turn and turn == response_turn:
                has_response = True
            continue
        if not parent:
            continue

        item = payload.get("type")
        if kind == "event_msg" and item == "task_started":
            attribution = payload.get("turn_attribution") or {}
            turn = payload.get("turn_id")
            parent_turn = attribution.get("parent_turn_id")
            handoff = "spawn" if first_task else "followup"
            first_task = False
            has_response = False
            batches = 0
            calls = set()
            outputs = set()
            delegated = False
            ran_command = False
        elif turn and kind == "response_item":
            name = payload.get("name")
            if item == "custom_tool_call":
                calls.add(payload.get("call_id") if name else None)
                batches += name == "exec"
            elif item == "custom_tool_call_output":
                outputs.add(payload.get("call_id"))
            elif item == "function_call" and name in ("spawn_agent", "followup_task"):
                delegated = True
        elif turn and kind == "event_msg" and item == "item_completed":
            ran_command |= payload["item"].get("type") == "CommandExecution"
        elif kind == "event_msg" and item == "turn_aborted":
            turn = None
        elif turn and kind == "event_msg" and item == "task_complete":
            completed = event_time(event)
            if start <= completed < end:
                if (
                    not parent_turn
                    or not has_response
                    or turn != payload.get("turn_id")
                    or calls != outputs
                    or None in calls
                    or (ran_command and not batches)
                ):
                    warnings["incomplete handoff records excluded"] += 1
                else:
                    yield {
                        "handoff": handoff,
                        "exec_batches": batches,
                        "delegated": delegated,
                        "parent_thread_id": parent,
                        "parent_turn_id": parent_turn,
                        "thread_id": thread,
                        "turn_id": turn,
                    }
            turn = None


def handoff_candidates(paths, start, end, warnings):
    models = defaultdict(set)
    turns = {}
    for path in paths:
        for row in completed_handoffs(path, start, end, warnings, models):
            key = row["thread_id"], row["turn_id"]
            if turns.setdefault(key, row) != row:
                turns[key] = None

    rows = []
    for key, row in turns.items():
        if not row:
            warnings["conflicting handoff records excluded"] += 1
            continue
        parent = row["parent_thread_id"], row["parent_turn_id"]
        if any(len(models[k]) != 1 or None in models[k] for k in (parent, key)):
            warnings["handoffs without unambiguous parent and child models excluded"] += 1
            continue
        (parent_model,) = models[parent]
        (model,) = models[key]
        limit = 4 if model == parent_model else 2
        if row["exec_batches"] <= limit:
            rows.append({**row, "parent_model": parent_model, "model": model})
    rows.sort(key=lambda row: (row["parent_turn_id"], row["turn_id"]))
    return rows
