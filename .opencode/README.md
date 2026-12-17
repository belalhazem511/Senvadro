# OpenCode local skill and agent registry

All 25 skill packages have an independent, populated `skills/<name>/SKILL.md` with frontmatter, activation, actionable procedure, output and stop conditions. They contain no external URLs or remote loading instructions. `SKILL-ROUTER.md` gives task-specific selection; load only the active lifecycle skill and necessary specialists.

The four core phases are planning, implementation, code-review and finalizing. The other 21 skills cover visual design, frontend, architecture, cinematic motion, 3D, quotation, QA, security, performance and integration. These are original locally authored adaptations, not full upstream distributions. Human-only provenance is in `docs/discovery/SKILL-PROVENANCE.md`; do not read it during routine activation.

Existing agents, commands and configuration remain unchanged. Verify your installed OpenCode version and role permissions before use. The config was only syntax-checked, not runtime-tested. Worktrees are not security sandboxes. Phase Zero is documentation-only until owner approval.
