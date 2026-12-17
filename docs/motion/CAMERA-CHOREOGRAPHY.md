# Camera choreography

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Proposed camera uses hero three-quarter view with centered sculpture framing and restrained perspective. Establish named camera keyframes from approved renders, not arbitrary angles. Interpolate position and target with deterministic easing; prevent clipping, disorienting rotation and extreme FOV. Maintain a text-safe region on desktop and center sculpture in stacked mobile composition. Cursor response low amplitude, disabled on touch/reduced motion. Scroll reversal must reconstruct exact progress state. Record position/target/FOV, aspect policy, duration and ownership in scene specs after prototype. Test narrow, ultrawide, resize mid-timeline and tab resume.

## Reference basis
- [Three.js](https://github.com/mrdoob/three.js) — guidance, not copied content.
- [R3F performance](https://r3f.docs.pmnd.rs/advanced/pitfalls) — guidance, not copied content.

## Revision 0.2 note (2026-12-17)
Camera keyframes are no longer provisional: measured camera xyz/scale/yaw/light values for all 40 keyframes live in docs/design/FIGMA-MAP.md Rev 0.2 section 3.1, with scene ranges and durations in docs/motion/STORYBOARD.md Rev 0.2. This document keeps the qualitative rules (text-safe region, deterministic easing, reversal fidelity, clipping/FOV guards); builders implement from the measured tables, and the Judge scores against them. Cursor response stays fine-pointer only, low amplitude, disabled on touch/reduced motion (plus/minus 2deg clamp per handoff row 3).
