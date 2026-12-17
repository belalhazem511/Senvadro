# TDR-008 - Request delivery and contact

Status: Owner accepted with conditions (2026-12-17) | Revision 0.2 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT WITH CONDITIONS per independent Judge TDR review; conditions recorded in docs/decisions/INDEX.md.

## Context and drivers
Durable acceptance, reliability, privacy, ease of use. Batch 2 owner decisions (docs/discovery/PHASE-00.2-DECISION-PACK.md): the dashboard and database are the authoritative system of record, not email; customers receive confirmation and quotation emails through branded templates; administrators are notified of new requests; approved quotations are delivered as branded PDF documents.

## Alternatives considered
CRM/form provider; server mail with durable store; managed lead API; transactional email provider behind an abstraction with delivery records (selected direction); dashboard-only delivery without email (rejected: no customer confirmation path); PDF via external document service vs in-house rendering (deferred to the stack decision).

## Proposed outcome (not accepted)
One server adapter for quote/contact submission feeding the dashboard inbox, plus a transactional email service behind an abstracted interface. Branded templates for: request confirmation, new-request notification, additional-information request, official quotation delivery, revised quotation delivery and follow-up. Store email delivery records with provider message identifiers and failure statuses; safe retries with duplicate protection; a successful provider API response is never treated as confirmed delivery; requests and quotations persist even if email fails. Branded PDF quotation generation with company/customer information, quotation number, issue and expiration dates, scope, itemized services and prices, currency and total, estimated timeline, payment terms, T&Cs and revision number. No final quotation is sent without explicit administrator approval. No online payments, electronic signing or customer accounts in v1.

## Consequences
Affected tasks: T013, T022 plus admin dashboard tasks in TASK-GRAPH Rev 0.2 (T025 request lifecycle, T026 requests/leads UI, T027 quotation management UI, T037 delivery domain). Supersedes the Revision 0.1 wording. Record trade-offs, version/contract changes and rejected alternatives when the owner signs off. No silent implementation before acceptance.

## Confirmation
Idempotency, delivery success/failure recording, retry without duplicates, provider timeout handling, consent and data handling, PDF rendering fidelity against the approved brand, and approval gating before send. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, or measurable quality regression.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
