#!/usr/bin/env python3
"""Claude Code PreToolUse hook: block tool calls that touch .env files."""
import json
import re
import sys

# Example files hold no secrets, so they stay readable.
# shortcut: matches literal names only, use OS permissions or a sandbox for hard isolation
ENV_FILE = re.compile(
    r"(?<![\w.-])\.env(?!\.(?:example|sample|template)(?![\w.-]))(?:\.[\w-]+)*(?![\w-])",
    re.IGNORECASE,
)
FIELDS = ("file_path", "path", "glob", "command")


def blocked(tool_input):
    return any(ENV_FILE.search(str(tool_input.get(field) or "")) for field in FIELDS)


if __name__ == "__main__":
    try:
        hit = blocked(json.load(sys.stdin).get("tool_input") or {})
    except (ValueError, AttributeError) as error:
        print(f"env-guard: unreadable hook input: {error}", file=sys.stderr)
        sys.exit(2)
    if hit:
        print("env-guard: .env files are off limits. Ask the user for what you need.", file=sys.stderr)
        sys.exit(2)
