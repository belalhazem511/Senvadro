# Test strategy

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Use unit tests for pure pricing/domain logic and catalog validation; integration tests for server request validation, persistence/provider and idempotency; Playwright E2E for routes, quote/contact and failure; visual regression for signed-off frames; manual keyboard, screen reader and animation review; performance and security checks. Unit tests cover unknown/manual amounts, quantity, currencies, range, stale rules, overlapping bundles and rounding. Browser flows use test provider and synthetic data only. CI must run relevant checks after every task and full suite on integration head; no production PII. Record exact command, exit code, commit, environment and artifact. Do not claim passing checks until run.

## Reference basis
- [Playwright](https://github.com/microsoft/playwright) — guidance, not copied content.
- [tasks](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md) — guidance, not copied content.
- [Superpowers](https://github.com/obra/superpowers) — guidance, not copied content.
