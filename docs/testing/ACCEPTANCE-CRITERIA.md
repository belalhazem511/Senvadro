# Acceptance criteria

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17

| ID | Given / when / then | Evidence |
|---|---|---|
| AC01 | visitor opens home with JS off -> sees heading, service links and quote/contact fallback | HTML + screenshot |
| AC02 | opens a service -> finds deliverables, work and prefilled quote CTA | E2E |
| AC03 | opens approved project -> sees real contribution and related service | content check |
| AC04 | selects multiple services, edits prior step -> choices preserved and summary updated | E2E |
| AC05 | no price rule exists -> manual review label, no fabricated total | unit + UI |
| AC06 | malicious client total/stale rules -> server recalculates or rejects with actionable error | integration |
| AC07 | repeats same request after timeout -> no duplicate accepted lead | integration |
| AC08 | provider unavailable -> error/retry, not false receipt | integration |
| AC09 | reduced motion/GPU unavailable -> static poster and usable DOM | browser + manual |
| AC10 | keyboard/mobile/zoom -> all critical flows usable, errors identified | manual + axe |
| AC11 | staging noindex and public canonical metadata valid | crawl |
| AC12 | approved keyframes and budget met or exception approved | independent evidence |
| AC13 (new, FR-14) | admin logs in with password plus TOTP code -> session granted; wrong code, expired session or missing CSRF -> denied with generic error; recovery code works once then is consumed | auth E2E + audit log check |
| AC14 (new, FR-14) | attempt to disable/delete the last active administrator -> blocked with 409; every protected admin route denies unauthenticated and role-less requests server-side | integration |
| AC15 (new, FR-14) | password reset uses hashed single-use short-expiry token; sensitive changes require reauthentication; authentication and admin actions appear in audit logs with no secret material | integration + log review |
| AC16 (new, FR-15/16) | quotation cannot be sent without explicit administrator approval; approved snapshot is immutable; revisions create new versions; PDF and email delivery records exist | E2E |
| AC17 (new, FR-17) | content edit in CMS changes the public page without deployment; a malformed section edit is rejected by schema and cannot break typography, motion or accessibility | E2E + schema test |
| AC18 (new, FR-18) | published pricing rules calculate server-side identically to preview; unpublished rules leave manual review as default; submission snapshots preserve rule versions | unit + integration |
| AC19 (new, FR-19) | analytics event with any PII field -> 422 and nothing stored; duplicate events deduplicate; funnel counts equal raw record counts; CSV contains aggregates only; dashboard works with external provider disabled | integration + browser |
| AC20 (new, design) | Judge compares browser screenshots to FIGMA-MAP Rev 0.2 rows at 1440/1920/768/390; deviations listed and either fixed or owner-waived before sign-off | independent visual review |
| AC21 (new, POC) | POC-01..POC-05 pass all eight objective tests with recorded evidence before dependent tasks start | evidence/poc/ + Judge checkpoint |

Trace to PRD and each task. All unverified until implementation. Owner-approved frames and real provider test are necessary release criteria. Revision 0.2 adds AC13-AC21 for the admin platform (FR-14..FR-19), design fidelity and POC gating.

## Reference basis
- [spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) - guidance, not copied content.
- [checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md) - guidance, not copied content.
- docs/design/FIGMA-MAP.md Rev 0.2; docs/execution/POC-PHASE.md Rev 0.2; docs/decisions/TDR-012/TDR-013.
