# Content management strategy

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: aligned with the approved administrative CMS requirements (PRD FR-17, FR-18; decision pack batch 2; TASK-GRAPH T032/T033/T034). Supersedes the Revision 0.1 statement "Do not introduce admin/auth by default" - the owner-approved scope now includes an authenticated admin platform (FR-14, TDR-012 Proposed) that hosts the CMS.

## Approved direction (FR-17 / FR-18)
Structured in-house CMS inside the authenticated dashboard: site text, homepage CTAs, services/categories, portfolio, about, outsourcing models, media, SEO titles/descriptions/social previews, navigation, contact details, and section visibility/ordering - all changeable without deployments. Sections use predefined validated schemas; content edits cannot break the design system, typography, motion, WebGL components or accessibility. Versioned content with draft/publish/preview, version history, rollback, audit entries and cache invalidation (T032 domain, T033 editor UI).

## Pricing and quotation questions (separate approval path)
Pricing rules and dynamic quotation questions are versioned separately from page content and require explicit approval before taking effect (FR-18; T028/T034; TDR-011 server-authoritative). The server always validates the active catalog version regardless of CMS state. Submission snapshots preserve the rule versions in effect (DATABASE.md).

## Architecture fit
- Content records live in the first-party database (DATABASE.md), edited through admin route handlers (API-CONTRACTS.md) behind session auth and RBAC (TDR-012).
- Public pages read published content server-side (ARCHITECTURE.md module map: app/(public) reads content contracts; features may not import CMS internals).
- Preview of unpublished content is authenticated-only; never exposed via static endpoints or unauthenticated APIs.
- Media uploads are metadata-managed in the media library (T030) with rights/proof-tier flags for portfolio items.

## Rejected alternatives (recorded, not revisiting)
Headless CMS for nontechnical frequent editors (rejected for launch: extra credentials, vendor dependency, cost; revisit if editing frequency/roles change); hybrid CMS with pricing in source (rejected: pricing must be server-versioned and approvable regardless); static markdown (rejected: no in-dashboard workflow, requires deployments - contradicts FR-17). Owner confirms editors, frequency, approvals and localization at implementation start.

## Governance
Document schema, publication rights and rollback before T032. Audit every publish/rollback. No public registration touches CMS; customers never authenticate.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
- docs/product/PRD.md FR-17, FR-18; docs/architecture/ARCHITECTURE.md Rev 0.2; docs/decisions/TDR-007 (content management, Proposed); docs/decisions/TDR-012 (authentication, Proposed).
