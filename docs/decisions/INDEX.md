# Decision register

Status: Owner decisions recorded 2026-12-17 | Revision: 0.4 | Date: 2026-12-17
Authority: the owner records acceptance here with date, revision and evidence. Independent Judge recommendations are preserved in `docs/execution/reviews/pre-implementation/TDR-REVIEW.md`; Judge findings were not edited.

## TDR states

| ID | Title | State | Revision |
|---|---|---|---|
| [TDR-001](TDR-001-database.md) | Database and lead persistence | Owner accepted with conditions | Rev 0.2 |
| [TDR-002](TDR-002-execution-ledger.md) | Execution ledger | Owner accepted | Rev 0.1 |
| [TDR-003](TDR-003-framework.md) | Framework and tooling | Owner accepted with conditions (sole version authority) | Rev 0.4 |
| [TDR-004](TDR-004-rendering.md) | Rendering strategy | Owner accepted with conditions | Rev 0.2 |
| [TDR-005](TDR-005-motion-engine.md) | Motion engine | Owner accepted with conditions | Rev 0.2 |
| [TDR-006](TDR-006-3d-engine.md) | 3D rendering engine | Owner accepted with conditions | Rev 0.2 |
| [TDR-007](TDR-007-content-management.md) | Content and pricing management | Owner accepted with conditions | Rev 0.2 |
| [TDR-008](TDR-008-contact-flow.md) | Request delivery and contact | Owner accepted with conditions | Rev 0.2 |
| [TDR-009](TDR-009-deployment.md) | Hosting and release | Revised Rev 0.2; owner conditional authorization recorded; verification conditions NOT fulfilled; not unconditionally accepted | Rev 0.2 |
| [TDR-010](TDR-010-agent-isolation.md) | Agent isolation and review | Owner accepted | Rev 0.2 |
| [TDR-011](TDR-011-quotation-pricing.md) | Quotation pricing policy | Owner accepted | Rev 0.2 |
| [TDR-012](TDR-012-authentication.md) | Authentication and admin access control | Owner accepted with conditions | Rev 0.2 |
| [TDR-013](TDR-013-analytics.md) | Analytics platform and privacy posture | Owner accepted with conditions | Rev 0.2 |

## Owner TDR decision record - 2026-12-17

Owner decision basis: acceptance of the independent Judge CONDITIONAL GO recommendation and TDR review (`docs/execution/reviews/pre-implementation/TDR-REVIEW.md`). All conditions below are preserved from that review. Acceptance of a TDR does not mark its conditions fulfilled, and does not authorize work outside the approved gates.

### ACCEPT (no conditions)
- **TDR-002 Execution ledger** - accepted. Note: ledger evidence needs a baseline commit, which is a project prerequisite, not a defect in this decision.
- **TDR-010 Agent isolation and review** - accepted. Conditions: record baseline commit before worktree use and run BLK-06 smoke tests on the real repository as Gate F evidence. No POC/terminal launch before that.
- **TDR-011 Quotation pricing policy** - accepted. Verification requirements: verify rule tests per mode, stale rule rejection, tampered total rejection, snapshot immutability and mode toggling in T020/T022/T028.

