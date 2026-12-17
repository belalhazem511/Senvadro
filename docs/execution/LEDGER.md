# Execution ledger

Status: Active — owner decisions recorded | Revision: 0.2 | Date: 2026-12-17
Writers: integration owner only (sole writer).
Branch: main. Baseline SHA: `3059489b723b4f30db80af73f4dcefcdc4752994`.

## Current state
Owner accepted the independent Judge CONDITIONAL GO direction on 2026-12-17 and authorized the Git baseline and T001 Foundation. Gates A-H and TDR-001..TDR-013 carry owner decisions (see `APPROVAL-GATES.md`, `docs/decisions/INDEX.md`); conditional requirements remain open and are not marked fulfilled. Baseline created 2026-12-17. No task is VERIFIED, INTEGRATED or MERGED. No application tests are PASS yet; T001 evidence is recorded under `evidence/T001/`.

## Tasks

| Task | State | Owner (proposed) | Evidence / commit |
|---|---|---|---|
| T001 | REVIEW — independent Judge pending | A | Candidate `df03e7ea7d7c582a1442ab884aed5a7c5ca129f1` on branch `T001-builder-a` (base `3059489`); evidence `evidence/T001/REPORT.md`; self-approval prohibited |
| T002 | BLOCKED | B | Not started (depends on T001) |
| T003 | BLOCKED | B | Not started (depends on T002) |
| T004 | BLOCKED | A | Not started (depends on T001) |
| T005 | BLOCKED | A | Not started (depends on T004, T002) |
| T006 | BLOCKED | A | Not started (depends on T003, T005; POC-01+POC-02 gate) |
| T007 | BLOCKED | B | Not started (depends on T003, T004; POC-04 gate) |
| T008 | BLOCKED | B | Not started (depends on T007) |
| T009 | BLOCKED | A | Not started (depends on T003, T004; POC-03 gate) |
| T010 | BLOCKED | B | Not started (depends on T009) |
| T011 | BLOCKED | A | Not started (depends on T008, T004) |
| T012 | BLOCKED | B | Not started (depends on T003) |
| T013 | BLOCKED | B | Not started (depends on T003, T022) |
| T014 | BLOCKED | A | Not started (depends on T006, T008, T010, T011, T012, T021, T013) |
| T015 | BLOCKED | A | Not started (depends on T014; POC-05 gate) |
| T016 | BLOCKED | B | Not started (depends on T008, T010, T011, T012, T013, T021) |
| T017 | BLOCKED | A | Not started (depends on T015, T016, T022; POC-05 gate) |
| T018 | BLOCKED | Judge | Not started (depends on T017) |
| T019 | BLOCKED | Finalizer | Not started (depends on T018; TDR-009 hosting verification) |
| T020 | BLOCKED | A | Not started (depends on T001, T002, T007) |
| T021 | BLOCKED | B | Not started (depends on T020, T003, T008) |
| T022 | BLOCKED | A | Not started (depends on T020) |
| T023 | BLOCKED | A | Not started (depends on T001; TDR-012 conditions) |
| T024 | BLOCKED | B | Not started (depends on T023, T002) |
| T025 | BLOCKED | A | Not started (depends on T001, T022) |
| T026 | BLOCKED | B | Not started (depends on T024, T025) |
| T027 | BLOCKED | B | Not started (depends on T024, T021, T025, T037) |
| T028 | BLOCKED | A | Not started (depends on T020) |
| T029 | BLOCKED | B | Not started (depends on T024, T028) |
| T030 | BLOCKED | B | Not started (depends on T024) |
| T031 | BLOCKED | B | Not started (depends on T024) |
| T032 | BLOCKED | A | Not started (depends on T001; TDR-007 conditions) |
| T033 | BLOCKED | B | Not started (depends on T024, T032) |
| T034 | BLOCKED | B | Not started (depends on T024, T028) |
| T035 | BLOCKED | A | Not started (depends on T001, T016, T025; TDR-013 conditions) |
| T036 | BLOCKED | B | Not started (depends on T024, T035) |
| T037 | BLOCKED | A | Not started (depends on T022, T025; TDR-008 conditions) |
| POC-01 | BLOCKED | A | Not started (depends on T001, T002, T004, T005; NOT RUN) |
| POC-02 | BLOCKED | A | Not started (depends on T004, POC-01; NOT RUN) |
| POC-03 | BLOCKED | A | Not started (depends on T003, T004, POC-01; NOT RUN) |
| POC-04 | BLOCKED | A | Not started (depends on T003, T004, POC-01; NOT RUN) |
| POC-05 | BLOCKED | A | Not started (depends on T002, POC-01; NOT RUN) |

## Notes on T001 transition
T001 moved BLOCKED → READY → PLANNED → IN_PROGRESS after: owner gate/TDR decisions (2026-12-17), baseline commit `3059489`, Gate F baseline smoke checks, and owner authorization of T001. T001 is NOT VERIFIED: independent Judge review and owner merge approval are required. See `evidence/T001/` and the integration checkpoint.

## State machine
BLOCKED → READY (prereqs/gates) → PLANNED (plan approved) → IN_PROGRESS → REVIEW → CHANGES_REQUESTED or VERIFIED → INTEGRATED → MERGED. Failure moves back to appropriate state with reason. Release separate. Record date, base/head SHA, test/evidence, reviewer findings and approval, never self-certified. This is engineering execution ledger, not a financial ledger.

## Reference basis
- [ExecPlans](https://github.com/openai/openai-cookbook/blob/main/articles/codex_exec_plans.md) — guidance, not copied content.
