# Assignments

## Active

### HW-001 — Python baseline: API request report

- Status: `Assigned`
- Assigned: 24 November 2026
- Due: 5 December 2026, 18:00
- Rescheduled from: 28 November 2026, 18:00
- Reschedule reason: the first guided session established a true beginner
  Python baseline; the original three-day deadline was not realistic.
- Objective: establish the starting Python level and identify the first gaps.
- Work directory: `work/hw001-python-diagnostic/`

Current checkpoint — due 26 November 2026, 18:30:

- Add one test for an empty status-code list.
- Add one test for a list containing only failed status codes.
- Run `make check`.
- Be ready to explain `return`, `assert`, Ruff, Pyright, and pytest.

Checkpoint acceptance:

- Three tests pass.
- `make check` exits successfully.
- The student can explain why each expected count is correct.

Tasks:

1. Use Python 3.12+ and create an isolated environment.
2. Read `materials/hw001_requests.json`.
3. Implement a CLI that produces this JSON summary:
   - total request count;
   - successful request count (`200–299`);
   - failed request count;
   - status-code counts;
   - average duration rounded to two decimals;
   - endpoint with the slowest individual request.
4. Handle an empty list and malformed input with a clear result or error.
5. Add type hints and split file I/O from summary calculation.
6. Add pytest tests for valid, empty, and malformed input.
7. Add a README with setup, run, and test commands.

Acceptance criteria:

- The mentor can run the documented commands from a clean checkout.
- Valid input produces the expected deterministic JSON.
- Invalid input exits non-zero and explains the problem.
- At least three meaningful tests pass.
- No secrets, absolute local paths, or generated environment files are committed.
- The student can explain every line used in the solution.

Evidence:

- Source code and tests in the work directory.
- Terminal output showing the CLI result and passing tests.
- `NOTES.md` listing time spent, blockers, and any AI assistance used.

Diagnostic rule:

- Attempt the task without AI assistance for the first 60 minutes and record
  blockers. AI assistance is allowed afterwards, but all generated code must be
  understood and disclosed in `NOTES.md`.

Review:

- Pending.
- Final review session: 5 December 2026 at 19:00.

## Assignment template

### HW-000 — Title

- Status: `Assigned`
- Assigned:
- Due:
- Objective:
- Tasks:
- Acceptance criteria:
- Evidence:
- Review:
- Rescheduled from:

## Completed

No completed assignments yet.
