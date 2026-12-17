# Motion orchestration

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

## Principles
Motion communicates transformation, hierarchy and feedback. Native scrolling remains authoritative. One scene orchestrator owns progress, active scene, quality and reduced-motion state; DOM owns content and interactions. Use GSAP timelines/ScrollTrigger for multi-element choreography (proposed), Three.js/R3F for selective 3D; CSS for micro-interactions. No overlapping animation engines controlling same property. Avoid mandatory smooth-scroll library; evaluate only if native approach insufficient.

## Lifecycle
Create on mounted scene, measure after assets/layout, refresh on resize, cancel interrupted transition, dispose observers/timelines/RAF/GPU resources on unmount. Pause offscreen/hidden tab, resume deterministic state. Fallback on context loss or asset error; no blocking overlay. No sound by default.

## Timing proposal
Micro 120–220ms, navigation 250–450ms, major reveal 650–1000ms, scroll progression tied to section progress. Text visible without JS; avoid prolonged stagger. Continuous scene can respond to cursor subtly on fine pointer only. Reduced motion uses instant states or short opacity, no camera motion/pinned sequence.

## Evidence
Timeline keyframes, video of scroll forward/back, resize, reduced-motion, CPU/GPU profile and fallback capture. Human approval required for choreography.

## Reference basis
- [GSAP docs](https://gsap.com/docs/v3/) — guidance, not copied content.
- [R3F performance](https://r3f.docs.pmnd.rs/advanced/pitfalls) — guidance, not copied content.
- [WCAG](https://www.w3.org/TR/WCAG22/) — guidance, not copied content.

## Revision 0.2 note (2026-12-17)
The scene roster is now the eight measured V5 scenes (Origin, Transformation, Product gallery, Service universe, Engineering in motion, Collaboration, Build your project, Resolution) per docs/motion/STORYBOARD.md Rev 0.2; any older seven-scene naming (genesis/brand-formation/...) is superseded. The single-orchestrator principle, native-scroll authority, timing bands and reduced-motion rules above remain binding and are consistent with the inspected handoff (FIGMA-MAP Rev 0.2 section 4).
