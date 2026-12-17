# TDR-009 — Hosting and release

Status: Revised Rev 0.2 — owner conditional authorization recorded; verification conditions NOT yet fulfilled; not unconditionally accepted | Revision: 0.2 | Date: 2026-12-17

## Context and drivers
Static delivery, endpoint runtime, previews, rollback. Project vision and PRD are authoritative. Revision 0.2 (integration owner, 2026-12-17): revised per Judge finding B-07/TDR-REVIEW; adds the explicit hosting verification checklist required before deployment. This revision does NOT select a paid hosting provider and does NOT invent commercial decisions.

## Alternatives considered
Vercel; Netlify; other managed host. Compare cost, complexity, operational risks, user impact and reversibility. Provider selection and any paid commitment remain an owner decision before deployment (T019).

## Proposed outcome (not accepted unconditionally)
Vercel remains a candidate only, subject to an approved owner account, contract and adapter/runtime verification. No provider is selected or committed by this TDR. No paid plan is chosen. Hosting, domain, TLS, backup, rollback and provider costs are owner decisions recorded before T019/deployment (owner checklist section H).

## Hosting verification checklist (required before deployment / T019)
Each item must be verified and recorded with evidence before any production deployment:

1. Adapter and runtime support: confirm the chosen host supports the Next.js 16.5.3 App Router target (TDR-003) with Node runtime for route handlers (quotation/request/auth/CMS/analytics APIs), server components and image/asset delivery.
2. Preview environment: confirm preview/staging deployments work, carry `noindex`, and use isolated test credentials.
3. Domain and TLS: confirm custom domain, DNS and TLS provisioning and renewal.
4. Region: record the hosting region and confirm it meets the owner's data-residency and latency constraints.
5. Quotas and limits: record build limits, function/media quotas, bandwidth and concurrency limits; confirm they fit the launch scope.
6. Cost: record the selected plan and cost model as an owner decision; do not assume a free or paid plan without owner approval.
7. Privacy and data: confirm hosting logs, analytics, data retention and processor terms are compatible with ANALYTICS-PRIVACY.md and required legal/privacy review (owner/legal, TDR-013 conditions).
8. Backups and rollback: confirm the artifact/version rollback path and non-destructive data rollback plan (ROLLBACK.md); prove rollback in staging.
9. Headers and security: confirm cache headers, security headers, redirects and error routes.
10. CI and release flow: confirm the release checks run in CI and no automated production deployment happens without gate and owner approval.

## Consequences
Affected tasks: T001 (documentation/config reference only), T019 (release readiness and deployment), and every deployment-dependent release check. No production deployment is allowed until the checklist above is verified, TDR-009 is accepted without open verification conditions, Gate E is satisfied and the owner approves release. Local POC-01..05 and T001-T005 do not need hosting, a database provider, email, or production analytics.

## Confirmation
Record owner, date, revision, checklist evidence and the chosen option here before marking unconditionally Accepted. Current owner decision (2026-12-17): conditional authorization recorded separately in docs/decisions/INDEX.md; do not treat verification items as fulfilled.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, measurable quality regression, or any provider/cost/privacy change.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) — guidance, not copied content.
- Judge TDR-REVIEW.md (TDR-009 REVISE recommendation) and FINDINGS.md B-07.
- docs/execution/APPROVAL-GATES.md; docs/testing/RELEASE-CHECKLIST.md; docs/operations/ROLLBACK.md.
