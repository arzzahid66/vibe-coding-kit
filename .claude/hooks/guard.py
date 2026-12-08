#!/usr/bin/env python3
"""Safety guard for Claude Code (a PreToolUse hook).

A rule in AGENTS.md is a request the AI can forget. This hook is a lock:
it runs outside the AI, before every file write and shell command.

It blocks:
  1. Writing a real-looking secret (API key, token, private key) into a file.
     Files named .env or .env.<something> are allowed, except .env.example.
  2. Shell commands that pipe a download straight into a shell (curl ... | sh).
  3. Skipping git hooks with --no-verify.
  4. Force-pushing (git push --force / -f). --force-with-lease is allowed.
  5. Printing .env files with cat, head, tail, less, more or grep.

Exit code 2 = blocked; the message goes back to Claude so it can fix course.
Exit code 0 = allowed. Any unexpected input is allowed (the hook never breaks your session).
Needs only the Python standard library.
"""
import json
import os
import re
import sys

SECRET_PATTERNS = [
    ("Anthropic API key", r"sk-ant-[A-Za-z0-9_-]{20,}"),
    ("OpenAI API key", r"sk-(?:proj-)?[A-Za-z0-9_-]{32,}"),
    ("GitHub token", r"(?:ghp|gho|ghs|ghu)_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40,}"),
    ("AWS access key", r"AKIA[0-9A-Z]{16}"),
    ("Google API key", r"AIza[0-9A-Za-z_-]{35}"),
    ("Slack token", r"xox[abprs]-[A-Za-z0-9-]{10,}"),
    ("Stripe secret key", r"[sr]k_live_[0-9A-Za-z]{20,}"),
    ("private key", r"-----BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----"),
]

DANGEROUS_COMMANDS = [
    (r"\b(?:curl|wget)\b[^|;&]*\|\s*(?:sudo\s+)?(?:ba|z|da)?sh\b",
     "Piping a download straight into a shell runs code nobody has read. "
     "Download the script, show it to the user, and ask before running it."),
    (r"\b(?:curl|wget)\b[^|;&]*\|\s*(?:sudo\s+)?python3?\b",
     "Piping a download straight into Python runs code nobody has read. "
     "Download it, show it to the user, and ask first."),
    (r"\bgit\b[^;&|]*\s--no-verify\b",
     "--no-verify skips the git hooks that check this project. Fix the problem the hook reports instead."),
    (r"\bgit\s+push\b[^;&|]*\s(?:--force(?!-with-lease)\b|-f\b)",
     "Force-push can delete other people's work. Use a normal push, or ask the user."),
    (r"\b(?:cat|head|tail|less|more|grep)\b[^;&|]*(?:^|[\s/])\.env(?!\.example)(?:\.[\w-]+)?\b",
     "Don't print .env files: they hold secrets. Read .env.example instead, or ask the user."),
]


def block(message: str) -> None:
    print(f"Blocked by .claude/hooks/guard.py: {message}", file=sys.stderr)
    sys.exit(2)


def written_text(tool_name: str, tool_input: dict) -> str:
    if tool_name == "Write":
        return tool_input.get("content") or ""
    if tool_name == "Edit":
        return tool_input.get("new_string") or ""
    if tool_name == "MultiEdit":
        return "\n".join(e.get("new_string") or "" for e in tool_input.get("edits") or [])
    return ""


def is_env_file(path: str) -> bool:
    name = os.path.basename(path or "")
    return (name == ".env" or name.startswith(".env.")) and name != ".env.example"


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    tool_name = event.get("tool_name") or ""
    tool_input = event.get("tool_input") or {}

    if tool_name in ("Write", "Edit", "MultiEdit"):
        if is_env_file(tool_input.get("file_path", "")):
            sys.exit(0)
        text = written_text(tool_name, tool_input)
        for label, pattern in SECRET_PATTERNS:
            if re.search(pattern, text):
                block(
                    f"this looks like a real {label} going into "
                    f"{tool_input.get('file_path', 'a file')}. Never put secrets in code. "
                    "Read it from an environment variable and add a fake value to .env.example."
                )

    if tool_name == "Bash":
        command = tool_input.get("command") or ""
        for pattern, message in DANGEROUS_COMMANDS:
            if re.search(pattern, command):
                block(message)

    sys.exit(0)


if __name__ == "__main__":
    main()
