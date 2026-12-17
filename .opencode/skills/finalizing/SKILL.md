---
name: finalizing
description: Verify review closure and prepare a truthful merge/release handoff without bypassing human approval.
---

# Finalizing

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Check candidate and integrated SHA, task acceptance, judge verdict and all finding dispositions. Require new evidence after fixes or rebases; do not reuse a stale approval. Confirm the recovery state is accurate: latest checkpoint and handoff exist, cite real SHAs (or `UNAVAILABLE`) and list no unresolved discrepancies.
2. Run the agreed integrated checks from a clean isolated environment: static checks, unit/integration, critical E2E, build, visual and security/performance checks as applicable. Note commands not run and why.
3. Compare final diff with plan and ownership. Verify no credentials, customer PII, temporary logs, unreviewed packages, unexpected generated files or unapproved copy.
4. Ensure docs, requirements traceability, API contracts, tests and task evidence match behavior. Accepted decisions are append-only or superseded by a new record, not silently rewritten.
5. Prepare final report with accepted evidence, residual risks, rollback and release prerequisites. Checkpoint (`/checkpoint`) immediately before the ledger update. The integration owner alone updates canonical LEDGER; builders write their own evidence.
6. Request owner approval for merge/release. A green build is not a deployment instruction. If any gate fails, mark BLOCKED and return the specific finding to its owner.

## Required output
Finalization handoff with exact SHA, verdict, validation matrix, evidence, residual risks and approval request.

## Acceptance / stop conditions
No unresolved blocker; integration checks current; no automatic merge/push/release. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
