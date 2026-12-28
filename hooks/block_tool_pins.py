#!/usr/bin/env python3
"""Refuse an agent's edit or command that ties a project to one version of an installed tool.

A PreToolUse hook for Claude Code and Codex. Installed tools (compilers, runtimes,
SDKs, CLIs) change on every system upgrade, so a pinned one breaks the project.
Libraries locked in manifests and lockfiles are allowed. Any internal failure lets
the call through: this is a guardrail, not a security boundary.
"""

import json
import re
import sys
from collections.abc import Iterable
from pathlib import PurePath

VERSION_FILE = re.compile(
    r"^(\.tool-versions|\.(nvmrc|(node|python|ruby|java|bun)-version|sdkmanrc)"
    r"|toolchain\.env|rust-toolchain(\.toml)?)$"
)
# Library versions belong here, and a separate updater maintains them.
LIBRARY_FILE = re.compile(
    r"(^pyproject\.toml|^pom\.xml|^requirements.*\.txt|^Cargo\.toml|\.versions\.toml"
    r"|\.gradle(\.kts)?|\.lock|\.lockb|^package-lock\.json|-lock\.yaml|\.diff|\.patch|\.log)$"
)
NUMBER = r"v?\d+(\.\d+)*"
START = r"(?:^|[;&|(`]|\b(?:sudo|run|then|do|exec)\s)[ \t]*"
INSTALL = re.compile(
    START
    + r"(?:"
    + "|".join(
        [
            rf"uv\s+tool\s+install\b[^\n;&|#]*?(?:==|@|\s--python[= ]){NUMBER}",
            rf"pipx\s+install\b[^\n;&|#]*?=={NUMBER}",
            rf"cargo\s+install\b[^\n;&|#]*?(?:@|--version[= ]+){NUMBER}",
            rf"(?:npm|pnpm|bun|yarn)\s+(?:i|install|add)\s[^\n;&|#]*(?:-g|--global)\b[^\n;&|#]*?\w@{NUMBER}",
            rf"(?:npm|pnpm|bun)\s+(?:-g|--global)\s[^\n;&|#]*?\w@{NUMBER}",
            rf"pebble\s+sdk\s+(?:install|activate)\s+{NUMBER}",
            rf"rustup\s+(?:install|default|override\s+set|toolchain\s+install)\s+{NUMBER}",
            rf"(?:nvm|fnm)\s+(?:install|use|default)\s+{NUMBER}",
            rf"(?:mise|asdf)\s+(?:use|install|global|local|set)\s[^\n;&|#]*?[\s@]{NUMBER}",
            rf"uv\s+python\s+pin\s+{NUMBER}",
        ]
    )
    + r")",
    re.MULTILINE,
)
STORED = re.compile(
    r"\b(?:NODE|PYTHON|JAVA|JDK|BUN|DENO|GO|RUST|RUBY|UV|GRADLE|MAVEN|NPM|PNPM|\w+_(?:SDK|TOOL|CLI))_VERSION\b"
    rf"[\"']?\s*(?:=|:)\s*[\"']?{NUMBER}"
)
CHECK = re.compile(r"--version\b[^\n]{0,80}?(?:\s==?\s|!=|=~|\bgrep\b)[^\n]{0,30}?(?:\bv\d+|\d+\.\d+)")
# Running an exact version once pins nothing; writing that command down does.
RUN = re.compile(START + rf"(?:uvx|uv\s+tool\s+run)\b[^\n;&|#]*?(?:==|@|\s--python[= ]){NUMBER}", re.MULTILINE)
PACKAGE_MANAGER = re.compile(rf"\"packageManager\"\s*:\s*\"\w+@{NUMBER}")
# An instruction such as "Pin pebble-tool 5.0.40" makes every later agent do it.
INSTRUCTION = re.compile(
    r"\bpin(?:ned)?\s+(?:the\s+)?(?:pebble(?:-tool)?|node|npm|bun|deno|python|uv|java|jdk|gradle|rust|go|\w*\s?sdk)"
    r"\s+(?:to\s+)?v?\d+(?:\.\d+)*",
    re.IGNORECASE,
)
COPIES_VERSION_FILE = re.compile(START + r"cp\s[^\n;&|]*\btoolchain\.env\b", re.MULTILINE)
# Discarded output, merged streams, "->" and "=>" are not file writes.
WRITES_FILE = re.compile(r"(?<![\d&=-])>(?!\s*/dev/null|&)|\btee\b|\bsed\s+-i|write_text|\bopen\(")
WRITTEN_VERSION_FILE = re.compile(r"(?:>\s*|\btee\s+(?:-a\s+)?)[\"']?([^\s\"';&|<>]+)")


