# Visual regression procedure

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Pin browser/OS/fonts, viewport, DPR, locale and stable test data. Disable nondeterministic animations for baseline DOM captures; separately seek deterministic scene progress. Capture hero/service/work/quote states at desktop and mobile, including error and manual review. Compare screenshot diffs; inspect before approving changes. Do not automatically update snapshots on failing tests. Record baseline approval, commit, diff path, reason and device. Video/live review for scroll/reverse/resize and transitions; screenshots alone do not prove smoothness.

## Reference basis
- [snapshots](https://playwright.dev/docs/test-snapshots) — guidance, not copied content.
- [Playwright](https://github.com/microsoft/playwright) — guidance, not copied content.
