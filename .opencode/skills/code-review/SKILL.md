---
name: code-review
description: Independently inspect a candidate or integrated change for correctness, regressions, security, design and maintainability.
---

# Code Review

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Obtain approved task, base SHA, candidate SHA, acceptance criteria and evidence. Review exact diff (including deletions, configuration and generated assets). Inspect surrounding contracts only where necessary. Checkpoint before and after the review; write findings only to `evidence/**` or your own checkpoint.
2. Evaluate behavior before style: incorrect data, missed edge cases, stale state, race conditions, validation, permissions, failure recovery and backwards compatibility. Check whether claimed results are actually demonstrated.
3. Verify architecture: import boundaries, client/server separation, ownership, no duplicate functionality or dependencies without decision. For quotation, recalculate representative cases from approved rules and attempt invalid/duplicate requests in test environment.
4. Independently run agreed checks on isolated candidate/integration environment. Review browser behavior for UI and motion; capture keyframes, mobile and reduced-motion states. Never use production secrets/data.
5. Classify findings: BLOCKER (unsafe or prevents release), HIGH (material correctness or requirement failure), MEDIUM (important but nonblocking only if owner accepts), LOW (minor). Each finding includes file/line or route/state, reproduction, expected/actual, violated criterion and suggested outcome.
6. Report findings first, then evidence and verdict. Do not edit source; do not treat an author's tests as independent proof. Re-review the new exact SHA after fixes and check integrated head separately.

## Required output
Review report with findings, command results, coverage gaps and VERIFIED / CHANGES_REQUESTED / BLOCKED verdict.

## Acceptance / stop conditions
No source edits; exact SHA verified; unresolved blockers/high findings prevent readiness. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
