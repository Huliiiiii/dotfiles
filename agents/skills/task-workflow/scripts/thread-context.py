#!/usr/bin/env -S python3 -B
"""Show the latest recorded input size for selected local Codex threads."""

import json
import mmap
import os
import sys

from thread_lookup import run


def last_input(path):
    with open(path, "rb") as file:
        if not os.fstat(file.fileno()).st_size:
            raise ValueError("empty rollout")
        with mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as log:
            end = len(log)
            while (pos := log.rfind(b'"token_count"', 0, end)) >= 0:
                start = log.rfind(b"\n", 0, pos) + 1
                end = start
                log.seek(start)
                line = log.readline()
                try:
                    event = json.loads(line)
                except (json.JSONDecodeError, UnicodeDecodeError):
                    if line.endswith(b"\n"):
                        raise
                    continue
                payload = event["payload"]
                if event["type"] != "event_msg" or payload.get("type") != "token_count":
                    continue
                info = payload.get("info")
                if info and info.get("last_token_usage"):
                    usage = info["last_token_usage"]
                    return {
                        "timestamp": event["timestamp"],
                        "last_input_tokens": usage["input_tokens"],
                        "cached_input_tokens": usage["cached_input_tokens"],
                        "context_window": info.get("model_context_window"),
                    }
    raise ValueError("no recorded input usage")


def context(home, thread, turn):
    return {
        "thread_id": thread["id"],
        "agent": thread["agent_path"],
        "model": thread["model"],
        **last_input(thread["rollout_path"]),
    }


if __name__ == "__main__":
    sys.exit(run(__doc__, context))
