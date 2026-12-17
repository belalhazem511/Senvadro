# Reference library and provenance

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

## Source policy
Original SENVADRO text; these links inform structure and engineering. Prior Deep Research observed high adoption for Spec Kit (~155k), OpenCode (~233k), Anthropic skills (~208k), Three.js (~119k), Playwright (~103k), R3F (~34k) and GSAP (~32k) around Dec 16, 2026; approximate prior observations, not independently recounted here. Stars are not skill-specific and do not prove quality. The additional skill repositories were checked by search in this turn. Links to branches are mutable, not pinned commits; verify exact revision/license before installing any upstream source. No upstream skill body, scripts, dependency or asset is bundled verbatim.

| Source | Link | Role |
|---|---|---|
| Spec Kit | [Reference](https://github.com/github/spec-kit) | Engineering/design reference |
| spec | [Reference](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) | Engineering/design reference |
| plan | [Reference](https://github.com/github/spec-kit/blob/main/templates/plan-template.md) | Engineering/design reference |
| tasks | [Reference](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md) | Engineering/design reference |
| checklist | [Reference](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md) | Engineering/design reference |
| ExecPlans | [Reference](https://github.com/openai/openai-cookbook/blob/main/articles/codex_exec_plans.md) | Engineering/design reference |
| AGENTS | [Reference](https://github.com/agentsmd/agents.md) | Engineering/design reference |
| OpenCode agents | [Reference](https://opencode.ai/docs/agents/) | Engineering/design reference |
| OpenCode skills | [Reference](https://opencode.ai/docs/skills/) | Engineering/design reference |
| OpenCode permissions | [Reference](https://opencode.ai/docs/permissions/) | Engineering/design reference |
| OpenCode commands | [Reference](https://opencode.ai/docs/commands/) | Engineering/design reference |
| OpenCode source | [Reference](https://github.com/anomalyco/opencode) | Engineering/design reference |
| Agent Skills | [Reference](https://agentskills.io/specification) | Engineering/design reference |
| Anthropic skills | [Reference](https://github.com/anthropics/skills) | Engineering/design reference |
| MADR | [Reference](https://github.com/adr/madr/blob/develop/template/adr-template.md) | Engineering/design reference |
| arc42 | [Reference](https://github.com/arc42/arc42-template) | Engineering/design reference |
| C4 | [Reference](https://c4model.com/) | Engineering/design reference |
| Playwright | [Reference](https://github.com/microsoft/playwright) | Engineering/design reference |
| snapshots | [Reference](https://playwright.dev/docs/test-snapshots) | Engineering/design reference |
| a11y testing | [Reference](https://playwright.dev/docs/accessibility-testing) | Engineering/design reference |
| WCAG | [Reference](https://www.w3.org/TR/WCAG22/) | Engineering/design reference |
| OWASP | [Reference](https://cheatsheetseries.owasp.org/) | Engineering/design reference |
| Three.js | [Reference](https://github.com/mrdoob/three.js) | Engineering/design reference |
| R3F | [Reference](https://github.com/pmndrs/react-three-fiber) | Engineering/design reference |
| R3F performance | [Reference](https://r3f.docs.pmnd.rs/advanced/pitfalls) | Engineering/design reference |
| GSAP | [Reference](https://github.com/greensock/GSAP) | Engineering/design reference |
| GSAP docs | [Reference](https://gsap.com/docs/v3/) | Engineering/design reference |
| GSAP license | [Reference](https://gsap.com/standard-license/) | Engineering/design reference |
| Fluent tokens | [Reference](https://github.com/microsoft/fluentui/blob/master/docs/architecture/design-tokens.md) | Engineering/design reference |
| Google SEO | [Reference](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) | Engineering/design reference |
| web vitals | [Reference](https://web.dev/articles/vitals) | Engineering/design reference |
| Lighthouse | [Reference](https://github.com/GoogleChrome/lighthouse) | Engineering/design reference |
| GrowthBook | [Reference](https://github.com/growthbook/growthbook) | Engineering/design reference |
| Runbook | [Reference](https://github.com/SkeltonThatcher/run-book-template) | Engineering/design reference |
| PagerDuty | [Reference](https://github.com/PagerDuty/incident-response-docs) | Engineering/design reference |
| Superpowers | [Reference](https://github.com/obra/superpowers) | Engineering/design reference |
| writing plans | [Reference](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md) | Engineering/design reference |
| execution | [Reference](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md) | Engineering/design reference |
| UI UX Pro Max | [Reference](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Engineering/design reference |
| UI UX skill | [Reference](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md) | Engineering/design reference |
| Vercel skills | [Reference](https://github.com/vercel-labs/agent-skills) | Engineering/design reference |
| React skill | [Reference](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | Engineering/design reference |
| Astro | [Reference](https://docs.astro.build/) | Engineering/design reference |
| Next | [Reference](https://nextjs.org/docs) | Engineering/design reference |
| GitHub PR | [Reference](https://docs.github.com/en/pull-requests) | Engineering/design reference |
| Git worktree | [Reference](https://git-scm.com/docs/git-worktree) | Engineering/design reference |
| OpenAPI | [Reference](https://spec.openapis.org/oas/latest.html) | Engineering/design reference |
| divulgacion.trioeclipses.es | [Reference](https://divulgacion.trioeclipses.es/) | Observed reference site (shallow inspection only: GSAP + ScrollTrigger in inspected chunks; no three.js/WebGL fingerprint found; lazy chunks not fully enumerated; do not upgrade to a fact) |

## Licensing
MIT/Apache upstreams require applicable notices when redistributing their actual content. arc42/OWASP documentation has share-alike terms; GSAP has its own standard license. Anthropic skill licenses vary. This pack contains original instructions, not a vendored installation. Verify per-file license and commit before copying, and quarantine community instructions until reviewed. Do not auto-install scripts or MCP servers. Record URL, revision, checked date, license, reviewer and purpose in a future dependency/source review.

## Reference basis
Original project proposal from the owner brief and prior planning discussion.
