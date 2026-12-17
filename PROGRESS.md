# Progress

## Current status

- Track: Applied AI preparation.
- Current phase: Python diagnostic and foundations.
- Course-readiness deadline: 15 March 2027.
- Course: RAG Agents by Hanna Yastrebova.
- Course window: 15 March — 5 May 2027.
- Planned course time: Monday/Wednesday 19:00, subject to provider changes.
- Weekly study schedule: Tuesday/Thursday/Saturday at 19:00.
- Reminder automation: not configured.
- Current assignment: none (HW-003 Passed 4 Dec 2026).
- Pace: accelerated from 3 Dec 2026 (student request: denser, less busywork).
- Lesson 2: 26 November 2026, completed (Thursday).
- Missed session 28 Nov: makeup via Week 2 start 30 Nov.
- Week 2–3 compressed closed (comprehensions + resilient parse/CLI).
- Next session: Tue 8 Dec 2026 — httpx typed client.
- HW-001 summary chunk: Passed on 27 November 2026.
- Recovered lesson: the missed 24 November Python diagnostic was completed on
  25 November 2026.
- Recovery lesson: 25 November 2026, completed.
- Environment ready: Python 3.12.6, Git 2.46.0, `uv` 0.13.10, pytest 9.2.0.

## Milestones

- [x] Python diagnostic passed.
- [ ] Python foundations passed.
- [ ] FastAPI API completed.
- [ ] PostgreSQL integration completed.
- [ ] Docker Compose environment completed.
- [ ] External API integration completed.
- [ ] Course-readiness project passed.
- [ ] RAG course started.
- [ ] Course project completed.
- [ ] Production hardening completed.
- [ ] First Applied AI applications sent.

## Session log

### 23 November 2026

- Chose Applied AI rather than Core ML, speech, or CV as the transition target.
- Selected the RAG Agents course as the specialization course.
- Agreed that Python/backend preparation is required before 15 March.
- Created this dedicated mentor workspace.

### 24 November 2026

- Received detailed written confirmation of course prerequisites, assignments,
  final project, and code-review process.
- Confirmed that the course is suitable as a RAG specialization but does not
  include mandatory API service, automated tests, Docker, or deployment.
- Kept the enrollment decision and added mentor-led production requirements.
- Created the 16-week preparation curriculum.
- Assigned the initial Python diagnostic.
- The scheduled first lesson was missed.

### 25 November 2026

- Started a recovery session for the missed first lesson.
- Checked the local environment: Python must be upgraded to 3.12+ and `uv`
  must be installed before starting HW-001.
- Created the project environment with Python 3.12.6 and installed pytest.
- Configured PyCharm to use the project environment.
- Passed the first typed-variable and status-counting exercises.
- Covered CPython execution, bytecode, type annotations, and memory management.
- Initialized `pyproject.toml` and `uv.lock`; Ruff and Pyright checks pass.
- Passed the first typed function exercise with verified output.
- Made the module import-safe with a `__main__` guard; formatting, lint, and
  type checks pass.
- Passed the first pytest test and added one-command local quality checks.
- Verified test failure and recovery through both the terminal and PyCharm.
- Rescheduled HW-001 from 28 November to 5 December after the guided diagnostic
  established a true beginner Python baseline.

### 26 November 2026

- Started Lesson 2 (Thursday implementation session).
- Checkpoint Passed: empty-list and failed-only tests added; `make check`
  green. Corrected understanding of `assert` (built-in statement; failure
  raises `AssertionError`).
- Guided JSON path Passed: read `materials/hw001_requests.json`, extract
  `status_code` with `isinstance` narrowing, print `success_count 5`.
- Covered: cwd vs interpreter, package imports, `json.loads` return shape,
  Pyright narrowing at I/O boundary.
- Next: expand toward full HW-001 summary (totals, averages, slowest endpoint).

### 27 November 2026

- Reviewed HW-001 `summary` chunk: Passed after fixes for count fields,
  `round(..., 2)`, and failed = not successful.
- Verified sample output: 8 / 5 / 3 / 225.12 / `/process/17`.

### 28 November 2026

- Scheduled Saturday review session was missed. Not silently dropped:
  logged as missed. Intended content was HW-001 review/practice.

### 30 November 2026

- HW-001 Passed. Oral argv quiz waived.
- Catch-up session: closed missed 28 Nov by starting Week 2 immediately.
- Assigned HW-002: `RequestRecord` dataclass + parse + refactor summary.

### 1 December 2026

- HW-002 Passed: typed records, parse, summary, `asdict` JSON, make check,
  sample CLI 8/5/3/225.12/`/process/17`.
- Next session content: finish Week 2 (comprehensions) or start Week 3.

### 3 December 2026

- Thursday session (date in schedule was wrongly listed as Dec 4; today is Dec 3).
- Lesson: comprehensions and iterators.
- Guided exercise: first submit `Revise` (average via list); resubmit `Passed`
  with generator expression. `make check` green; sample CLI OK.
- Student flagged pace too slow / test busywork. Agreed accelerated track:
  cancel micro comprehension HW; denser error-boundary HW; httpx next.
- Assigned HW-003 (revised): resilient parse + CLI error contract; due
  Saturday 5 Dec 2026, 19:00.

### 4 December 2026

- Lesson continued: exceptions, error boundary, resilient list parse.
- Guided: after two Revises (raise-all-errors; TypeError leak), Passed —
  `(records, errors)` + only `RequestParseError` from record parse.
- HW-003 remains: wire CLI (`with`, stderr/exit codes for mixed vs fatal I/O),
  due Sat 5 Dec 19:00.
- HW-003 first submit: `Revise` — mixed exits without summary stdout; not-list
  leaks TypeError traceback; still no `with open` in read path.
- HW-003 Passed after fixes: `with open`, mixed summary+stderr exit 0,
  not-list caught without traceback. Next: httpx on Tue 8 Dec.
