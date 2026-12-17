# System architecture

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17

## Context and scope
Public SENVADRO flagship serves visitors, potential clients and owner/content reviewers; an authenticated admin platform serves internal operators (12 approved modules: auth with TOTP 2FA, request lifecycle, quotation management, CMS with versioning, pricing rules, analytics, plus portfolio/roles/settings per decision pack). Browser receives accessible static/SSR HTML, progressively enhanced motion and quote UI; server handles lead validation, delivery, sessions and admin APIs. External provider (TDR-008) receives requests; hosting/CDN distributes pages. No customer accounts and no payment system in launch scope; customers submit quotations and requests without any account (decision pack 2.7).

## Architecture (Rev 0.2 - stack decided, versions pinned in TDR-003 Rev 0.3)
Next.js App Router modular monolith (TDR-003, owner directional approval 2026-12-17): one application containing server-rendered public pages, route handlers for quotation/request/auth/CMS/analytics APIs, an authenticated admin section, and a single deployment. GSAP + ScrollTrigger (TDR-005) orchestrates motion; Three.js via React Three Fiber (TDR-006) renders 3D islands as client-only components; CSS design tokens from the verified Figma palette; typed content behind the CMS boundary (TDR-007). Package versions pinned in TDR-003 Rev 0.3 (Next 16.5.3, React 19.3.1, TypeScript 5.9.3, GSAP 3.15.1, three 0.187.0, R3F 9.8.2, drei 10.7.9, lenis 1.3.31 conditional, Vitest 5.1.2, Playwright 1.66.0; Node 22.13+/24 LTS).

```mermaid
flowchart LR
  V[Visitor] --> CDN[Public pages / CDN - Next SSR/SSG]
  CDN --> UI[Semantic content + client islands]
  UI --> M[Motion layer GSAP + ScrollTrigger]
  UI --> R3F[3D island R3F Canvas - deferred]
  UI --> Q[Quote UI - DOM only]
  Q --> API[Route handlers: quote / request / catalog]
  API --> DB[First-party database]
  API --> P[Lead delivery - TDR-008 behind abstraction]
  A[Admin section] --> AUTH[Auth: session + TOTP + RBAC]
  AUTH --> DB
  A --> ADMIN[Request / quotation / CMS / pricing APIs]
  ADMIN --> DB
  DB --> AN[Analytics aggregation - first-party KPIs]
  AN --> EX[Optional Plausible/Umami - consent, no PII]
  UI --> EV[Consent-aware event endpoints]
  EV --> DB
```

## Boundaries
Public routing and composition depend on features; features depend on shared/design-system contracts; experience only reads presentation state and decorative assets, never business logic or PII. Quote core is pure domain logic shared by preview and server, server revalidates all values and is authoritative for pricing (TDR-011): the homepage configurator stops at review and never produces an automatic price. Auth boundaries: session cookies server-only, authorization checked on every protected route handler, no secrets in the client bundle. Infrastructure adapters encapsulate provider credentials (lead delivery, email, analytics provider, PDF). Content and pricing are versioned, approved, validated. Analytics events are first-party records; external providers never receive names, emails, phones, budgets or project descriptions (decision pack 2.8).

## Module map (modular monolith)
- app/(public): eight-scene homepage, work, services, outsourcing, about, legal - server components by default.
- app/(admin): authenticated dashboard shell - request list, quotation flow, CMS editor, pricing rules, analytics, users/roles, settings.
- app/api: route handlers grouped by contract (docs/architecture/API-CONTRACTS.md).
- domain/: pure quotation and request logic shared by preview and server.
- design-system/: tokens, primitives, motion contracts (FIGMA-MAP.md + DESIGN-SYSTEM.md authoritative for visuals).
- infra/: provider adapters (delivery, email, analytics, PDF) with interfaces for test doubles.

Feature folders own their routes, components and tests; cross-feature imports go through documented contracts only (MODULE-BOUNDARIES.md).

## Cross-cutting
Security: least privilege, input validation, throttling, idempotency, no PII logging, mandatory TOTP 2FA for admin (SECURITY.md + new TDR-012). Accessibility: semantic DOM, fallbacks, reduced-motion before renderer init (FIGMA-MAP row 8). SEO: static indexable content, canonical URLs, alt text (handoff row 10). Performance: deferred 3D, poster-first rendering, budgets in PERFORMANCE-BUDGET.md (Rev 0.2 aligned to handoff: 220KB poster, less than 170KB initial JS, LCP at or under 2.5s, 60fps target with 22/33ms degradation rules). Quality: TypeScript, lint, unit/contract/E2E/visual/a11y, independent Judge. Separate worktrees not sandboxes (TDR-010).

## Decisions and risks
TDR-001 persistence, 002 execution ledger, 003 framework (versions pinned Rev 0.3), 004 rendering, 005 motion, 006 3D, 007 CMS, 008 lead delivery, 009 deployment, 010 isolation, 011 quotation pricing, 012 authentication (new), 013 analytics (new). Key risks: React 19.4 would break R3F peer range; Next 16 async request APIs change handler code; ESLint 10 flat config + react-hooks v7 may flag existing patterns; shared rendering across scenes is subject to POC validation (owner decision); WebGPU deferred. Confirm requirements before coding. No production implementation yet.

## Reference basis
- [arc42](https://github.com/arc42/arc42-template) - guidance, not copied content.
- [C4](https://c4model.com/) - guidance, not copied content.
- [Next.js](https://nextjs.org/docs) - guidance, not copied content.
- [spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) - guidance, not copied content.
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
- docs/design/FIGMA-MAP.md Rev 0.2; docs/discovery/PHASE-00.2-DECISION-PACK.md; docs/decisions/TDR-001..TDR-013.
