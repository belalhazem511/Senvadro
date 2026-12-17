# TDR-011 - Quotation pricing policy

Status: Owner accepted (2026-12-17) | Revision 0.2 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT per independent Judge TDR review; conditions recorded in docs/decisions/INDEX.md.

## Context and drivers
Honest indicative ranges, multi-service, money precision, unknown scope. Batch 2 owner decisions (docs/discovery/PHASE-00.2-DECISION-PACK.md) define a hybrid quotation engine: three pricing modes configurable per service through the admin dashboard (fixed price, estimated price range, custom quotation requiring manual review), with manual review as the default launch mode. The architecture must support automatic pricing from day one, but public numerical estimates remain disabled until approved pricing rules are configured. No price may be invented; incomplete pricing must never produce a misleading total. Project vision and PRD are authoritative.

## Alternatives considered
Manual-only forever (rejected: architecture must support automatic pricing); approved range rules only (insufficient: no fixed or feature-based pricing); fixed price (rejected: wrong model for custom projects); external estimation service (rejected: cost, opacity); hybrid three-mode engine with manual default (selected direction).

## Proposed outcome (not accepted)
Hybrid quotation engine: per-service pricing mode (fixed | range | manual) stored as versioned, dashboard-configurable rules; base prices, price ranges, feature-based pricing, complexity multipliers, add-ons and discounts supported; per-service enable/disable of automatic pricing; manual review is the launch default for every service until the owner publishes approved rules. Integer minor units with currency metadata; all calculations and validation server-side; server recomputes from IDs and inputs, never trusts client totals; versioned rules with immutable pricing snapshots on submission and approval. Configurable currencies (USD default; optional EUR, GBP, EGP, SAR, AED) and budget ranges as data; no currency conversion, tax or exchange-rate integration in v1 unless explicitly approved. Customer budget, system estimate and final approved quotation are always visually distinguished; requests are never auto-rejected on budget.

## Consequences
Affected tasks: T020, T021, T022 plus admin dashboard tasks in TASK-GRAPH Rev 0.2 (T027 quotation management UI, T028 pricing rules/service catalog domain, T029 service/pricing UI, T034 dynamic quotation questions). Supersedes the Revision 0.1 manual-only proposal. Record trade-offs, version/contract changes and rejected alternatives when the owner signs off. No silent implementation before acceptance.

## Confirmation
Rule tests per mode, stale rule and schema versions, unknown IDs, multi-currency display without conversion, tampered client totals, snapshot immutability after rule edits, manual-review reasons, mode toggling per service, and no invented numbers in any state. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, or measurable quality regression.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
