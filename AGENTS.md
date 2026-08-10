# AGENTS.md

## Project overview

This repository contains an IT Ticket Tracker MVP built with Python, FastAPI,
Pydantic, an in-memory Python list, HTML, Tailwind CSS, and vanilla JavaScript.

The project is currently in the TDD Red phase. The backend contract skeleton and
automated tests exist, but `TicketService` business methods intentionally raise
`NotImplementedError`.

## Sources of truth

Read these documents before changing behavior:

1. `docs/requirements.md` — product requirements and edge cases
2. `docs/system-design.md` — module interfaces, API contracts, and architecture
3. `docs/test-plan.md` — the approved 60 test case IDs and expected results

Do not add fields, features, status transitions, or business rules that are not
defined in these documents. Do not weaken or rewrite expected results merely to
make tests pass.

## Project structure

- `apps/backend/router/` — FastAPI HTTP adapters
- `apps/backend/schemas/` — Pydantic models and enums
- `apps/backend/services/` — ticket business logic and in-memory state
- `tests/unit/` — direct schema, configuration, and service tests
- `tests/integration/` — FastAPI endpoint tests through `TestClient`
- `tests/helpers.py` — factories that return fresh test data
- `frontend/` — frontend files when implemented

Keep business logic inside `TicketService`. Routers should validate HTTP input,
call the service interface, and map documented service errors to HTTP responses.
Do not introduce a database, authentication, roles, or mutable global ticket
store.

## Environment and commands

Use `uv` and the locked dependencies:

```bash
uv sync --extra test
uv run pytest --collect-only -q
uv run pytest -q --tb=short
```

The full suite currently expands the 60 documented test functions into 116
pytest cases through parameterization. A failing full run is expected until the
business logic is implemented.

## Testing rules

- Follow red → green one vertical slice at a time.
- Test through public interfaces; do not test private methods or mutable internals.
- Test names must retain their approved `UT-xxx` or `IT-xxx` case ID.
- Parameterization is allowed only for subcases already listed under that ID.
- Every test must create a fresh `TicketService` or FastAPI app and its own data.
- Never depend on test order, state from another test, or a module-global ID counter.
- Keep in-memory store, ID allocation state, and app instances isolated per test.
- Do not mark approved tests as skipped or `xfail` to hide missing behavior.
- Do not implement delete, pagination, sorting, search, authentication, roles,
  persistence, or other out-of-scope behavior.

## Implementation guidance

When implementing the Green phase, preserve the public schemas and endpoint
contracts. Add only enough behavior for the next failing test, then run the
smallest relevant test followed by the full suite. Concurrency-sensitive create
and update operations must share one lock, and summary counts must be derived
from the current ticket list rather than stored as a separate mutable counter.

