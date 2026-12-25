# Contributing to SpendWise

Thanks for contributing! Here is our working agreement in one page.

## Workflow

1. **One issue per pull request.** Link the issue in your PR description with `Closes #<number>`.
2. **Branch naming:** create feature/fix branches from `main` using `<type>/<issue>-<short-slug>`, for example:
   - `feat/12-login`
   - `fix/34-balance-rounding`
   - `docs/73-contributing`
3. **Commit messages:** follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`).

## Before opening a PR

1. Run the project's local checks (build, lint, and tests) and ensure everything passes.
2. Keep diffs focused on the single issue you are solving — avoid unrelated formatting churn.
3. Update relevant documentation when behavior or setup steps change.

## Review tags

Reviewers use three labels to clarify what blocks merging:

- **must fix** — required change before the PR can be merged.
- **should fix** — strongly recommended improvement; discuss if you prefer a follow-up.
- **nit** — optional polish or style suggestion.
