# Blockers — open impediments

Status: Revision 0.1 | Updated: 2026-12-17 | Writers: integration owner only
Authoritative for gate state: `docs/execution/APPROVAL-GATES.md`. Authoritative for task status: `docs/execution/LEDGER.md`.

## Open blockers

| ID | Blocker | Owner | Next action | Evidence |
|---|---|---|---|---|
| BLK-01 | Legacy blocker: all 16 gates/TDRs now carry owner decisions (2026-12-17), but conditional requirements remain open (see APPROVAL-GATES conditions and INDEX conditions; TDR-009 partially verified before deployment) | human owner / assigned task owners | Satisfy each recorded condition at its assigned task or release gate; do not mark unmet conditions fulfilled | `docs/execution/APPROVAL-GATES.md`, `docs/decisions/INDEX.md` |
| BLK-02 | RESOLVED 2026-12-17: owner authorized baseline; integration owner ran `git init` + baseline commit per APPROVAL-GATES baseline-first ordering (see CURRENT-STATE for baseline SHA) | integration owner | Keep baseline SHA recorded in CURRENT-STATE and LEDGER | `git rev-parse HEAD` |
| BLK-03 | Open business decisions: markets/languages, official wordmark and typefaces, verifiable project proof, currencies and pricing rules, hosting, privacy owner, retention | human owner | Answer `docs/discovery/STAKEHOLDER-QUESTIONS.md`, then update the affected TDRs | `docs/discovery/STAKEHOLDER-QUESTIONS.md` |
| BLK-04 | CI workflows and `CODEOWNERS` are 0-byte placeholders; committing them unchanged would break GitHub | planner / T001 | Populate in T001 only, with owner-approved content | `.github/workflows/*.yml`, `.github/CODEOWNERS`, `docs/execution/PLACEHOLDER-REGISTER.md` |
| BLK-05 | Application test harness does not exist; all application checks remain NOT RUN | T001 | Establish commands in T001, then record real exit codes | `docs/execution/DEFINITION-OF-DONE.md` |
| BLK-06 | Continuity smoke tests needing a Git baseline, a second terminal or a live interruption are not runnable yet (uncommitted-change preservation, duplicate-ownership live test, interrupted-session recovery, compaction recovery) | integration owner | Re-run after BLK-02 clears; keep NOT RUN until then | Phase 00.1 report smoke-test table; the remaining runnable tests already PASS |
| BLK-07 | Model IDs are free-tier and volatile; no model is pinned, so evidence must always record the model actually used | integration owner | Record model per checkpoint; pin only if the owner later selects a stable provider | `opencode models` output, `docs/execution/context/CURRENT-STATE.md` |

## Resolved during Phase 00.1 (summary, not reopened here)
- Worktree vs `external_directory` conflict (audit C1) → in-tree `.worktrees/<TASK-ID>-<role>` strategy, no permission exceptions; recorded in `TDR-010`, `AGENT-WORKFLOW.md`, `FILE-OWNERSHIP.md`, `INTEGRATION-STRATEGY.md`.
- Unpinned `/implement` (C7) → permission-enforced: only builder agents hold source edit rights.
- Duplicate/redundant permission rules (C8) → deduplicated; `docs/**` and `evidence/**` use `**` so nested paths match.
- Stale upstream-installation statements (C9) → corrected in `README.md`, addendum in `NATIVE-SKILLS-VALIDATION.md`.
- Skill advertisement gap (B6) → investigated; exact-ID loading works for `seo-content` and `shader-engineering`.
- Unenforced skill/network/subagent policy (M9) → `skill`, `webfetch`, `websearch` set to `ask`, `subagent` set to `deny` in `opencode.jsonc`.
- Shared quotation contract ambiguity → `src/features/quotation/contract/**` owned by T020 (builder-a), frozen before T021; see `FILE-OWNERSHIP.md`.
- Role-versus-path ownership ambiguities (audit C5, C6) → clarified in `FILE-OWNERSHIP.md`.

## Rules
Never mark a blocker resolved without recording the actual evidence path and command output. Human approvals cannot be recorded by an agent.
