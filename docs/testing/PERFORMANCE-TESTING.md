# Performance testing

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Run Lighthouse or equivalent on production build under documented device/network conditions, repeat three runs and record median. Inspect critical resource transfer, hero LCP element, JS chunks, long tasks, CLS, interaction latency proxies, canvas frame distribution, GPU draw calls, memory and repeated navigation. Use approved performance budget and named mid-range devices. Compare poster-first vs enhanced route and context loss. Test quote with 3D unloaded and slow network. After launch field p75 metrics determine actual CWV; do not call lab result field evidence. Document exceptions with owner acceptance.

## Reference basis
- [web vitals](https://web.dev/articles/vitals) — guidance, not copied content.
- [Lighthouse](https://github.com/GoogleChrome/lighthouse) — guidance, not copied content.
- [R3F performance](https://r3f.docs.pmnd.rs/advanced/pitfalls) — guidance, not copied content.
