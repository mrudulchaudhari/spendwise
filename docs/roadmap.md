# Spendwise — Roadmap

Spendwise turns UPI payment messages into categorised expenses. Payments whose
payee it can identify are categorised automatically; the rest wait in a review
inbox where the user picks a category (and Spendwise learns from it) or flags a
wrong detection.

The backend is a versioned JSON API. The laptop web UI is its first client; a
mobile app can be built later against the same API without backend changes.

---

## 1. How a user gets started

1. **Sign up** with email and password. A default set of categories is created
   (Food, Groceries, Transport, Shopping, Bills, Rent, Transfers, Other).
2. **Empty state.** The home page offers three ways to bring in payments:
   - paste one or more UPI SMS messages (with a preview before saving),
   - import a bank or UPI statement as CSV,
   - add a payment by hand.

   Later, the mobile app logs in with the same account and sends payment SMS
   to the same API.
3. **Payments land.** The amount is always parsed. The payee is matched against
   the user's learned rules, then a list of known merchants, then the AI agent.
   - Confident match, and the payee is a merchant → saved as `auto`.
   - Anything else (unknown names, opaque QR codes, payments to people) →
     `needs_review`, with the agent's suggestion filled in.
4. **Review inbox.** The user clears the inbox, mostly with the keyboard: accept
   the suggestion, pick another category, or flag a wrong detection (not a
   payment, wrong amount, duplicate, wrong payee). Choosing a category can save
   a rule for that payee, so its next payment is categorised automatically.
5. **Dashboard.** Monthly spending by category, budgets, a 6-month trend.
6. **Chat.** Ask questions ("what did I spend on Swiggy in November?") or give
   instructions ("mark all KUMAR payments as rent").

---

## 2. Code conventions

- **Feature modules.** Each feature lives in its own package under
  `backend/src/spendwise/<feature>/` (see ADR-0004):
  - `router.py`: HTTP only. Validates input, calls the service, returns schemas.
  - `service.py`: business logic. No FastAPI imports, so it is easy to test.
  - `models.py`: SQLAlchemy tables.
  - `schemas.py`: Pydantic request and response models.
- **Pure domain code stays pure.** The SMS parser has no database or HTTP code.
- **Outside services sit behind an interface.** The LLM client is a `Protocol`;
  tests use a fake, so CI never calls the real API.
- **Quality gates on every PR:** `ruff check`, `ruff format --check`,
  `pyrefly check`, `pytest`.
- **One issue per pull request.** Each PR adds unit tests (`tests/unit/`) and
  integration tests (`tests/integration/`, real app and Postgres) for what it
  adds (ADR-0009).
- **Conventional Commits** (`feat(ingest): …`, `fix(parser): …`).

---

## 3. Working agreement

- **Implementer (maintainer):** writes the code and tests for each issue on its
  own branch, and opens a PR with `Closes #N`.
- **Reviewer:** reviews every PR, writes the ADRs, and keeps the issues and this
  roadmap up to date.
- **Issues** describe the why, the topics involved, steps with hints, the tests
  to write, what "done" means, pitfalls and references. They give hints, not
  finished code. Large issues are split into sub-issues, one PR each.
- **Decisions:** an issue with a *Decision needed* section lists the options.
  The implementer decides; the reviewer records the decision as an ADR.
- **Review comments** are tagged **must fix** (blocks merging), **should fix**
  (strongly recommended) or **nit** (optional).
- **Merging:** PRs target `main` and merge once CI is green and every
  **must fix** is resolved.

---

## 4. Modules

Each module is a GitHub
[milestone](https://github.com/mrudulchaudhari/spendwise/milestones). Inside it:

- **Parent issues** give the overview: why, topics, pitfalls and references.
- **Sub-issues** are the units of work, one small PR each. Every API endpoint
  is its own sub-issue (schema, service function, route and tests).
- Small parents with no sub-issues are worked on directly.

Backend modules come first; the web UI starts once the API it needs exists.

| #   | Module                  | What it delivers                                                                                    | ADRs            |
| --- | ----------------------- | --------------------------------------------------------------------------------------------------- | --------------- |
| M0  | Skeleton                | uv project, settings, `GET /health`, Dockerfile, docker-compose (API + Postgres), CI, image published to GHCR | 0001–0004       |
| M1  | Database foundation     | Async SQLAlchemy engine and session, Alembic, test database fixture                                 | 0005            |
| M2  | Users and auth          | Register, login, refresh, `GET /me`, JWT, password hashing; `openapi.json` committed with a drift check in CI | Auth            |
| M3  | Categories              | Default categories per user, CRUD                                                                   |                 |
| M4  | Transactions core       | Transaction model and statuses, manual create, list with filters and cursor pagination, edit        | 0006, statuses  |
| M5  | SMS parser              | Pure parser with a fixture suite of anonymised bank SMS                                             | 0007            |
| M6  | Ingest                  | `/ingest/sms`, `/ingest/preview`, `/ingest/sms/bulk`, duplicate handling                            | Deduplication   |
| M7  | Review and rules        | Merchant list, learned payee rules, review queue, reject, bulk review                               |                 |
| M8  | Agent categoriser       | Claude structured output `{category, confidence, is_person}` in a background task                   | LLM usage       |
| M9  | Insights and budgets    | Budgets CRUD, monthly summary, trend                                                                |                 |
| M10 | CSV import              | Statement upload and import report                                                                  |                 |
| M11 | Chat agent              | `/chat` over SSE; tools call the services                                                           |                 |
| M12 | Web UI                  | Review inbox, transactions, add/paste, dashboard, rules, chat panel                                 | 0008 (proposed) |
| M13 | Releases                | Version tags, matching image tags, changelog                                                        |                 |

"Done" for every module: CI green, unit and integration tests for the new behaviour,
the README updated if setup changed, and any decision recorded as an ADR by the
reviewer.
