# Persistence and data model

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17

## Proposed default (Rev 0.2 - stack decided)
A first-party database is the source of truth for business records and analytics (decision pack 2.7/2.8); TDR-001 selects the engine and TDR-009 the hosting, both proposed not accepted. A provider/CRM may still mirror accepted requests (TDR-008), but the provider is never the only durable copy: email alone is not durable. No client/customer accounts; customers submit quotations and requests without registration. Admin accounts are individual, owner-provisioned, with mandatory TOTP two-factor authentication (TDR-012).

## Logical records (not physical schema)
Public/catalog:
- Service: stable id, slug, display name, active status, scope schema, pillar (software engineering / AI and data / IT outsourcing).
- PricingRuleSet: version, currency, approval date, rules and status; server authoritative (TDR-011); no automatic price from the homepage preview.
- ContentPage / CaseStudy: versioned CMS records with draft/published state, author, timestamps (TDR-007).

Quotation and requests:
- QuoteDraft: service IDs, non-PII scope, version, timestamp/expiry; client storage only if approved.
- Request: server generated reference, idempotency key, requestType quote/contact, selected service IDs/scope, server estimate snapshot (range/manual review only), name/work email, optional company/phone, notes, consent metadata if required, timestamps, lifecycle status (submitted/under review/accepted/rejected/closed), owner-assigned reviewer.
- Quotation: version linked to a request, line items, currency, manual price approved by a human, delivery status, PDF artifact reference, email delivery records. Quote details are sensitive business info.

Authentication and admin (new, TDR-012):
- AdminUser: id, individual email, display name, password hash (Argon2id or established library), role (MVP: Admin; future roles listed in decision pack), status active/suspended, created/updated timestamps; protection against deleting or disabling the last active administrator.
- TwoFactorSecret: per-user encrypted TOTP secret, enrollment state, verified-at.
- RecoveryCode: hashed one-time codes, used_at tracking.
- Session: server-side record with expiry, revocation, last-seen; cookie carries only an opaque token.
- AuditLog: actor, action, target, timestamp, correlation id; authentication and admin actions; no password material.
- PasswordResetToken: hashed, single-use, short expiry.

Analytics (new, TDR-013):
- AnalyticsEvent: deduplicated event name, anonymous session id if used, route, service IDs, quote step/status, device category, referrer/UTM fields, timestamp; never free text, names, emails, phones, budgets or raw form data.
- AggregatedKPI rows or views for the dashboard: requests by service/category, qualified leads, approved/delivered quotations, won/lost, acceptance rate, average response time, funnel step counts with abandonment; every KPI explicitly defined; CSV export reads aggregates only.

## Persistence rules
Unique idempotency key scoped to submission; transactional create/outbox or equivalent reliable delivery; status transitions recorded; restrict staff access by role; encrypt in transit at rest; retention and deletion defined with owner/legal review; no PII in logs. Migration and backup/restore defined before release. Analytics records are separate from lead records; lead provider receives only what submission requires. First-party records remain operational if an external analytics provider is unavailable.

## Out of scope
Payment data, customer accounts, full credentials storage beyond admin auth, session replay, fingerprinting.

## Reference basis
- [plan](https://github.com/github/spec-kit/blob/main/templates/plan-template.md) - guidance, not copied content.
- [OWASP](https://cheatsheetseries.owasp.org/) - guidance, not copied content.
- docs/discovery/PHASE-00.2-DECISION-PACK.md sections 2.7-2.8; docs/decisions/TDR-001, TDR-008, TDR-011, TDR-012, TDR-013.
