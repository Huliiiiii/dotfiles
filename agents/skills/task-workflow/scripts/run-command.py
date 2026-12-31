#!/usr/bin/env python3
import argparse
import os
import re
import signal
import subprocess
import sys
import tempfile
from collections import deque
from pathlib import Path

DIAGNOSTIC = re.compile(
    r"\b(?:error|fatal|failed|panic|panicked|traceback|assertionerror)\b"
    r"|:\d+:\d+|^test result:",
    re.IGNORECASE,
)


def preview(stream, limit, pattern):
    start = ""
    end = deque()
    total = end_size = matches = 0
    excerpts = []
    remaining = limit

    progress = ""
    while True:
        line = stream.readline(65536)
        if line.endswith("\r"):
            progress = line[:-1] or progress
            continue
        if not line:
            if not progress:
                break
            line = progress
        progress = ""
        total += len(line)
        if len(start) < limit:
            start += line[: limit - len(start)]

        end.append(line)
        end_size += len(line)
        while end_size - len(end[0]) >= limit:
            end_size -= len(end.popleft())

        match = pattern.search(line)
        if not match:
            continue
        matches += 1
        if remaining:
            offset = max(0, match.start() - remaining // 3)
            excerpt = line[offset : offset + remaining]
            excerpts.append(excerpt)
            remaining -= len(excerpt)

    if total <= limit:
        return start, matches
    if matches:
        return "".join(excerpts), matches
    separator = "\n…\n" if limit >= 6 else ""
    available = limit - len(separator)
    split = available // 3
    return start[:split] + separator + "".join(end)[split - available :], 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=12000)
    parser.add_argument("--match")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    if len(args.command) < 2 or args.command[0] != "--":
        parser.error("expected -- COMMAND [ARG ...]")
    try:
        pattern = re.compile(args.match) if args.match is not None else DIAGNOSTIC
    except re.error as error:
        parser.error(str(error))

    with tempfile.NamedTemporaryFile(delete=False, suffix=".log") as log:
        path = Path(log.name)
        try:
            result = subprocess.run(
                args.command[1:], check=False, stdout=log, stderr=subprocess.STDOUT
            )
        except OSError as error:
            path.unlink()
            parser.exit(
                127 if isinstance(error, FileNotFoundError) else 126, f"{error}\n"
            )

    with path.open(encoding="utf-8", errors="replace", newline="") as stream:
        output, matches = preview(stream, args.limit, pattern)
    encoded = output.encode("utf-8")
    with path.open("rb") as raw:
        unchanged = raw.read(len(encoded) + 1) == encoded

    sys.stdout.buffer.write(encoded)
    sys.stdout.flush()
    if output and not output.endswith("\n"):
        print(file=sys.stderr)

    code = result.returncode
    status = [f"signal={-code}" if code < 0 else f"exit={code}"]
    if unchanged and not output:
        status.append("empty")
    if args.match is not None or not unchanged:
        status.append(f"matches={matches}")
    if unchanged:
        path.unlink()
    else:
        status.append(f"preview log={path}")
    print(" ".join(status), file=sys.stderr, flush=True)
    if code < 0:
        if -code not in (signal.SIGKILL, signal.SIGSTOP):
            signal.signal(-code, signal.SIG_DFL)
        os.kill(os.getpid(), -code)
    return code


if __name__ == "__main__":
    sys.exit(main())
