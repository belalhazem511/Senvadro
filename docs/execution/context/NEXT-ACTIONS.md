# Next actions - ordered

Status: Revision 0.2 | Updated: 2026-12-17 | Writers: integration owner only (Revision 0.2 applied by the planner session under explicit owner instruction; integration owner to countersign)
Do not start any action that requires an unaccepted gate.

## Design-First workflow (owner decision, 2026-12-17; Phase 00.2 Batch 3 paused, batches 1-2 preserved)

1. **Design work / owner** - steps 1-7: creative direction research; high-fidelity visual concepts; owner selection and approval; complete UI/UX screen designs; Figma design system and interactive prototype; cinematic motion storyboard and scene specifications; independent design review.
2. **Planner** - resume Phase 00.2 Batch 3 (brand identity and premium UI/UX confirmation, cinematic animations and interactive 3D, technical architecture and technology stack) ONLY after the owner supplies approved visual designs and Figma references; use those artifacts as the input.
3. **Planner** - consolidation pass per decision pack section 2.9: ARCHITECTURE, DATABASE, API-CONTRACTS, SECURITY, ANALYTICS-PRIVACY, new authentication/analytics TDRs, TASK-GRAPH additions for dashboard modules, acceptance criteria - after Batch 3 decisions (step 9 of the workflow).
4. **Human owner** - review the Phase Zero pack, Phase 00.1 report and Phase 00.2 decision pack; accept or reject gates A-H and TDR-001...TDR-011 in `APPROVAL-GATES.md` and `decisions/INDEX.md` (record date, revision, evidence); answer remaining BLK-03 items (hosting, privacy owner, retention, providers).
5. **Human owner** - authorize the Git baseline (`git init`, `.gitignore` final check, initial commit) exactly as ordered in `docs/execution/APPROVAL-GATES.md`.
6. **Planner** - run `/plan T001` only after steps 4-5; write the plan and a checkpoint `checkpoints/T001--planner.md`; stop for approval.
7. **Integration owner** - after plan approval, move T001 to READY/PLANNED in `docs/execution/LEDGER.md` (sole writer) and create `.worktrees/T001-builder-a` per `docs/execution/AGENT-WORKFLOW.md`.
8. **Builder A / Builder B** - implement in separate worktrees per handoff; **Judge** - review the exact candidate SHA in a detached worktree, write findings to `evidence/` and `checkpoints/<ID>--judge.md`, never edit source; **Finalizer** - verify closure, synchronize documentation, update the ledger, request human merge approval. (Three-agent implementation = step 10 of the workflow.)
9. **Integration owner** - re-run continuity smoke tests blocked on a repository (BLK-06); refresh `docs/execution/context/CURRENT-STATE.md`, which is stale after Revision 0.2 of `PROJECT-STATE.md`.

## Standing rules
One task, one owner, one worktree, one checkpoint writer. Checkpoint before milestones and before ending a session. Mark missing evidence NOT RUN. Never invent prices, proof, clients, metrics or brand specifications. Implementation, framework initialization and dependency installation remain blocked until gates are accepted and the workflow above reaches step 9.
