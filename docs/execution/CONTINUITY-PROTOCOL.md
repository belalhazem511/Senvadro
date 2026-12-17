# Continuity protocol — checkpoints, handoffs and recovery

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-17

## Purpose
No critical project state may exist only in conversation history. The repository is the primary source of project knowledge. This file defines where each kind of state lives, who may write it, and how any agent resumes work after a context limit, quota exhaustion, compaction, agent failure, terminal closure, machine restart, model change or ownership transfer.

## Authoritative sources — one home per fact
Checkpoints and handoffs **reference** these files; they never restate their full contents.

| Information | Authoritative file | Sole writer |
|---|---|---|
| Task status | `docs/execution/LEDGER.md` | integration owner (finalizer) |
| Approval gate state | `docs/execution/APPROVAL-GATES.md` | human owner |
| Task requirements, acceptance, proposed ownership | `tasks/<TASK-ID>.md` | planner proposes, owner approves |
| Dependencies and scheduling rules | `docs/execution/TASK-GRAPH.md` | planner proposes, owner approves |
| Technical decisions | `docs/decisions/TDR-*.md`, `docs/decisions/INDEX.md` | owner accepts; planner drafts |
| Path ownership rules and clarifications | `docs/execution/FILE-OWNERSHIP.md` | integration owner |
| Workflow and worktree strategy | `docs/execution/AGENT-WORKFLOW.md` | integration owner |
| Continuity process (this file) | `docs/execution/CONTINUITY-PROTOCOL.md` | integration owner |
| Durable project identity and phase state | `docs/execution/PROJECT-STATE.md` | integration owner |
| Live operational snapshot | `docs/execution/context/CURRENT-STATE.md` | integration owner |
| Ordered next actions | `docs/execution/context/NEXT-ACTIONS.md` | integration owner |
| Open blockers | `docs/execution/context/BLOCKERS.md` | integration owner |
| Per-task working state | `docs/execution/context/checkpoints/<ID>--<role>.md` | the owning role only |
| Role transfer record | `docs/execution/context/handoffs/<role>.md` | that role only |
| Requirement coverage | `docs/product/REQUIREMENTS-TRACEABILITY.md` | planner |
| Skill selection | `.opencode/SKILL-ROUTER.md` | integration owner |

If a fact appears in two files, the authoritative file above wins and the other copy is corrected or removed.

## Workspace and single-writer rules
- One worktree per active task at `.worktrees/<TASK-ID>-<role>` inside the canonical repository; each OpenCode instance is launched with its working directory set to that workspace. See `docs/execution/AGENT-WORKFLOW.md`.
- Every checkpoint and handoff file has exactly one writer:

| Path | Sole writer |
|---|---|
| `checkpoints/<ID>--builder-a.md` | builder-a |
| `checkpoints/<ID>--builder-b.md` | builder-b |
| `checkpoints/<ID>--judge.md` | judge |
| `checkpoints/<ID>--planner.md` | planner |
| `checkpoints/<ID>--finalizer.md` | finalizer |
| `handoffs/<role>.md` | that role |
| `context/CURRENT-STATE.md`, `context/NEXT-ACTIONS.md`, `context/BLOCKERS.md` | integration owner |
| `LEDGER.md` | integration owner |

- Never two roles write the same file concurrently. Builders write checkpoints inside their own worktree so the file travels with the task branch.
- A role that cannot write under its permissions emits the checkpoint or handoff as structured Markdown output in chat; the integration owner persists it verbatim and records who authored it.
- Read-only roles never modify source. Report paths only.

## Checkpoint triggers
Create or refresh a checkpoint: before starting an authorized task; after planning; after a meaningful implementation milestone; after significant file changes; after validation runs; after receiving review findings; before compaction when it is observable; before changing models or ending a session; on encountering a blocker; before transferring ownership.

Do not wait for an exhausted context window. A hard interruption may prevent a final checkpoint, so every earlier checkpoint must already be sufficient for recovery.

## Required fields
Use `docs/templates/CHECKPOINT-TEMPLATE.md`. Mandatory: task ID, role, session ID when available, timestamp, phase, approved objective, branch and worktree, base/current commit SHA or explicit `UNAVAILABLE`, changed files, uncommitted changes, completed steps, unfinished steps, specification paths, decision IDs, commands with exit codes, test results, review findings, known defects, blockers, exact next action, required approvals, skills to reload.

Never fabricate a SHA, command output, test result or runtime evidence. Before Git initialization record all Git fields as `UNAVAILABLE — repository not initialized`. Never include secrets, tokens, credentials or customer data.

## Context budget
Load only, in order: (1) `AGENTS.md`, (2) current project state (`PROJECT-STATE.md`, `context/CURRENT-STATE.md`), (3) the task contract, (4) the most recent relevant checkpoint and handoff, (5) applicable TDRs, (6) referenced source files, (7) required local skills.

Do not read the repository repeatedly, do not load all 44 skills, and prefer targeted search and ranged reads. When context usage is observable, checkpoint before the limit while budget remains for validation and handoff. When it is not observable, checkpoint at milestones and report milestone-based checkpoints instead of an invented token count.

`opencode.jsonc` sets `compaction.auto: true`. Compaction is supplementary: it preserves the conversation, not the project. Repository checkpoints remain the recovery mechanism.

## Handoff
When transferring a task: persist the latest checkpoint; record unfinished changes; name the exact owner and workspace; record blocking review findings; record the next executable step; stop work in the previous session; require the receiving agent to acknowledge; verify actual workspace state before continuing. Full steps: `docs/templates/HANDOFF-TEMPLATE.md` and `.opencode/skills/session-recovery/SKILL.md`.

Duplicate ownership and concurrent execution of one task are forbidden. The receiving agent acknowledges by writing its own checkpoint that cites the handoff path.

## Session recovery
A replacement agent reads `AGENTS.md`, identifies its role, reads `LEDGER.md`, the task contract, the latest handoff and checkpoint, verifies branch/worktree and actual file state, inspects Git status and diff when Git exists, lists discrepancies, reloads only necessary skills and resumes at the first incomplete authorized step.

Actual repository state outranks stale checkpoint claims. Never repeat a completed step automatically, never discard uncommitted changes, never reset a branch or delete a worktree to simplify recovery, and never declare a task complete from another agent's summary — revalidate critical evidence.

## Prohibitions
No automatic bypass of provider limits, security policies or human approvals. No secrets in checkpoints. No fabrication of evidence. No second writer for a shared file. No application implementation while `docs/execution/APPROVAL-GATES.md` keeps the relevant gate unaccepted.

## Reference basis
Original SENVADRO continuity design for Phase 00.1; OpenCode V2 configuration schema for `compaction` and permission rule ordering.
