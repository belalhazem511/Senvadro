# Analytics and privacy

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Consolidated with decision pack 2.8 (approved direction: privacy-first business and conversion analytics) and TDR-013 (new).

## Principles
First-party database records are the source of truth for every business KPI. External traffic providers (Plausible or Umami, evaluated during implementation) are optional, consent-aware and abstracted behind an interface to avoid lock-in; the core business dashboard stays operational if the provider is unavailable. Never send names, emails, phones, budgets or project descriptions to external providers. No fingerprinting, session recording or invasive tracking. Never fabricate analytics data; every KPI is explicitly defined; events are deduplicated; collection is lightweight and non-blocking; an optional disable switch exists in settings. Owner/legal review defines privacy basis, regional obligations and retention before collection - no jurisdiction is assumed.

## Event contract (POST /api/events, TDR-013)
Allowed fields only: event name (allowlist), route, service IDs, quote step/status, timestamp, approved anonymous session ID if used, device category, country-level field where privacy permits, referrer/UTM campaign fields, CTA identifier. Never: quote free text, email, name, phone, company, raw form data, budget values, or any URL containing PII. Session replay disabled for forms. Rejects non-allowlisted fields with 422; dedupe key per event; default no third-party tracking until approved.

## KPI catalogue (business dashboard)
Requests: total, by service/category, qualified leads (after manual review). Quotations: approved and delivered, won/lost, acceptance rate, average response time, most requested services, estimated vs approved quotation values grouped by currency. Website (provider or first-party): unique visitors, page views, traffic sources/referrers, UTM attribution, most visited pages/services/case studies, device categories, country-level statistics where privacy permits, CTA click performance. Funnel: builder opened, service selected, requirements configured, budget step reached, review step reached, submitted, delivered, won/lost - with abandonment identification between each step.

## Dashboard requirements
Date range filters, interactive charts, period comparisons, funnel visualization, service performance breakdowns, CSV export of aggregated reports (aggregates only, no raw PII rows), loading/empty/error states. Response payloads are Cache-Control: no-store and role-gated.

## Governance
Define retention, processors, access, deletion and privacy notice before collection. Lead provider receives only submission-required fields and stays separate from analytics. Metrics such as quote starts/completions, success rate, service-to-inquiry and qualified lead rate are reported only from measured records; no baseline claims before data exists. Test network payloads in the browser and consent opt-out path.

## Reference basis
- [GrowthBook](https://github.com/growthbook/growthbook) - guidance, not copied content.
- [OWASP](https://cheatsheetseries.owasp.org/) - guidance, not copied content.
- docs/discovery/PHASE-00.2-DECISION-PACK.md section 2.8; docs/decisions/TDR-013-analytics.md.
