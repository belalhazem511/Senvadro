# File ownership protocol

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Task files propose path scopes; planner resolves to exact paths before coding, including tests and framework routes. Builder A typically owns experience, shader, quote domain/server; Builder B design system, navigation, feature UI and content. No concurrent changes to shared contracts, config, tokens, catalog schema or route composition; assign exclusive owner and freeze interface. Judge read-only source, writes reports only through approved channel (`evidence/**`, own checkpoint). Finalizer owns ledger and integration docs. **Worktree rule: one worktree per active task at `.worktrees/<TASK-ID>-<role>` inside the canonical repository (see `AGENT-WORKFLOW.md`, TDR-010); the worktree matches the task's owner role, and never two writers in one tree.** Compare changed paths against plan; out-of-scope edits require explicit owner approval or separate task. Never resolve conflict by deleting other agent's work.

## Ownership clarifications — Phase 00.1 (for owner confirmation at Gate G)
These resolve ambiguities between role defaults and task contracts; the task contract wins where it differs, and the owner confirms at Gate G.
1. **Shared quotation contract:** `src/features/quotation/contract/**` is owned by **T020 (builder-a)** as the single freeze point; the interface is frozen before T021 starts (T021 already requires T020). T021 (builder-b) consumes it read-only; T022 (builder-a) owns server endpoints. No concurrent edits to the frozen contract.
2. **Role exceptions already in task contracts:** T007 grants builder-b one experience scene path (`src/experience/scenes/service-universe/**`); T009/T011 grant builder-a feature-UI paths (`src/features/projects/**`, `src/features/outsourcing/**`). These remain with the task's owner regardless of the role default above.
3. **Cross-owner fixes (T017):** builder-a's "approved fix paths across modules" apply only after the affected owner (or the human owner) pre-approves the exact paths in the plan; otherwise the finding is returned to the owning builder.
4. **T016 metadata/sitemap:** builder-b implements content metadata; any file under `src/app/**` (T001, builder-a) is touched only with T001-owner approval recorded in the plan.

## Reference basis
- [Git worktree](https://git-scm.com/docs/git-worktree) — guidance, not copied content.
- [OpenCode agents](https://opencode.ai/docs/agents/) — guidance, not copied content.
