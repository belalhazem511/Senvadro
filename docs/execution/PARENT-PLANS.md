# Parent task plans

Status: Draft - owner review required | Revision: 0.1 | Date: 2026-12-17
Purpose: planning-level contracts for task groups before per-task /plan contracts are written to tasks/. Child task rows live in docs/execution/TASK-GRAPH.md Revision 0.2. This document does not approve tasks, gates or TDRs.

## PP-01 Creative engineering POC (POC-01 to POC-05)
- Objective: prove the critical creative engineering approach in a real browser before full homepage implementation.
- Requirements: docs/execution/POC-PHASE.md acceptance tests 1 to 8; design fidelity per docs/design/FIGMA-MAP.md; budgets per docs/motion/PERFORMANCE-BUDGET.md.
- Dependencies: T001, T002, T004, T005 foundation; POC-03/04 additionally require T003 (per TASK-GRAPH Rev 0.2); gates accepted; Git baseline exists; explicit owner implementation approval.
- Assigned builder: Terminal A for all five POC items (one POC task active at a time to avoid GPU/asset conflicts); Terminal C reviews each.
- File ownership: POC work confined to experience/ scene prototype paths and an isolated worktree (.worktrees/POC-0x-builder-a); no edits to design-system, features or app routes.
- Explicit non-goals: no production pages, no full scene roster, no CMS or dashboard work, no dependency installation before approval, no claim of 60 FPS without measured evidence.
- Figma references: FIGMA-MAP Rev 0.2 rows for Scenes 01, 03, 04 and all responsive tiers; V5 40-keyframe storyboard (FIGMA-MAP section 3.1, inspected 2026-12-17).
- Motion references: docs/motion/MOTION-SYSTEM.md, SCENE-SPECIFICATIONS.md, STORYBOARD.md.
- Acceptance criteria: the eight tests in POC-PHASE.md, each with recorded evidence; Judge recommendation delivered to owner.
- Required tests: browser evidence runs (screenshot, video, frame-time capture, console log, WebGL-disabled run, reduced-motion run, keyboard run).
- Review evidence: evidence/ files plus checkpoints/POC-0x-judge.md.
- Finalization requirements: Judge pass, owner decision recorded, findings resolved; no self-approval.
- Recovery checkpoint: checkpoints/POC-0x-builder-a.md before any context exhaustion.

## PP-02 Administration platform (T023 to T037)
- Objective: ship all 12 owner-approved dashboard modules incrementally, each an independent vertical slice with contracts and tests.
- Requirements: PRD FR-14 to FR-19, SCOPE launch scope, batch 1 and 2 decisions in docs/discovery/PHASE-00.2-DECISION-PACK.md, TDR-001/007/008/011 Revision 0.2, plus the authentication and analytics TDRs produced by the consolidation pass.
- Proposed waves (dependencies, not calendar): wave 1 foundation: T023, T024, T025, T032; wave 2 domain: T028, T037, T035; wave 3 modules: T026, T027, T029, T030, T031, T033, T034, T036. Waves 2 and 3 contain parallel A/B pairs with disjoint files.
- Assigned builder: A owns domain/API tasks (T023, T025, T028, T032, T035, T037); B owns UI tasks (T024, T026, T027, T029, T030, T031, T033, T034, T036); Terminal C reviews every task.
- File ownership: exact paths resolved by the planner at /plan time per FILE-OWNERSHIP.md; shared contracts frozen first (API contracts, auth session contract, CMS section schemas, pricing rule schema, design tokens, route composition). Never two writers on one file; API shape changes go through the frozen contract owner.
- Explicit non-goals: no customer accounts, no payments, no signing, no ERP/CRM, no unrestricted page builder, no invented prices or proof, no changes to the public design system from CMS content, no enterprise RBAC beyond the single Admin role with extensible hooks.
- Figma references: dashboard design follows the V4/V5 design system tokens for brand consistency but prioritizes productivity and clarity; dashboard screens are not part of the V4/V5 homepage node map (dashboard UI design approval is a separate owner step if desired).
- Motion references: micro-interactions only (MOTION-SYSTEM timing bands); no WebGL scenes inside the dashboard or the quotation wizard.
- Acceptance criteria: per-task contracts written at plan time; each task passes functional end-to-end verification plus accessibility checks; manual review remains the default pricing mode; server-authoritative pricing and immutable snapshots verified.
- Required tests: unit tests for domain logic, API contract tests, end-to-end flows for lifecycle and auth (2FA, recovery, last-admin protection), accessibility checks, security checks (CSRF, rate limiting, injection).
- Review evidence: Judge report per task with the exact candidate SHA; evidence/ plus checkpoints/ID-judge.md.
- Finalization requirements: Judge pass, findings resolved, integration owner updates LEDGER.md, human merge approval.
- Recovery checkpoint: checkpoints/ID-builder-a or ID-builder-b.md before any handoff.

## PP-03 Homepage production (T006 onward)
- Gated on POC acceptance (see TASK-GRAPH proposed dependency gates) and on approved FIGMA-MAP rows. Cubes follow the same section 14 requirements; scene-by-scene sequencing derives from the eight-scene journey in docs/design/DESIGN-SYNTHESIS.md.

