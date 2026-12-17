# Module boundaries and interfaces

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: extended to the complete module set of ARCHITECTURE Rev 0.2 - adds admin, authentication, analytics, CMS, request/quotation and email/delivery boundaries. Revision 0.1 table (public features only) is superseded by the table below. No status change: still Draft, no gate or TDR accepted.

## Ownership table
| Module | Owns | May depend on | May NOT |
|---|---|---|---|
| app/(public) route composition | page assembly, metadata, layout, OG for public routes | features, design-system, content contracts | import admin code, domain internals, infra adapters |
| app/(admin) route composition | dashboard shell, navigation, RBAC route guards, admin layout | admin features, design-system, auth contracts | import public feature internals, leak session logic to client |
| app/api public handlers | quote, request, catalog, events route handlers (API-CONTRACTS.md) | domain, infra lead/email adapters, content contracts | contain pricing rules or session logic (delegate to auth module) |
| app/api admin handlers | admin resource handlers per API-CONTRACTS.md | auth (session/RBAC check), admin domains | skip authorization checks or return unvalidated data |
| features/services, features/projects, features/quotation, features/contact | public UI for their route area, wizard state, pure pricing preview | shared, design-system, content contracts, domain (quotation preview) | import each other, import admin or auth internals |
| experience (scenes, orchestration, quality tiers) | decorative 3D/motion, GSAP orchestration, adaptive quality, poster fallback | approved assets, design-system tokens, presentation contracts | import business logic, PII, network calls beyond asset loading |
| auth (domain + UI) | credentials, Argon2id hashing, TOTP 2FA, sessions, CSRF, rate limiting, recovery codes, audit log, last-admin guard, RBAC engine (T023/T024, TDR-012) | infra (audit storage), shared crypto helpers | be imported by public features; export only session/RBAC contracts |
| admin/requests + leads | 10-status lifecycle, snapshots, audit history, idempotency, queues/detail UI (T025/T026) | auth RBAC, domain request logic, design-system | mutate quotations or pricing |
| admin/quotations | quotation list/detail/version compare/approval-before-send UI (T027) + delivery PDF/email (T037) | auth RBAC, domain quotation, infra PDF/email adapters | auto-send without explicit approval; recompute prices client-side |
| domain/ quotation + request | pure pricing calculation, rule evaluation, request state machine (T020-T022, T025, T028) | nothing (pure) | import React, infra, or auth |
| pricing rules engine | three pricing modes, rule versioning/approval, server-authoritative calculation (T028, TDR-011) | domain, content service catalog | be bypassed by any UI-computed total |
| admin/services + portfolio + media + settings | catalog CRUD, case-study CRUD with proof-tier flags, media library metadata, company settings (T029/T030/T031) | auth RBAC, design-system, content contracts | write raw content without schema validation |
| CMS (domain + editor) | section schemas, draft/publish/preview, version history, rollback, audit, cache invalidation (T032/T033, FR-17) | auth RBAC, content contracts, design-system (read-only tokens for preview) | alter pricing rules (separate approval path, FR-18); expose unpublished content unauthenticated |
| dynamic quotation questions | versioned question schemas, per-service configuration, snapshot compatibility (T034) | pricing rules engine, domain quotation | change historical submission snapshots |
| analytics (domain + dashboard) | first-party KPI/funnel aggregation, consent-aware provider abstraction, CSV export, no PII (T035/T036, TDR-013) | infra analytics adapter, content/request/quotation read models | receive names, emails, phones, budgets, project descriptions; run without consent for external providers |
| design-system | tokens, primitives, motion contracts (FIGMA-MAP + DESIGN-SYSTEM authoritative) | no feature dependencies | import features or admin |
| content | service/project/rule/section data contracts and schemas | schema definitions only | import UI; serve unpublished content to anonymous callers |
| infrastructure | lead delivery, email, PDF, analytics adapters with test-double interfaces (TDR-008/TDR-009) | pure domain contracts, secrets via env | be imported by features directly (only via app/api handlers) |
| shared | generic helpers/contracts | nothing feature-specific | import features, admin, experience |

## Rules
No cycles and no cross-feature private imports. Cross-module calls go through documented contracts (API-CONTRACTS.md for HTTP, domain exports for logic, content contracts for data). RBAC is checked in the route handler before any module logic runs (SECURITY.md). File ownership per FILE-OWNERSHIP.md and tasks/; shared contracts frozen before parallel work (THREE-TERMINAL.md). Builders never edit another builder's module; out-of-scope edits require owner approval.

## Reference basis
- docs/architecture/ARCHITECTURE.md Rev 0.2 (module map authority)
- docs/architecture/API-CONTRACTS.md Rev 0.2 (HTTP boundaries)
- docs/execution/TASK-GRAPH.md Rev 0.2 (T023-T037 module coverage)
- docs/execution/FILE-OWNERSHIP.md (builder ownership)
