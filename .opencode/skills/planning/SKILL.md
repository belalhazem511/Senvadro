---
name: planning
description: Plan one approved task before implementation; define boundaries, dependencies, acceptance and verification.
---

# Planning

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Read the task, approval gates and only the requirement/TDR sections it references. Record the current base SHA, task status and dependency evidence. Phase Zero permits specification work only; a task marked READY still requires the applicable human gate.
2. Inspect existing modules, interfaces and test conventions in the assigned scope. Separate observed facts, assumptions and decisions needed. Do not scan the entire repository if the task names sufficient paths.
3. Trace each requirement to an observable outcome. Include happy path, edge cases, failure recovery, accessibility and performance when relevant. For a visual task, define approved frame IDs, viewport sizes and motion keyframes. For a quotation task, include unpriced selections and manual review.
4. Compare viable alternatives using complexity, risk, maintainability and compatibility. Propose a new TDR for a changed architectural contract; do not override an accepted decision.
5. State exact owned paths, files that are read-only, shared interfaces, prerequisites, implementation order, test commands and rollback. Split a task when ownership overlaps or an external dependency is unresolved.
6. Give an execution plan with checkpoints: baseline, smallest working slice, negative tests, integration evidence, independent review. Estimate relative effort/risk, not invented timing. Request explicit approval and stop before application edits.
7. Persist `docs/execution/context/checkpoints/<TASK-ID>--planner.md` from `docs/templates/CHECKPOINT-TEMPLATE.md` (Git fields `UNAVAILABLE — repository not initialized` until a baseline exists), then stop. Planning without a persisted checkpoint is incomplete.

## Required output
Plan with task ID, base SHA, referenced requirements, owned paths, decisions, ordered steps, test matrix, rollback and status PROPOSED or BLOCKED.

## Acceptance / stop conditions
No unknown shared contract; every acceptance criterion testable; no source change; dependency and approval state recorded. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
