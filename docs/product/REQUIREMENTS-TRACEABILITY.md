# Requirement coverage

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17

| Requirement | Implementing task(s) | Primary verification |
|---|---|---|
| FR-01 | T003,T006 | hero and navigation E2E |
| FR-02 | T007,T008 | service schema, links, preselection |
| FR-03 | T009,T010 | content validation, case study E2E |
| FR-04 | T020,T021 | wizard state and multi-service E2E |
| FR-05 | T020,T021,T022 | price rule unit + server parity |
| FR-06 | T022 | endpoint integration, retries, receipt |
| FR-07 | T011 | outsourcing quote journey |
| FR-08 | T013 | contact request E2E |
| FR-09 | T004,T005,T006,T007,T009,T011,T014,T015 | timeline, visual and fallback |
| FR-10 | T002,T003,T015,T017 | responsive, keyboard, a11y |
| FR-11 | T016 | metadata, sitemap, index controls |
| FR-12 | T001,T008,T020 | content/rules validation |
| FR-13 | T013,T022,T016,T017 | privacy/security test |
| FR-14 Secure admin access | T023,T024 (auth core, admin shell/guards); audit and server-side authorization verified across admin tasks T025-T037 | auth E2E: TOTP, recovery codes, session expiry/revocation, CSRF, rate limit, last-admin guard, audit completeness |
| FR-15 Request/lead management | T025,T026 | lifecycle E2E across all 10 statuses, snapshot immutability, notes/audit |
| FR-16 Quotation review and delivery | T027,T028,T037 | approval-before-send E2E, PDF artifact, delivery records, revision history |
| FR-17 Website content management | T032,T033,T030 | CMS CRUD E2E, draft/publish/rollback, design-system protection test |
| FR-18 Catalog, questions, pricing | T028,T029,T034 | rule versioning/approval unit tests, server calculation parity, question schema snapshots |
| FR-19 Business and conversion analytics | T035,T036 | KPI aggregation vs raw counts, funnel abandonment, CSV aggregates only, PII rejection (422), provider-disabled path |
| NFR-01-05 | T001,T015,T017,T018,T019 | independent integrated evidence |

## POC gates (before dependent task groups)
| Gate | Unblocks |
|---|---|
| POC-01..POC-04 accepted (owner) | T006 onward (full homepage implementation) |
| POC-05 accepted (owner) | T015, T017 (responsive/performance tasks) |

Evidence status: all unexecuted. Each task review must record commit, commands, actual results and evidence path; update mapping when scope changes. FR-14..FR-19 rows added in Revision 0.2 to match TASK-GRAPH Rev 0.2 (T023-T037) and decision pack 2.7/2.8.

## Reference basis
- [tasks](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md) - guidance, not copied content.
- [checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md) - guidance, not copied content.
- docs/product/PRD.md FR-01..FR-19; docs/execution/TASK-GRAPH.md Rev 0.2; docs/execution/POC-PHASE.md Rev 0.2.
