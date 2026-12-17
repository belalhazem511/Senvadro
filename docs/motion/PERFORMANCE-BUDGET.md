# Performance budget

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: reconciled with the inspected V5 developer handoff (rows 9 and 10, measured 2026-12-17). Where the old draft and the handoff disagreed, the handoff wins; both remain proposals until ratification after T005/POC evidence.

## Field targets (p75, declared - measure before claiming)
- LCP at or below 2.5s; INP at or below 200ms; CLS at or below 0.1.
- 60fps target during key scroll segments (16.7ms/frame median).
- Degradation rules (handoff row 9): average frame time above 22ms for 2s -> drop pixel ratio and reflections; above 33ms -> switch to stills; pause offscreen rendering.
- Test on mobile hardware and throttled networks.

## Transfer budgets
- Mobile poster: at most 220KB (handoff row 10; supersedes the old 200KB hero poster draft).
- Initial compressed JS: under 170KB before deferred 3D (handoff row 10; supersedes the old 180KB gzip draft - note the handoff wording is compressed initial JS, confirm gzip vs brotli at T005).
- Initial 3D transfer: at most 1.5MB loaded after content (old draft, retained - handoff defers 3D entirely).
- Reserve image ratios; render heading/links/responsive poster first; defer 3D.

## Device and rendering caps
Cap desktop DPR around 1.5-2 and lower on weak devices; quality tiers at 1440/768/390 (POC-05); adaptive DPR and offscreen suspension required.

## Evidence rules
Capture 3 repeat runs with recorded network/CPU settings, WebGL capabilities, bundle report, memory after repeated navigation, and frame-time distribution over the key segment. Report actual numbers with the named test rig; never claim field performance from Lighthouse alone; never report a target as a measurement. These budgets are proposals, not measurements - adjust only with documented trade-off.

## Reference basis
docs/design/FIGMA-MAP.md Rev 0.2 section 4 rows 9-10 (measured handoff); docs/motion/SCENE-SPECIFICATIONS.md Rev 0.2; docs/testing/PERFORMANCE-TESTING.md.
