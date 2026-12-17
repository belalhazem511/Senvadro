# Handoff — judge

- Status: NONE — no active or historical handoff.
- Sole writer: judge (reports only; the integration owner persists a judge report verbatim if judge cannot write).
- Write scope: `evidence/**` and `docs/execution/context/checkpoints/<TASK-ID>--judge.md` only. Source modification remains forbidden by permission, not only by policy.
- Workspace rule: judge reviews in a detached review worktree `.worktrees/<TASK-ID>-judge` or read-only from the canonical tree; never edits a builder worktree.
- Before receiving work: read `AGENTS.md`, `docs/execution/LEDGER.md`, the task contract, the candidate SHA, the latest checkpoint and this file, then verify actual workspace state.
- Template: `docs/templates/HANDOFF-TEMPLATE.md`. Protocol: `docs/execution/CONTINUITY-PROTOCOL.md`.
