---
name: context-management
description: Create, refresh and budget durable checkpoints so no critical project state exists only in conversation history.
---

# Context Management

## Activation
Use when starting, milestone-advancing, validating, blocking, transferring or ending any authorized task, and before context compaction or a model change. Load with `session-recovery` for handoffs. `AGENTS.md`, approval gates, accepted TDRs and task contracts take precedence. During Phase Zero, specification and workflow work only; never write application code.

## Local procedure
1. Read `docs/execution/CONTINUITY-PROTOCOL.md` for authoritative-source rules and the required field list. Copy `docs/templates/CHECKPOINT-TEMPLATE.md` to `docs/execution/context/checkpoints/<TASK-ID>--<role>.md`; never invent a second format.
2. Write only your role's checkpoint file — sole writer per role. If your permissions deny the path (judge, or a builder outside its worktree), emit the checkpoint as structured Markdown output and ask the integration owner to persist it verbatim, recording authorship.
3. Fill every mandatory field. Git fields are `UNAVAILABLE — repository not initialized` until a baseline exists. Commands, exit codes, test results and SHAs come from actual observation only; otherwise write `NOT RUN` with the reason. Never include secrets, tokens, credentials or customer data.
4. Use progressive disclosure: load `AGENTS.md`, project state, the task contract, the latest checkpoint, applicable TDRs, referenced sources and required skills — nothing more. Never load all 44 skills; prefer targeted search and ranged reads.
5. Checkpoint at every trigger in the protocol: task start, after planning, after meaningful milestones and significant file changes, after validation runs, after review findings, before compaction when observable, before model change or session end, on blockers and before ownership transfer. Do not wait for an exhausted context window.
6. When context usage is observable, checkpoint while budget remains for validation and handoff. When it is not observable, checkpoint at milestones and report milestone-based checkpoints — never claim an exact token count.
7. Keep pointers, not duplicates: cite `LEDGER.md`, `APPROVAL-GATES.md`, task contracts and TDRs instead of copying them. `PROJECT-STATE.md`, `CURRENT-STATE.md`, `NEXT-ACTIONS.md` and `BLOCKERS.md` are integration-owner files; do not edit them from a task role.
8. Refresh `docs/execution/context/CURRENT-STATE.md` only as integration owner, and only after the underlying facts changed in their authoritative files.

## Required output
A complete checkpoint at the prescribed path (or structured output for an authorized writer) with all mandatory fields, truthful `UNAVAILABLE`/`NOT RUN` markers, exact next action, required approvals and skills to reload.

## Acceptance / stop conditions
Stop when the checkpoint is persisted or delivered, and the exact next action is executable by a fresh agent with only repository files. Stop and report BLOCKED if the write would cross ownership boundaries, if evidence would have to be fabricated, or if a required gate is unaccepted. Never mark a gate or ledger row approved from a checkpoint.
