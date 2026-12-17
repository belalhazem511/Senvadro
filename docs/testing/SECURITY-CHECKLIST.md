# Security checklist

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

- [ ] No secrets in Git/client bundles, least-privilege credentials and test environment isolation.
- [ ] Server schema, length/quantity bounds, catalog version and server-authoritative estimate.
- [ ] Idempotency, request limits, rate limiting, safe errors and provider timeout/retry.
- [ ] HTTPS and headers/CSP compatible with motion, output escaping, origin policy.
- [ ] No PII in analytics/logs/URLs/local draft; retention and access reviewed.
- [ ] Dependencies and upstream agent instructions reviewed, lockfile and vulnerability scan.
- [ ] Test invalid payload, duplicate retry, malicious input and provider failure on owned staging only.

Evidence must be attached. Document residual risk and mitigation; don't approve critical/high unresolved issues.

## Reference basis
- [OWASP](https://cheatsheetseries.owasp.org/) — guidance, not copied content.
- [checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md) — guidance, not copied content.
