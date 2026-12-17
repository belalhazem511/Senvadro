# Visitor flows

Status: Draft - owner review required | Revision 0.2 | Date: 2026-12-17 (batch 2 owner decisions captured in docs/discovery/PHASE-00.2-DECISION-PACK.md)

## F01 - service discovery
Landing -> service index -> service detail -> related portfolio -> quote with service preselected. Preserve selection on back and provide direct contact.

## F02 - quotation
Entry from global CTA or service detail -> select one or more services (single-service or complete multi-service project) -> answer dynamic service-specific conditional scope questions -> select features, complexity, timeline and engagement model (or "request guidance") -> optional budget step (approximate range, custom entry, flexible, "not sure - help me estimate", "prefer not to disclose"; never auto-rejected) -> review editable line items with explicit priced vs manual-review status, indicative range only where approved rules exist, or clear manual-review messaging -> provide contact details and consent notice -> submit -> unique request reference, confirmation screen and confirmation email after durable acceptance, or recoverable error. Allow skipping unknown scope via "Not sure yet"; never require an exact budget; no customer account.

## F03 - work
Home selected work -> work gallery -> project case study -> related services -> quote or contact. If no verified projects, display honest capability demonstrations labeled as such and remove misleading results claims. Optional proof (metrics, logos, testimonials) renders only where permissioned and present; missing fields hide automatically.

## F04 - outsourcing
Outsourcing -> engagement model (staff augmentation, dedicated project team, fixed-scope, ongoing maintenance/support) and required roles/skills/duration -> prefilled quote or short inquiry -> receipt. No fabricated team availability.

## F05 - direct contact
Contact -> short service/message form -> validated submission -> confirmation or retry. No mandatory quote. Keyboard focus follows heading/error state, browser back works; success includes actual request reference if provider supports it.

## F06 - admin request handling (non-public)
Admin login (password + mandatory TOTP 2FA) -> request inbox -> open request with snapshot of selections, questions, answers, budget and contact data -> status pipeline (New -> Under Review -> Awaiting Customer Information -> Quotation Draft -> Approved -> Sent -> Negotiation -> Accepted/Won, plus Rejected/Lost and Cancelled) with internal notes and history -> adjust scope/line items, terms, payment terms -> explicit approval -> branded PDF quotation -> send to customer with delivery record -> analytics update. Email failure never loses a request; dashboard and database remain the system of record.

## Reference basis
- [spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) - guidance, not copied content.
