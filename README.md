# claude-env-guard

A small [Claude Code](https://code.claude.com/docs) hook that stops Claude from reading or editing `.env` files.

It blocks `.env`, `.env.local`, `.env.production` and similar names. It allows `.env.example`, `.env.sample` and `.env.template`.

## Install

Requires Python 3. There are no other dependencies.

1. Copy `env_guard.py` to `.claude/hooks/` in your project.
2. Add this to `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read|Edit|Write|Grep|Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/env_guard.py\""
          }
        ]
      }
    ]
  }
}
```

## Limits

This is a guard rail against accidents, not a security boundary. It matches file names in the tool call, so it misses indirect access such as `cat .e*`, a recursive `grep`, or a script that opens the file itself. It can also block a harmless command that only mentions `.env`.

## Test

```bash
python3 test_env_guard.py
```

This is an unofficial community project, not affiliated with Anthropic.
