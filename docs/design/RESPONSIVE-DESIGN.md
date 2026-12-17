# Responsive layout

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: measured values from the inspected V5 frames (1440/1920/768/390) and the developer handoff grid annotation replace the earlier proposals. Source: docs/design/FIGMA-MAP.md Rev 0.2 sections 2.3 and 4 row 1.

## Measured grid (binding)
| Breakpoint | Columns | Margins | Gutter |
|---|---|---|---|
| 1440 and 1920 | 12 | 4.17% (60px at 1440) | 24px |
| 768 | 8 | 36px | 24px |
| 390 | 4 | 20px | 12px |

- Desktop content width 1320px at 1440 (measured: navigation and all section content at x=60).
- Reflow happens at content breakpoints, not device assumptions; keep the headline clear of the brightest metal ridge at every crop.
- Measured section heights per breakpoint are in FIGMA-MAP 2.3 - builders match those frames, not generic min-heights.

## Measured hero typography (binding)
1920: 254.638px / 283.347px. 1440: display class up to 126.72px. 768: 159.675px / 157.706px. 390: 89.915px / 84.381px. CTA height 52px; at 390 the hero CTA label shortens to "Build a project" (12.75px).

## Behavior rules
Desktop hero uses the split layout (type + ribbon art); mobile stacks text then poster/compact scene, no fixed full-height that hides CTA. Work gallery becomes a readable vertical list on phone (4 gallery states remain swipeable with visible controls). Header menu is a focus-trapping dialog: Escape closes and restores focus; compact opaque header on scroll reserves section-link height (handoff row 2). Quote uses normal scroll, mobile keyboard-safe controls and persistent progress without obscuring fields; the configurator preview sits below choices on 390 (storyboard mobile note 07). Touch targets at least 44px (handoff row 8); WCAG criteria checked separately. Test 320px without unintended horizontal overflow, 200% zoom, long labels, landscape and touch. If Arabic approved, verify RTL order, icons and mixed text.

## Reference basis
- [WCAG](https://www.w3.org/TR/WCAG22/) - guidance, not copied content.
- [UI UX skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md) - guidance, not copied content.
- docs/design/FIGMA-MAP.md Rev 0.2 (measured 2026-12-17).
