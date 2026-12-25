# ADR-0007: Parse SMS with rules on the server, not an LLM

- Status: Accepted
- Date: 2026-12-25

## Context

Payment messages come from many banks and UPI apps, each with its own format.
Amount, direction (debit or credit), UPI reference and payee must be extracted
reliably. Clients may be the web UI (pasted text), a CSV import, or a future
mobile app.

## Decision

- Parsing is a pure Python module (`spendwise.parser`), run on the server, so
  every client shares one parser.
- It uses deterministic rules (regular expressions per message format), not an
  LLM. The LLM is used only to categorise payees the rules cannot match
  (see the later LLM ADR).
- Every supported format has anonymised fixture messages with expected output
  under `backend/tests/fixtures/sms/`. A message flagged as a wrong detection
  becomes a new fixture.
- Text that is not a transaction (OTPs, promotions) is rejected with HTTP 422.
- Clients send only transaction-looking messages, never a full inbox.

## Consequences

- Parsing is fast, free, repeatable and fully tested.
- New bank formats need a new rule and fixture. The fixture suite keeps that safe.
- The future mobile app must send raw message text to the server. It should
  filter for transaction messages on the phone first, to avoid sending OTPs.
