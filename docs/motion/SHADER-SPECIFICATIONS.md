# Material and shader contracts

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Use physically plausible metallic/diffuse lime, dark titanium, restrained emissive accents; preserve brand color under lighting. Prefer standard material until custom GLSL is justified. Proposed effects: controlled edge highlight, subtle reveal mask, sparse signal trails; avoid strobing or high-frequency noise. Uniform contract: progress, time (paused when hidden), quality, base color, resolution if required. Shader must compile on target WebGL2 hardware, have fallback material/poster, no unbounded loops, no per-frame allocations. Measure draw calls/overdraw and verify color/contrast. No unreviewed external shader copying.

## Reference basis
- [Three.js](https://github.com/mrdoob/three.js) — guidance, not copied content.
- [R3F performance](https://r3f.docs.pmnd.rs/advanced/pitfalls) — guidance, not copied content.
