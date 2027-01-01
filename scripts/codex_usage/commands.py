import os
import re
import shlex
from pathlib import Path


def command_script(item):
    command = item["command"]
    return command[-1] if command[1:2] in (["-lc"], ["-c"]) else shlex.join(command)


def command_kind(words):
    tool = os.path.basename(words[0])
    if tool in {"cat", "sed", "head", "tail", "rg", "grep", "nl", "awk", "bat"}:
        return "read"
    if words[:2] == ["git", "diff"] or tool == "diff":
        return "diff"
    if (
        tool in {"pytest", "ruff", "tsc", "clippy-driver", "oxlint"}
        or tool in {"python", "python3"}
        and {"pytest", "unittest", "py_compile"} & set(words)
        or tool in {"cargo", "npm", "pnpm", "bun", "yarn", "go", "make", "just"}
        and {"test", "check", "clippy", "lint", "build", "typecheck"} & set(words)
    ):
        return "verify"


def local_path(path):
    if path and path.startswith("file:"):
        return str(Path.from_uri(path))
    return os.path.normpath(path) if path else None


def command_paths(words, directory):
    paths = set()
    for arg in words[1:]:
        if arg.startswith("-"):
            continue
        match = re.fullmatch(r"([^{}]*)\{([^{}]*,[^{}]*)\}([^{}]*)", arg)
        names = [match[1] + name + match[3] for name in match[2].split(",")] if match else [arg]
        paths.update(os.path.normpath(os.path.join(directory, name)) for name in names)
    return paths


def command_parts(item):
    cwd = local_path(item.get("cwd"))
    if not cwd or not item.get("command"):
        return []
    script = command_script(item)
    if "<<" in script or "$(" in script or "`" in script:
        return []
    lexer = shlex.shlex(script.replace("\n", ";"), posix=True, punctuation_chars=";&|")
    lexer.whitespace_split = True
    parts = []
    words = []
    try:
        for token in [*lexer, ";"]:
            if token not in {";", "&&", "||", "|", "&"}:
                words.append(token)
                continue
            if words:
                parts.append((words, token))
                words = []
    except ValueError:
        return []

    if any(separator in {"||", "&"} for _, separator in parts):
        return []
    success = item.get("exit_code") == 0
    last_chain = 0
    for index, (_, separator) in enumerate(parts[:-1]):
        if separator != "&&":
            last_chain = index + 1
    result = []
    for index, (words, _) in enumerate(parts):
        if words[0] == "cd" and len(words) == 2:
            cwd = os.path.normpath(os.path.join(cwd, words[1]))
            continue
        directory = cwd
        if words[:2] == ["git", "-C"] and len(words) >= 4:
            directory = os.path.normpath(os.path.join(cwd, words[2]))
            words = ["git", *words[3:]]
        kind = command_kind(words)
        paths = command_paths(words, directory) if kind in {"read", "diff"} else set()
        if kind == "diff" and "--check" in words:
            kind = "verify"
        result.append((kind, (directory, tuple(words)), paths, success and index >= last_chain))
    return result


def followup_commands(item):
    if item.get("exit_code") != 0:
        return []
    directory = local_path(item["cwd"])
    commands = []
    for part in re.split(r"[;\n|&]+", command_script(item)):
        try:
            words = shlex.split(part)
        except ValueError:
            continue
        if words and (kind := command_kind(words)):
            targets = {os.path.normpath(os.path.join(directory, arg)) for arg in words[1:]}
            verify = kind == "verify" or (kind == "diff" and "--check" in words)
            commands.append((kind, targets, verify))
    return commands


def checks_for_paths(parts, paths):
    checks = set()
    for kind, targets, verify in parts:
        if verify:
            checks.add("verify")
        if targets & paths:
            checks.add(kind)
    return checks


def command_checks(item, paths):
    return checks_for_paths(followup_commands(item), paths)


def failure_signature(item):
    code = item.get("exit_code")
    diagnostic = (item.get("aggregated_output") or "").strip()
    if not code or not diagnostic or not item.get("cwd") or not item.get("command"):
        return None
    script = command_script(item)
    if code == 1 and re.match(r"\s*(?:\S*/)?(?:rg|grep|diff|test|git diff|git grep)\b", script):
        return None
    return item["cwd"], item["command"], code, diagnostic


def changed_paths(item):
    changes = item["changes"]
    return set(changes) | {c["move_path"] for c in changes.values() if c.get("move_path")}
