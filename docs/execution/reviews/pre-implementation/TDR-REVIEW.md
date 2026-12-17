# TDR review - TDR-001 through TDR-013

Status: Final independent Judge recommendation | Revision: 0.2 | Date: 2026-12-17
Reviewer: independent Judge (final recovery). All TDRs remain Proposed; no TDR was edited. The Judge does not accept TDRs for the owner.

Recommendation labels: ACCEPT, ACCEPT WITH CONDITIONS, REVISE, REJECT.

## TDR-001 - Database and lead persistence
- State: Proposed Rev 0.2
- Assessment: Managed relational database as system of record is justified by CMS, snapshots, audit and first-party analytics. Provider selection is correctly left to the stack/hosting decision.
- Conditions: Select and document the provider before T022/T023; finalize schema before those tasks; define backup/restore and retention with owner/legal. Not needed before local POC-01..05.
- Recommendation: **ACCEPT WITH CONDITIONS**

## TDR-002 - Execution ledger
- State: Proposed Rev 0.1
- Assessment: Markdown ledger with sole integration-owner writer prevents concurrent write conflicts; state machine is clear.
- Note: Ledger evidence needs a baseline commit, which is a project prerequisite, not a defect in this decision.
- Recommendation: **ACCEPT**

## TDR-003 - Framework and tooling
- State: Proposed Rev 0.3
- Assessment: Next.js App Router modular monolith is justified for SSR/SEO, route handlers and one admin application. All 18 package specs were re-verified on the npm registry on 2026-12-17 and exist. `next@16.5.3` and `eslint-config-next@16.5.3` exist. `@react-three/fiber@9.8.2` peers confirm `react >=19 <19.4`; `eslint-config-next@16.5.3` peers confirm `typescript >=4.8.4 <6.1.0`. TypeScript 5.9.3 is the correct compatible pin; TypeScript 7.0.2 is latest but outside that peer range. Node v24.23.0 is above the 22.13+/24 floor.
- Conditions: (1) use 16.5.3 as the pin and remove stale 16.5.2 references in POC-PHASE, ARCHITECTURE, RENDERING-STRATEGY and DEPLOYMENT (F-03); (2) keep React below 19.4; (3) re-verify pins at T001; (4) confirm hosting adapter support for route handlers (TDR-009); (5) measure drei/postprocessing bundle size in POC.
- Recommendation: **ACCEPT WITH CONDITIONS**

## TDR-004 - Rendering strategy
- State: Proposed Rev 0.2
- Assessment: Server-rendered public content plus deferred 3D islands, poster fallback and DOM-owned content is sound. A connected-scenes shared renderer is the right scope; a full-page canvas behind all UI is correctly rejected. Admin has no WebGL.
- Conditions: POC-01..05 validate shared renderer, scene lifecycle, transitions and fallback. Choose hybrid DOM/canvas or full-3D gallery only after POC-03 (Q4). Use View Transitions with crossfade fallback; do not require it for content.
- Recommendation: **ACCEPT WITH CONDITIONS**

## TDR-005 - Motion engine
- State: Proposed Rev 0.2
- Assessment: GSAP plus ScrollTrigger as the single choreography engine is coherent; native CSS micro-interactions and one owner per animated property avoid duplicate engines. Native scroll remains authoritative; Lenis is conditional.
- Conditions: Owner/legal confirms GSAP Standard No-Charge license boundary before release (Q3/F-04); POC-02 proves reverse scroll, resize and frame pacing; adopt Lenis only on recorded POC evidence and owner confirmation. Research favors native-first; no evidence requires Lenis now.
- Recommendation: **ACCEPT WITH CONDITIONS**

## TDR-006 - 3D rendering engine
- State: Proposed Rev 0.2
- Assessment: R3F on Three.js as single 3D engine is feasible. Three.js 0.187 supports the required physical material features (anisotropy, clearcoat, transmission, sheen); WebGPU remains deferred because it is not Baseline. Compression, adaptive DPR, quality tiers, offscreen suspension and disposal are appropriate.
- Conditions: POC-01 validates materials, transmission cost (R1), tangents/anisotropy (R2) and context-loss recovery; POC-05 validates tiers, DPR, bundle size (R5) and fallback; record license evidence for KTX-Software and any purchased model before release (F-05). Use CC0/local HDRIs (Poly Haven) rather than CDN presets by default.
- Recommendation: **ACCEPT WITH CONDITIONS**

## TDR-007 - Content and pricing management
- State: Proposed Rev 0.2
- Assessment: In-house database-backed structured CMS with validated section schemas, draft/publish/preview, version history, rollback, audit and cache invalidation matches FR-17/FR-18. Rejection of an unrestricted page builder protects the design and motion system.
- Conditions: Document section schemas and publication rights before T032; define and run design-system protection tests; owner approves dashboard UI design as a separate step. Not needed for POC.
- Recommendation: **ACCEPT WITH CONDITIONS**

