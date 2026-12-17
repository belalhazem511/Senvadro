# TDR-010 — Agent isolation and review

Status: Owner accepted (2026-12-17) | Revision: 0.2 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT per independent Judge TDR review; record baseline commit before worktree use and run BLK-06 smoke tests on the real repository as Gate F evidence.

## Context and drivers
No overlapping edits, independent evidence, least privilege. Project vision and PRD are authoritative. Phase 00.1 audit finding C1: the earlier workflow draft placed worktrees as siblings (`../SENVADRO-A`), which every agent's `external_directory: deny` rule blocks — the documented model could not execute.

## Alternatives considered
Single worktree (rejected: two builders would share one tree); sibling worktrees outside the repository (rejected: requires an `external_directory` exception, weakening least privilege); in-tree worktrees at `.worktrees/<TASK-ID>-<role>` (chosen); isolated containers (deferred: cost/complexity not justified while permissions and path ownership already isolate untrusted changes).

## Proposed outcome (not accepted)
**Design C — in-tree worktrees:** one worktree per active task at `.worktrees/<TASK-ID>-<role>` inside the canonical repository; `.worktrees/` is git-ignored; each OpenCode instance launches with its working directory set to that workspace, so all reads/edits stay inside the Location boundary and no `external_directory` exception is ever granted. Builders own task worktrees, the judge reviews in a detached worktree (`.worktrees/<TASK-ID>-judge`), and Git's own single-checkout-per-branch rule plus `external_directory: deny` enforce one writer per tree. Recorded in `AGENT-WORKFLOW.md`, `FILE-OWNERSHIP.md`, `INTEGRATION-STRATEGY.md`.

## Verification evidence (Phase 00.1, isolated temporary fixture — not the project repository)
- `git worktree add .worktrees/<id>` from a nested directory → exit 0; tracked files present; `git status` in the main tree clean because `.worktrees/` is ignored → exit 0.
- `opencode debug config` executed from a worktree cwd discovers the project `opencode.jsonc` (default_agent and permissions observed) → config discovery works per-workspace.
- Duplicate checkout of the same branch in a second worktree → rejected by Git, exit 128.
- Detached judge worktree at a fixed SHA → exit 0.
- Fixture cleanup: the temp fixture lives under the approved temp directory; project data was never written there.

## Consequences
Affected tasks: T001,T018. Trade-offs: worktree paths are longer; a worktree directory appears inside the repository (mitigated by `.gitignore`); Git refuses two worktrees on one branch (desired). Version/contract changes: none to application contracts; workflow documents updated. Rejected alternatives recorded above. No silent implementation before acceptance.

## Confirmation
Smoke test permission config and worktree/branch identities; judge cannot edit source. Owner to record: chosen option (Design C), date, evidence and signature here before marking Accepted. Status deliberately remains Proposed until the owner signs.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, or measurable quality regression.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) — guidance, not copied content.
