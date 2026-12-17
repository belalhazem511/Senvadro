# Owner approval checklist

Status: Final | Revision: 0.2 | Date: 2026-12-17
Prepared by: independent Judge (final recovery). Nothing below has been accepted by any agent. The owner records date, revision and evidence for each item.

## Sequence (use this order)

1. Owner reads this review and approves the readiness recommendation.
2. Owner authorizes the Git baseline (documentation bookkeeping; no application code).
3. Owner accepts gates A-H and TDRs, with Gate F evidence recorded after baseline smoke tests.
4. Baseline commit and Gate F smoke tests are complete.
5. T001 starts. Foundation T001-T005 then POC-01..05 run in dependency order.
6. Only after POC evidence is accepted does full homepage implementation start.
7. Admin/backend implementation and production deployment follow their own prerequisites.

This order removes the circular prerequisite in BLK-02. Do not wait for another broad planning cycle.

## A. Immediate owner decisions

- [ ] Receive and approve the Judge readiness recommendation: **CONDITIONAL GO**.
- [ ] Authorize Git baseline now (see section F). This does not accept any gate.
- [ ] Confirm the review's limitations: no application tests run, no SHA exists yet, and the Judge did not directly access Figma. Owner visual sign-off remains required.

## B. Small documentation corrections before or with gate acceptance

These are one-pass corrections, not new planning. Assign to planner/integration owner:

- [ ] F-02: change asset counts from 39 to 43 in ASSET-MANIFEST, FIGMA-HANDOFF, PROJECT-STATE and ASSET-PIPELINE (or state an explicit exclusion).
- [ ] F-03: use Next.js 16.5.3 (and eslint-config-next 16.5.3) in POC-PHASE, ARCHITECTURE, RENDERING-STRATEGY and DEPLOYMENT; TDR-003 is the version authority.
- [ ] F-17: correct task mappings: TDR-012 to T023/T024; TDR-013 to T035/T036; FR-14 away from T035/T037.
- [ ] F-18: update BLOCKERS BLK-01 to 13 TDRs and BLK-02 to baseline-first order matching APPROVAL-GATES.
- [ ] F-06/F-07/F-13/F-20: bump JUDGE-REVIEW-PACK revision header, update old scene path names at T005/T007 plan time, add T003 to PP-01 foundation set, countersign PROJECT-STATE Rev 0.4 and refresh CURRENT-STATE.
- [ ] TDR-009: advance to Rev 0.2 with hosting verification checklist, or accept with explicit verification conditions before deployment.

## C. Gate acceptance (all Draft)

Recommended owner decision for each gate:
- [ ] Gate A - **ACCEPT WITH CONDITIONS**: promote A01 (English/global) and A05 (no invented proof) to facts; confirm remaining BLK-03 business facts.
- [ ] Gate B - **ACCEPT**: PRD, SCOPE and QUOTATION-SPEC.
- [ ] Gate C - **ACCEPT WITH CONDITIONS**: visual contract and Figma gaps; owner records frame/visual sign-off; fix F-02.
- [ ] Gate D - **ACCEPT WITH CONDITIONS**: storyboard/scenes/budgets; budgets are declared targets validated by POC.
- [ ] Gate E - **ACCEPT WITH CONDITIONS**: architecture and TDRs; fix TDR-009 and F-17/F-03; record licensing conditions.
- [ ] Gate F - **ACCEPT WITH CONDITIONS**: record baseline SHA and BLK-06 smoke tests on the real repository.
- [ ] Gate G - **ACCEPT WITH CONDITIONS**: task graph, ownership and LEDGER rows for T023-T037 and POC-01..05.
- [ ] Gate H - **ACCEPT WITH CONDITIONS**: AC01-AC21; T001 establishes test commands; no unmeasured performance claim.

Record owner, date, approved revision and evidence in APPROVAL-GATES.md.

## D. TDR acceptance (all Proposed)

Recommended:
- [ ] TDR-002, TDR-010, TDR-011 - **ACCEPT**.
- [ ] TDR-001 - **ACCEPT WITH CONDITIONS**: provider before T022/T023; backup/retention before release.
- [ ] TDR-003 - **ACCEPT WITH CONDITIONS**: 16.5.3 pins, React below 19.4, re-verify at T001, hosting adapter via TDR-009.
- [ ] TDR-004 - **ACCEPT WITH CONDITIONS**: POC validation of shared renderer and fallback; gallery mode after POC-03.
- [ ] TDR-005 - **ACCEPT WITH CONDITIONS**: GSAP license confirmation before release; POC-02 reverse scroll; Lenis conditional.
- [ ] TDR-006 - **ACCEPT WITH CONDITIONS**: POC-01 materials/frame pacing; POC-05 tiers/fallback; license evidence before release.
- [ ] TDR-007 - **ACCEPT WITH CONDITIONS**: schemas/publication rights before T032; design-system protection tests; dashboard UI approval.
- [ ] TDR-008 - **ACCEPT WITH CONDITIONS**: email provider/PDF approach before T022/T037; delivery/idempotency tests.
- [ ] TDR-009 - **REVISE** to Rev 0.2 first, or accept with explicit verification conditions before deployment.
- [ ] TDR-012 - **ACCEPT WITH CONDITIONS**: fix task list (T023/T024); select auth library; TOTP/recovery/CSRF/last-admin tests.
- [ ] TDR-013 - **ACCEPT WITH CONDITIONS**: fix task list (T035/T036/settings); privacy review and consent UI before external provider; first-party path works without provider.

