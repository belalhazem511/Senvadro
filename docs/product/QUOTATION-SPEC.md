# Quotation builder specification

Status: Draft - owner review required | Revision 0.2 | Date: 2026-12-17 (batch 2 owner decisions captured in docs/discovery/PHASE-00.2-DECISION-PACK.md; not yet approved in APPROVAL-GATES.md)

## Purpose and semantics
A prospect configures an individual service or a complete multi-service project and submits a tailored quotation request. Estimates are indicative, never contracts or payments. Every service carries one of three pricing modes: fixed price, estimated price range, or custom quotation requiring manual review. Manual review is the default launch mode: the architecture supports automatic pricing from day one, but public numerical estimates remain disabled until owner-approved pricing rules are configured. No price may be invented. If pricing information is incomplete, never display a misleading total; clearly explain that additional services require manual review. All automated estimates are indicative and subject to final scope confirmation. All calculations are validated server-side.

## Steps and fields
1. Services: multi-select approved service IDs across all three pillars; single-service requests and multi-service projects both supported; deduplicate overlapping bundled work using catalog rules.
2. Scope: dynamic, service-specific conditional questions loaded from versioned quotation schemas (admin-managed); select features, complexity, timeline and engagement model (staff augmentation, dedicated project team, fixed-scope, ongoing maintenance/support, or "request guidance from the team"); include "not sure". No confidential documents or uploads in v1.
3. Budget (optional): approximate budget range, custom budget entry, flexible budget (open to recommendations), "not sure yet - help me estimate", "prefer not to disclose". Budget ranges and available currencies are configurable through the admin dashboard. Currencies: USD as default, optional EUR, GBP, EGP, SAR, AED. No currency conversion, tax calculation or exchange-rate integration in v1 unless explicitly approved. Until approved budget ranges exist, custom and non-numerical options remain available without invented values. The customer budget is a qualification signal only - never a calculated service price and never a binding commitment; requests are never auto-rejected on budget. The interface must distinguish: customer available budget vs system-generated estimated quotation vs final approved quotation.
4. Review: live quotation summary with selections, question and answer set, line items with explicit priced vs manual-review status per line, currency, schema and rule versions, assumptions and exclusions; back and edit without data loss.
5. Request: name, work email, optional company/phone, message and privacy acknowledgement where required. Submit once; accessible error summary; retry with the same idempotency key; receipt only after durable acceptance; after acceptance send the customer confirmation email and notify configured administrators.

## Pricing contract
Catalog and quotation schemas are versioned and owner-approved. Per-service pricing mode: fixed | range | manual. Money uses integer minor units with currency metadata; quantity and min/max constraints; line items have unique IDs and explicit calculation order; discounts, add-ons, complexity multipliers and feature-based pricing apply only when configured server-side. Server recomputes from IDs and inputs, never trusts client totals. Reject unknown IDs and negative quantities; no floating-point currency math. Catalog or schema version mismatch prompts refresh/review, never a silent price change. Manual scope returns estimateStatus=manual_review with reasons; never coerce unknown to zero. Every submitted request stores an immutable snapshot of the exact question schema, answers and pricing state used at submission; approved quotations keep immutable snapshots and revision history. Budget ranges and currencies are dashboard-configurable data, not code.

## State
select -> scope -> budget -> delivery -> review -> contact -> submitting -> success/error; changes invalidate the old preview. Semantic forms and fieldsets, focus next heading, allow back; no WebGL inside the wizard. Persist non-PII draft only with approved policy and expiry; no personal details in URL/localStorage/analytics.

## Acceptance
Single-service and multi-service selection with preselected routes; all five budget options; priced and manual-review lines clearly distinguished; unknown price; stale schema/rule versions; edit/back/refresh; duplicate retry; provider failure; reduced motion; mobile and keyboard; server-side recompute proven; snapshots retained after schema or pricing changes; no invented numbers anywhere. See architecture API contracts, TDR-008 and TDR-011.

## Reference basis
- [spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) - guidance, not copied content.
- [OWASP](https://cheatsheetseries.owasp.org/) - guidance, not copied content.
