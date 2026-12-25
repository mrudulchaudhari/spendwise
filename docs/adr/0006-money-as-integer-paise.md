# ADR-0006: Store money as integer paise

- Status: Accepted
- Date: 2026-12-25

## Context

Floats cannot represent amounts like ₹0.10 exactly, and sums drift. UPI amounts
have at most two decimal places.

## Decision

- Store amounts as `BIGINT` paise (₹450.50 → `45050`).
- The API sends amounts as integer paise in a field named `amount_paise`.
  Clients format them for display.
- Parsing turns `"Rs.450.50"` into `45050` using `Decimal`, never `float`.
- Currency is INR only for now. A `currency` column can be added later if needed.

## Consequences

- No rounding errors in totals or budgets.
- Every client must divide by 100 for display. The `amount_paise` field name
  makes that hard to miss.
