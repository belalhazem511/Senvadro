# Phase Zero approval gates

Status: Owner decisions recorded 2026-12-17 | Revision 0.2 | Date: 2026-12-17
Owner decision basis: acceptance of the independent Judge CONDITIONAL GO recommendation; gate decisions apply the Judge's recommended direction. Conditions are preserved from `docs/execution/reviews/pre-implementation/OWNER-APPROVAL-CHECKLIST.md` and `FINAL-READINESS-REVIEW.md` section 5. A gate being accepted with conditions does NOT mean its conditions are fulfilled.

## Gate states

| Gate | Artifacts | State (2026-12-17) | Conditions / required follow-through |
|---|---|---|---|
| A | discovery, assumptions, evidence | ACCEPT WITH CONDITIONS | Promote A01 (English/global) and A05 (no invented proof) from assumptions to facts; confirm remaining BLK-03 business facts. |
| B | vision, PRD, scope, quote spec | ACCEPTED | PRD FR-01..FR-19, SCOPE and QUOTATION-SPEC are coherent; formal acceptance recorded. |
| C | brand, creative, wireframes | ACCEPT WITH CONDITIONS | Visual contract measured; Figma gaps closed/waived/scoped; asset count corrected to 43 (F-02); owner records frame/visual sign-off (Judge did not access Figma directly). |
| D | storyboard, scenes, budget | ACCEPT WITH CONDITIONS | Storyboard, scene contracts and budgets complete; budgets are declared targets validated by POCs; Q1 easing hint verified in POC-02. |
| E | architecture, TDRs, API/data | ACCEPT WITH CONDITIONS | Architecture and TDRs accepted with conditions (see documents/INDEX.md); TDR-009 revised Rev 0.2 with hosting verification checklist and conditionally authorized; F-17/F-03 corrected; licensing/provider conditions recorded (F-04/F-05). |
| F | agent workflow, permissions | ACCEPT WITH CONDITIONS | Baseline committed (see CURRENT-STATE) and BLK-06 continuity smoke tests run on the real repository; record results as Gate F evidence. |
| G | tasks, graph, ownership | ACCEPT WITH CONDITIONS | Task graph covers T001-T037 and POC-01..05; LEDGER rows for T023-T037 and POC-01..05 added; PP-01 includes T003 and task mappings corrected (F-17/F-20). |
| H | QA, acceptance, ops | ACCEPT WITH CONDITIONS | AC01-AC21 complete; T001 establishes the test harness and commands; no performance claim until POC evidence exists. |

## Pre-T001 conditions versus later conditions

**Must be satisfied before T001 starts:**
- Gates A-H owner decisions recorded (done 2026-12-17).
- Relevant TDRs owner decisions recorded (done 2026-12-17: TDR-001/003/004/005/006/007/008/010/011/012/013; TDR-002 accepted; TDR-009 conditional).
- Git baseline created and SHA recorded (see CURRENT-STATE).
- Gate F baseline smoke tests run on the real repository (BLK-06 testable subset; see evidence).
- T001 plan written and approved; T001 contract status updated.
- F-02, F-03, F-06, F-07, F-13, F-17, F-18, F-19, F-20 documentation corrections applied (done 2026-12-17).

**Conditions assigned to later tasks / POCs / release (do NOT block T001):**
- TDR-003 condition (3): re-verify pins at T001 (done in T001 with lockfile). Conditions (1)(2)(5): enforce 16.5.3 pins/React <19.4 in T001; measure drei/postprocessing bundle in POC.
- TDR-009 hosting verification checklist: before T019 / production deployment.
- TDR-001 database provider, schema, backup/retention: before T022/T023 and release.
- TDR-004/006 POC validation: POC-01..05.
- TDR-005 GSAP license boundary and Lenis: before release / POC-02.
- TDR-007 section schemas/publication rights/design-system tests: before T032; dashboard UI approval separate.
- TDR-008 email provider/PDF approach: before T022/T037.
- TDR-012 auth library selection, 2FA tests, UI design: T023/T024.
- TDR-013 privacy review/consent UI/retention: before T035/T036 and any provider load.
- POC dependency gates: T006 requires POC-01+POC-02; T007 requires POC-04; T009 requires POC-03; T015/T017 require POC-05.
- Business/legal/licensing evidence (BLK-03, F-04, F-05): assigned tasks and release.
- BLK-04 CI/CODEOWNERS population: T001 (owner-approved content; no push).

## Git baseline ordering (Phase 00.1 — resolves baseline/gate circularity)
The baseline is **documentation bookkeeping, not application implementation**: `git init` + `.gitignore` review + one initial commit of the Phase Zero/00.1 pack contains no application code, no framework and no CI, so it does **not** require gates accepted and does **not** accept any gate itself. Recommended order, each step by explicit owner authorization:
1. Owner authorizes the baseline in writing (separate from gate sign-off) - DONE 2026-12-17.
2. Integration owner runs `git init`, verifies `.gitignore`, commits the pack, and records the baseline SHA in `CURRENT-STATE.md` and the ledger evidence fields - DONE 2026-12-17 (SHA recorded in CURRENT-STATE).
3. Owner accepts gates A-H and TDRs normally; Gate F evidence includes the baseline SHA plus workflow/permission smoke tests - owner decisions recorded 2026-12-17; smoke tests run after baseline.
4. Only after gates are accepted may T001 begin.

No agent may run `git init`, commit, push or enable CI on its own. No remote repository is created and nothing is pushed.

## Reference basis
- [checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md) — guidance, not copied content.
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) — guidance, not copied content.
- `docs/execution/reviews/pre-implementation/FINAL-READINESS-REVIEW.md`, `TDR-REVIEW.md`, `OWNER-APPROVAL-CHECKLIST.md`.