def find_pin(tool: str, tool_input: dict) -> str | None:
    """The first text in a tool call that pins an installed tool, or None."""
    if tool == "Bash":
        return pin_in_command(tool_input["command"])
    if tool == "apply_patch":
        return next((pin for change in patch_changes(tool_input["command"]) if (pin := pin_in_change(*change))), None)
    path = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
    after = next((tool_input[k] for k in ("content", "new_string", "new_source") if k in tool_input), "")
    return pin_in_change(path, tool_input.get("old_string", ""), after)


def pin_in_change(path: str, before: str, after: str) -> str | None:
    name = PurePath(path).name
    if name == "package.json":
        return new_match([PACKAGE_MANAGER], before, after)
    if "tool_pins" in name or LIBRARY_FILE.search(name):
        return None
    if VERSION_FILE.match(name) and after.strip():
        return name
    return new_match((INSTALL, RUN, STORED, CHECK, INSTRUCTION), before, after)


def pin_in_command(command: str) -> str | None:
    for target in WRITTEN_VERSION_FILE.findall(command):
        if VERSION_FILE.match(PurePath(target).name):
            return target
    patterns = [INSTALL, COPIES_VERSION_FILE]
    if WRITES_FILE.search(command):
        patterns += [RUN, STORED, CHECK, INSTRUCTION]
    return new_match(patterns, "", command)


def new_match(patterns: Iterable[re.Pattern[str]], before: str, after: str) -> str | None:
    """A match that the change adds, so editing near an existing pin is allowed."""
    for pattern in patterns:
        existing = {match.group().strip() for match in pattern.finditer(before)}
        for match in pattern.finditer(after):
            if (text := match.group().strip()) not in existing:
                return text
    return None


def patch_changes(patch: str) -> list[tuple[str, str, str]]:
    """Each file in a Codex patch, with its removed and added text."""
    changes = []
    for section in re.split(r"^\*\*\* (?=(?:Add|Update) File: )", patch, flags=re.MULTILINE)[1:]:
        header, _, body = section.partition("\n")
        lines = body.splitlines()
        removed = "\n".join(line[1:] for line in lines if line.startswith("-"))
        added = "\n".join(line[1:] for line in lines if line.startswith("+"))
        moved = re.search(r"^\*\*\* Move to: (.+)$", body, re.MULTILINE)
        path = moved[1] if moved else header.split(": ", 1)[1]
        changes.append((path.strip(), removed, added))
    return changes


def main() -> None:
    call = json.load(sys.stdin)
    pin = find_pin(call["tool_name"], call["tool_input"])
    if pin is None:
        return
    reason = (
        f"Blocked: `{pin[:200]}` ties this to one version of an installed tool. "
        "A system upgrade must never break a project, so use whatever version is installed: "
        "no version files, exact-version installs or version checks. "
        "If a new release breaks something, fix the code. "
        "Library dependencies are different: lock them in the project's manifest and lockfile. "
        "Do not work around this block. If the exact version is genuinely needed, stop and ask the user."
    )
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            }
        )
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # noqa: BLE001 - A broken guardrail must not stop all work.
        print(f"block_tool_pins: {error!r}", file=sys.stderr)
