# Motion visual QA

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Capture approved baseline at named browser/OS/device/viewport with stable fonts and seeded scene states. Screenshot keyframes at 0/25/50/75/100; record videos forward/reverse, rapid scroll, pointer, touch, resizing, menu, case study navigation, quote interactions and reduced motion. Compare DOM layout and canvas composition separately. Do not loosen screenshot tolerance to conceal defects; review differences and approve new baselines. Inspect actual runtime, console, network, dropped frames and context loss. Report severity, timestamp/commit, viewport, expected/actual, evidence, reproduction and owner. Static screenshots cannot establish animation smoothness; human video/live review required.

## Reference basis
- [snapshots](https://playwright.dev/docs/test-snapshots) — guidance, not copied content.
- [Playwright](https://github.com/microsoft/playwright) — guidance, not copied content.
