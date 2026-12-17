# Next actions - ordered

Status: Revision 0.4 | Updated: 2026-12-17 | Writers: integration owner only

## Current state
Owner accepted the T001 Judge verdict (PASS WITH NON-BLOCKING NOTES) and authorized local T001 integration and T002 implementation. T001 is integrated into local `main` at `76cd40cf12a2cc0cc523d11f5d8974eacb72e8ba` preserving `540b278` and `f256b8b`; integrated verification PASS (`evidence/T001/INTEGRATION-REPORT.md`). T002 Design Tokens (builder-b) is in progress on branch `T002-builder-b` from the integrated `main`. No remote; nothing pushed.

## Ordered next actions
1. **Builder B** — implement T002 Design Tokens in `.worktrees/T002-builder-b`, run verification, commit candidate and write `evidence/T002/` plus handoff/checkpoint; no self-approval.
2. **Independent Judge** — review T002 candidate against the T002 contract, design specs and module boundaries; write findings/verdict to Judge-owned files only; no source edits.
3. **Human owner** — decide on T002 merge and the next task (sequential path T001 -> T002 -> T004 -> T003 -> T005 -> POC-01 -> POC-02 -> POC-03 -> POC-04 -> POC-05).
4. **Planner/builder** — satisfy OBL-01/BLK-09: expand module-boundary contract tests to full `MODULE-BOUNDARIES.md` Rev 0.2 rows with negative cases before feature implementation; remove redundant ternary.
5. **Owner** — continue supplying later-stage decisions at their assigned tasks: hosting verification (TDR-009, before T019), database provider (before T022/T023), privacy owner/retention/consent (before T035/T036), email provider/PDF approach (before T022/T037), GSAP license boundary and KTX/model/font licenses (before release), CODEOWNERS handles (BLK-04).
6. **Integration owner** — keep continuity smoke tests updated; re-run live two-terminal/compaction/interruption tests when genuine conditions exist (NOT RUN until then).
7. **Owner** — review and accept POC-01..05 evidence after foundation; only then authorize full homepage tasks T006 onward.

## Standing rules
One task, one owner, one worktree, one checkpoint writer. Checkpoint before milestones and before ending a session. Mark missing evidence NOT RUN. Never invent prices, proof, clients, metrics or brand specifications. No deployment or push without owner authorization. Independent Judge review before any VERIFIED state; no self-approval.
