# Cube flow dependency graph

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17

Task IDs are stable, not numeric execution order. T020 to T022 are added for quotation; earlier tasks retained. All tasks blocked until planning approval. A = creative/domain engineering; B = UI/content; Judge = independent verification; finalizer = integration owner assistant.

Revision 0.2 adds: (a) the creative engineering POC group (owner brief section 12), (b) the full administration platform group covering all 12 approved modules (owner brief sections 9 and 10), (c) proposed dependency gates linking full homepage implementation to POC acceptance. All additions are proposals pending owner approval of the consolidated package. LEDGER.md rows for new tasks are added by the integration owner at approval time; LEDGER.md is not edited here.

## Base graph (unchanged from Revision 0.1)
| Task | Dependencies | Proposed owner |
|---|---|---|
| T001 | Phase Zero | A |
| T002 | T001 | B |
| T003 | T002 | B |
| T004 | T001 | A |
| T005 | T004, T002 | A |
| T006 | T003, T005 | A |
| T007 | T003, T004 | B |
| T008 | T007 | B |
| T009 | T003, T004 | A |
| T010 | T009 | B |
| T011 | T008, T004 | A |
| T012 | T003 | B |
| T013 | T003, T022 | B |
| T014 | T006, T008, T010, T011, T012, T021, T013 | A |
| T015 | T014 | A |
| T016 | T008, T010, T011, T012, T013, T021 | B |
| T017 | T015, T016, T022 | A |
| T018 | T017 | Judge |
| T019 | T018 | Finalizer |
| T020 | T001, T002, T007 | A |
| T021 | T020, T003, T008 | B |
| T022 | T020 | A |


## POC group (new, Revision 0.2) - creative engineering proof of concept
Contracts: docs/execution/POC-PHASE.md (acceptance tests 1 to 8). Evidence in evidence/, Judge checkpoint per POC. POC IDs are task IDs in this graph.
| Task | Dependencies | Owner | Objective and acceptance summary | Figma and motion refs |
|---|---|---|---|---|
| POC-01 | T001, T002, T004, T005 | A | Photorealistic cinematic hero runnable in browser: PBR materials, lighting, reflections, camera move, typography choreography, poster fallback; passes POC tests 1 to 8 | FIGMA-MAP Scene 01; V5 storyboard |
| POC-02 | T004, POC-01 | A | Scroll-driven camera and object choreography: synchronized camera path, reverse-scroll correctness, frame pacing within budget | FIGMA-MAP Scenes 01 and 02; V5 storyboard |
| POC-03 | T003, T004, POC-01 | A | Spatial project gallery: multi-project spatial browsing, device presentations, shared-element transition, accessible fallback | FIGMA-MAP Scene 03; V5 gallery |
| POC-04 | T003, T004, POC-01 | A | Interactive service scene transformation: three pillars transform scene and DOM content coherently, services independently selectable | FIGMA-MAP Scene 04 |
| POC-05 | T002, POC-01 | A | Responsive performance and fallback: quality tiers at 1440/768/390, adaptive DPR, offscreen suspension, WebGL failure fallback, reduced motion, touch and keyboard | FIGMA-MAP all scenes; PERFORMANCE-BUDGET |

Proposed dependency gates (new, owner may reject individually): T006 additionally depends on POC-01 and POC-02 (the full hero waits for approach validation); T007 additionally on POC-04; T009 additionally on POC-03; T015 additionally on POC-05; T017 additionally on POC-05.


## Administration platform group (new, Revision 0.2) - all 12 approved modules
Parent plan: docs/execution/PARENT-PLANS.md (admin platform). Cube requirements are mandatory for every task below: task ID, objective, requirements, dependencies, assigned builder, file ownership, explicit non-goals, Figma references, motion references, acceptance criteria, required tests, review evidence, finalization requirements, recovery checkpoint. Full contracts are written to tasks/ID.md at plan time before work starts, per AGENTS.md.
| Task | Dependencies | Owner | Modules covered | Objective summary |
|---|---|---|---|---|
| T023 | T001 | A | 1 Secure authentication | Auth core: email/password plus mandatory TOTP 2FA, Argon2id, sessions, CSRF, rate limiting, recovery codes, audit log, last-admin protection, extensible RBAC engine |
| T024 | T023, T002 | B | 1 Secure authentication | Admin shell: layout, navigation, RBAC-gated routes, login/2FA/recovery screens, accessibility |
| T025 | T001, T022 | A | 2 Customer requests | Request lifecycle domain and API: 10-status pipeline, immutable submission snapshots, audit history, idempotency |
| T026 | T024, T025 | B | 2 Customer requests, 3 Lead tracking | Requests and lead tracking UI: queues, detail, status transitions, notes, pipeline views |
| T027 | T024, T021, T025, T037 | B | 4 Quotation management | Quotation management UI: list, detail, version comparison, approval before send, status actions |
| T028 | T020 | A | 5 Service management, 12 Pricing rule management | Pricing rules engine and service catalog domain: three pricing modes, rule versioning and approval, server-side calculation, versioned quotation schemas |
| T029 | T024, T028 | B | 5 Service management, 12 Pricing rule management | Service and pricing UI: catalog CRUD, pricing mode configuration, rule version history and approval flow |
| T030 | T024 | B | 6 Portfolio management, 7 Media management | Portfolio and media UI: case study CRUD with proof-tier permission flags, media library, asset metadata, auto-hide missing data |
| T031 | T024 | B | 8 Company settings | Company settings UI: identity settings, currency configuration, email template settings, operational preferences |
| T032 | T001 | A | 10 Structured in-house CMS | CMS domain: section schemas, draft/publish/preview, version history, rollback, audit, cache invalidation |
| T033 | T024, T032 | B | 10 Structured in-house CMS | CMS editor UI: schema-driven section editing, preview, version history and rollback, publish controls, design-system protection |
| T034 | T024, T028 | B | 11 Dynamic quotation questions | Dynamic quotation question builder: versioned question schemas, per-service configuration, snapshot compatibility |
| T035 | T001, T016, T025 | A | 9 Analytics | Analytics domain: first-party business and funnel metrics, consent-aware traffic provider abstraction, CSV export, no PII |
| T036 | T024, T035 | B | 9 Analytics | Analytics dashboard UI: KPI and funnel views, export, consent status, graceful degradation when provider unavailable |
| T037 | T022, T025 | A | 4 Quotation management delivery | Delivery domain: branded PDF generation, transactional email abstraction with delivery records, explicit approval gate before send |

Module coverage check: 1 auth (T023, T024); 2 requests (T025, T026); 3 leads (T026); 4 quotations (T027, T037); 5 services (T028, T029); 6 portfolio (T030); 7 media (T030); 8 settings (T031); 9 analytics (T035, T036); 10 CMS (T032, T033); 11 dynamic questions (T034); 12 pricing rules (T028, T029). All 12 approved modules covered.

## Scheduling rule
Only tasks whose dependencies are finalized and whose gate is approved move to READY; the integration owner is the sole LEDGER.md writer. Builders never run two tasks touching the same file simultaneously; shared contracts are frozen before parallelization (FILE-OWNERSHIP.md, THREE-TERMINAL.md).

