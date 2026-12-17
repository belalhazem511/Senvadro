# Findings - pre-implementation independent Judge review

Status: Final | Revision: 0.2 | Date: 2026-12-17
Reviewer: independent Judge (final recovery). Evidence basis: direct filesystem inspection, document re-read, npm registry checks, git state check, asset count check. Application tests: NOT RUN (no harness, BLK-05). SHA-based evidence: NOT RUN (no repository, BLK-02).

Severity: BLOCKER prevents safe implementation. HIGH must resolve before affected work begins. MEDIUM resolve before gate acceptance or affected task. LOW documentation clarification.

## Current findings

### F-01 - RESOLVED (was HIGH) - FIGMA-HANDOFF and FIGMA-MAP contradiction
FIGMA-HANDOFF Rev 0.2 now states the completed inspection and documents gap 1 as a limitation; FIGMA-MAP section 7 records gap 1 as closed (trigger-level behavior validated in POC-02/POC-03) and gap 2 as closed with four Brief screenshots. No remaining contradiction was found. Evidence: FIGMA-HANDOFF lines 4-11; FIGMA-MAP section 7; ASSET-MANIFEST screenshot rows.

### F-02 - OPEN - MEDIUM - Asset manifest and related docs say 39 files; filesystem has 43
- Files: docs/motion/ASSET-MANIFEST.md rule 7 and note; docs/design/FIGMA-HANDOFF.md line 11; docs/execution/PROJECT-STATE.md line 29; docs/motion/ASSET-PIPELINE.md Rev 0.2 note.
- Evidence: `find assets/figma -type f` returns 43 files: 13 in `screenshots/`, 13 in `v4/`, 17 in `v5/`. The manifest inventory already lists 13 screenshots (including the four Brief states), but count statements still say 39.
- Impact: asset audit is inconsistent; the four added Brief screenshots are real and listed, so the inventory is usable, but totals mislead reviewers.
- Action: update all count statements to 43, or state an explicit exclusion. Owner role: planner. Verify by recounting files and checking manifest totals.

### F-03 - OPEN - MEDIUM - Version pin is 16.5.3 in TDR-003 but 16.5.2 in several docs
- Files: docs/decisions/TDR-003-framework.md (16.5.3); docs/execution/POC-PHASE.md line 12 (16.5.2); docs/architecture/ARCHITECTURE.md line 8 (16.5.2); docs/architecture/RENDERING-STRATEGY.md (16.5.2); docs/architecture/DEPLOYMENT.md (16.5.2); docs/execution/JUDGE-REVIEW-PACK.md conflict row 8 (historical 16.5.2).
- Evidence: grep across docs shows these stale references. Registry check confirms next@16.5.3 and eslint-config-next@16.5.3 exist.
- Impact: risk that T001/POC scaffolding uses the older patch or the owner sees conflicting versions.
- Action: make TDR-003 16.5.3 the sole authority and update the four source docs; mark JUDGE-REVIEW-PACK conflict row as historical. Owner role: planner/integration owner. Verify with grep and T001 lockfile.

### F-04 - OPEN - MEDIUM - GSAP license boundary needs owner/legal confirmation
- Files: docs/decisions/TDR-005-motion-engine.md; docs/research/creative-engineering/OPEN-SOURCE-REFERENCES.md; RESEARCH-HANDOFF Q3.
- Issue: GSAP Standard No-Charge license is free while end users pay no access/usage fee. Reuse in paid client deliverables may need a commercial license.
- Impact: release risk; not a POC/documented blocker.
- Action: owner/legal confirms coverage for the SENVADRO site and quotation flow and sets policy for paid client reuse before release. Verify: recorded license decision.

### F-05 - OPEN - MEDIUM - Asset/tooling license terms not fully evidenced
- Files: docs/motion/ASSET-PIPELINE.md; docs/research/creative-engineering/3D-ASSET-PIPELINE.md.
- Issue: KTX-Software license is NOASSERTION; purchased model terms and font license evidence are not recorded. Poly Haven CC0 is verified per research. V4 animal imagery must not ship.
- Impact: release-blocking for affected production assets; not for POC using own/CC0 assets.
- Action: add license evidence to release checklist; verify KTX-Software, purchased models and font licenses before shipping. Verify: license register with source, date, reviewer, terms.

