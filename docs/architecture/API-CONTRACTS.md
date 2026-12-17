# Proposed API contracts

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
All routes are Next.js route handlers under app/api (TDR-003). Nothing here is implemented; final schemas require TDR-008/011/012/013 review and T020 contract tests.

## Public endpoints (no authentication)
GET /api/catalog: optional if static versioned catalog suffices; response contains public service IDs, approved scope schema and public rule metadata, never internal margin/secret.
POST /api/quote/estimate: optional server preview if necessary; validate catalogVersion, currency, selections and scope; return estimateStatus (range/manual_review), lineItems, min/max minor units when applicable, assumptions, ruleVersion and reasons. No PII required. Client can use identical pure rules for instant preview; server authoritative; never an automatic price (TDR-011).
POST /api/requests: requestType quote/contact, idempotencyKey, catalogVersion if quote, selections, scope, contact fields and privacy acknowledgement if applicable. Validate server-side and recompute estimate. On accepted durable handoff return 201/202 with non-sensitive requestReference and status. No invented success. 400 malformed, 422 field errors, 409 stale catalog/idempotency mismatch, 429 retry later, 503 temporary provider failure. Same key/same payload returns same result; same key/different payload conflict. Error body stable code, safe message, field errors, correlation reference; no internal stack or PII.
POST /api/events (new, TDR-013): consent-aware analytics event ingest; allowlisted event names and fields only (route, service IDs, quote step/status, device category, UTM/referrer); dedupe key per event; rejects any free-text or PII field with 422; rate limited; never blocks page interactions.

## Admin endpoints (session cookie + server-side authorization on every route, TDR-012)
Auth:
- POST /api/auth/login: email + password; on credential success require TOTP code (or recovery code); returns session cookie (HttpOnly, Secure, SameSite) on full verification only; generic errors; rate limited per account and IP with privacy-aware storage.
- POST /api/auth/logout: revokes current session.
- POST /api/auth/totp/setup, POST /api/auth/totp/confirm: enrollment flow returning secret/QR server-side only; activation requires a verified code; returns recovery codes once.
- POST /api/auth/password/forgot, POST /api/auth/password/reset: hashed single-use short-expiry tokens; generic response either way.
- POST /api/auth/reauth: step-up reauthentication required before sensitive account/security changes.
- GET /api/auth/session: current user, role, 2FA state (no secrets).
- CSRF: origin/Double-Submit strategy appropriate to cookie session; unsafe methods require valid token.
Resources (role-gated; MVP single Admin role, RBAC architecture extensible):
- GET/POST /api/admin/requests, GET/PATCH /api/admin/requests/:ref: lifecycle list/detail/update with audit entries.
- GET/POST /api/admin/quotations, GET/PATCH /api/admin/quotations/:id, POST /api/admin/quotations/:id/deliver: manual pricing, PDF generation behind adapter, delivery records.
- CRUD /api/admin/pages, /api/admin/services, /api/admin/pricing-rules: versioned content and pricing with approval state; publish requires explicit action.
- GET /api/admin/analytics/summary, GET /api/admin/analytics/funnel, GET /api/admin/analytics/export.csv (new, TDR-013): aggregated KPIs with date-range filters and period comparison; empty/error states defined; no raw PII rows; CSV contains aggregates only.
- GET/POST/PATCH /api/admin/users, /api/admin/users/:id/status: owner-controlled provisioning, activation, suspension; block disabling the last active admin (409).
- GET /api/admin/audit: filtered audit log read.

## Security and test
Content-Type JSON, size/field length limits, allowlisted IDs/enums, normalized input, bot/rate limits, origin/CSRF strategy per auth model; safe email rendering and injection controls. Timeouts and bounded retries. Keep secrets server-only; session/TOTP/recovery secrets never leave the server. No caching responses with PII; admin responses `Cache-Control: no-store`. Contract tests: tampering total, stale catalog, duplicate, malformed, unknown option, provider timeout, data minimization, session fixation, CSRF rejection, 2FA failure/lockout, recovery-code reuse, last-admin protection, analytics PII rejection, event dedupe.

## Reference basis
- [OpenAPI](https://spec.openapis.org/oas/latest.html) - guidance, not copied content.
- [plan](https://github.com/github/spec-kit/blob/main/templates/plan-template.md) - guidance, not copied content.
- [OWASP](https://cheatsheetseries.owasp.org/) - guidance, not copied content.
- docs/architecture/SECURITY.md; docs/decisions/TDR-012-authentication.md; docs/decisions/TDR-013-analytics.md.
