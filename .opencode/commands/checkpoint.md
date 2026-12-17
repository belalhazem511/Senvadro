---
description: Create or refresh a checkpoint for the current task
---

Run as the current role; file permissions enforce sole-writer ownership. Load context-management. For task $ARGUMENTS (or the active task), copy docs/templates/CHECKPOINT-TEMPLATE.md to docs/execution/context/checkpoints/<TASK-ID>--<role>.md and fill every field from observed state only: Git fields `UNAVAILABLE — repository not initialized` until a baseline exists, unobserved results `NOT RUN` with reason. If the write path is denied for this role, emit the checkpoint as structured output for the integration owner to persist verbatim. Never fabricate SHAs, test results or commands; never include secrets.
