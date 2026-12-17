# Deployment strategy

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17

Proposed GitHub + Vercel or equivalent supported static/server runtime, aligned with the proposed Next.js 16.5.3 App Router direction (TDR-003 Rev 0.3, Proposed - not accepted; deployment itself is TDR-009, Proposed). TDR-009 must verify adapter support for Next route handlers, lead endpoint execution, region, quotas, costs and privacy before acceptance. Framework choice here is a proposal only and changes nothing until the owner accepts TDR-003 and TDR-009. Environments: local with fake provider and data; preview/staging with isolated test credentials and noindex; production with protected deployment, verified domain and server secrets. Pin framework/dependencies, reproducible package manager lock, CI check on PR. No automated production deployment until gates and owner approve. Verify DNS/TLS, headers, form delivery with test lead, static fallback, analytics consent, canonical/sitemap, error routes and rollback. Keep previous known good artifact and content/pricing version; avoid rolling back data destructively.

## Reference basis
- [Runbook](https://github.com/SkeltonThatcher/run-book-template) — guidance, not copied content.
- [arc42](https://github.com/arc42/arc42-template) — guidance, not copied content.
