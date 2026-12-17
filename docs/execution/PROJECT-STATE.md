# Project state - durable identity and phase

Status: Owner decisions recorded, T001 integrated | Revision: 0.6 | Date: 2026-12-17
Writers: integration owner only. Operational detail lives in `docs/execution/context/CURRENT-STATE.md`.
Revision 0.5 (integration owner, 2026-12-17): countersigned Revision 0.4; recorded owner acceptance of the Judge CONDITIONAL GO direction; recorded owner decisions for gates A-H and TDR-001..TDR-013 (TDR-009 revised Rev 0.2, conditional only); recorded local Git baseline `3059489b723b4f30db80af73f4dcefcdc4752994` on branch `main`; recorded documentation corrections F-02/F-03/F-06/F-07/F-13/F-17/F-18/F-19/F-20 and separate remediation evidence; recorded T001 Foundation candidate `df03e7ea7d7c582a1442ab884aed5a7c5ca129f1` on branch `T001-builder-a`, awaiting independent Judge review. No gate/TDR condition is marked fulfilled except those verified in T001 evidence.

## Identity
SENVADRO - cinematic agency website with services, outsourcing, portfolio, case studies, self-service indicative quotation, service requests, and a first-class admin dashboard (Phase 00.2 batch 2 scope). Phase Zero documentation pack plus Phase 00.1 engineering-harness hardening plus Phase 00.2 planning package complete. Independent Judge recommended CONDITIONAL GO. Owner accepted the direction and authorized the Git baseline and T001 Foundation.

## Authoritative pointers
| Question | Read |
|---|---|
| Which gates are accepted? | `docs/execution/APPROVAL-GATES.md` |
| What is the status of each task? | `docs/execution/LEDGER.md` |
| What must a task deliver? | `tasks/<TASK-ID>.md` |
| Which decisions are accepted? | `docs/decisions/INDEX.md` |
| How do agents work? | `docs/execution/AGENT-WORKFLOW.md`, `docs/execution/CONTINUITY-PROTOCOL.md` |
| What is blocked right now? | `docs/execution/context/BLOCKERS.md` |
| What happens next? | `docs/execution/context/NEXT-ACTIONS.md` |
| What did the Judge find? | `docs/execution/reviews/pre-implementation/` (original findings preserved) |
| What remediation evidence exists? | `docs/execution/reviews/pre-implementation/REMEDIATION-EVIDENCE.md` |
| What did the owner decide in Phase 00.2? | `docs/discovery/PHASE-00.2-DECISION-PACK.md` |
| What does the Judge review first? | `docs/execution/JUDGE-REVIEW-PACK.md` |

## Durable facts
- Owner decisions recorded 2026-12-17: Gates A-H follow the Judge recommended direction (Gate B accepted; other gates accepted with conditions in `APPROVAL-GATES.md`). TDR-002, TDR-010, TDR-011 accepted; TDR-001, 003, 004, 005, 006, 007, 008, 012, 013 accepted with conditions; TDR-009 revised to Rev 0.2 and conditionally authorized (verification checklist not fulfilled; not unconditionally accepted). Conditions preserved in `docs/decisions/INDEX.md`.
- Thirteen TDRs (TDR-001...TDR-013) exist with owner decisions recorded; conditions remain open items assigned to tasks/release. TDR-003 Rev 0.3 is the sole version authority.
- Task graph (TASK-GRAPH Rev 0.2) covers T001-T037 and POC-01..05. LEDGER now has all rows; T001 is REVIEW (candidate `df03e7e`), all others BLOCKED.
- Phase 00.2 batches 1 and 2 owner decisions are captured in `docs/discovery/PHASE-00.2-DECISION-PACK.md`.
- Design-First workflow: V4/V5 synthesis is the approved creative direction; V5 photorealistic engineering artwork and cinematic motion; V4 editorial composition/typography/storytelling; original SENVADRO identity; eight-scene homepage journey; 40-keyframe storyboard; V4 animal imagery must not ship; Figma raster assets are visual references, not real-time 3D models. Owner approved documented Figma gap resolutions and scoped waivers. Production motion fidelity remains subject to browser POC evidence.
- 43 verified reference assets exist in `assets/figma/` (13 screenshots, 13 v4, 17 v5) with manifest; no temporary Figma URLs; V4 animal imagery must not ship.
- Git baseline exists locally: branch `main`, baseline SHA `3059489b723b4f30db80af73f4dcefcdc4752994`. No remote repository exists; nothing was pushed.
- T001 Foundation candidate exists on branch `T001-builder-a` at `df03e7ea7d7c582a1442ab884aed5a7c5ca129f1` (worktree `.worktrees/T001-builder-a`), pending independent Judge review. Application scaffold/tests were created in T001 only; no homepage, backend or admin implementation.
- Upstream skills are installed and offline-verified against `skills-lock.json` by `python scripts/skills/install_native.py --verify`.

## Revision 0.6 (integration owner, 2026-12-17)
Owner accepted the T001 Judge verdict (PASS WITH NON-BLOCKING NOTES) and authorized local T001 integration and T002 implementation. Recorded dispositions J-01/J-02 (TDR-003 Rev 0.4) and J-03 (OBL-01/BLK-09). Merged reviewed candidate `df03e7e` into `main` at `76cd40cf12a2cc0cc523d11f5d8974eacb72e8ba`, preserving `540b278` and `f256b8b`; integrated verification PASS (`evidence/T001/INTEGRATION-REPORT.md`). No push, no remote, no release. Deferred conditions remain open.

## Phase history
- Phase Zero: documentation pack drafted (2026-12-16), readiness audit returned CONDITIONALLY READY.
- Phase 00.1: workflow defects remediated and continuity established (2026-12-17).
- Phase 00.2: batches 1-2 owner decisions, Design-First workflow steps 1-7 and 9, consolidation package, independent Judge final review (CONDITIONAL GO, Revision 0.2 review pack), owner acceptance of Judge direction and remediation corrections (2026-12-17).
- Foundation transition (2026-12-17): local Git baseline created; Gate F baseline smoke checks recorded; T001 Foundation implemented as candidate on `T001-builder-a`; awaiting independent Judge review and owner merge decision.