Record owner, date, revision and evidence in docs/decisions/INDEX.md.

## E. Figma residual gaps (owner confirmation)

- [ ] Gap 1: closed as documented limitation; trigger behavior validated in POC-02/POC-03.
- [ ] Gap 2: closed with four Brief state screenshots; state 3 is the Configure frame.
- [ ] Gap 3: waived (no implementation impact).
- [ ] Gap 4: scoped to V4-governed rows; structural scoring elsewhere.
- [ ] Gap 5: waived (Inter 400/500/600 verified by usage).
- [ ] Confirm V4 animal imagery must not ship and Figma raster assets are reference-only.

## F. Git baseline and Gate F evidence

- [ ] Owner authorizes git init and initial commit of the planning tree.
- [ ] Integration owner verifies `.gitignore` (includes `.worktrees/`, `.env*`, build outputs), commits the planning tree, records baseline SHA in CURRENT-STATE and LEDGER.
- [ ] Verify `git rev-parse HEAD` and clean `git status`.
- [ ] Run BLK-06 continuity smoke tests on the real repository; record results as Gate F evidence.
- [ ] Do not push placeholder CI/CODEOWNERS. Populate them in T001 with owner-approved content (BLK-04).

## G. POC approval and implementation authorization

- [ ] Approve the proposed POC dependency gates or amend them: T006 <- POC-01+POC-02; T007 <- POC-04; T009 <- POC-03; T015/T017 <- POC-05.
- [ ] After baseline and gate acceptance, explicitly authorize foundation tasks T001-T005.
- [ ] After foundation, explicitly authorize POC-01..05. No hosting, email, production analytics or admin work is required for these local POCs.
- [ ] After POC evidence and Judge review, accept POC-01..05 and authorize T006 onward.
- [ ] Do not authorize full homepage before POC acceptance; do not authorize production deployment before TDR-009 and release conditions.

## H. Business, legal and later-stage decisions (timing)

Before POC/foundation (not required):
- No need to finalize hosting, email provider, production analytics, privacy owner/retention, real case-study proof, pricing rules or currencies before an isolated local 3D POC.

Before the relevant admin/production task:
- [ ] Pricing/currencies rules and manual default confirmed before T020/T022/T028.
- [ ] Real case-study proof/assets before T009/T010 production content (POC may use labelled illustrative placeholders).
- [ ] Privacy owner, retention, notice and consent before analytics collection/T035/T036.
- [ ] Email provider and PDF approach before T022/T037.
- [ ] Hosting/domain/TLS/backup/rollback before T019/deployment.

Before release:
- [ ] GSAP license boundary confirmed (F-04).
- [ ] KTX-Software, purchased model and font license evidence recorded (F-05); use Poly Haven CC0 HDRs locally.
- [ ] Remove `.skill-backup-20261217-000316/` and the temp fixture when the owner chooses; not an implementation blocker.

## I. Integration-owner actions at approval

- [ ] Add LEDGER rows for T023-T037 and POC-01..05.
- [ ] Refresh CURRENT-STATE, NEXT-ACTIONS and PROJECT-STATE (countersign Rev 0.4).
- [ ] Fix F-02/F-03/F-06/F-17/F-18/F-20 in the owned docs (or route to planner where required).
- [ ] Record baseline SHA and Gate F smoke-test evidence.

## J. Recommended first execution path

- [ ] **First executable task: T001 Foundation.**
- [ ] Single-session sequential path: T001 -> T002 -> T004 -> T003 -> T005 -> POC-01 -> POC-02 -> POC-03 -> POC-04 -> POC-05.
- [ ] Independent Judge review and owner acceptance follow each step; one session must not self-approve.
- [ ] With two builders and a Judge, use `.worktrees/<TASK-ID>-<role>` per TDR-010 after baseline; never overlap files.

## Reference basis
FINAL-READINESS-REVIEW.md; TDR-REVIEW.md; FINDINGS.md; POC-READINESS.md; APPROVAL-GATES.md; BLOCKERS.md; TASK-GRAPH.md; POC-PHASE.md; JUDGE-REVIEW-PACK.md.
