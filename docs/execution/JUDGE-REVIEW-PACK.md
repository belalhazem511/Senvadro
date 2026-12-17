# Judge review pack - consolidation package

Status: Draft - prepared for independent Judge review | Revision 0.2 | Date: 2026-12-17
Revision 0.2 (integration owner, 2026-12-17): header revision corrected from 0.1; asset count corrected to 43; conflict 8 marked historical with 16.5.2 references updated to 16.5.3. Findings remain the Judge's original evidence in `docs/execution/reviews/pre-implementation/`.
Prepared by: planner (PHASE-00.2 consolidation session). This pack does NOT accept any gate or TDR and does not authorize implementation. Owner response 2026-12-17: planning direction and V4/V5 synthesis directionally approved; Gates A-H and TDR-001..TDR-013 acceptance pending this independent review; a Creative Engineering Research Agent works in parallel and its findings will be evaluated before final approval.

## A. Authoritative document index (read order for the Judge)
Visual contract (authority for all fidelity scoring):
1. docs/design/FIGMA-MAP.md Rev 0.2 - measured node contract: tokens, typography, grids, 8 scenes per breakpoint, 40-keyframe timeline (3.1), 11 handoff annotations (4), variants, residual gaps (7).
2. docs/design/DESIGN-SYNTHESIS.md Rev 0.1 - creative rules, preserved properties, rejected patterns (V4 animals rejected; combined direction 70% V5 / 30% V4).
3. docs/design/DESIGN-SYSTEM.md Rev 0.2 - verified palette and typography tokens.
4. docs/design/RESPONSIVE-DESIGN.md Rev 0.2 - measured grid and hero type per breakpoint.
5. docs/motion/ASSET-MANIFEST.md - 43 exported reference files (13 screenshots, 13 v4, 17 v5), ship/reference rules, production replacement matrix.

Motion contracts:
6. docs/motion/STORYBOARD.md Rev 0.2 - eight measured scenes, scroll ranges, reduced motion.
7. docs/motion/SCENE-SPECIFICATIONS.md Rev 0.2 - per-scene camera anchors, materials, degradation rules.
8. docs/motion/PERFORMANCE-BUDGET.md Rev 0.2 - handoff-aligned budgets and evidence rules.
9. docs/motion/MOTION-SYSTEM.md, CAMERA-CHOREOGRAPHY.md, ASSET-PIPELINE.md - principles with Rev 0.2 notes.

Architecture and decisions (all Proposed, none accepted):
10. docs/decisions/INDEX.md Rev 0.2 - TDR register (TDR-001..TDR-013).
11. docs/decisions/TDR-003-framework.md Rev 0.3 - framework choice + 16 pinned versions + risks.
12. docs/decisions/TDR-012-authentication.md, TDR-013-analytics.md - new, Proposed.
13. docs/architecture/ARCHITECTURE.md Rev 0.2 - modular monolith, module map, boundaries.
14. docs/architecture/DATABASE.md, API-CONTRACTS.md, SECURITY.md, ANALYTICS-PRIVACY.md - all Rev 0.2.

Execution readiness (proposals only):
15. docs/execution/POC-PHASE.md Rev 0.2 - POC-01..05 cubes + 8 objective tests.
16. docs/execution/TASK-GRAPH.md Rev 0.2 - T001..T037 + POC group + proposed gates.
17. docs/execution/THREE-TERMINAL.md Rev 0.2 - roles, verified launch commands, isolation rules.
18. docs/execution/PARENT-PLANS.md - PP-01..PP-03 planning contracts.
19. docs/product/REQUIREMENTS-TRACEABILITY.md Rev 0.2 - FR-01..FR-19 to tasks + POC gates.
20. docs/testing/ACCEPTANCE-CRITERIA.md Rev 0.2 - AC01..AC21.
21. docs/discovery/PHASE-00.2-DECISION-PACK.md - owner decisions; consolidation session section appended last.
22. docs/execution/context/checkpoints/PHASE-00.2--planner.md + handoffs/planner.md - session state.

Judge note: where any older document contradicts items 1-4, FIGMA-MAP Rev 0.2 plus DESIGN-SYNTHESIS win (FIGMA-MAP section 8 rule 4). Section E below lists known contradictions.

