# Next actions - ordered

Status: Revision 0.3 | Updated: 2026-12-17 | Writers: integration owner only

## Current state
Owner accepted the independent Judge CONDITIONAL GO direction on 2026-12-17. Gate A-H decisions and TDR-001..TDR-013 decisions are recorded. Local Git baseline `3059489b723b4f30db80af73f4dcefcdc4752994` exists on branch `main`. T001 Foundation candidate `df03e7ea7d7c582a1442ab884aed5a7c5ca129f1` exists on branch `T001-builder-a` and awaits independent Judge review. T002-T005 and POC-01..05 have not started.

## Ordered next actions
1. **Independent Judge** - review T001 candidate `df03e7ea7d7c582a1442ab884aed5a7c5ca129f1` (branch `T001-builder-a`, base `3059489`) against the T001 contract, TDR-003 and MODULE-BOUNDARIES; verify actual commands and evidence in `evidence/T001/REPORT.md`; write findings/verdict to Judge-owned evidence/checkpoint only; no source edits.
2. **Builder A** - fix any Judge findings on the same branch; re-submit exact new SHA.
3. **Human owner** - approve merge of T001 candidate (or return findings). Integration owner integrates only after approval.
4. **Integration owner** - record T001 verdict, merge decision, update LEDGER; after T001 integration, T002 becomes READY (owner authorization required for next task if needed); sequential path remains T001 -> T002 -> T004 -> T003 -> T005 -> POC-01 -> POC-02 -> POC-03 -> POC-04 -> POC-05.
5. **Owner** - continue supplying later-stage decisions at their assigned tasks: hosting verification (TDR-009, before T019), database provider (before T022/T023), privacy owner/retention/consent (before T035/T036), email provider/PDF approach (before T022/T037), GSAP license boundary and KTX/model/font licenses (before release), CODEOWNERS handles.
6. **Integration owner** - keep continuity smoke tests updated; re-run live two-terminal/compaction/interruption tests when genuine conditions exist (NOT RUN until then).
7. **Owner** - review and accept POC-01..05 evidence after foundation; only then authorize full homepage tasks T006 onward.

## Standing rules
One task, one owner, one worktree, one checkpoint writer. Checkpoint before milestones and before ending a session. Mark missing evidence NOT RUN. Never invent prices, proof, clients, metrics or brand specifications. No deployment or push without owner authorization. Independent Judge review before any VERIFIED state; no self-approval.
