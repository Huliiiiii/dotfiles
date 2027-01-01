"""Summarize local Codex response usage, including archived rollouts."""

import argparse
import json
import os
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from compression import zstd

from .handoffs import handoff_candidates
from .logs import rollouts
from .rechecks import RECHECK_FIELDS, parent_rechecks
from .traces import TRACE_MODES, trace_report
from .usage import DIMENSIONS, usage_report


def parse_args():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Standard credits use known model rates only. Adjusted credits divide only the "
        "GPT-6.3 Astra portion by 3. Included plan usage and actual charges are unknown. "
        "Child roles are inferred from the role guides loaded by each thread.",
    )
    parser.add_argument("--codex-home", type=Path, default=os.getenv("CODEX_HOME", "~/.codex"))
    parser.add_argument(
        "--timezone", default="Asia/Hong_Kong", help="IANA time zone (default: Asia/Hong_Kong)"
    )
    dates = parser.add_mutually_exclusive_group()
    dates.add_argument("--today", action="store_true", help="current calendar day (default)")
    dates.add_argument(
        "--start", type=datetime.fromisoformat, help="inclusive ISO date or datetime"
    )
    parser.add_argument(
        "--end",
        type=datetime.fromisoformat,
        help="exclusive ISO date or datetime (default: next midnight after start date)",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--reuse",
        action="store_true",
        help="count distinct root turns per child thread and follow-ups within each root turn",
    )
    mode.add_argument(
        "--delegation", action="store_true", help="child usage by direct parent and child role"
    )
    mode.add_argument(
        "--handoffs",
        action="store_true",
        help="review child turns completed in the window with at most 2 direct functions.exec "
        "calls across models or fewer than 5 on the same model. Excludes descendants' calls. "
        "The first task in a thread is counted as a spawn, later tasks as follow-ups.",
    )
    mode.add_argument(
        "--parent-rechecks",
        action="store_true",
        help="Flag possible parent rechecks of child work. Usage covers entire matching requests, not potential savings.",
    )
    parser.add_argument(
        "--group-by",
        nargs="+",
        metavar="FIELD",
        help="group usage by one or more fields: "
        + ", ".join(DIMENSIONS)
        + ". For --parent-rechecks: "
        + ", ".join(RECHECK_FIELDS),
    )
    parser.add_argument("--json", action="store_true", help="print machine-readable results")
    for name, help_text in TRACE_MODES.items():
        parser.add_argument("--" + name.replace("_", "-"), action="store_true", help=help_text)
    args = parser.parse_args()
    args.traces = any(getattr(args, key) for key in TRACE_MODES)
    dimensions = RECHECK_FIELDS if args.parent_rechecks else DIMENSIONS
    if args.group_by and not set(args.group_by).issubset(dimensions):
        parser.error("available grouping fields: " + ", ".join(dimensions))
    if args.traces and (
        args.group_by or args.reuse or args.delegation or args.handoffs or args.parent_rechecks
    ):
        parser.error("trace reports cannot be combined with grouping or other report modes")
    if args.reuse and args.group_by:
        parser.error("--reuse groups results by role and does not support --group-by")
    if args.handoffs and args.group_by:
        parser.error("--handoffs reports individual child turns and does not support --group-by")
    if args.end and not args.start:
        parser.error("--end requires --start")
    try:
        zone = ZoneInfo(args.timezone)
    except (ZoneInfoNotFoundError, ValueError):
        parser.error(f"unknown time zone: {args.timezone}")

    def local(value):
        return value.astimezone(zone) if value.tzinfo else value.replace(tzinfo=zone)

    args.start = (
        local(args.start)
        if args.start
        else datetime.now(zone).replace(hour=0, minute=0, second=0, microsecond=0)
    )
    args.end = (
        local(args.end)
        if args.end
        else args.start.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
    )
    if args.start.timestamp() >= args.end.timestamp():
        parser.error("--end must be later than --start")
    return args


def report(args):
    warnings = Counter()
    start, end = args.start.timestamp(), args.end.timestamp()
    home = args.codex_home.expanduser()
    older = [] if args.parent_rechecks else None
    paths = rollouts(home, start, older)
    if args.parent_rechecks:
        result = parent_rechecks(
            paths, older, start, end, warnings, args.group_by or RECHECK_FIELDS, args.start.tzinfo
        )
    elif args.traces:
        result = trace_report(paths, start, end, warnings, args)
    elif args.handoffs:
        rows = handoff_candidates(paths, start, end, warnings)
        result = {"rows": rows, "total": {"candidates": len(rows)}}
    else:
        result = usage_report(paths, start, end, warnings, args)
    return {
        "start": args.start.isoformat(),
        "end_exclusive": args.end.isoformat(),
        **result,
        "warnings": warnings,
    }


def display(value):
    if value is None:
        return "-"
    if isinstance(value, float):
        return f"{value:.3f}"
    return str(value)


def print_rows(rows):
    columns = list(rows[0])
    table = [columns] + [[display(row.get(key, "")) for key in columns] for row in rows]
    widths = [max(map(len, column)) for column in zip(*table)]
    for line in table:
        print("  ".join(value.rjust(width) for value, width in zip(line, widths)))


def print_table(result, handoffs=False, trace=False):
    rows = list(result["rows"])
    if handoffs:
        print(
            f"{len(rows)} review candidates. Direct functions.exec calls only. "
            "Descendants' calls are excluded. No savings inferred."
        )
    if rows:
        columns = list(rows[0])
        if not handoffs:
            rows.append({columns[0]: "TOTAL", **result["total"]})
        print_rows(rows)
        if "standard_credits" in result["total"]:
            print(
                "Standard credits are estimates for priced requests only, independent of subscription allowances. Adjusted credits divide GPT-6.3 Astra by three."
            )
    elif not handoffs:
        print("No matching events." if trace else "No matching token_usage_record events.")


def main():
    args = parse_args()
    try:
        result = report(args)
    except (OSError, ValueError, KeyError, EOFError, zstd.ZstdError) as error:
        sys.exit(f"Cannot summarize Codex usage: {error}")
    if args.json:
        print(json.dumps(result, indent=2))
        return

    print(f"[{result['start']}, {result['end_exclusive']})")
    if args.parent_rechecks:
        print(
            "Possible rechecks. Percentages use all parent requests and tokens in root turns with direct children. Child groups can overlap."
        )
        print(
            "Full request usage, not savings. Adjusted API USD excludes Fast and long-context premiums. Workspace IDs are SHA-256 prefixes of working directories."
        )
        print_table(result)
        if result["by_purpose"]:
            print_rows(result["by_purpose"])
        for row in result["candidates"]:
            print(
                row["timestamp"],
                row["response_id"],
                row["root_turn_id"],
                "mixed" if row["mixed"] else "candidate_only",
                row["total"],
            )
            for hit in row["matches"]:
                print(
                    " ",
                    hit["child_thread_id"],
                    hit["category"],
                    "before_completion" if hit["before_completion"] else "after_completion",
                )
    elif args.traces:
        for name in TRACE_MODES:
            if name in result:
                print(name)
                print_table(result[name], trace=True)
                for candidate in result[name].get("candidates", []):
                    print("  ".join(f"{key}={value}" for key, value in candidate.items()))
    else:
        print_table(result, args.handoffs)
    for warning, count in result["warnings"].items():
        print(f"{warning}: {count}", file=sys.stderr)
