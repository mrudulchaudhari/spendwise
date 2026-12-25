# ADR-0001: Record architecture decisions

- Status: Accepted
- Date: 2026-12-25

## Context

The project is built module by module, and a mobile client may be built later by
someone else. Without a record, the reasons behind decisions are lost and get
argued again.

## Decision

Record significant decisions as ADRs in `docs/adr/`, numbered in order and using
`template.md`. A decision is significant if it is hard to reverse, affects more
than one module, or affects API clients.

## Consequences

- New contributors can read why the code looks the way it does.
- Writing an ADR adds a little work to the PRs that make decisions.
