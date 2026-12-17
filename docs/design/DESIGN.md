# UI design specification

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

## Layout
Desktop max content width proposed 1440px, 12-column grid, fluid side gutters 24–80px; tablet 8 and phone 4 columns. Use fluid type via clamp after review. Propose display 72–112px desktop / 40–56px phone, body 16–18px, captions 12–14px; actual fonts licensed and tested. Keep readable line lengths ~55–75 characters. Use visual scale contrast, negative space and fewer stronger sections.

## Homepage hierarchy
Navigation/quote CTA; hero; expertise; selected work; approach; outsourcing; about summary and closing CTA. Consolidate about into approach if content thin. Service and work pages are distinct; quote is a focused non-cinematic flow. Main content is HTML, never canvas-only. Design error/empty/loading states, not just ideal frames.

## Review
Check 360, 390, 768, 1024, 1440 widths, long titles, text zoom and keyboard. Compare to signed-off frames, not a copied reference. Approve typography, imagery and quote UI before implementation.

## Reference basis
- [UI UX skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md) — guidance, not copied content.
- [Fluent tokens](https://github.com/microsoft/fluentui/blob/master/docs/architecture/design-tokens.md) — guidance, not copied content.
