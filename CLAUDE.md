@AGENTS.md

## Claude Code only
- Use plan mode (Shift+Tab) before any change that touches more than one file.
- Commands: `/plan-feature`, `/review`, `/security-check`, `/handoff` (in `.claude/commands/`).
- Skills: `tdd` (failing test first, with proof) and `verify` (checks before "done"). Claude loads them when needed, or type `/tdd` or `/verify`.
- Subagents: `code-reviewer` (every change, fresh eyes) and `security-reviewer` (login, payments, user data, uploads, outside APIs).
- Hook: `.claude/hooks/guard.py` blocks secrets in code, `curl ... | sh`, `--no-verify`, force-push, and printing `.env`. Needs `python3`.
- Keep the context small: under 10 MCP servers on per project. Turn off the ones you aren't using with `/mcp`.
- When the chat gets long: `/handoff`, then `/clear`, then start again from `docs/PROGRESS.md`.