## B. Residual Figma inspection gaps (FIGMA-MAP section 7) - impact and resolution
| # | Gap | Impact if left open | Recommended resolution | Est. effort |
|---|---|---|---|---|
| 1 | Prototype interaction wiring | Medium if left as pixels; closed as documented limitation: root frames and recorded interaction counts are in FIGMA-HANDOFF Rev 0.2; trigger-level behavior is validated in POC-02/POC-03 and scored as behavior | Closed (planner recovery 2026-12-17): no per-trigger pixel contract; POC validates hover/swipe/toggle behavior | None (closed) |
| 2 | Brief intermediate states | Medium if left unknown; closed: four reference screenshots (brief_state0/1/2/4, 1320x563) capture states 0/1/2/4; state 3 review is the Configure frame | Closed (planner recovery 2026-12-17): manifest rows and FIGMA-MAP scene 07 updated | None (closed) |
| 3 | V5-HANDOFF auto-layout/token naming | Low: tokens verified; only Figma-internal style names missing | Waived (owner decision 2026-12-17): code token names are defined in DESIGN-SYSTEM; no implementation impact | None (waived) |
| 4 | V4 sections 04-08 child-level measurements | Low: V4 is the 30% editorial reference; primary authority is V5 | Scoped (owner decision): verify only where V4 governs implementation; otherwise structural scoring | Small if pursued |
| 5 | Font text-style names | Low: Inter 400/500/600 verified by usage | Waived (owner decision 2026-12-17): DESIGN-SYSTEM defines style names | None (waived) |

Suggested Judge position: gaps 1-2 closed as documented limitations; gaps 3 and 5 waived with rationale; gap 4 scoped to V4-governed rows. No MCP re-inspection required for documentation sign-off.

## C. Proposed dependency versions and official verification sources (researched 2026-12-17)
Full table and risk list: docs/decisions/TDR-003-framework.md Rev 0.3. Summary:
| Package | Version | Official source verified |
|---|---|---|
| next | 16.5.3 | nextjs.org/docs/app/guides/upgrading/version-16 + npm registry (verified 2026-12-17) |
| eslint-config-next | 16.5.3 | npm registry (version-locked to next; verified 2026-12-17) |
| react, react-dom | 19.3.1 | react.dev/blog/2026/09/09/react-19-3 + npm registry |
| typescript | 5.9.3 | npm registry (typescript@5 dist-tag; TS 7.0.2 latest but breaks eslint-config-next peer <6.1.0) |
| gsap (incl. ScrollTrigger) | 3.15.1 | gsap.com/docs/v3, gsap.com/pricing + npm registry |
| three | 0.187.0 | threejs.org + npm registry |
| @react-three/fiber | 9.8.2 | docs.pmnd.rs/react-three-fiber + npm registry (peer react >=19 <19.4) |
| @react-three/drei | 10.7.9 | docs.pmnd.rs + npm registry (peer fiber ^9, three >=0.159) |
| @types/three | 0.187.0 | npm registry (lockstep with three) |
| @types/react | 19.3.4 | npm registry |
| @types/react-dom | 19.3.0 | npm registry |
| lenis | 1.3.31 | github.com/darkroomengineering/lenis + npm registry (@studio-freight/lenis deprecated; conditional use only) |
| eslint | 10.17.0 | npm registry (flat config only) |
| vitest | 5.1.2 | vitest.dev + npm registry (Node >=22.12) |
| @testing-library/react | 16.3.3 | npm registry |
| playwright, @playwright/test | 1.66.0 | playwright.dev + npm registry |
Node floor: 22.13+ or 24 LTS. Local machine verified: Node v24.23.0, npm 11.21.3. Research method: official docs sites + npm registry metadata (websearch was unavailable to the research subagent; npm registry used as authoritative publish data). Top risks: Next 16 async request APIs + Turbopack default + middleware renamed proxy; R3F caps react <19.4; ESLint 10 flat config + react-hooks v7; three/@types lockstep; Next 16 scroll-behavior change relevant if Lenis adopted.

