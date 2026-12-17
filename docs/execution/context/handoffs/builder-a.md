# Handoff — builder-a

- Status: NONE — no active or historical handoff.
- Sole writer: builder-a (a handoff for a task is written by builder-a only; the integration owner persists it verbatim if builder-a cannot write).
- Workspace rule: builder-a runs in `.worktrees/<TASK-ID>-builder-a` inside the canonical repository; never in the canonical working tree and never in another role's worktree.
- Scope: creative engine, geometry, motion, quotation domain/server tasks named in `tasks/*.md`.
- Before receiving work: read `AGENTS.md`, `docs/execution/LEDGER.md`, the task contract, the latest checkpoint and this file, then verify actual workspace state.
- Template: `docs/templates/HANDOFF-TEMPLATE.md`. Protocol: `docs/execution/CONTINUITY-PROTOCOL.md`.
