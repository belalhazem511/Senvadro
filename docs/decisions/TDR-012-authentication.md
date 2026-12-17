# TDR-012 - Authentication and admin access control

Status: Owner accepted with conditions (2026-12-17) | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: affected-task list corrected per Judge finding F-17; conditions recorded in docs/decisions/INDEX.md.
Created by the consolidation pass as recorded in decision pack 2.7 (no authentication TDR existed).

## Context and drivers
The approved scope adds an authenticated admin platform (request lifecycle, quotation management, CMS, pricing rules, analytics, users/roles/settings) with individual administrator accounts. Decision pack 2.7 fixes the direction: email/password with mandatory TOTP two-factor authentication, extensible RBAC architecture, launch with one Admin role and no public registration; customers never authenticate. This TDR turns that direction into an implementable, testable decision.

## Alternatives considered
Managed auth service / external IdP (rejected for launch: adds provider dependency, cost and data-residency questions for a single-admin MVP; revisit if team grows); password-only with no 2FA (rejected: explicitly excluded by owner - mandatory TOTP); magic-link only (rejected: depends on email deliverability for every login and complicates recovery codes and reauthentication); custom cryptography (rejected: no custom cryptography - Argon2id via an established library or an established auth library). Compare cost, complexity, operational risks, user impact and reversibility.

## Proposed outcome (not accepted)
Server-side sessions in the first-party database with opaque HttpOnly/Secure/SameSite cookies; Argon2id password hashing (or an established auth library that provides it); mandatory TOTP enrollment with hashed single-use recovery codes; login rate limiting with generic errors and privacy-aware storage; hashed single-use short-expiry password-reset tokens; CSRF protection on unsafe methods; server-side authorization on every protected route (deny by default); audit logging for authentication and admin actions; reauthentication step-up for sensitive account/security changes; owner-controlled provisioning with activation/suspension and a guard that blocks removing the last active administrator. RBAC is modeled as role records from day one even though MVP ships a single Admin role; future roles (Super Admin, Content Editor, Sales Manager, Quotation Manager, Portfolio Manager, Analytics Viewer) are data, not schema changes. Contracts: API-CONTRACTS.md admin section; storage: DATABASE.md auth records; controls: SECURITY.md.

## Consequences
Affected tasks: T023 (auth core: identity, TOTP, sessions, CSRF, rate limiting, recovery codes, audit log, last-admin guard), T024 (admin shell, login/2FA/recovery screens, RBAC-gated routes), plus every admin task that consumes session/RBAC context (T026-T037); FR-14 traceability corrected (Judge finding F-17). POC phase unaffected (public only). Implementation cost increases versus password-only, accepted for security. Recovery codes and TOTP enrollment flows need UI and tests. Sessions in database mean a query per request context - acceptable at this scale; revisit if latency evidence appears.

## Confirmation
Prototype: enroll TOTP, login with password plus code, recovery-code login, session expiry/revocation, CSRF rejection, last-admin guard, audit entries. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
Team growth requiring more roles, identity-provider requirement, failed security review, or a change to the owner direction in decision pack 2.7.

## Reference basis
- docs/discovery/PHASE-00.2-DECISION-PACK.md section 2.7 - owner direction.
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) - guidance, not copied content.
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
