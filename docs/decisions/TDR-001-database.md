# TDR-001 - Database and lead persistence

Status: Owner accepted with conditions (2026-12-17) | Revision 0.2 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT WITH CONDITIONS per independent Judge TDR review; conditions recorded in docs/decisions/INDEX.md.

## Context and drivers
Durable acceptance, privacy, low operational cost. Batch 2 owner decisions (docs/discovery/PHASE-00.2-DECISION-PACK.md) make a database the system of record: the in-house database-backed CMS (TDR-007), request and quotation storage with immutable snapshots (TDR-008, TDR-011), admin audit logs, and first-party analytics (PRD FR-19) all require durable relational persistence. Email is transport, never the record. Project vision and PRD are authoritative.

## Alternatives considered
External CRM/provider with durable idempotency (now insufficient alone - cannot host CMS, snapshots, audit and analytics); managed minimal DB/outbox; managed relational database as sole system of record; no persistence/email-only (rejected: contradicts snapshot, CMS and audit requirements). Compare cost, complexity, operational risks, user impact and reversibility.

## Proposed outcome (not accepted)
Managed relational database as the authoritative system of record for content, catalog, quotation schemas, pricing snapshots, requests, quotations, audit history and first-party analytics, with idempotent write paths and retention/deletion controls. Concrete provider selected in the batch 3 stack decision (with TDR-003 and TDR-009); schema design revised in docs/architecture/DATABASE.md after that decision.

## Consequences
Affected tasks: T001, T022 plus the admin dashboard tasks in TASK-GRAPH Rev 0.2 (T025, T026, T032, T033, T035, T036 and the remaining admin modules that persist data). Record trade-offs, version/contract changes and rejected alternatives when the owner signs off. No silent implementation before acceptance.

## Confirmation
Provider failure and retry, retention/deletion, duplicate key, backup, snapshot immutability, audit-log append-only behavior, and analytics derived from first-party rows only. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, or measurable quality regression.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
