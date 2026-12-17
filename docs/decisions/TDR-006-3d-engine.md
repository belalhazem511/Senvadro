# TDR-006 - 3D rendering engine

Status: Owner accepted with conditions (2026-12-17) | Revision 0.2 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT WITH CONDITIONS per independent Judge TDR review; conditions recorded in docs/decisions/INDEX.md.

## Context and drivers
Logo geometry, GPU budget, React integration. Project vision and PRD are authoritative. Revision 0.2: the eight-scene journey needs photorealistic materials (brushed titanium, translucent lime glass), realistic reflections and shadows, progressive assembly, service-scene transformation, spatial gallery and shared-element transitions - far beyond the original logo-mesh scope. Owner brief requires evaluating Three.js, React Three Fiber, GLSL, WebGL and applicable WebGPU, a shared rendering experience for connected scenes, texture/geometry compression, adaptive DPR, offscreen suspension and device quality tiers.

## Alternatives considered
React Three Fiber on Three.js (chosen: React integration for scene lifecycle and design-system coherence); direct Three.js without R3F (fallback if R3F abstractions prove limiting in POC - keep the option, do not adopt both); static images or video only (rejected: fails POC-01 to POC-04 requirements - interactive scenes and shared-element transitions are core creative direction); WebGPU-first renderer (deferred: compatibility risk; evaluate after POC with WebGL as the guaranteed baseline). Compare cost, complexity, operational risks, user impact and reversibility.

## Proposed outcome (not accepted)
React Three Fiber with Three.js as the single 3D engine: one shared renderer/canvas experience for connected scenes (TDR-004) with per-scene lifecycle, GLSL materials only where PBR plus environment lighting cannot achieve the approved look, DRACO/meshopt geometry compression and KTX2 texture compression, adaptive device pixel ratio and quality tiers (1440/768/390), offscreen scene suspension, explicit GPU resource disposal, poster fallback for low-capability devices and WebGL failure. Procedural geometry preferred for engineering scenes; GLB assets only where inspection confirms a real model exists (never renamed raster artwork).

## Consequences
Affected tasks: T005, POC-01 to POC-05, T006, T007, T009, T011, T014, T015. Record trade-offs, version/contract changes, and any rejected alternatives when owner signs off. No silent implementation before acceptance.

## Confirmation
Approved silhouette matches FIGMA-MAP rows, measured GPU cost and frame pacing in POC, context-loss recovery, mobile tier behavior, no blocking of content or SEO rendering, disposal without leaks across route changes. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, or measurable quality regression.

## Research integration note (2026-12-17)
three.js 0.187 MeshPhysicalMaterial verified to carry anisotropy/clearcoat/iridescence/transmission/sheen; WebGLRenderer.transmissionResolutionScale and transmission render-target cost structure verified from source. drei <View> requires R3F >8.1.0. Anisotropic brushed metal needs correct tangents; fall back to normal-map-only metal at lower tiers if tangents or anisotropyMap misbehave. Dark-to-light seams between scenes need verification at 0/25/50/75/100 and reverse. Bundle size of drei + postprocessing must be measured in POC against the 170KB critical JS budget.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
- [Three.js](https://threejs.org/docs/) - guidance, not copied content.
- [R3F](https://r3f.docs.pmnd.rs/) - guidance, not copied content.
