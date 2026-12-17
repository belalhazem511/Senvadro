# Current state — live operational snapshot

Status: Revision 0.1 | Updated: 2026-12-17 | Writers: integration owner only
Durable identity: `docs/execution/PROJECT-STATE.md`. Gate and task truth: `APPROVAL-GATES.md`, `LEDGER.md`.

## Active work
| Item | Owner | Workspace | Status |
|---|---|---|---|
| Phase 00.1 remediation and continuity setup | Phase Zero preparer session (planner role) | `B:\SENVADRO\SENVADRO` | Complete — report at `docs/execution/PHASE-00.1-REPORT.md`, awaiting owner review |
| T001…T022 | see `LEDGER.md` | none (no repository) | BLOCKED — gates unaccepted |

No builder or judge session is active. No worktree exists; `.worktrees/` is reserved and git-ignored but empty.

## Session and model
- Session: OpenCode v2.5.1, model `opencode/mimo-v2.6-flash-free` (free-tier, volatile; models are not pinned by design — see `CONTINUITY-PROTOCOL.md`).
- Default agent is `planner`; builders, judge and finalizer are selected explicitly per session.

## Continuity artifacts
- Protocol: `docs/execution/CONTINUITY-PROTOCOL.md`
- Templates: `docs/templates/CHECKPOINT-TEMPLATE.md`, `docs/templates/HANDOFF-TEMPLATE.md`
- Checkpoints: `docs/execution/context/checkpoints/`
- Handoffs: `docs/execution/context/handoffs/` (one file per role, sole writer per role)
- Skills: `.opencode/skills/context-management`, `.opencode/skills/session-recovery`
- Commands: `/checkpoint`, `/resume`, `/handoff`

## Last verification
- Offline upstream integrity: PASS (`install_native.py --verify`, exit 0).
- Agent discovery: PASS (`opencode debug agents` lists all five custom agents).
- Skill loading by exact ID: PASS for `seo-content`, `shader-engineering`.
- Git worktree mechanics: PASS in an isolated temporary fixture (branch worktree, detached worktree, duplicate-branch rejection, in-tree worktree with ignored path, config discovery from worktree cwd). Fixture removed or retained only under the approved temp directory.
- Smoke tests: 10 PASS / 5 NOT RUN / 0 FAIL — full table in `docs/execution/PHASE-00.1-REPORT.md` §10; NOT RUN items tracked in `docs/execution/context/BLOCKERS.md` (BLK-06).

## Caution
This snapshot is a pointer sheet, not a second ledger. If it disagrees with `LEDGER.md`, `APPROVAL-GATES.md` or a task contract, those files win and this one is stale.
