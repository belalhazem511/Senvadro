# Blockers — open impediments

Status: Revision 0.3 | Updated: 2026-12-17 | Writers: integration owner only
Authoritative for gate state: `docs/execution/APPROVAL-GATES.md`. Authoritative for task status: `docs/execution/LEDGER.md`.

## Open / tracked blockers

| ID | Blocker | Owner | Next action | Evidence |
|---|---|---|---|---|
| BLK-01 | Owner decisions recorded 2026-12-17 for gates A-H and TDR-001..TDR-013, but conditional requirements remain open by design (see APPROVAL-GATES conditions and decisions/INDEX conditions; TDR-009 hosting verification is NOT fulfilled) | task owners / human owner | Satisfy each condition at its assigned task or release gate; never mark unmet conditions fulfilled | `docs/execution/APPROVAL-GATES.md`, `docs/decisions/INDEX.md` |
| BLK-02 | RESOLVED 2026-12-17: local Git repository initialized; baseline commit `3059489b723b4f30db80af73f4dcefcdc4752994` on `main`; clean status; no remote, nothing pushed | integration owner | Keep SHA recorded | `git rev-parse HEAD`; `REMEDIATION-EVIDENCE.md` |
| BLK-03 | Open business decisions: remaining BLK-03 facts (markets/languages confirmation, official wordmark/typefaces, verifiable project proof, currencies and pricing rules, hosting, privacy owner, retention) | human owner | Answer `docs/discovery/STAKEHOLDER-QUESTIONS.md` at the relevant task timing; Gate A condition includes promoting A01/A05 to facts | `docs/discovery/STAKEHOLDER-QUESTIONS.md` |
| BLK-04 | CI workflows are now valid YAML (ci.yml real quality gate; security/visual-qa/release are manual non-deploying stubs). `.github/CODEOWNERS` is still empty: no authorized GitHub handles were supplied; do not invent them | human owner / later tasks | Supply owner GitHub handles for CODEOWNERS; populate security/visual-qa/release workflows in assigned tasks | `.github/workflows/*.yml`, `.github/CODEOWNERS`, `docs/execution/PLACEHOLDER-REGISTER.md` |
| BLK-05 | RESOLVED for foundation 2026-12-17: T001 created test harness and commands (`lint`, `typecheck`, `test`, `test:e2e`, `build`, `verify`); T001 checks ran PASS (see CURRENT-STATE). Feature/browser/POC test suites remain NOT RUN until their tasks | task owners | Run task-specific suites when implemented; record real exit codes | `evidence/T001/REPORT.md`; `CURRENT-STATE.md` |
| BLK-06 | Continuity smoke tests: baseline subset PASS on real repository (clean status, in-tree worktree, duplicate-branch refusal, uncommitted change preservation). Remaining tests need genuine two-terminal/compaction/live-interruption conditions and are NOT RUN | integration owner | Run when the genuine condition exists; keep NOT RUN until then | `REMEDIATION-EVIDENCE.md` Gate F section |
| BLK-07 | Model IDs are free-tier and volatile; no model is pinned, so evidence must always record the model actually used | integration owner | Record model per checkpoint; pin only if owner later selects a stable provider | `CURRENT-STATE.md` |
| BLK-08 | RESOLVED 2026-12-17: T001 Judge verdict PASS WITH NON-BLOCKING NOTES accepted by owner; candidate `df03e7ea7d7c582a1442ab884aed5a7c5ca129f1` merged into `main` at `76cd40cf12a2cc0cc523d11f5d8974eacb72e8ba`; integrated verification PASS | integration owner | Keep evidence; no push | `evidence/T001/judge-review.md`, `evidence/T001/INTEGRATION-REPORT.md` |
| BLK-09 | OBL-01 (Judge J-03, owner accepted 2026-12-17): module-boundary contract tests cover only part of `MODULE-BOUNDARIES.md` Rev 0.2; negative cases and full rule map are required before feature implementation | next foundation/feature builder; planner assigns | Expand `tests/contracts/module-boundaries.test.ts` (full module rows, negative fixtures for prohibited edges, remove redundant ternary at old lines 138-139) before feature work starts | `evidence/T001/judge-review.md` J-03; `docs/execution/LEDGER.md` OBL-01 |

## Resolved during Phase 00.1 (summary, not reopened here)
- Worktree vs `external_directory` conflict, unpinned `/implement`, duplicate permission rules, stale upstream-installation statements, skill advertisement gap, unenforced skill/network/subagent policy, shared quotation contract ambiguity, role-versus-path ownership ambiguities: see Revision 0.1 history in Git or `docs/execution/PHASE-00.1-REPORT.md`.

## Rules
Never mark a blocker resolved without recording the actual evidence path and command output. Human approvals cannot be recorded by an agent.
