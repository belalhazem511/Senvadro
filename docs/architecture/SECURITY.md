# Security architecture

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17

## Threat model
Untrusted visitors, bot/spam traffic, malicious form input, credential stuffing and 2FA bypass against admin accounts, session hijacking, privilege escalation between admin roles, compromised dependencies, leaked credentials, untrusted agent skill/asset, exposed lead information and quotation business data, analytics PII leakage. Boundaries: browser to public endpoint to catalog/provider; browser to authenticated admin section to database; deployment/CI separate from production data.

## Controls
Public surface: server validates types, length, enum and cross-field rules; no raw HTML interpolation, no client-authoritative amount. Throttle with privacy-aware storage, generic errors, abuse mitigation accessible fallback, idempotency and request size caps. Use HTTPS; CSP tailored to scripts/wasm/connect/img, other secure headers, safe external links. Test CSP with the animation stack (GSAP/R3F); avoid unsafe-eval unless justified and approved.

Authentication and admin (new - TDR-012, decision pack 2.7): individual owner-provisioned accounts only, no public registration, no shared credentials. Passwords hashed with Argon2id or an established library (no custom cryptography). Mandatory TOTP two-factor authentication with recovery codes. Server-side sessions with expiration and revocation; opaque cookie, HttpOnly/Secure/SameSite. CSRF protection on unsafe methods. Login rate limiting per account and IP with generic errors. Secure password recovery via hashed single-use short-expiry tokens and safe email rendering. Authentication and admin audit logs. Reauthentication required before sensitive account/security changes. Server-side authorization checked on every protected endpoint (deny by default). Block deleting or disabling the last active administrator. Secrets via platform environment; .env.example names only after decisions, no production keys in worktrees. Least-privilege provider tokens, redacted logs, no PII analytics (TDR-013). Dependency lock, scan and license review; no random agent scripts, no deployment from builders.

## Verification
Test injection, malformed and excessive requests, stale pricing, duplicate retries, response leakage, rate limits and provider failure. Auth test set: wrong password, expired/invalid/replayed TOTP, recovery-code reuse, session expiry and revocation, CSRF rejection, privilege escalation attempts across routes, last-admin lockout guard, audit log completeness. Analytics test set: PII field rejection, dedupe, consent opt-out produces no payload. Review retention/legal notice, backup if persisted, access and incident path. No offensive testing against external targets; test local/staging owned systems only.

## Reference basis
- [OWASP](https://cheatsheetseries.owasp.org/) - guidance, not copied content.
- [checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md) - guidance, not copied content.
- docs/decisions/TDR-012-authentication.md; docs/architecture/API-CONTRACTS.md; docs/testing/SECURITY-CHECKLIST.md.
