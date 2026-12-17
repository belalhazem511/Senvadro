# TDR-007 - Content and pricing management

Status: Owner accepted with conditions (2026-12-17) | Revision 0.2 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT WITH CONDITIONS per independent Judge TDR review; conditions recorded in docs/decisions/INDEX.md.

## Context and drivers
Editor workflow, approvals, maintainability. Batch 2 owner decisions (docs/discovery/PHASE-00.2-DECISION-PACK.md) require administrators to manage services, portfolio, site text, media, SEO, navigation, contact details, section visibility/ordering, dynamic quotation questions and pricing rules from the dashboard - with no deployment for routine updates and no external headless CMS. Content must be separated from presentation so the approved design system, responsive layout, typography, cinematic motion, WebGL scenes, component architecture and accessibility cannot be broken by content edits. Project vision and PRD are authoritative.

## Alternatives considered
Typed repository files (rejected by owner: every routine update would need a deployment); external headless CMS (rejected: new vendor, cost, network dependency); hybrid repository content with dashboard visibility (rejected: does not meet the no-deploy requirement); in-house database-backed structured CMS with predefined validated section schemas (selected direction). Avoid microservices and enterprise workflow complexity.

## Proposed outcome (not accepted)
In-house, database-backed, structured CMS inside the admin dashboard: draft and published states, preview before publishing, explicit publish confirmation, version history with rollback, audit logs, server-side validation and cache invalidation after publishing. Predefined validated section schemas instead of a drag-and-drop page builder. Versioned quotation schemas with wizard preview; every submitted request keeps the exact question and answer snapshot used at submission. Versioned pricing rules with historical snapshots so changes never alter previously submitted or approved quotations. Single Admin role at launch with extensible authorization architecture. Modular, typed, validated boundaries separating CMS, quotation engine, public website and administration modules.

## Consequences
Affected tasks: T001, T008, T020 plus admin dashboard tasks in TASK-GRAPH Rev 0.2 (T032 CMS domain, T033 CMS editor UI, T030 portfolio/media, T031 settings). Supersedes the Revision 0.1 repository-content proposal. Record trade-offs, version/contract changes and rejected alternatives when the owner signs off. No silent implementation before acceptance.

## Confirmation
Schema checks, draft/published transitions, preview, rollback, publication rights, audit entries, cache invalidation, snapshot immutability after schema/pricing edits, and design-system protection tests. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, or measurable quality regression.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
