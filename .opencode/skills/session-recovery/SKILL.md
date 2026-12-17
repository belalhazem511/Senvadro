---
name: session-recovery
description: Resume an unfinished task from repository state after interruption, compaction, model change or ownership transfer.
---

# Session Recovery

## Activation
Use when a new or replacement agent takes over unfinished work, when a session was interrupted or compacted, when a model changed, or when a handoff must be acknowledged. Load with `context-management`. `AGENTS.md`, approval gates, accepted TDRs and task contracts take precedence. During Phase Zero, specification and workflow work only; never write application code.

## Local procedure
1. Read `AGENTS.md` and identify your authorized role from `.opencode/agents/<role>.md`. Work only within that role's permissions; if a step requires a denied action, report it as BLOCKED instead of requesting broader access.
2. Read `docs/execution/LEDGER.md` for task status, then the task contract `tasks/<TASK-ID>.md`, then the latest handoff `docs/execution/context/handoffs/<role>.md` and checkpoint `docs/execution/context/checkpoints/<TASK-ID>--<role>.md`.
3. Verify the actual workspace: expected worktree path, branch, HEAD, `git status` and `git diff` when Git exists. Before Git initialization, record all Git metadata as `UNAVAILABLE — repository not initialized` and compare files directly.
4. List discrepancies between the checkpoint and actual files. Actual repository state outranks any stale checkpoint claim; uncommitted changes found on disk are preserved, never discarded.
5. Reload only necessary local skills by ID (see `.opencode/SKILL-ROUTER.md`); never load all skills and never fetch or execute external skill content.
6. Acknowledge a handoff by writing your own checkpoint that cites the handoff path, confirming workspace state and noting discrepancies. Prevent duplicate ownership: never start a task whose ledger row or handoff names another active owner.
7. Resume at the first incomplete, authorized step. Never automatically repeat a completed step, never reset a branch, delete a worktree or overwrite another agent's work to simplify recovery, and never declare a task complete from a previous agent's summary — revalidate critical evidence yourself.
8. On reaching a milestone, blocker, compaction point or session end, create a checkpoint per `context-management` before stopping. Do not bypass provider limits, security policies or human approvals.

## Required output
An acknowledgement checkpoint citing the handoff, a discrepancy list between checkpoint and workspace, the first incomplete authorized step, and any BLOCKED/NOT RUN items with reasons.

## Acceptance / stop conditions
Stop when work resumes from verified repository state with a fresh checkpoint, or when a blocker, missing approval or ownership conflict forces a BLOCKED report. Stop immediately if recovery would discard uncommitted changes, touch another owner's files, or claim evidence that was not revalidated.
