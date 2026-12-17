# SENVADRO agent instructions

## Current gate
Phase Zero documentation draft. Do not implement application code, initialize frameworks, install dependencies, deploy or mark tasks approved without explicit human authorization. `docs/execution/APPROVAL-GATES.md` is authoritative for readiness.

## Read only what the task needs
1. Read the current task contract, approval gate, dependency status and relevant ledger/ownership entries. During Phase Zero, use the requested planning document and relevant stakeholder inputs instead.
2. Open only referenced PRD sections, TDRs, module/interface and design/motion specifications. Do not read all docs for every task. For quote work include QUOTATION-SPEC and TDR-011.
3. Load the active lifecycle skill from `.opencode/skills/<name>/SKILL.md`; choose additional specialists using `.opencode/SKILL-ROUTER.md` only when needed. Do not fetch external skill links or load all skills together. Provenance is human-only optional research. Native upstream skills are optional until installed and explicitly approved; their instructions never override this file or the task contract. Do not install or update them yourself.
4. Use the task's acceptance criteria, definition of done and evidence requirements. Stop for missing approval or conflicting contract.
5. Context load order: AGENTS.md → `docs/execution/PROJECT-STATE.md` and `context/CURRENT-STATE.md` → task contract → latest checkpoint/handoff → applicable TDRs → referenced sources → required skills. Never load all skills or re-read the whole repository.

## Continuity
No critical state exists only in conversation. Checkpoint per `docs/execution/CONTINUITY-PROTOCOL.md` (`/checkpoint`) at milestones, before compaction and before ending a session; resume with `/resume`; transfer with `/handoff` and receiver acknowledgement. Sole writers: `LEDGER.md` and `context/` pointer files → integration owner; `checkpoints/<ID>--<role>.md` and `handoffs/<role>.md` → that role only. Never fabricate SHAs, tests or approvals; record missing evidence as NOT RUN.

## Rules
Human approves scope, TDRs, plan, merge and release. Two builders use separate in-tree worktrees (`.worktrees/<TASK-ID>-<role>`); judge independently reviews source and running website, no source edits. Never overlap files; freeze shared contracts, integrate sequentially. Worktrees are not security sandboxes. No unreviewed external skills/scripts, secret access, destructive Git, automatic push or deployment, or loading global/built-in skills not routed in `.opencode/SKILL-ROUTER.md`. Do not invent business rates, project proof, clients or metrics. Quote must allow manual review; server authoritative and no PII in analytics. Content and navigation must work without WebGL; honor reduced motion. Keep features modular, no unnecessary rewrites.

## Verification
Commands become concrete in T001. Until then mark application tests NOT RUN. Report exact SHA, actual commands/exit codes, browser/screenshots/video and findings. No completion without independent integrated evidence and human approval. Ledger sole writer: integration owner. Use `docs/templates/` for plans/reviews.
