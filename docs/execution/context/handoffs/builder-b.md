# Handoff — builder-b

- Status: NONE — no active or historical handoff.
- Sole writer: builder-b (a handoff for a task is written by builder-b only; the integration owner persists it verbatim if builder-b cannot write).
- Workspace rule: builder-b runs in `.worktrees/<TASK-ID>-builder-b` inside the canonical repository; never in the canonical working tree and never in another role's worktree.
- Scope: UI, content, design system, navigation, feature UI and quotation wizard tasks named in `tasks/*.md`.
- Before receiving work: read `AGENTS.md`, `docs/execution/LEDGER.md`, the task contract, the latest checkpoint and this file, then verify actual workspace state.
- Template: `docs/templates/HANDOFF-TEMPLATE.md`. Protocol: `docs/execution/CONTINUITY-PROTOCOL.md`.
