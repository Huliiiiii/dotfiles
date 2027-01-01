from collections import Counter, defaultdict

from .logs import event_time, inferred_role, response_record, session_events, subagent

# Standard credits per million uncached input, cached input and output tokens.
# https://help.openai.com/en/articles/12642688 (2026-12-17)
RATES = {
    "gpt-6.3-astra": (200, 10, 1000),
    "gpt-6.2-astra": (200, 10, 1000),
    "gpt-6.2-sol": (50, 2.5, 250),
    "gpt-6.1-sol": (50, 2.5, 250),
    "gpt-6.1-terra": (25, 1.25, 125),
    "gpt-6-astra": (250, 25, 1250),
    "gpt-6-sol": (50, 5, 250),
    "gpt-6-luna": (2.5, 0.25, 12.5),
    "gpt-5.6-sol": (125, 12.5, 750),
    "gpt-5.6-terra": (50, 5, 300),
    "gpt-5.6-luna": (5, 0.5, 30),
    "gpt-5.3-codex": (43.75, 4.375, 350),
    "gpt-5.2": (43.75, 4.375, 350),
}

DIMENSIONS = (
    "role",
    "model",
    "effort",
    "parent_role",
    "parent_thread_id",
    "session_id",
    "thread_id",
    "root_turn_id",
    "turn_id",
)


def read_rollout(path, start, end, warnings):
    meta = None
    role = None
    efforts = {}
    records = []
    has_token_count = False
    for event in session_events(path, end, warnings):
        if event is not None:
            payload = event["payload"]
            match event["type"]:
                case "session_meta" if meta is None:
                    meta = payload
                case "turn_context":
                    efforts[payload.get("turn_id")] = payload.get("effort") or "unknown"
                case "response_item" if (
                    payload.get("type") == "custom_tool_call" and payload.get("name") == "exec"
                ):
                    command = payload["input"]
                    role = role or inferred_role(command)
                case "token_usage_record":
                    timestamp = event_time(event)
                    if start <= timestamp < end:
                        # Only usage is per response. The other counters are cumulative.
                        records.append(response_record(payload))
                case "event_msg" if (
                    payload.get("type") == "token_count"
                    and payload.get("info")
                    and not has_token_count
                ):
                    has_token_count = start <= event_time(event) < end
    if not records:
        if has_token_count:
            warnings["files with only usage snapshots in this window (excluded)"] += 1
        return
    if not meta:
        warnings["requests without session metadata"] += len(records)
        return

    agent = subagent(meta)
    spawn = agent.get("thread_spawn", {})
    parent = spawn.get("parent_thread_id")
    if parent:
        role = role or spawn.get("agent_role") or "unknown"
    else:
        role = "unknown" if agent else "main"

    for record in records:
        if record["thread_id"] != meta["id"]:
            warnings["inherited requests ignored"] += 1
            continue
        auto = agent.get("other") == "guardian" or record["model"] == "codex-auto-review"
        record["role"] = "auto-review" if auto else role
        record["parent_thread_id"] = None if auto else parent
        record["effort"] = efforts.get(record["turn_id"], "unknown")
        yield record


def first_response(record, seen, warnings, *, required=False):
    response = record.get("response_id")
    if not response:
        if required:
            warnings["requests without response ID excluded"] += 1
            return False
        warnings["requests without response ID (not deduplicated)"] += 1
    elif response in seen:
        warnings["duplicate responses ignored"] += 1
        return False
    seen.add(response)
    return True


def request_cost(record):
    usage = record["usage"]
    cached = usage["cached_input_tokens"]
    uncached = usage["input_tokens"] - cached
    output = usage["output_tokens"]
    if min(uncached, cached, output) < 0 or uncached + cached + output != usage["total_tokens"]:
        raise ValueError(f"inconsistent token counts in {record['response_id']}")
    model = record["model"]
    tokens = Counter(uncached=uncached, cached=cached, output=output, total=usage["total_tokens"])
    if model in RATES:
        input_rate, cached_rate, output_rate = RATES[model]
        cost = uncached * input_rate + cached * cached_rate + output * output_rate
        tokens["standard_credits"] = cost
        tokens["adjusted_credits"] = cost / 3 if model == "gpt-6.3-astra" else cost
    else:
        tokens["unpriced"] = 1
    return tokens


def summarize(records, *, api_usd=False):
    threads = defaultdict(set)
    totals = Counter(uncached=0, cached=0, output=0, total=0)
    for record in records:
        threads[record["thread_id"]].add((record["root_turn_id"], record["turn_id"]))
        totals.update(record["_cost"] if "_cost" in record else request_cost(record))
    unpriced = totals.pop("unpriced", 0)
    for field in ("standard_credits", "adjusted_credits"):
        totals[field] = totals[field] / 1_000_000 if field in totals else None
    totals["unpriced"] = unpriced
    if api_usd:
        adjusted = totals["adjusted_credits"]
        totals["adjusted_api_usd"] = adjusted / 25 if adjusted is not None else None
    return {
        "threads": len(threads),
        "turns": sum(map(len, threads.values())),
        "requests": len(records),
        **totals,
    }


def percentage(part, total):
    return 100 * part / total if total else None


def reuse(records):
    roots = defaultdict(set)
    turns = set()
    for record in records:
        thread = record["thread_id"]
        root = record["root_turn_id"]
        roots[thread].add(root)
        turns.add((thread, root, record["turn_id"]))
    counts = [len(ids) for ids in roots.values()]
    return {
        "threads": len(roots),
        "turns": len(turns),
        "thread_roots": sum(counts),
        "multi_root_threads": sum(count > 1 for count in counts),
        "extra_roots": sum(counts) - len(roots),
        "extra_turns_within_root": len(turns) - sum(counts),
        "max_roots": max(counts, default=0),
    }


def usage_report(paths, start, end, warnings, args):
    seen = set()
    roles = {}
    groups = defaultdict(list)
    records = []
    for path in paths:
        for record in read_rollout(path, start, end, warnings):
            if not first_response(record, seen, warnings):
                continue
            roles[record["thread_id"]] = record["role"]
            if record["parent_thread_id"] or not (args.reuse or args.delegation):
                if not args.reuse:
                    record["_cost"] = request_cost(record)
                records.append(record)

    fields = args.group_by or (["parent_role", "role"] if args.delegation else ["role"])
    for record in records:
        parent = record["parent_thread_id"]
        if parent:
            fallback = "main" if parent == record.get("session_id") else "unknown"
            record["parent_role"] = roles.get(parent, fallback)
        groups[tuple(record.get(key) for key in fields)].append(record)

    aggregate = reuse if args.reuse else summarize
    rows = [{**dict(zip(fields, key)), **aggregate(group)} for key, group in groups.items()]
    sort_key = "turns" if args.reuse else "standard_credits"
    rows.sort(key=lambda row: row[sort_key] or 0, reverse=True)
    return {"rows": rows, "total": aggregate(records)}
