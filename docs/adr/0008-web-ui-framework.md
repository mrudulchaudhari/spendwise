# ADR-0008: Web UI framework

- Status: Proposed
- Date: 2026-12-25

## Context

The laptop UI needs a keyboard-driven review inbox, tables with filters, a
dashboard with charts, and a chat panel that streams replies. ADR-0003 requires
the UI to use only the public JSON API.

## Options

1. **React + Vite + TypeScript**, with TanStack Query and Tailwind/shadcn. Types
   are generated from `openapi.json`.
   - Uses exactly the API a mobile app will use, so the API gets tested for real.
   - Adds a Node toolchain and a second CI workflow.
2. **HTMX + Jinja**, served by FastAPI.
   - Stays in Python with a single toolchain.
   - Needs HTML routes alongside the JSON API, which goes against ADR-0003.

## Decision

Pending. To be decided before M12 (Web UI).
