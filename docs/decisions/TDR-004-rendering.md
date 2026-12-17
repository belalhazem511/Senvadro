# TDR-004 - Rendering strategy

Status: Owner accepted with conditions (2026-12-17) | Revision 0.2 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT WITH CONDITIONS per independent Judge TDR review; conditions recorded in docs/decisions/INDEX.md.

## Context and drivers
Content first, responsive fallback, progressive enhancement. Project vision and PRD are authoritative. Revision 0.2: the eight-scene cinematic homepage (docs/design/DESIGN-SYNTHESIS.md) requires a shared rendering experience for connected scenes instead of one continuously running canvas per section, plus shared-element transitions between scenes and the gallery.

## Alternatives considered
Static/SSR plus isolated interactive islands (still preferred for content pages); full SPA (rejected: SEO and initial content rendering); fully client WebGL (rejected: usability, SEO, accessibility); one persistent full-page WebGL canvas behind all content (rejected for v1: highest risk to accessibility, SEO and failure handling - only a connected-scenes shared renderer within the experience layer, never behind the quotation wizard, dashboard or legal content). Compare cost, complexity, operational risks, user impact and reversibility.

## Proposed outcome (not accepted)
Server-rendered and statically generated public pages with meaningful HTML; interactive islands hydrate on demand (quotation wizard as DOM island; 3D experience as an asynchronously loaded shared renderer serving connected scenes with scene lifecycle and offscreen suspension); DOM owns content and navigation so no content depends on frame callbacks; poster or lightweight motion fallback on WebGL failure, low-capability devices and reduced motion; the admin section renders server-side behind authentication with no WebGL. Route content, headings, links and metadata render without WebGL.

## Consequences
Affected tasks: T001, T005, POC-01 to POC-05, T006 onward. Record trade-offs, version/contract changes, and any rejected alternatives when owner signs off. No silent implementation before acceptance.

## Confirmation
No-JS reading path, poster on WebGL failure and context loss, stable layout and dimensions (no hydration mismatch or layout shift), SEO crawl of all public routes, shared-renderer performance measured in POC. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, or measurable quality regression.

## Research integration note (2026-12-17)
Cross-document View Transitions are Baseline as of December 2026 (same-origin required) and are directly relevant to Scene 03 gallery -> case study; GSAP Flip is verified present in the GSAP distribution as a fallback. Shared-canvas options with verified mechanisms include drei <View> (gl.scissor, R3F >8.1.0 requirement) and a single continuous world camera rig; the storyboard title "Eight scenes, one moving camera" argues for the latter. WebGPU is not Baseline per MDN, supporting the WebGL baseline.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
- [Astro](https://docs.astro.build/) - guidance, not copied content.
- [Next](https://nextjs.org/docs) - guidance, not copied content.
- [R3F performance](https://r3f.docs.pmnd.rs/advanced/pitfalls) - guidance, not copied content.
