---
name: documentation-sync
description: Keep specifications, accepted decisions, evidence and execution ledger consistent with verified changes.
---

# Documentation Sync

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Read relevant task, actual diff and review/finalization reports. Identify changed behavior, API/data contracts, component tokens, scene contracts, validation or operations. Distinguish implemented, tested, approved and merely proposed.
2. Map changed requirements to PRD/traceability, architecture/TDR, design/motion, API, testing and operations docs. Update only affected sections and only with approved facts; avoid broad regeneration of unrelated files.
3. For changed technical decisions, propose a new record or mark supersession explicitly; do not erase history. If actual implementation conflicts with approved contract, report blocker instead of editing docs to legitimize it.
4. Keep evidence references exact: task ID, base/candidate/integrated SHA, command/exit status, screenshot/video path and known gaps. No fake results or real PII. Document pending pricing/content/provider inputs.
5. Canonical LEDGER has one designated writer. Builders provide individual handoff/evidence; reviewer reports verdict. Finalization owner updates statuses only according to gates and human approval.
6. Verify local links, task IDs, required fields and consistency between status and evidence. Record docs changed and unresolved decisions; do not imply release occurred if it did not.

## Required output
Document change list, traceability, evidence links and ledger handoff.

## Acceptance / stop conditions
No undocumented contract drift, false completion, broken references or concurrent ledger writes. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
