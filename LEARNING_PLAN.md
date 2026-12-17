# Learning Plan

## Target

Be ready for the RAG Agents course on 15 March 2027 and begin applying for
Applied AI roles after production-hardening the course project.

Detailed weekly scheduling and deliverables live in `CURRICULUM.md`.

## Phase 1 — Python foundations

Target: 24 November — mid/late December 2026 (accelerated from 3 Dec 2026;
was 31 December). FastAPI still waits on Phase 1 exit criteria.

- Syntax and standard collections.
- Functions, modules, classes, dataclasses.
- Type hints and Pydantic.
- Exceptions and context managers.
- Virtual environments and dependency management.
- Async/await and HTTP clients.
- pytest and testable design.

Exit criteria:

- Build a typed Python CLI and HTTP client.
- Explain async execution and common failure modes.
- Pass unit tests and lint/type checks selected by the mentor.

## Phase 2 — Production API foundations

Target: 1 January — 15 February 2027.

- FastAPI and REST contracts.
- Validation and error handling.
- PostgreSQL and SQLAlchemy.
- Migrations.
- Background jobs.
- Docker and Docker Compose.
- Logging and configuration.

Exit criteria:

- A documented API starts with `docker compose up`.
- It stores data in PostgreSQL and calls an external API.
- Integration tests cover the main happy and failure paths.

## Phase 3 — Course readiness project

Target: 16 February — 14 March 2027.

- Document upload and processing.
- External LLM API integration.
- Background processing and status endpoint.
- Tests, logs, README, and security review.

Readiness command flow:

```text
git clone
→ docker compose up
→ upload a document
→ persist processing state
→ call an external API
→ return a validated result
→ run passing tests
```

## Phase 4 — RAG Agents course

Target: 15 March — 5 May 2027.

- Attend planned Monday/Wednesday 19:00 sessions.
- Complete every course assignment with mentor review.
- Maintain an architecture decision log.
- Build the confirmed individual RAG chatbot repository.
- Implement retrieval, filtering/search improvement, generation, one external
  tool, agent workflow, basic evaluation, observability, and guardrails.
- Preserve before/after evidence, changelog, and remaining limitations.

The provider notes that lesson days may change; update the schedule when the
official calendar is available.

The provider confirmed that the course does not require a FastAPI service,
automated unit/integration tests, a full evaluation pipeline, Docker, or
deployment. Those remain mentor-led portfolio requirements rather than course
prerequisites.

## Phase 5 — Production hardening and job search

Target: May — June 2027.

- CI/CD and cloud deployment.
- Expand the course evaluation from 5–10 repeated queries to a maintained
  30–50 case evaluation dataset.
- FastAPI service, unit/integration tests, and Docker Compose.
- Tracing, latency, and cost reporting.
- Retries, fallbacks, rate limits, and security.
- CV, portfolio narrative, system-design practice, and mock interviews.
