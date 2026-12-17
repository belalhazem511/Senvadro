# Scene contracts

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: aligned to the eight measured V5 scenes and the 40-keyframe tables in docs/design/FIGMA-MAP.md section 3.1 (inspected 2026-12-17). Supersedes the seven-scene draft naming (genesis/brand-formation/...).

## Shared contract
Inputs: normalized scroll progress 0-1, viewport, quality tier, reduced-motion flag, active service ID if applicable, gallery state index if applicable. Outputs: decorative canvas/poster state only, lifecycle events for diagnostics. DOM content and navigation do not depend on frame callbacks. Dispose resource ownership explicitly; renderer persistent only where it demonstrably improves performance (subject to POC validation - owner decision on shared rendering). Camera is one continuous spline across all scenes with ease at rest; scene boundary keyframes match exactly. Pointer clamp +/-2deg on fine pointers; no idle rotation (handoff row 3).

| Scene | Geometry / camera (measured anchors) | Trigger / interactions | QA |
|---|---|---|---|
| 01 Origin | Titanium ribbon fold; camera enters from (0,0.18,3.8) to (0.35,0.1,2.2), scale 1x to 1.6x, light 32% to 100% | Scroll 00-13%, 1.2s linear; poster-first | Immediate CTA, no flash; headline clear of brightest metal ridge |
| 02 Transformation | Glass layer separates from laminate; camera (0.35,0.1,2.2) to (0,0.22,2), light 100% to 90% | Scroll 13-24%, 1.0s linear | Reversible, no text overlap with art |
| 03 Product gallery | Display plane travel; camera (0,0.22,2) to (1,0.15,2), yaw -5deg at midpoint; 4 gallery states | Scroll 24-40% plus Next/swipe/arrow keys; View study expands, Close returns | Real or labelled-illustrative media; static accessible list; badges visible |
| 04 Service universe | Instrument isolates per pillar; camera (1,0.15,2) to (0.2,0.25,2.4), yaw swings +/-4deg; 3 states | Scroll 40-53% plus pillar selection swaps instrument and DOM copy | No hidden service text; rows keyboard selectable |
| 05 Engineering in motion | Chassis assembly (4 stages); camera (0.2,0.25,2.4) to (0.04,0.58,2.65), light 59% to 95% | Scroll 53-65%, 1.4s linear; stage highlight | Stage labels in DOM; settles to process overview |
| 06 Collaboration | Bridge seam join; camera (0.04,0.58,2.65) to (0.35,0.1,2.1), scale 1x to 1.32x | Scroll 65-77%, 900ms | Static equivalent; no claim of actual staffing |
| 07 Build your project | Camera FIXED at (0.35,0.1,2.1), 1x, yaw 0; DOM preview panel fills 5 states | Scroll 77-89% and toggle input; 240/480ms state timing | Keyboard-first island; stops at review; server-authoritative pricing intact |
| 08 Resolution | Pull back to Hold at (0,0.18,3.8), 1x, light 40%; closing type at 75% | Scroll 89-100%, 1.1s linear | Keyboard and mobile action unaffected; settled silhouette exact to approval |

## Materials (measured, handoff row 4)
One bent titanium strip over transparent lime insert; metal roughness 0.28; glass IOR 1.5; one broad studio key plus edge light; baked occlusion where possible; supplied stills as posters; editable meshes/lights/shaders are production work (never Figma raster).

## Performance degradation (measured, handoff row 9)
60fps target (16.7ms/frame). If average frame time exceeds 22ms for 2s: drop pixel ratio and reflections. If it exceeds 33ms: switch to stills. Pause offscreen rendering. Test on mobile hardware and throttled networks; these are declared targets, not measurements.

## Reduced motion (binding)
Honored before renderer initialization: settled posters replace scrubbing, immediate state switches, normal scrolling, focus preserved (FIGMA-MAP row 8).

## Prototype T005/POC validation
POC-01..POC-05 determine actual geometry, camera spline implementation, quality tiers and asset limits before full scene roster. Review all scenes at progress 0/25/50/75/100, reverse scroll, fast jumps, resize, fallback and context loss.

## Reference basis
docs/design/FIGMA-MAP.md Rev 0.2 sections 3.1, 4, 6; docs/motion/STORYBOARD.md Rev 0.2; docs/motion/PERFORMANCE-BUDGET.md.
