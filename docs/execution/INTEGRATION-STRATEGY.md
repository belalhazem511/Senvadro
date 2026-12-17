# Integration and merge policy

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Use approved base commit and task branches. Each PR records task, scope, exact head SHA, tests, visual evidence and risks. Judge verifies actual diff against base, not builder report; if new commit appears review stale. Integrate one reviewed branch at a time into dedicated integration branch, handle conflicts with affected owners, re-run all relevant checks; independent judge validates integrated head. Human approves main merge and production deploy separately. No force push, auto-merge, secret copying, rebase of other active branches or destructive cleanup. Preserve history and previous release rollback. Branch protection setup requires actual repo admin.

**Worktrees and handoffs (Phase 00.1):** all worktrees live in-tree at `.worktrees/<TASK-ID>-<role>` (TDR-010, `AGENT-WORKFLOW.md`); sequential integration means only one task branch is checked out for merging at a time, and a builder worktree is removed or parked only by its owner after finalization — never force-deleted by another role. Before any transfer, the outgoing role persists its checkpoint and `/handoff`; the incoming role acknowledges and re-verifies actual workspace state (`docs/execution/CONTINUITY-PROTOCOL.md`). The finalizer remains the sole writer of `LEDGER.md`; no merge or status change happens without recorded human approval.

## Reference basis
- [GitHub PR](https://docs.github.com/en/pull-requests) — guidance, not copied content.
- [Git worktree](https://git-scm.com/docs/git-worktree) — guidance, not copied content.
