# Risk register

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

| Risk | Impact | Mitigation / trigger |
|---|---|---|
| Heavy 3D delays conversion | High | poster first, defer canvas, budget and device tests |
| Unapproved pricing | High | manual-only mode until approved rule set |
| Lead lost or duplicated | High | durable acceptance, idempotency, provider integration tests |
| Unverified portfolio claims | High | owner evidence/rights gate |
| Agent merge conflict | High | worktree, disjoint ownership, sequential integration |
| Skill prompt injection or unsafe tools | High | inspect provenance, no auto-install, restricted shell/secrets |
| Accessibility motion issue | High | reduced motion, DOM fallback, manual review |
| Privacy leakage | High | no PII in analytics/logs, minimal collection, retention |
| Stack compatibility | Medium | authorized T005 spike, TDR, lock versions |
| Content/asset gaps | Medium | honest empty states, block publication not entire plan |

Risk likelihood is unmeasured; owner assigns priorities and owners before implementation. Record trigger, mitigation evidence, residual risk and decision.

## Reference basis
Original project proposal from the owner brief and prior planning discussion.
