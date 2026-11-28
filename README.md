# Vibe Coding Kit 🧰

![Vibe coding, without the chaos: 5 files that keep your AI coding agent on track](assets/overview.png)

**Simple Markdown files that keep your AI coding agent on track. They work with any language and any AI tool.**

AI coding tools are fast. Without rules, they also guess, over-build, forget what they did yesterday, and sometimes put your API keys in the code. This kit fixes that with a few plain text files.

Works with: Claude Code, Cursor, Codex, GitHub Copilot, Gemini CLI, and any project (Python, JavaScript, Next.js, Go, and so on).

---

## What's inside

| File | What it does | In one line |
|---|---|---|
| `AGENTS.md` | The rulebook | "Here's how we work in this project." Most AI coding tools read it automatically. |
| `CLAUDE.md` | Claude Code bridge | Imports `AGENTS.md`, plus a few Claude-only tips |
| `docs/specs/_TEMPLATE.md` | Plan before code | One page: what to build, and how we'll know it works |
| `docs/PROGRESS.md` | The AI's memory | Where we stopped and what comes next |
| `docs/decisions/_TEMPLATE.md` | Why we chose X | So nobody (human or AI) undoes a decision by accident |
| `docs/SECURITY-CHECKLIST.md` | Before you launch | 15 checks that catch most beginner security mistakes |
| `.claude/settings.json` | Auto guardrails | Blocks Claude from reading `.env`, force-pushing, `rm -rf` |
| `.claude/commands/*.md` | Slash commands | `/plan-feature`, `/review`, `/security-check`, `/handoff` |
| `.claude/agents/security-reviewer.md` | A second pair of eyes | A separate AI that only reviews for security |
| `PROMPTS.md` | Copy-paste prompts | Good prompts for everyday tasks |

---

## Use it in 5 minutes

1. **Copy** everything into the root of your project.
2. **Open `AGENTS.md`** and fill in the 3 blanks: what the project is, where things are, and your commands (install / run / check).
3. **Make one "check" command** that runs your linter, your tests, and a secret scan. Example: `npm run check` or `make check`. This is the most important line in the whole kit.
4. **Add `.env` to `.gitignore`** if it isn't there already.
5. **Start your next feature with:** `/plan-feature <your idea>` (Claude Code), or paste the "Plan a feature" prompt from `PROMPTS.md` into any other tool.

That's it. 

---

## The daily loop

```
Plan  →  Build one small step  →  Run the check  →  Review  →  Save progress  →  /clear
```

- **One chat = one feature.** Long chats make the AI forget your rules.
- **Don't trust "done."** Trust a green check.
- **Same AI mistake twice?** Add one line to `AGENTS.md`.

---

## The 4 coding rules inside (from the Karpathy guidelines)

1. **Think before coding:** say your assumptions, and ask when something is unclear.
2. **Keep it simple:** write the minimum code, with no "might need it later" features.
3. **Touch only what's needed:** no surprise refactors.
4. **Turn goals into tests:** "Fix the bug" means writing a failing test first, then making it pass.

These are adapted from [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills), a popular CLAUDE.md built from Andrej Karpathy's notes on common LLM coding mistakes.

---

## Not using Claude Code?
- **Cursor, Codex, Copilot, Gemini:** most of them read `AGENTS.md` automatically. The `.claude/` folder is simply ignored.
- **Slash commands:** open the `.md` files in `.claude/commands/` and paste their text as a prompt.

## Learn more
- AGENTS.md standard: https://agents.md/
- Claude Code best practices: https://code.claude.com/docs/en/best-practices
- GitHub Spec Kit (if you want even more structure): https://github.github.com/spec-kit/
- OWASP Top 10, the basics of web security: https://owasp.org/www-project-top-ten/

Free to use, copy, and change. If it helps you, share it with someone who's learning. 🙌
