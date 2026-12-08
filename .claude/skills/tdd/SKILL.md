---
name: tdd
description: Test-first workflow with proof. Write a failing test, watch it fail for the right reason, write the smallest fix, watch it pass. Use when building a feature, fixing a bug, adding an API endpoint, or when the user says "write the test first".
---
# Test-first, with proof

The rule: **no production code changes until a test fails for the right reason.** A test that was written but never run does not count.

## Steps
0. **Find the test command.** Use the one in `AGENTS.md`. If it's missing, look at the project (`pytest`, `npm test`, `go test`, ...). Don't guess.
1. **Say what must be true.** If there's a spec in `docs/specs/`, take its acceptance criteria. Otherwise write 1 to 3 lines: "When X happens, Y should happen."
2. **Write the tests.** One test per behaviour, plus edge cases: empty input, wrong type, too big, no permission, the error path.
3. **RED: run them and watch them fail.** The failure must come from the missing feature or the bug, not from a typo, a broken import, or bad test setup. If it fails for the wrong reason, fix the test first. Commit: `test: add failing test for <thing>`.
4. **Write the smallest code that makes them pass.** Nothing extra.
5. **GREEN: run the same tests again** and show they pass. Commit: `fix: <thing>` or `feat: <thing>`.
6. **Clean up** names and duplication while the tests stay green. Then run the full check command from `AGENTS.md`.
7. **Report the proof** in a few lines:

```
Test: tests/test_reports.py::test_late_after_915
RED:   failed, AssertionError: expected 1 late employee, got 0
GREEN: passed (pytest tests/test_reports.py, 4 passed)
Check: passed (make check)
```

## Rules
- Test what the user sees (the API response, the returned value), not internal details.
- Each test sets up its own data. Tests must not depend on each other.
- Mock outside services (payment APIs, email, LLM calls). Never hit them for real in unit tests.
- Never delete, skip, or weaken a test to make it pass. If a test seems wrong, stop and ask.
- Never write "PASS" for a test you did not run.

<!-- Adapted from the tdd-workflow skill in ECC (https://github.com/affaan-m/ECC), MIT License, Copyright (c) 2026 Affaan Mustafa. -->