### F-06 - OPEN - LOW - JUDGE-REVIEW-PACK revision header and conflict 8 are stale
- Files: docs/execution/JUDGE-REVIEW-PACK.md top line says Revision 0.1; planner handoff says pack Rev 0.2; section E says conflict 8 is resolved but source docs still say 16.5.2 (F-03).
- Impact: minor status drift.
- Action: bump header to the actual revision and correct conflict 8 wording. Owner: integration owner/planner.

### F-07 - OPEN - LOW - Old scene path names remain in task contracts
- Files: tasks/T005-brand-scene-prototype.md (`src/experience/scenes/brand-formation/**`); tasks/T007-services-experience.md (reported `src/experience/scenes/capabilities/**`); docs/execution/PARENT-PLANS.md PP-01 has stale "pending inspection" note.
- Issue: DESIGN-SYNTHESIS and SCENE-SPECIFICATIONS supersede these names with eight measured scene names.
- Impact: path confusion at T005/T007 plan time; not blocking.
- Action: update path names when planning those tasks; refresh PP-01 note. Owner: planner/builders at plan time.

### F-08 - RESOLVED (was MEDIUM) - Residual Figma gaps
FIGMA-MAP section 7: gap 1 closed as documented limitation; gap 2 closed with four screenshots; gap 3 waived; gap 4 scoped; gap 5 waived; gap 6 (per-scene annotations) recorded as not a gap. This matches the Planner recovery claim.

### F-09 - RESOLVED (was MEDIUM) - Per-scene annotation text
Per-scene target/mobile/transition notes are captured in FIGMA-MAP section 3.1 and STORYBOARD Rev 0.2; no truncation remains in the implementation contract. Research P2 is closed as not a gap.

### F-10 - VERIFIED (was LOW) - Node/npm floor
Node v24.23.0 and npm 11.21.3 verified locally; satisfies Node 22.13+/24 floor from TDR-003.

### F-11 - CLOSED AS DOCUMENTED RISK - React 19.4 breaks R3F peer range
npm registry confirms `@react-three/fiber@9.8.2` peers `react >=19 <19.4`. TDR-003 and TDR-006 document the cap. Condition: pin React 19.3.1 and re-check at dependency updates. No document change required beyond enforcing the lockfile.

### F-12 - OPEN - MEDIUM - No Git repository; baseline not created
- Evidence: `git rev-parse --is-inside-work-tree` -> fatal, not a git repository; BLK-02.
- Impact: no baseline SHA, branch, worktree or SHA-based evidence. Documentation review can proceed; this is not a reason to prohibit authorized Git initialization.
- Action: owner authorizes baseline per APPROVAL-GATES; integration owner runs git init, checks `.gitignore`, commits the planning tree, records SHA. Verify: git rev-parse HEAD, clean status, SHA recorded.

### F-13 - OPEN - LOW - PROJECT-STATE Rev 0.4 countersign and CURRENT-STATE refresh pending
- Evidence: PROJECT-STATE Revision 0.4 says integration owner countersign pending; CURRENT-STATE still describes Phase 00.1 snapshot and does not mention the Judge review.
- Action: integration owner countersigns PROJECT-STATE and refreshes CURRENT-STATE/NEXT-ACTIONS. Administrative, not blocking.

### F-14 - RESOLVED (was MEDIUM) - Banding check
POC-PHASE acceptance test 1 now requires a banding/dither check on dark scenes before fidelity scoring. Research P3a is folded in.

### F-15 - NOTE - LOW - Reference-site observations stay shallow
divulgacion.trioeclipses.es appears DOM+GSAP driven in inspected chunks with no WebGL fingerprint; lazy chunks were not fully enumerated. Keep as a hint only; do not base architecture decisions on it. No action needed beyond preserving the caveat.

### F-16 - RESOLVED (was LOW) - Optional POC acceptance additions
POC-PHASE test 1 (banding/dither), test 3 (transmission/render cost) and release note (license review evidence) now include research P3 additions. No further owner decision needed.

