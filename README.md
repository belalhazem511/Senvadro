# SENVADRO — Agentic engineering blueprint

**Build. Scale. Innovate.** A cinematic website for software development, custom systems, frontend/backend, web, mobile, AI, data and outsourcing, with portfolio and self-service indicative quotation/request journey.

## Start here
This is a populated **Phase Zero planning pack**, not a runnable website. All application source placeholders are intentionally empty. No framework installed, no tests run, no production prices or client proof invented. The brand raster is a reference only. The owner must approve the draft specs and open decisions before implementation.

1. Review `docs/product/VISION.md`, `PRD.md`, `QUOTATION-SPEC.md` and `docs/discovery/STAKEHOLDER-QUESTIONS.md`.
2. Review brand/design/motion specs and approve original assets/Figma keyframes. Review TDRs and choose stack, lead provider, pricing and data policy.
3. Follow `docs/execution/APPROVAL-GATES.md`; approve all gates. Use `.opencode/SKILL-ROUTER.md` and local skills as needed. External references are optional human research.
4. Verify `opencode --version`; starter config targets V2 and must be smoke-tested. If V1, use official migration/legacy configuration. Start planner with `/plan T001` only after approval. Do not run builders in same worktree.
5. Follow `docs/execution/AGENT-WORKFLOW.md`, `TASK-GRAPH.md` and `LEDGER.md`. Task IDs are stable; quote tasks T020–T022 precede integration.

## What's inside
- `docs/` original product/brand/motion/architecture/QA/operations specifications and source links.
- `.opencode/` 25 self-contained offline skill procedures, a task-based router, agent roles and commands; no third-party scripts installed.
- `tasks/` dependency-based task contracts; all blocked until approvals.
- `src/`, `assets/`, `content/`, `tests/`, `scripts/`, `.github/`: preserved scaffold; non-executable placeholders pending T001; GitHub workflow placeholders must be populated before enabling CI.

## Reference discipline
See `docs/discovery/REFERENCE-LIBRARY.md`, `SOURCE-MAP.md` and official upstream links. Upstream skills are installed and hash-locked in `skills-lock.json`; verify them offline with `python scripts/skills/install_native.py --verify`. See `docs/discovery/NATIVE-SKILLS-SETUP.md`. Review exact commit and license before enabling use. Business and technical decisions remain proposed, not final.
