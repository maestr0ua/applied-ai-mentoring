# Assignments

## Active

Нет активного ДЗ.

**Следующая сессия:** вторник 8 декабря 2026, 19:00.  
**Тема:** httpx — typed HTTP client (ускоренный Phase 1).  
FastAPI не начинаем, пока не закрыты httpx + async.

## Completed

### HW-003 — Resilient parse + error boundary (accelerated)

- **Status:** `Passed` (4 December 2026)
- **Folder:** `work/hw001-python-diagnostic/`
- `RequestParseError`, resilient `(records, errors)`, `with open`, CLI:
  fatal I/O/not-list → stderr+exit 1; mixed → summary stdout + errors stderr +
  exit 0. Sample CLI OK. `make check` green.

### Guided — Exceptions / resilient parse (4 Dec)

- **Status:** `Passed` (4 December 2026)
- **Folder:** `work/hw001-python-diagnostic/`
- `RequestParseError`; `parse_request_list` → `(records, errors)`; type checks
  через `RequestParseError`; contract tests. `make check` green.

### Guided — Comprehensions (live, 3 Dec)

- **Status:** `Passed` (3 December 2026)
- **Folder:** `work/hw001-python-diagnostic/`
- `successful_endpoints`, `durations_ms`, `get_average_duration` через
  comprehension / generator. `make check` green. Sample CLI OK.

### HW-002 — Typed domain model for request report

- **Status:** `Passed` (1 December 2026)
- **Folder:** `work/hw001-python-diagnostic/`
- `RequestRecord` / `ResultRecord`, `parse_request_*`, `summary` на typed
  records, `asdict` → JSON. `make check` green. Sample CLI OK.

### HW-001 — API request report

- **Status:** `Passed` (30 November 2026)
