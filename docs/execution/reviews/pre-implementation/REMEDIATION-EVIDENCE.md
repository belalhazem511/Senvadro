# Remediation evidence — pre-implementation Judge findings

Status: Recorded by integration owner 2026-12-17 | Separate from Judge findings
Purpose: record remediation evidence for Judge findings without editing the Judge's original files (`FINDINGS.md`, `TDR-REVIEW.md`, `FINAL-READINESS-REVIEW.md`, `POC-READINESS.md`, `OWNER-APPROVAL-CHECKLIST.md`). The Judge files are preserved as written. This file only reports what the integration owner changed and how it was verified.

Baseline commit: `3059489b723b4f30db80af73f4dcefcdc4752994` (branch `main`).

| Finding | Judge status | Remediation applied 2026-12-17 | Verification |
|---|---|---|---|
| F-02 | OPEN MEDIUM (asset count 39 vs 43) | Updated authoritative count statements to 43 (13 screenshots, 13 v4, 17 v5) in `docs/motion/ASSET-MANIFEST.md` Rev 0.2, `docs/design/FIGMA-HANDOFF.md`, `docs/execution/PROJECT-STATE.md`, `docs/motion/ASSET-PIPELINE.md`, `docs/execution/JUDGE-REVIEW-PACK.md`. Historical session records in planner checkpoint/handoff and decision pack are labelled historical. | `find assets/figma -type f` = 43; only historical planner/decision-pack notes mention 39. |
| F-03 | OPEN MEDIUM (stale 16.5.2) | Set Next.js 16.5.3 in `ARCHITECTURE.md`, `DEPLOYMENT.md`, `RENDERING-STRATEGY.md`, `POC-PHASE.md`; marked JUDGE-REVIEW-PACK conflict 8 historical; planner checkpoint labelled historical. Added to `TDR-003` that it is the sole version authority. | grep for 16.5.2 shows only historical notes/review files. |
| F-04 | OPEN MEDIUM (GSAP license) | Recorded as condition for release in INDEX.md (TDR-005) and Gate E conditions. Not resolved; owner/legal action required before release. | Condition recorded; no claim of resolution. |
| F-05 | OPEN MEDIUM (asset/tooling licenses) | Recorded as release condition in INDEX.md (TDR-006) and Gate E conditions. Not resolved. | Condition recorded; no claim of resolution. |
| F-06/F-03 pack header | OPEN LOW | `JUDGE-REVIEW-PACK.md` header bumped to Revision 0.2; conflict 8 wording updated; asset count updated. | Header reads Revision 0.2. |
| F-07 | OPEN LOW (old scene paths) | T005 path `src/experience/scenes/origin/**`; T007 and FILE-OWNERSHIP path `src/experience/scenes/service-universe/**`; PARENT-PLANS stale note removed. | grep finds no old scene paths outside Judge review files. |
| F-12 | OPEN MEDIUM (no Git repository) | Owner authorized local Git baseline. `.gitignore` audited (secrets/credentials/tokens/private config/backups/temp fixtures/build outputs/node_modules/worktrees excluded). `git init -b main`, initial commit of planning package. | `git rev-parse HEAD` = `3059489b723b4f30db80af73f4dcefcdc4752994`; status clean. No remote; nothing pushed. |
| F-13 | OPEN LOW (state refresh) | PROJECT-STATE countersigned and refreshed to Rev 0.5; CURRENT-STATE and NEXT-ACTIONS refreshed. | See files. |
| F-17 | OPEN MEDIUM (task mappings) | TDR-012 affected tasks corrected to T023/T024 + session/RBAC consumers; TDR-013 corrected to T035/T036/T031; FR-14 traceability corrected. | Cross-checked against TASK-GRAPH Rev 0.2. |
| F-18 | OPEN MEDIUM (TDR count and baseline order) | BLOCKERS: BLK-01 updated to 13 TDRs and owner-decision state; BLK-02 baseline-first resolved and SHA recorded. APPROVAL-GATES records baseline-first order and owner decisions. | grep shows no 11/11 TDR count outside historical review/Phase 00.1 report. |
| F-19 | OPEN LOW (research budgets) | Added supersession notes in `PERFORMANCE-STRATEGY.md`, `SCENE-FEASIBILITY.md`, `3D-ASSET-PIPELINE.md`: contract budgets 220KB poster / <170KB initial JS supersede advisory research budgets. | Notes present; contract numbers unchanged. |
| F-20 | OPEN LOW (PP-01 omits T003; TDR task references) | PP-01 dependencies include T003 for POC-03/04; "pending inspection" removed; TDR-001/007/008/011 consequence task references updated to TASK-GRAPH Rev 0.2 tasks. | Files updated. |
| TDR-009 | REVISE | Revised to Rev 0.2 with explicit hosting verification checklist; owner conditional authorization recorded separately; no paid provider or commercial decision selected. | TDR-009 Rev 0.2; INDEX records separate conditional authorization. |

## Owner decisions recorded 2026-12-17
- TDR ACCEPT: TDR-002, TDR-010, TDR-011. TDR ACCEPT WITH CONDITIONS: TDR-001, TDR-003, TDR-004, TDR-005, TDR-006, TDR-007, TDR-008, TDR-012, TDR-013. TDR-009 revised and conditionally authorized (not unconditionally accepted). Conditions preserved in `docs/decisions/INDEX.md`.
- Gates A-H: owner applied the Judge recommended direction; Gate B accepted; all other gates accepted with explicit conditions in `docs/execution/APPROVAL-GATES.md`.

## Gate F baseline smoke evidence
| Check | Result | Evidence |
|---|---|---|
| Baseline HEAD | PASS | `git rev-parse HEAD` → `3059489b723b4f30db80af73f4dcefcdc4752994` |
| Clean working tree | PASS | `git status --porcelain` → empty |
| In-tree worktree creation on real repo | PASS | `git worktree add .worktrees/smoke-baseline -b smoke-baseline-check HEAD` exit 0; worktree listed at baseline |
| Duplicate branch refusal | PASS | second `git worktree add ... -b smoke-baseline-check` → `fatal: a branch named 'smoke-baseline-check' already exists`, exit 255 |
| Worktree cleanup | PASS | `git worktree remove` exit 0; `git branch -D` deleted test branch; only main worktree remains |
| `.worktrees/` ignored | PASS | status empty after worktree creation |
| Uncommitted change preservation | PASS | created scratch file, status showed `?? smoke-preservation-check.txt`, content intact; scratch file removed |
| Duplicate task ownership (live two terminals) | NOT RUN | Requires a second live terminal; control documented in protocol/handoff templates |
| Context compaction recovery | NOT RUN | Requires a real compaction event |
| Interrupted session recovery (live) | NOT RUN | Requires a genuine interruption; procedure exercised indirectly by `/resume` previously |
| Skill/webfetch/subagent ask runtime prompt | NOT RUN | Requires interactive approval flow |

No files outside the working tree were changed. No remote repository created. Nothing pushed.
