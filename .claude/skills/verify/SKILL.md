---
name: verify
description: Check the work before calling it done. Runs the project's checks and reports PASS or FAIL with real output. Use before saying a task is "done", before a commit or PR, and after a refactor.
---
# Verify before "done"

"Done" means a green check, not a feeling. Run each step that applies, show the real output, and stop at the first failure to fix it.

## Steps
1. **Check command.** Run the "Check" command from `AGENTS.md` (lint + tests + secret scan). If the project has no single check command, run each part below on its own.
2. **Types and lint** (if not covered above): e.g. `ruff check .` and `pyright`, or `npm run lint` and `tsc --noEmit`.
3. **Tests.** Run the full test suite. Note passed / failed counts and coverage if the project tracks it.
4. **Secrets.** Run `gitleaks detect` if installed. Otherwise search the changed files for `sk-`, `ghp_`, `AKIA`, `password =`, `BEGIN PRIVATE KEY`.
5. **Leftovers.** Search the changed files for debug prints, `console.log`, `breakpoint()`, and commented-out code.
6. **Diff.** Run `git diff --stat`. Every changed file must belong to this task. Anything else is a surprise change: undo it or explain it.

## Report
```
VERIFY
Check:    PASS / FAIL  (command you ran)
Lint:     PASS / FAIL  (N issues)
Tests:    PASS / FAIL  (X/Y passed)
Secrets:  PASS / FAIL
Leftover: PASS / FAIL
Diff:     N files, all part of this task: yes / no

Ready: YES / NO
To fix:
1. ...
```

## Rules
- Only write PASS for a step you actually ran. If you could not run a step, write `NOT RUN` and why.
- Local checks passing does not mean it works on the server. If the task was a deploy, say what was checked where.
- Never turn off a check, a test, or a lint rule to get to green.

<!-- Adapted from the verification-loop skill in ECC (https://github.com/affaan-m/ECC), MIT License, Copyright (c) 2026 Affaan Mustafa. -->