## TDR-008 - Request delivery and contact
- State: Proposed Rev 0.2
- Assessment: Dashboard/database as system of record plus transactional email behind an abstraction, delivery records, safe retries, branded PDF and approval-before-send is coherent with FR-15/FR-16 and batch 2.
- Conditions: Select email provider and PDF approach before T022/T037 (or in TDR-009); verify idempotency, provider failure recording and approval gate in integration tests. Not needed before local POCs.
- Recommendation: **ACCEPT WITH CONDITIONS**

## TDR-009 - Hosting and release
- State: Proposed Rev 0.1
- Assessment: Vercel is a reasonable candidate, but this is the least developed TDR. Adapter support for Next route handlers, region, quotas, cost, preview noindex, TLS, rollback and privacy are not verified.
- Conditions: Advance to Rev. 0.2 with a verification checklist covering adapter/runtime support, region, quotas, cost, privacy, preview and rollback. This is not needed before POC-01..05; it is needed before deployment/T019 and for final Gate E acceptance. Owner may accept with explicit verification conditions if preferred.
- Recommendation: **REVISE**

## TDR-010 - Agent isolation and review
- State: Proposed Rev 0.2
- Assessment: In-tree worktrees at `.worktrees/<TASK-ID>-<role>` avoid external-directory exceptions; duplicate branch checkout is refused by Git; Judge has read-only source. Correctly states worktrees are not security sandboxes.
- Conditions: Record baseline commit before use and run BLK-06 smoke tests on the real repository as Gate F evidence. No POC/terminal launch before that.
- Recommendation: **ACCEPT**

## TDR-011 - Quotation pricing policy
- State: Proposed Rev 0.2
- Assessment: Hybrid three-mode engine with manual default, versioned rules, immutable snapshots, server-authoritative calculation and multi-currency without conversion matches batch 2. No invented prices.
- Conditions: Verify rule tests per mode, stale rule rejection, tampered total rejection, snapshot immutability and mode toggling in T020/T022/T028. These are verification requirements, not changes to the decision.
- Recommendation: **ACCEPT**

## TDR-012 - Authentication and admin access control
- State: Proposed Rev 0.1
- Assessment: Email/password plus mandatory TOTP, Argon2id or established library, opaque server sessions, CSRF, rate limiting, recovery codes, audit logging, last-admin guard, reauthentication and extensible RBAC are sound and align with SECURITY.md and batch 2.
- Conditions: (1) Fix the affected-task list: TDR-012 currently names T025 (request lifecycle) and T035 (analytics) but should reference T023/T024 for auth core/admin shell and the admin tasks that consume session/RBAC; correct FR-14 traceability (F-17). (2) Select and document the auth library. (3) Design and test TOTP enrollment, recovery-code use, session revocation, CSRF and last-admin guard. (4) Dashboard auth screens need UI design.
- Recommendation: **ACCEPT WITH CONDITIONS**

## TDR-013 - Analytics platform and privacy posture
- State: Proposed Rev 0.1
- Assessment: Two-layer analytics with first-party database source of truth and optional consent-aware Plausible/Umami provider behind an interface is sound. No PII to external providers, no fingerprinting/session recording, dedupe, fixed KPI catalogue, aggregate-only CSV and provider-disable path align with batch 2.
- Conditions: (1) Fix affected-task references: event ingest belongs with analytics domain T035, not T023; dashboard is T036; settings/privacy work belongs with T031 and related admin tasks, not T034/T037 (F-17). (2) Run provider evaluation inside T035/T036; first-party analytics ship without provider. (3) Owner/legal privacy review and consent UI before any external provider loads. (4) No data collection before retention/notice decision.
- Recommendation: **ACCEPT WITH CONDITIONS**

## Summary

| Recommendation | TDRs | Count |
|---|---|---|
| ACCEPT | TDR-002, TDR-010, TDR-011 | 3 |
| ACCEPT WITH CONDITIONS | TDR-001, TDR-003, TDR-004, TDR-005, TDR-006, TDR-007, TDR-008, TDR-012, TDR-013 | 9 |
| REVISE | TDR-009 | 1 |
| REJECT | none | 0 |

No TDR is recommended for rejection. Acceptance is recorded by the owner in docs/decisions/INDEX.md with date, revision and evidence.

## Reference basis
TDR-001..TDR-013; ARCHITECTURE, DATABASE, API-CONTRACTS, SECURITY, ANALYTICS-PRIVACY, CMS-STRATEGY; PHASE-00.2-DECISION-PACK; POC-PHASE Rev 0.2; TASK-GRAPH Rev 0.2; REQUIREMENTS-TRACEABILITY Rev 0.2; RESEARCH-HANDOFF; npm registry metadata verification 2026-12-17; FINDINGS.md F-03, F-04, F-05, F-17.
