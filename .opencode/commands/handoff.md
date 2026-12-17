---
description: Persist a task handoff and record ownership transfer
agent: finalizer
---

Load session-recovery. For task $ARGUMENTS require the transferring role's latest checkpoint and structured handoff output; persist them verbatim to docs/execution/context/handoffs/<role>.md and docs/execution/context/checkpoints/<TASK-ID>--<role>.md, recording the author role and timestamp. Confirm: unfinished changes recorded, exact receiving owner and workspace named, blocking findings listed, next executable step stated, previous session stopped. Require the receiving agent's acknowledgement checkpoint before work continues. Never change LEDGER.md ownership without the transfer evidence, never approve gates on the owner's behalf, and never allow two roles to hold one task concurrently.
