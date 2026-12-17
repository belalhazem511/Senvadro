---
name: git-worktree-isolation
description: Coordinate independent builder worktrees with explicit ownership, stable base and safe integration.
---

# Git Worktree Isolation

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Confirm repository root, current status, approved task IDs, base SHA and dependency commits. Preserve existing uncommitted work; do not reset or clean someone else’s changes.
2. Allocate one task branch/worktree per builder and one disposable review/integration environment. Use unique branch and directory names. Example after approval: git worktree add -b agent/Txxx ../project-Txxx <approved-sha>. Check actual names before running.
3. Freeze shared interface changes in prerequisite tasks or obtain explicit coordination. Record exact owned paths and allowed evidence location; no edits to another worktree, canonical ledger or shared files without integration owner approval.
4. Use isolated test config and synthetic data, no production credentials. Git worktrees share Git objects/config and are not security sandboxes; restrict shell and filesystem separately. Never run unreviewed scripts or destructive git operations.
5. Provide candidate SHA and diff to judge. Integration owner merges approved changes sequentially, reruns integrated tests and sends new head for review. If conflict arises, stop and assign a single owner; never silently pick one version.
6. Keep branches/worktrees until evidence and owner approval are complete. Removal only for confirmed clean worktree with explicit authorization; no automatic push, force push, merge or deployment.

## Required output
Base/head/branch/worktree manifest, ownership and integration evidence.

## Acceptance / stop conditions
No overlapping write paths, no destructive actions or automatic push; independent integrated review. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
