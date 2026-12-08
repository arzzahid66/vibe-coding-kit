---
description: Review current changes like a strict senior engineer, in a fresh context.
---
Use the `code-reviewer` subagent on `git diff main...HEAD` plus any uncommitted changes. Tell it which spec in `docs/specs/` this branch implements, if there is one.

Then show me its findings grouped as must-fix / should-fix / nit, with file:line for each, and its verdict (APPROVE / WARNING / BLOCK).

Don't change anything until I say so.
