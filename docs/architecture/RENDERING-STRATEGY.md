# Rendering and hydration

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17

Prefer build-time generated public pages and meaningful HTML; route content, headings, links, metadata and poster rendered without WebGL. Hydrate quote island when needed and scene asynchronously after critical content. Choose server endpoint runtime compatible with host; do not embed provider secrets at build client side. Use suspense/loading only around optional visuals; retain poster on errors. Stable server/client markup and dimensions avoid hydration mismatch and layout shift. No client-only routing for primary content. Framework is proposed as Next.js 16.5.3 App Router (TDR-003 Rev 0.3, Proposed - not accepted): server components by default, client islands for quote UI and 3D, route handlers per API-CONTRACTS.md. The chosen route/SSG behavior and streaming/suspension patterns are exercised in T001/T005. Host/adapter selection (Vercel or equivalent) and preview behavior, deploy and fallback proof remain to be confirmed under TDR-009 (Proposed) in T005. On low-capability devices render static or reduced tier; if JS disabled provide short alternate contact path and contact info.

## Reference basis
- [Astro](https://docs.astro.build/) — guidance, not copied content.
- [Next](https://nextjs.org/docs) — guidance, not copied content.
- [R3F performance](https://r3f.docs.pmnd.rs/advanced/pitfalls) — guidance, not copied content.
