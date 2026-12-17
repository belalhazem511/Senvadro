# Design tokens and system

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: verified Figma tokens (get_variable_defs on both files, 2026-12-17) replace proposals. Source of truth: docs/design/FIGMA-MAP.md Rev 0.2 section 2.

## Verified palette (measured)
| Token | V4 value | V5 value | Use |
|---|---|---|---|
| accent-lime | #C7F935 | #C7F935 | Primary accent, both files |
| ink / midnight | #0A1018 (Ink) | #060B12 (Midnight) | Text on light, dark surfaces |
| paper | #FFFFFF + #FCFCFC section bg | #F1F2EE (Paper) | Light environments |
| void | - | #010306 | Deepest V5 background |
| white | #FFFFFF | #FFFFFF | Text on dark |

Supporting measured grays: V4 #F3F4EF (Mist), #03080F, #515962 #666E73 #AEB5BF #C8CBC7 #D5D8D7 #343739 #3C424A; V5 #020307, #4E5860 (label gray), #C4C9C6 (divider), #BBC3CA (secondary text), #343A41 (divider on dark), #D0D5D6 #383C40.

## Verified typography (measured)
- Family: Inter only. Weights: Regular 400, Medium 500, Semi Bold 600.
- Display scale is fluid per breakpoint (hero sizes in RESPONSIVE-DESIGN.md Rev 0.2); letter-spacing scales with display size from -0.3px at 15px to -17.09px at 213px.
- Labels: 11px Semi Bold, tracking +0.55px, uppercase "0N / LABEL" pattern with 8x8 registration/signal mark.
- Body: 15-16px Regular/Medium, line-height 18-28px.
- CTA: 15px Semi Bold, height 52px, radius 40px (V4) / 30px (V5), padding 22px; pick one radius per surface and document it in the component.

## Token hierarchy
Primitive palette/spacing/type (above) -> semantic foreground/background/action/border/focus/error -> component variants. Store one typed/CSS token source and map components to semantics. Spacing base 4, steps 4/8/12/16/24/32/48/64/96/128; content widths and grid from RESPONSIVE-DESIGN.md (1320 content, 12/8/4 columns). Radius 0-12px for editorial precision; full radius only where semantically useful (CTA pills). Motion durations: micro 120-220ms, UI 220-400ms, scene 600-1200ms, with reduced-motion overrides. Easing families: responsive ease-out, calm ease-in-out, scene custom curves approved visually.

## Rules
Use real semantic HTML; avoid inline magic colors and duplicated easing. Focus indicator visible on dark and light surfaces (test on #060B12 and #F1F2EE). States default/hover/active/focus/disabled/loading/error/success. Component variants are typed; spacing and typography scale fluidly. Icons consistent, decorative hidden from assistive tech. Validate contrast before accepting tokens (label gray #4E5860 and secondary #BBC3CA need checking on their surfaces). Logo: original SVG only, never redesigned (assets/figma manifest lists ship-eligible exports).

## Artifact
docs/design/FIGMA-MAP.md Rev 0.2 (measured contract) plus this document define the token set for implementation; any new token requires Judge-visible rationale.

## Reference basis
Figma MCP get_variable_defs, read-only, 2026-12-17; docs/design/FIGMA-MAP.md Rev 0.2 section 2; docs/design/DESIGN-SYNTHESIS.md.
