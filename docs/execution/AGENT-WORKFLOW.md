# Three-terminal agent workflow

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

## Roles
Human technical lead approves scope, decisions, task plans and merge. Planner (read/plan) creates scoped work plan. Terminal A builder-a handles creative engine/domain tasks; Terminal B builder-b handles UI/content tasks; Terminal C judge reviews exact commits and running preview independently. Finalizer can operate in integration terminal only after judge findings resolved; no approval authority.

## Start
After Phase Zero approvals initialize repository and commit approved baseline. Inspect `git status`, `git rev-parse HEAD` and `opencode --version`. Verify configuration matches installed version (V2 starter included; V1 needs migration). **Authoritative worktree strategy (Phase 00.1, recorded in TDR-010): one worktree per active task, created inside the canonical repository at `.worktrees/<TASK-ID>-<role>`** — e.g. `git worktree add .worktrees/T004-builder-a -b agent/T004 HEAD`, detached review copy `git worktree add --detach .worktrees/T004-judge HEAD`. `.worktrees/` is git-ignored so a builder worktree never appears as an untracked change in the main tree or another worktree. Launch each OpenCode instance with its working directory set to its assigned workspace; this keeps every agent inside the Location boundary so no `external_directory` exception is ever required (least privilege preserved). Never place two implementation agents in one working tree, and never check out the same branch in two worktrees (Git rejects this — verified, exit 128). Worktrees isolate files, not security privileges; restrict secrets, shell, network and use separate sandbox if needed. Avoid untrusted upstream scripts.

## Continuity
Every role checkpoints per `docs/execution/CONTINUITY-PROTOCOL.md` using `/checkpoint`; a replacement agent starts with `/resume`; ownership transfer uses `/handoff` with receiver acknowledgement. Checkpoints live in `docs/execution/context/checkpoints/<TASK-ID>--<role>.md` (sole writer per role); builders checkpoint inside their worktree so state travels with the task branch. Only the integration owner (finalizer) writes `LEDGER.md` and the `context/` pointer files.

## Lifecycle
Each builder loads planning → approved exact paths/tests → implementation → evidence. Judge compares base/head and requirement IDs, reviews code and browser state, runs checks in review workspace or disposable isolated sandbox with no production credentials, reports severity and reproduction; no source edits. Builders fix own findings and submit new SHA. Finalizer reruns integrated gates, records ledger and requests owner merge. Merge sequentially; repeat tests after integration and re-review changed commit. Use /plan /implement /review /verify /integrate /finalize /status; no automatic Git push/deploy.

## Reference basis
- [OpenCode agents](https://opencode.ai/docs/agents/) — guidance, not copied content.
- [OpenCode permissions](https://opencode.ai/docs/permissions/) — guidance, not copied content.
- [Git worktree](https://git-scm.com/docs/git-worktree) — guidance, not copied content.
- [Superpowers](https://github.com/obra/superpowers) — guidance, not copied content.
