# Preparation Curriculum

## Cadence

- Tuesday 19:00 — new concept and guided examples.
- Thursday 19:00 — implementation session and questions.
- Saturday 19:00 — review, correction, and next assignment.
- Expected load: 10–12 hours per week including sessions and homework
  (accelerated pace agreed 3 December 2026).
- Preparation window: 24 November 2026 — 14 March 2027.
- Acceleration: compress remaining Python foundations (errors → httpx → async).
  No micro-syntax homework; fewer but denser deliverables. FastAPI still after
  Phase 1 exit criteria (typed CLI, HTTP client, async failure modes).

## Course-readiness definition

By 14 March, the student can independently:

- write structured, typed Python;
- consume and expose HTTP APIs;
- use async I/O and handle failures;
- build a FastAPI service;
- persist data in PostgreSQL;
- test core behavior with pytest;
- run the system with Docker Compose;
- integrate an external LLM API safely;
- explain the code and architecture.

## Weekly program

### Week 1 · 24–28 November — Diagnostic and environment

- Python runtime, `uv`, virtual environments, project layout.
- Values, collections, control flow, functions.
- Reading JSON and handling malformed input.
- Baseline diagnostic assignment.

Deliverable: typed JSON-processing CLI with tests.

### Week 2 · 1–5 December — Functions and data modeling

- Function design, modules, imports.
- Comprehensions and iterators.
- Type hints, `dataclass`, enums.
- Separating I/O from business logic.

Deliverable: refactored CLI with typed domain objects.

### Week 3 · 3–5 December — Errors and resilient I/O (compressed)

- Exceptions and error boundaries.
- Files / context managers.
- Contract tests only (no per-helper test ritual).

Deliverable: resilient parse + CLI error contract (HW-003).

### Week 4 · 8–12 December — HTTP client (was Week 5)

- HTTP methods, status codes, headers, JSON.
- `httpx`, timeouts, retries, and API errors.
- Configuration and secret handling.
- pytest: mock only at HTTP boundary; parametrize where it pays off.

Deliverable: typed client for a public HTTP API.

### Week 5 · 13–20 December — Async Python (was Week 6)

- Coroutines, tasks, concurrency, cancellation.
- Async HTTP and bounded concurrency.

Deliverable: concurrent API client with deterministic tests.

### Week 6 · buffer / catch-up · late December

- Close Phase 1 gaps, harden client, light holiday load if needed.

### Week 7 · early January — FastAPI foundations (may start late Dec if Phase 1 done)

- Routes, request/response models, validation.
- Dependency injection and exception handlers.
- OpenAPI and contract thinking.

Deliverable: in-memory CRUD API.

### Week 8 · 12–16 January — FastAPI structure

- Thin routes and service/repository boundaries.
- Pydantic settings.
- Application lifecycle and logging.

Deliverable: multi-module API with testable services.

### Week 9 · 19–23 January — API testing

- FastAPI test client.
- Contract, integration, and failure-path tests.
- Idempotency and validation.

Deliverable: tested API with documented commands.

### Week 10 · 26–30 January — SQL and PostgreSQL

- Relational modeling, keys, constraints.
- SELECT, INSERT, UPDATE, DELETE, joins.
- Transactions and indexes.

Deliverable: schema and SQL exercises for the readiness project.

### Week 11 · 2–6 February — SQLAlchemy and migrations

- ORM mapping and repository implementation.
- Sessions and transaction boundaries.
- Alembic migrations.

Deliverable: FastAPI service persisted in PostgreSQL.

### Week 12 · 9–13 February — Docker

- Images, containers, layers, environment variables.
- Dockerfile and Docker Compose.
- Health checks and startup dependencies.

Deliverable: API and PostgreSQL start with one command.

### Week 13 · 16–20 February — Background processing

- Long-running operations and job status.
- Background tasks, retries, and failure state.
- Logging with correlation identifiers.

Deliverable: asynchronous document-processing workflow.

### Week 14 · 23–27 February — LLM API and prompt basics

- Provider API, tokens, temperature, and cost.
- Structured outputs and validation.
- Prompt roles, constraints, and injection basics.
- No RAG yet; the course will teach it.

Deliverable: validated LLM extraction endpoint with mocked tests.

### Week 15 · 2–6 March — Readiness project integration

- Document upload.
- PostgreSQL state.
- External LLM call.
- Error handling and security review.

Deliverable: end-to-end release candidate.

### Week 16 · 9–13 March — Stabilization and assessment

- Fix blockers and test failure paths.
- README and architecture explanation.
- Mock course assignment and oral review.

Deliverable: passed course-readiness assessment by 13 March.

## During the RAG course

The official course provides:

- knowledge-base preparation and retrieval;
- metadata filtering and one of query rewriting, hybrid search, or reranking;
- generation grounded in retrieved context;
- an external data source or tool;
- an agent workflow;
- basic evaluation, observability, guardrails, and code review.

Our mentor extension adds what the course does not require:

- FastAPI service;
- unit and integration tests;
- a 30–50 question evaluation dataset;
- Docker Compose;
- CI;
- production tracing and metrics;
- deployment after the course project is stable.