### ACCEPT WITH CONDITIONS
- **TDR-001 Database and lead persistence** - select and document the provider before T022/T023; finalize schema before those tasks; define backup/restore and retention with owner/legal. Not needed before local POC-01..05.
- **TDR-003 Framework and tooling** - (1) use 16.5.3 as the pin (sole version authority) and remove stale 16.5.2 references; (2) keep React below 19.4; (3) re-verify pins at T001; (4) confirm hosting adapter support for route handlers (TDR-009); (5) measure drei/postprocessing bundle size in POC. Note: stale references were corrected 2026-12-17.
- **TDR-004 Rendering strategy** - POC-01..05 validate shared renderer, scene lifecycle, transitions and fallback; choose hybrid DOM/canvas or full-3D gallery only after POC-03 (Q4); use View Transitions with crossfade fallback; do not require it for content.
- **TDR-005 Motion engine** - owner/legal confirms GSAP Standard No-Charge license boundary before release (Q3/F-04); POC-02 proves reverse scroll, resize and frame pacing; adopt Lenis only on recorded POC evidence and owner confirmation; no evidence requires Lenis now.
- **TDR-006 3D rendering engine** - POC-01 validates materials, transmission cost (R1), tangents/anisotropy (R2) and context-loss recovery; POC-05 validates tiers, DPR, bundle size (R5) and fallback; record license evidence for KTX-Software and any purchased model before release (F-05); use CC0/local HDRIs (Poly Haven) by default.
- **TDR-007 Content and pricing management** - document section schemas and publication rights before T032; define and run design-system protection tests; owner approves dashboard UI design as a separate step. Not needed for POC.
- **TDR-008 Request delivery and contact** - select email provider and PDF approach before T022/T037 (or in TDR-009); verify idempotency, provider failure recording and approval gate in integration tests. Not needed before local POCs.
- **TDR-012 Authentication and admin access control** - (1) affected-task list corrected to T023/T024 and session/RBAC consumers, FR-14 traceability corrected (F-17); (2) select and document the auth library; (3) design and test TOTP enrollment, recovery-code use, session revocation, CSRF and last-admin guard; (4) dashboard auth screens need UI design.
- **TDR-013 Analytics platform and privacy posture** - (1) affected-task references corrected to T035/T036 and settings/privacy tasks (T031), not T034/T037 exceptions (F-17); (2) run provider evaluation inside T035/T036; first-party analytics ship without provider; (3) owner/legal privacy review and consent UI before any external provider loads; (4) no data collection before retention/notice decision.

### TDR-009 Hosting and release - revised, conditional authorization only
- Revised to Rev 0.2 (2026-12-17) with an explicit hosting verification checklist (adapter/runtime support, preview noindex, domain/TLS, region, quotas, limits, cost, privacy/data, backups/rollback, headers/security, CI/release flow).
- Owner authorization is recorded SEPARATELY as conditional: hosting verification requirements must be satisfied before deployment / T019. TDR-009 is NOT marked unconditionally accepted. No paid hosting provider was selected and no commercial decision was invented. (The original status model had no conditional-acceptance state; this separate record avoids silently marking conditions fulfilled.)

## Owner decision record — T001 Judge verdict (2026-12-17)
The owner accepted the independent Judge verdict on T001 Foundation candidate `df03e7ea7d7c582a1442ab884aed5a7c5ca129f1`: **PASS WITH NON-BLOCKING NOTES** (`evidence/T001/judge-review.md`). No BLOCKER or HIGH findings. Disposition of the non-blocking notes:
- **J-01 (MEDIUM, accepted)** — ESLint 10 nested-plugin peer warning recorded in TDR-003 Rev 0.4 as an accepted tooling risk. ESLint is not downgraded; dependency resolution is not modified.
- **J-02 (LOW, accepted)** — `@types/node 24.19.5` added to the TDR-003 Rev 0.4 approved tooling pin table.
- **J-03 (LOW, accepted as a traceable obligation)** — module-boundary contract tests must be expanded with negative cases before feature implementation; tracked as `OBL-01` in `docs/execution/LEDGER.md` and `BLK-09` in `docs/execution/context/BLOCKERS.md`.
- **CODEOWNERS** — the documented limitation is preserved: `.github/CODEOWNERS` remains empty because no authorized owner handles exist (BLK-04 open).
- **Manual-only CI workflows** — the explicit limitation is preserved: `security.yml`, `visual-qa.yml` and `release.yml` are non-deploying stubs; only `ci.yml` is the real CI workflow. GitHub-hosted execution remains NOT RUN (no remote, no push).
- **Deferred items** — BLK-06 live conditions, POC-01..05, performance claims and deployment remain NOT RUN/open; no deferred condition is marked fulfilled.

## Revision history
- Revision 0.4 (2026-12-17): owner accepted T001 Judge verdict and recorded dispositions J-01/J-02/J-03; TDR-003 advanced to Rev 0.4 (pin table adds `@types/node`, ESLint peer risk noted).
- Revision 0.3 (2026-12-17): owner decisions recorded for TDR-001..TDR-013; TDR-009 revised Rev 0.2 and conditionally authorized; conditions preserved.
- Revision 0.2: TDR-012 and TDR-013 added; TDR-003 advanced to Rev 0.3.
- Revision 0.1: initial register.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
- `docs/execution/reviews/pre-implementation/TDR-REVIEW.md`, `FINAL-READINESS-REVIEW.md`, `OWNER-APPROVAL-CHECKLIST.md`.
