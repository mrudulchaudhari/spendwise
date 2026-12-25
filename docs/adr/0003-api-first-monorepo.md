# ADR-0003: API-first monorepo

- Status: Accepted
- Date: 2026-12-25

## Context

The laptop web UI is built first. A mobile app may be built later by another
developer, against the same backend.

## Decision

- One repository:
  - `backend/`: the FastAPI service.
  - `web/`: the web UI.
  - `docs/`: the roadmap and ADRs.
- The backend exposes only a versioned JSON API under `/api/v1`.
- The web UI uses only that public API, with no private endpoints, so the API
  is exercised exactly as a mobile app would use it.
- `openapi.json` is generated from the code and committed at the repository root.
  CI fails if the code and the committed file disagree. Client developers build
  against this file.
- Breaking API changes need a new version prefix or an ADR.

## Consequences

- The mobile app needs no backend work beyond what the web UI already uses.
- API changes show up in pull requests as a diff to `openapi.json`.
- One repository holds two toolchains (Python and, for the web UI, possibly
  Node), so CI has one workflow per folder.
