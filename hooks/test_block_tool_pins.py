"""Run the hook as each agent does: one JSON tool call on stdin, one decision on stdout."""

import json
import subprocess
import sys
import time
from pathlib import Path

import pytest

HOOK = Path(__file__).with_name("block_tool_pins.py")


def decision(tool: str, **tool_input: str) -> str:
    result = subprocess.run(
        [sys.executable, HOOK],
        input=json.dumps({"tool_name": tool, "tool_input": tool_input}),
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stderr == ""
    if not result.stdout:
        return "allow"
    output = json.loads(result.stdout)["hookSpecificOutput"]
    assert output["hookEventName"] == "PreToolUse"
    assert "system upgrade must never break a project" in output["permissionDecisionReason"]
    return output["permissionDecision"]


def patch(path: str, *lines: str) -> str:
    return "\n".join(["*** Begin Patch", f"*** Update File: {path}", "@@", *lines, "*** End Patch"])


@pytest.mark.parametrize(
    "path, text",
    [
        ("/p/.nvmrc", "22"),
        ("/p/toolchain.env", "ANYTHING=1"),
        ("/p/AGENTS.md", "uv tool install pebble-tool==5.0.40"),
        ("/p/AGENTS.md", "Target emery only. Pin pebble-tool 5.0.40 and SDK 4.33.1."),
        ("/p/README.md", "```sh\npebble sdk install 4.44\n```"),
        ("/p/build.sh", "PEBBLE_TOOL_VERSION=5.2.0"),
        ("/p/build.sh", '[ "$(node --version)" = v22 ] || exit 1'),
        ("/p/build.sh", "bun --version | grep -q 1.4"),
        ("/p/plan.md", "uvx --from pebble-tool==5.0.39 pebble build"),
        ("/p/plan.md", "uv tool install --python 3.13 pebble-tool"),
        ("/p/package.json", '{"packageManager": "bun@1.2.3"}'),
    ],
)
def test_writing_a_tool_pin_is_denied(path, text):
    assert decision("Write", file_path=path, content=text) == "deny"
    assert decision("Edit", file_path=path, old_string="", new_string=text) == "deny"
    assert decision("apply_patch", command=patch(path, *(f"+{line}" for line in text.splitlines()))) == "deny"


@pytest.mark.parametrize(
    "path, text",
    [
        ("/p/package.json", '"oxlint": "1.82.0"'),
        ("/p/pyproject.toml", "# was: uv tool install ruff==0.9.1"),
        ("/p/design.md", "Pin Zod 4.6.2 as a runtime dependency"),
        ("/p/test_cli.py", 'assert run_mm("--version") == 0'),
        ("/p/schema.ts", "const SCHEMA_VERSION = 7;"),
        ("/p/README.md", "uv tool install pebble-tool\npebble sdk install latest"),
        ("/p/AGENTS.md", "Never write `tool==x.y` install commands."),
        ("/p/cli.py", 'parser.add_argument("--version")'),
        ("/p/board.md", "The pin enters 0.8 mm below the plate."),
    ],
)
def test_libraries_and_own_versions_are_allowed(path, text):
    assert decision("Write", file_path=path, content=text) == "allow"


@pytest.mark.parametrize(
    "command",
    [
        "uv tool install 'pebble-tool==5.0.40'",
        "cd /p && npm install -g @openai/codex@0.155.0",
        "echo 3.12 > .python-version",
        "cat > build.sh <<'EOF'\nPEBBLE_SDK_VERSION=4.44\nEOF",
        "cat > run.sh <<'EOF'\nuvx --from pebble-tool==5.0.39 pebble build\nEOF",
        "cd /p; cp ../gym-watch/toolchain.env .",
    ],
)
def test_a_command_that_pins_a_tool_is_denied(command):
    assert decision("Bash", command=command) == "deny"


@pytest.mark.parametrize(
    "command",
    [
        "uv tool upgrade pebble-tool",
        "uvx --from yt-dlp==2026.12.12 yt-dlp URL",
        "bun add -d --exact oxlint@1.82.0",
        "rg 'uv tool install pebble-tool==5.0.40' .",
        "rg PEBBLE_TOOL_VERSION=5 . 2>/dev/null",
        "cat .python-version; node --version",
        "rm toolchain.env",
    ],
)
def test_searching_upgrading_and_removing_are_allowed(command):
    assert decision("Bash", command=command) == "allow"


def test_removing_or_editing_beside_an_existing_pin_is_allowed():
    pin = "PEBBLE_TOOL_VERSION=5.2.0"
    assert decision("Edit", file_path="/p/a.sh", old_string=pin, new_string="") == "allow"
    assert decision("Edit", file_path="/p/a.sh", old_string=pin, new_string=f"{pin}\necho hi") == "allow"
    assert decision("apply_patch", command=patch("/p/a.sh", f"-{pin}", "+echo hi")) == "allow"


def test_changing_a_pin_to_a_shorter_version_is_denied():
    assert decision("Edit", file_path="/p/a.sh", old_string="NODE_VERSION=22", new_string="NODE_VERSION=2") == "deny"


def test_a_moved_file_is_judged_by_its_new_name():
    move = "*** Begin Patch\n*** Update File: {}\n*** Move to: {}\n@@\n-old\n+3.12\n*** End Patch"
    assert decision("apply_patch", command=move.format("notes.txt", ".python-version")) == "deny"
    assert decision("apply_patch", command=move.format(".python-version", "notes.txt")) == "allow"


@pytest.mark.parametrize("text", ["\n" * 1_000_000, "--version | grep " + "a" * 1_000_000, "a_" * 500_000])
def test_large_files_are_checked_quickly(text):
    started = time.monotonic()
    assert decision("Write", file_path="/p/data.txt", content=text) == "allow"
    assert time.monotonic() - started < 2


def test_a_malformed_call_is_let_through():
    result = subprocess.run([sys.executable, HOOK], input="{", capture_output=True, text=True, check=False)
    assert (result.returncode, result.stdout) == (0, "")
