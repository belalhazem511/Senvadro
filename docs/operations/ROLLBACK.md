# Rollback plan

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Triggers: failed smoke, severe regression, lead delivery loss, privacy issue or broken pricing. Owner freezes release, records SHA and impacted scope, disables optional scene or estimate if isolated, restores last approved artifact/config/content version via hosting console. Preserve lead records and idempotency; avoid destructive DB rollback. Recheck routes, quote/contact test, fallback, metadata and provider. Notify stakeholders and write incident record. Hosting-specific steps and responsible person pending TDR-009; prove rollback in staging.

## Reference basis
- [Runbook](https://github.com/SkeltonThatcher/run-book-template) — guidance, not copied content.
- [PagerDuty](https://github.com/PagerDuty/incident-response-docs) — guidance, not copied content.
