# T021 — Quotation Wizard

Status: Planned — not authorized | Revision: 0.1 | Date: 2026-12-16

## Contract
Status: BLOCKED — Phase Zero approval required. Proposed owner: B. Requirements: FR-04; FR-05; FR-06. Prerequisites: T020, T003, T008.

## Objective and scope
Quote UI, progress, scope, review, request states; shared client contract. Read PRD, ARCHITECTURE, task graph and relevant design/motion/quotation docs; confirm TDRs and exact file list during planning.

## Ownership
Proposed path allocation: src/features/quotation/ui/**, quote route, UI tests. Task-specific tests and evidence directory only. Do not edit other owners' files, shared config/contracts, unrelated features or main; request integration owner approval for boundary changes.

## Plan before edits
Inspect base commit and prerequisites; list exact files and tests, edge cases, failure fallback, dependencies and risks; obtain task approval. Preserve current structure or document justified framework path changes.

## Acceptance criteria
Preselection, edit/back, conditional fields, manual review, mobile/keyboard, retry and failure; mock integration until T022 merged. Verify against approved spec, not just source code.

## Validation and evidence
Run task-relevant unit/contract/browser tests, then established lint/typecheck/build commands as applicable. Capture actual command, exit code, commit, device/viewport, screenshots/video for visible changes, errors and limitations under evidence/T021/. If a command is not configured, mark NOT RUN, not PASS. Judge reviews independently; fix findings in builder worktree, re-review exact commit.

## Completion
No blocking findings; finalizer checks merged integration evidence, synchronizes docs and ledger. Human approval required for merge/release. No work has been performed.

## Reference basis
- [tasks](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md) — guidance, not copied content.
- [ExecPlans](https://github.com/openai/openai-cookbook/blob/main/articles/codex_exec_plans.md) — guidance, not copied content.
- [checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md) — guidance, not copied content.
