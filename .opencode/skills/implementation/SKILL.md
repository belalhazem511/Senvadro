---
name: implementation
description: Implement an approved vertical slice within owned paths, preserving contracts and producing test evidence.
---

# Implementation

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Confirm approved plan, task, worktree branch and base SHA. Check git status; preserve pre-existing work. Verify prerequisite commits are present and shared contracts have not drifted. Create or refresh your checkpoint (`/checkpoint`) before the first edit.
2. Load at most the specialist skills needed for the task. Establish a baseline with relevant existing checks. If a baseline fails, document whether the failure predates the task; do not hide it.
3. Implement the smallest end-to-end behavior first, then error/loading/empty/disabled states. Keep business logic outside presentation, pure calculation outside IO, and 3D state outside business state. Reuse approved tokens/components.
4. Prefer existing dependencies and APIs. Introduce new packages, migrations, global tokens or shared types only with approval. Do not expose keys, real customer data or unapproved claims; use synthetic test fixtures.
5. Add targeted tests with the change. For UI, open the running page at agreed desktop/mobile widths; exercise keyboard, touch, reduced motion and errors. For quotation, verify server-authoritative results, manual-price and retry cases.
6. Run task-specific checks and inspect the actual diff for scope creep. Record commands, exit codes and output excerpts, screenshots/video when applicable, exact SHA and unresolved issues. Send evidence to judge, never self-approve or push.

## Required output
Candidate diff and review handoff, with requirement-to-test mapping and evidence.

## Acceptance / stop conditions
Approved scope only; tests genuine; no fabricated success; no merge or deploy. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
