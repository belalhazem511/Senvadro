# Component inventory

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

| Component | Required states and behavior |
|---|---|
| Header / mobile menu | link focus, expanded, escape, focus return, no scroll trap |
| CTA / link | default, hover, focus, active, disabled only for controls; real navigation |
| Service row | keyboard expandable where applicable; persistent text and details link |
| Project preview | image alt, category, title, fallback, honest label; no hover-only info |
| Scene frame | static poster, loading, ready, context loss, reduced motion |
| Quote stepper | active/completed/error/current semantics; back navigation |
| Service chooser | checkbox groups, selected, unavailable, validation |
| Scope field | label, helper, required, invalid, conditional visibility |
| Estimate summary | range/manual-review, currency, version, exclusions, edit action |
| Request form | idle, submitting, field errors, retry, receipt |
| Footer | actual contact links and privacy |

Specify component props and events during T002/T020. No component owns global scene orchestration. Screen-reader labels and keyboard behaviors tested with each feature.

## Reference basis
- [Fluent tokens](https://github.com/microsoft/fluentui/blob/master/docs/architecture/design-tokens.md) — guidance, not copied content.
- [WCAG](https://www.w3.org/TR/WCAG22/) — guidance, not copied content.