### F-17 - OPEN - MEDIUM - TDR-012/013 and FR-14 task mappings are wrong
- Files/lines: TDR-012 line 16 says "T023 (auth foundation), T025 (admin shell/guards), T035 (users/roles)"; TDR-013 line 16 says "T023 (event ingest endpoint), T036 (analytics dashboard module), plus ... T034/T037"; REQUIREMENTS-TRACEABILITY line 20 maps FR-14 to "T023,T024,T035 audit trail, T037 guard rails".
- Actual TASK-GRAPH: T023 auth core; T024 admin shell; T025 request lifecycle; T035 analytics domain; T036 analytics dashboard; T034 dynamic questions; T037 delivery; T031 settings.
- Impact: requirements traceability for the admin platform points to the wrong tasks; could misassign implementation or verification.
- Action: correct TDR-012 to T023/T024 (and session consumers), TDR-013 to T035/T036 (and settings/privacy tasks as appropriate), and FR-14 to T023/T024 plus the admin tasks that record audit/authorization. Verify against TASK-GRAPH and traceability table.

### F-18 - OPEN - MEDIUM - Blocker register conflicts with baseline ordering and TDR count
- Files: docs/execution/context/BLOCKERS.md BLK-01 says "11/11 TDRs Proposed" (13 exist); BLK-02 says "After gates are accepted, authorize git init", while docs/execution/APPROVAL-GATES.md says baseline is documentation bookkeeping that does not require gates and recommends baseline before gate sign-off.
- Impact: circular prerequisite risk for Gate F/baseline; stale TDR count.
- Action: update BLK-01 to 13 TDRs, align BLK-02 to APPROVAL-GATES baseline-first order, and use the owner checklist sequence. Owner: integration owner. Verify: BLOCKERS matches APPROVAL-GATES.

### F-19 - OPEN - LOW - Research performance figures differ from contract budgets
- Files: docs/research/creative-engineering/PERFORMANCE-STRATEGY.md section 1 and SCENE-FEASIBILITY POC-01 use poster <=200KB and critical JS <=180KB; PERFORMANCE-BUDGET Rev 0.2 and POC-PHASE use 220KB poster and <170KB initial JS.
- Impact: low; research is advisory and contract docs are authoritative. Could confuse POC evidence comparison.
- Action: add a note in research docs that contract budgets supersede, or align the numbers. Not blocking; use 220KB/170KB for POC acceptance.

### F-20 - OPEN - LOW - PP-01 omits T003 and TDRs still say tasks "to be added"
- Files: docs/execution/PARENT-PLANS.md PP-01 lists dependencies "T001, T002, T004, T005 foundation only" but POC-03/04 require T003; PP-01 says Figma keyframes "pending inspection". TDR-001/007/008/011 consequences still say admin tasks "to be added in the task-graph update" though TASK-GRAPH Rev 0.2 added them.
- Impact: minor planning/traceability drift.
- Action: include T003 in PP-01 foundation set, remove pending-inspection wording, and update TDR consequence references at next touch. Not blocking.

## Summary counts

- BLOCKER: 0
- HIGH (open): 0
- MEDIUM (open): 7 (F-02, F-03, F-04, F-05, F-12, F-17, F-18)
- LOW (open/note): 6 (F-06, F-07, F-13, F-15, F-19, F-20)
- RESOLVED/VERIFIED: 6 (F-01, F-08, F-09, F-10, F-14, F-16) plus F-11 closed as documented risk

No BLOCKER exists. The HIGH item from the provisional review (F-01) is resolved. F-02, F-03, F-17 and F-18 should be fixed before or with gate acceptance; none prevents an authorized Git baseline or a local POC once owner approval is given.

## Reference basis
Direct re-read of all listed files; `find assets/figma -type f`; `git rev-parse --is-inside-work-tree`; `node -v`; `npm -v`; `npm view` registry checks 2026-12-17; RESEARCH-HANDOFF; JUDGE-REVIEW-PACK; TASK-GRAPH Rev 0.2; REQUIREMENTS-TRACEABILITY Rev 0.2.
