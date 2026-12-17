# TDR-013 - Analytics platform and privacy posture

Status: Owner accepted with conditions (2026-12-17) | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: affected-task list corrected per Judge finding F-17; conditions recorded in docs/decisions/INDEX.md.
Created by the consolidation pass as recorded in decision pack 2.8 (no analytics TDR existed).

## Context and drivers
Decision pack 2.8 approves a privacy-first business and conversion analytics module: first-party database records are the source of truth, an optional consent-aware traffic provider (Plausible or Umami) is abstracted to avoid lock-in, no PII ever reaches external providers, no fingerprinting or session recording, every KPI explicitly defined, deduplicated events, lightweight non-blocking collection, optional disable from settings, and the core business dashboard must remain operational without the external provider. This TDR fixes the implementation direction.

## Alternatives considered
Third-party suite with cookies (Google Analytics style; rejected: consent burden, PII-at-risk surface, conflicts with the privacy-first owner direction); first-party only with no traffic provider (kept as a fallback - acceptable if provider evaluation fails); single external provider hard-wired (rejected: lock-in - decision pack requires an abstraction); client-side-only funnels (rejected: business KPIs need durable server records). Compare cost, complexity, operational risks, user impact and reversibility.

## Proposed outcome (not accepted)
Two-layer analytics: (1) first-party event ingest (POST /api/events) writing allowlisted, deduplicated AnalyticsEvent rows into the first-party database - source of truth for all business KPIs and the funnel; (2) an optional consent-aware traffic provider behind a provider interface for website KPIs (visitors, page views, sources, devices), evaluated as Plausible or Umami during implementation, disable-able from settings, receiving no PII and no quote/budget fields. Dashboard serves date-range filters, period comparison, funnel visualization with abandonment, service breakdown and aggregate CSV export, all role-gated with loading/empty/error states. Event allowlist and KPI catalogue are fixed in ANALYTICS-PRIVACY.md Rev 0.2; privacy basis, retention and notice require owner/legal review before collection starts; no jurisdiction assumed; no baseline claims before measured data exists.

## Consequences
Affected tasks: T035 (analytics domain and event ingest endpoint), T036 (analytics dashboard module), T031 (settings/privacy toggles and consent status), plus privacy notice/consent UI work in the admin tasks; FR-14/analytics traceability corrected (Judge finding F-17). Adds schema and aggregation queries; CSV export must read aggregates only. Provider evaluation is a bounded spike inside the analytics task, not a launch blocker - first-party KPIs ship regardless. Consent UI must exist before any provider loads; core dashboard must be demo-able with the provider disabled.

## Confirmation
Prototype: emit allowlisted event, verify PII field rejection (422), dedupe, funnel aggregation matches raw counts, CSV contains aggregates only, provider disabled path fully functional, consent opt-out produces no provider payload. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
Legal/privacy review outcome changing retention or consent, provider change, new KPI requirements, or evidence that event volume harms page performance.

## Reference basis
- docs/discovery/PHASE-00.2-DECISION-PACK.md section 2.8 - owner direction.
- docs/architecture/ANALYTICS-PRIVACY.md Rev 0.2 - event contract and KPI catalogue.
- [OWASP](https://cheatsheetseries.owasp.org/) - guidance, not copied content.
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
