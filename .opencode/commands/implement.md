---
description: Implement approved task (builders only)
---

Authorized roles: builder-a and builder-b only — any other agent stops immediately (source edit is permission-denied for planner, judge and finalizer). Load implementation, planning and context-management. For task $ARGUMENTS confirm role, assigned worktree `.worktrees/<TASK-ID>-<role>`, accepted gates, approved plan, ownership and prerequisite SHAs; checkpoint before the first edit; stop if any is absent. Execute only approved scope, checkpoint after milestones, then hand off evidence via /handoff.
