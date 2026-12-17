# Three-terminal launch procedure and ownership

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Extends docs/execution/AGENT-WORKFLOW.md and TDR-010 (in-tree worktrees) with the owner-approved three-session split (brief section 13). Four-skill lifecycle preserved: Planning -> Implementation -> Code Review -> Finalizing, using the installed native skills only; no duplicate skill downloads, no loading every skill at once.
Revision 0.2: launch commands verified against the installed OpenCode V2 CLI on 2026-12-17 (opencode --version = v2.5.1; opencode api get /api/info returned version 2.5.1 with a healthy shared service). Syntax source: https://opencode.ai/docs/cli (V2).

## Roles
- Terminal A - Creative Engineering and Core Systems Builder: shared rendering architecture, 3D scenes, shaders, camera choreography, animation engine, asset optimization; in later task groups, backend domain logic and contracts (quotation engine, request API, auth/domain services).
- Terminal B - Product Experience Builder: design system, responsive layouts, public website components, navigation, project gallery UI, service interfaces, quotation UX; in later task groups, CMS and dashboard UI.
- Terminal C - Independent Judge: reviews design fidelity against the V4/V5 synthesis (FIGMA-MAP.md), architecture, code quality, motion quality, functional correctness, accessibility, security, performance, responsive behavior and test evidence. Judge never silently fixes implementation files and never approves incomplete tasks; returns findings with evidence and sends failed tasks back to the assigned builder. Judge writes only to evidence/** and checkpoints/<ID>--judge.md.

## Launch procedure (exact order)
1. Preconditions: owner accepts gates A-H and the consolidated package; Git baseline authorized and initial commit exists (BLK-01/02); batch 3 + consolidation specs approved; POC approval decision recorded.
2. Integration owner: verify repository state (git status clean, rev-parse HEAD), opencode --version against configuration (expected v2.5.1 or the then-current approved version), opencode api get /api/info healthy, and skills-lock verification.
3. Integration owner: create worktrees per task at .worktrees/<TASK-ID>-<role> (TDR-010); assign file ownership from FILE-OWNERSHIP.md with exact paths per task; freeze shared contracts (tokens, route composition, API contracts) before parallelization.
4. Launch Terminal A and Terminal B as independent OpenCode sessions, each opened in its own worktree directory, loading only its routed skills (implementation skills for builders; one skill at a time). Verified V2 syntax, one command per terminal:
   - Terminal A: opencode B:\SENVADRO\SENVADRO\.worktrees\<TASK-ID>-builderA
   - Terminal B: opencode B:\SENVADRO\SENVADRO\.worktrees\<TASK-ID>-builderB
   - Terminal C: opencode B:\SENVADRO\SENVADRO\.worktrees\<TASK-ID>-judge
   (Passing a directory argument is the documented V2 way to work in a different project; alternatively cd into the worktree first. Non-interactive submission is opencode run "prompt" - use only for scripted checks, not for builder sessions. Sessions share one background service; use opencode --standalone only if diagnosing service issues.)
5. Builders execute cubes: Plan -> Implement -> Review (self) -> Fix -> Verify -> Finalize, checkpointing before stopping; no cross-tree edits; no shared-file edits without the frozen interface.
6. Integration owner: after each builder finalizes, create the Judge review worktree (detached) at .worktrees/<TASK-ID>-judge and hand Terminal C the exact candidate SHA plus the task contract and FIGMA-MAP rows.
7. Terminal C: independent review (source + running preview), writes evidence and checkpoint; pass returns to finalizer, fail returns to the owning builder with findings.
8. Finalizer (integration terminal): only after findings resolved - verify closure, synchronize documentation, update LEDGER.md (sole writer), request human merge approval. No automatic push or deployment.
9. Integration sequence: merge reviewed changes one task at a time, re-running the Judge on the integrated result before the next merge; two builders never edit the same file concurrently - dependencies from TASK-GRAPH.md define what runs in parallel.

## Isolation and safety
Prefer the verified in-tree worktree strategy; never two writers in one tree; worktrees are not security sandboxes - least-privilege permissions still apply. File ownership conflicts are resolved by the planner before work starts, not during edits. No builder commits to main; no reviewer edits source; no agent marks a task complete without evidence. The project opencode.jsonc (V2 schema) already denies git push, external_directory and unapproved skills/edit/webfetch; keep it that way.

## Prerequisites not yet met (honest state)
Gates all Draft, no Git repository, POC not approved, consolidation package awaiting owner sign-off - therefore no terminal may be launched yet. This document defines the procedure to execute once the owner approves. Verified 2026-12-17: OpenCode v2.5.1 installed and service healthy; command syntax current.

## Reference basis
- https://opencode.ai/docs/cli - V2 CLI syntax (verified 2026-12-17).
- docs/execution/AGENT-WORKFLOW.md; docs/decisions/TDR-010; docs/execution/FILE-OWNERSHIP.md; docs/execution/TASK-GRAPH.md.
