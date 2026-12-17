# Adaptive motion policy

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

| Mode | Experience |
|---|---|
| Desktop capable | selective live 3D, scroll scrub, subtle fine-pointer response |
| Tablet/touch | shorter choreography, fewer particles, no hover dependency |
| Phone/low power | static hero poster or lightweight scene, native scroll, no pinned long sections |
| Reduced motion | settled frames; instant or subtle opacity; no camera fly-through |
| Unsupported/context lost | stable poster; content and CTAs unaffected |

Detect capabilities and media preferences, not user agent alone; use conservative default, cap DPR and downgrade after sustained frame cost. Re-evaluate on resize, not continuously thrash quality. Pause hidden/offscreen. Provide motion control if persistent movement requires one. Test device matrix and reduced-motion at initial load and runtime change.

## Reference basis
- [GSAP docs](https://gsap.com/docs/v3/) — guidance, not copied content.
- [WCAG](https://www.w3.org/TR/WCAG22/) — guidance, not copied content.
- [R3F performance](https://r3f.docs.pmnd.rs/advanced/pitfalls) — guidance, not copied content.
