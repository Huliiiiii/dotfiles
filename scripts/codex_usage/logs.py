import json
import re
from datetime import datetime

from compression import zstd

ROLE = re.compile(r"roles/(coder|scout|researcher|reviewer|oracle|runner|writer|operator)\b")


def raise_error(error):
    raise error


def rollouts(home, start, older=None):
    roots = [home / name for name in ("sessions", "archived_sessions") if (home / name).is_dir()]
    if not roots:
        raise FileNotFoundError(f"no sessions or archived_sessions under {home}")
    for root in roots:
        for directory, _, names in root.walk(on_error=raise_error):
            for name in names:
                if not name.endswith((".jsonl", ".jsonl.zst")):
                    continue
                path = directory / name
                # An old thread can be resumed today. Only skip files last written before the window.
                modified = path.stat().st_mtime
                if modified >= start:
                    yield path
                elif older is not None:
                    older.append((modified, path))


def rollout_events(path, warnings):
    opener = zstd.open if path.suffix == ".zst" else open
    with opener(path, "rb") as stream:
        for line in stream:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                warnings["malformed lines"] += 1
                yield None


def inferred_role(command):
    match = ROLE.search(command)
    if not match:
        return None
    # Code reviewers sometimes load the writing guides too.
    if (
        match[1] == "reviewer"
        and "writing-review" in command
        and "software-engineering" not in command
    ):
        return "writing-review"
    return match[1]


def event_time(event):
    return datetime.fromisoformat(event["timestamp"]).timestamp()


def session_events(path, end, warnings):
    started = False
    for event in rollout_events(path, warnings):
        if event and event["type"] == "session_meta":
            if started:
                continue
            if event_time(event) >= end:
                return
            started = True
        yield event


def subagent(meta):
    source = meta.get("source")
    return source.get("subagent", {}) if isinstance(source, dict) else {}


def parent_thread(meta):
    return subagent(meta).get("thread_spawn", {}).get("parent_thread_id")


def response_record(payload):
    payload.pop("turn_token_usage", None)
    payload.pop("thread_token_usage", None)
    return payload