## D. Remaining owner approval checklist
Nothing below has been accepted by any agent.
- [ ] Approve the consolidation package itself (this pack's section A documents, Rev as marked).
- [ ] Judge completes independent review; owner evaluates Judge findings AND the parallel Creative Engineering Research Agent findings.
- [ ] Accept or reject gates A-H (docs/execution/APPROVAL-GATES.md) - currently all Draft.
- [ ] Accept or reject TDR-001..TDR-013 individually (INDEX.md) - currently all Proposed; TDR-003 carries pinned versions for sign-off as a unit.
- [ ] Decide the 5 residual Figma gaps (section B): close 1-2, waive 3-5 (or your own split).
- [ ] Approve or amend the proposed POC dependency gates (TASK-GRAPH line: T006/T007/T009/T015/T017).
- [ ] Authorize Git baseline (BLK-02): git init + initial commit of the planning tree (currently zero repository; all files uncommitted).
- [ ] After gates + baseline: explicit implementation approval for the POC phase (POC-01..05 first; POC-01..04 gate homepage tasks, POC-05 gates T015/T017).
- [ ] Integration-owner actions at approval: LEDGER rows for T023-T037 and POC tasks; CURRENT-STATE/NEXT-ACTIONS/PROJECT-STATE refresh.
- [ ] Standing blockers to resolve when ready: BLK-03 (hosting, privacy owner, retention, providers), BLK-04..BLK-07 per APPROVAL-GATES; owner removal of temp fixture and .skill-backup-20261217-000316/.

## E. Unresolved conflicts found in consistency verification (2026-12-17)
| # | Documents | Conflict | Severity | Recommended resolution |
|---|---|---|---|---|
| 1 | PROJECT-STATE.md vs decisions INDEX | PROJECT-STATE says "Eleven TDRs (TDR-001...TDR-011)"; thirteen now exist (TDR-012/013 added) and it does not record consolidation completion | Medium (status drift) | Integration owner refreshes PROJECT-STATE (sole-writer boundary respected; planner did not edit) |
| 2 | decision pack line 38 vs appended consolidation section | Line 38 (batch record) says "TDR-001 through TDR-011 remain Proposed"; appended section says TDR-001..013 | Low (historical vs current) | Accept line 38 as historical record of that session; the appended section is authoritative - or add "(superseded, see consolidation session)" |
| 3 | DESIGN-SYNTHESIS line 37 vs SCENE-SPECIFICATIONS Rev 0.2 | Scene mapping still uses old skeleton names (genesis/brand-formation/...) and says "revision required for assembly" - the revision is now done | Low | Refresh the mapping line to the eight measured scene names at next planner touch; not blocking |
| 4 | FIGMA-HANDOFF.md line 5 vs FIGMA-MAP Rev 0.2 | Says "Design files not yet supplied" - files were supplied and inspected | Medium (contradicts core fact) | Mark FIGMA-HANDOFF superseded by FIGMA-MAP Rev 0.2, or update its status line |
| 5 | CMS-STRATEGY.md vs approved scope (FR-14/FR-17) | Says "Do not introduce admin/auth by default" and "TDR-007 decision pending" - approved scope now has authenticated in-dashboard CMS (T032/T033) | High (contradicts approved direction) | Revise CMS-STRATEGY to Rev 0.2 aligning with ARCHITECTURE Rev 0.2 module map and FR-17; planner-owned, next touch |
| 6 | MODULE-BOUNDARIES.md vs ARCHITECTURE Rev 0.2 | Boundary table (Rev 0.1) has no admin, auth, analytics, CMS or email-adapter modules | Medium (needed before T001) | Extend the boundary table with the ARCHITECTURE module map before implementation starts |
| 7 | POC-PHASE wording vs TASK-GRAPH gates | POC-PHASE says "T006 onward gated on POC-01..04"; TASK-GRAPH gates per task (T006: POC-01+02, T007: POC-04, T009: POC-03) | Low (wording) | Align POC-PHASE wording to the graph; TASK-GRAPH is the dependency authority (PARENT-PLANS already defers to it) |
| 8 | RENDERING-STRATEGY / DEPLOYMENT (Rev 0.1) vs TDR-003 Rev 0.3 | Both still say "confirm framework adapter in T001/T005" - framework now decided (historical note: draft said Next 16.5.2; TDR-003 is the version authority and pins 16.5.3) though adapter/host still open (TDR-009) | Low | Note Next.js as chosen framework at next touch; hosting verification remains genuinely open |

Resolution update (planner recovery 2026-12-17): conflicts 1-8 in the table above are resolved in the source documents. Conflict 1: PROJECT-STATE records TDR-001..TDR-013. Conflict 2: decision pack line 38 is marked historical. Conflict 3: DESIGN-SYNTHESIS now uses the eight measured scene names and states the revision is complete. Conflict 4: FIGMA-HANDOFF and FIGMA-MAP gap 1 are reconciled as a documented limitation. Conflict 5: CMS-STRATEGY Rev 0.2 aligns with approved scope. Conflict 6: MODULE-BOUNDARIES Rev 0.2 includes admin/auth/analytics/CMS/email modules. Conflict 7: POC-PHASE wording defers to TASK-GRAPH. Conflict 8: RENDERING-STRATEGY and DEPLOYMENT note Next.js as the proposed framework with hosting still open; all stale 16.5.2 references now read 16.5.3 (TDR-003 is the sole version authority). No conflict blocks Judge review.

No conflicts found between: TASK-GRAPH gates and PARENT-PLANS; PERFORMANCE-BUDGET and handoff rows (old numbers explicitly marked superseded); API-CONTRACTS and SECURITY/ANALYTICS-PRIVACY; traceability FR-14..19 and task titles; ACCEPTANCE-CRITERIA AC13-AC21 and TDR-012/013; asset manifest paths and FIGMA-MAP section 5.

## Reference basis
Owner response 2026-12-17; docs/design/FIGMA-MAP.md Rev 0.2; docs/decisions/TDR-003 Rev 0.3; docs/execution/TASK-GRAPH.md Rev 0.2; docs/execution/APPROVAL-GATES.md; consistency grep sweep of docs/ 2026-12-17.
