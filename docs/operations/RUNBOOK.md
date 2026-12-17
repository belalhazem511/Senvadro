# Operational runbook

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Owner/contact and provider not yet assigned. For a failed site: check deployment status, DNS/TLS and CDN; compare last known good build; verify static routes and errors. For failed requests: inspect redacted correlation ID, provider status, idempotency and delivery queue; never resubmit PII blindly; notify owner, restore safely, verify one synthetic request. For canvas errors: confirm static poster fallback and disable enhancement if widespread. For price mismatch: disable estimate/rules, use manual review, restore approved rule version and review affected requests. Severity: critical site/lead loss or data exposure; high quote unusable; lower cosmetic defects. Escalate to owner, record timeline, mitigation, recovery and follow-up. No unapproved production changes.

## Reference basis
- [Runbook](https://github.com/SkeltonThatcher/run-book-template) — guidance, not copied content.
- [PagerDuty](https://github.com/PagerDuty/incident-response-docs) — guidance, not copied content.
