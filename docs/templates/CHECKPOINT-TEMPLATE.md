# Checkpoint template

Copy to `docs/execution/context/checkpoints/<TASK-ID>--<role>.md`. One writer: the owning role. Never fabricate a field; write `UNAVAILABLE` or `NOT RUN` instead.

```markdown
# Checkpoint — <TASK-ID> — <role>

- Task ID: <T0xx or PHASE-xx.x>
- Role: <builder-a | builder-b | judge | planner | finalizer>
- Session: <session id when available, else UNAVAILABLE>
- Timestamp: <ISO date and time, local>
- Phase: <planning | implementing | reviewing | finalizing | blocked | handoff>
- Approved objective: <one sentence, cite the task contract>
- Workspace: <absolute worktree path, or canonical repository path>
- Branch: <name, or UNAVAILABLE — repository not initialized>
- Base commit SHA: <sha, or UNAVAILABLE — repository not initialized>
- Current commit SHA: <sha, or UNAVAILABLE — repository not initialized>
- Model in use: <provider/model, or unknown>

## Changed files
- <path> — <why>

## Uncommitted changes
- <path and state, or NONE>

## Completed steps
1. <step with evidence>

## Unfinished steps
1. <step>

## Specifications read
- <path>

## Decisions applied
- <TDR id and state>

## Commands and exit codes
- `<command>` → exit <n>, <one-line result>

## Test results
- <suite or NOT RUN — reason>

## Review findings
- <severity, file/line, status, or NONE>

## Known defects
- <or NONE>

## Blockers
- <BLK id or NONE>

## Exact next action
- <single executable step>

## Required approvals
- <gate/owner decision, or NONE>

## Skills to reload
- <skill id, or none>
```

Rules: cite authoritative files instead of copying them; no secrets or customer data; refresh after every milestone, validation run, review finding and before compaction or session end.
