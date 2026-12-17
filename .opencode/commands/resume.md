---
description: Assess and resume an interrupted task from repository state
agent: planner
---

Load session-recovery and context-management. For task $ARGUMENTS read AGENTS.md, LEDGER.md, the task contract, the latest handoff and checkpoint; verify actual worktree/branch/file state (Git metadata `UNAVAILABLE — repository not initialized` until a baseline exists); list checkpoint-versus-reality discrepancies; reload only needed skills; identify the first incomplete authorized step and the exact owner. Produce a recovery report only — no source edits, no repeated completed steps, no discarded uncommitted changes, no branch reset or worktree deletion. If another role owns the task or a gate is unaccepted, report BLOCKED.
