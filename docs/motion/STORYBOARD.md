# Cinematic storyboard

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: consolidated with the inspected V5 40-keyframe storyboard (node 6:410) and V4 6-chapter storyboard (node 4:315). Scene names, scroll ranges and keyframe values are measured, not proposed; the narrative layer stays subject to owner approval. Authoritative keyframe tables: docs/design/FIGMA-MAP.md section 3.1.

## Eight-scene master journey (measured scroll ranges, V5-STORY)
| # | Scene (V5) | Scroll range | Duration/Ease | Narrative and shot | Exit / fallback |
|---|---|---|---|---|---|
| 01 | Origin | 00-13% | 1.2s linear | Dark seam catches light, camera enters the fold of the titanium ribbon; headline "Software in motion." already visible | skip/reduced motion: settled poster, content first |
| 02 | Transformation | 13-24% | 1.0s linear | Glass layer lifts and separates from the laminate; editorial two-column copy explains first-idea-to-live-product | scroll reveals structure; poster |
| 03 | Product gallery | 24-40% | 620ms ease | Camera travels laterally across the display; Range and Phase studies cross-fade (4 gallery states) | static accessible list; ILLUSTRATIVE CONCEPT badges kept; no fake product imagery |
| 04 | Service universe | 40-53% | 480ms ease | Instrument isolates per pillar: interface, API/data, team system; DOM rows swap descriptions (3 states) | service links always usable; static preview |
| 05 | Engineering in motion | 53-65% | 1.4s linear | Chassis assembles through Discover / Design / Build / Launch stages, camera rising with it | settle into process overview; simple reveal |
| 06 | Collaboration | 65-77% | 900ms linear | Camera crosses the bridge seam between banks; glass link joins - four engagement models | outsourcing CTA; simple network poster |
| 07 | Build your project | 77-89% | 240/480ms states | Camera fixed; DOM preview panel fills (empty, then product, data, team, review); no camera motion | quote preview stops at review; immediate quote link |
| 08 | Resolution | 89-100% | 1.1s linear | Pull back through the frame, type sets "Lets build whats next.", light settles to 40% | immediate quote/contact links; settled silhouette |

Total scroll length is proportional to eight chapters of editorial content; ranges are guidance for choreography, never forced scroll duration (handoff row 3: normalize native scroll per chapter).

## Keyframe discipline
Each scene carries exactly 5 keyframes (local 0/25/50/75/100) with camera xyz (subject-width units), scale, yaw and light values - all extracted into FIGMA-MAP 3.1. Builders implement from those tables; the Judge scores against them. Camera path is a continuous spline across scene boundaries with ease at rest; boundary keyframes match (scene N 100% equals scene N+1 0%).

## V4 editorial reference (6 chapters, pacing authority)
01 Takeoff (scroll 0-80%, linear scrub); 02 Product reveal (next/swipe, 620ms ease-in-out); 03 Change expertise (choose pillar, 480ms ease out); 04 Assembly (scroll 10-90%, four beats, gaps 72 to 0px); 05 Brief (200/380ms ease out); 06 Return to wing (scroll 0-65%, 800ms, 1.2x to 1.45x crop).

## Reduced motion (measured V4 row, binding)
Settled artwork instead of camera/pin/scrub; instant state changes; normal scrolling; focus preserved; never require a gesture to reveal content; honor reduced motion before initializing the renderer (handoff row 8).

## Mobile notes (measured, per scene)
01 fold moves 18px; 02 vertical crop below X; 03 swipe/tap Next; 04 stills above tap rows; 05 step highlighting; 06 short crop with stat; 07 preview below choices; 08 one locked closing shot.

## Rules
Content and navigation work without WebGL; posters serve as LCP and fallback (220KB mobile poster budget); DOM text never depends on frame callbacks; approve key frames with the owner before implementation; no V4 animal imagery (DESIGN-SYNTHESIS rule 1).

## Reference basis
docs/design/FIGMA-MAP.md Rev 0.2 sections 3.1 and 6 (measured 2026-12-17); docs/motion/SCENE-SPECIFICATIONS.md; docs/design/DESIGN-SYNTHESIS.md.
