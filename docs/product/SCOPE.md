# Scope and exclusions

Status: Draft - owner review required | Revision 0.2 | Date: 2026-12-17 (batch 2 owner decisions captured in docs/discovery/PHASE-00.2-DECISION-PACK.md)

## Launch scope
Public marketing site plus an interactive quotation/request journey: home, service index and details, work index and case studies, outsourcing, about/approach and contact. Quote supports single-service and complete multi-service configuration, dynamic conditional scope questions, optional budget capture, estimate preview (priced only where approved rules exist, manual review otherwise), request submission and confirmation. Design system and one shared cinematic experience with lightweight fallbacks.

The SENVADRO Admin Dashboard ships as a first-class product module (not an enterprise administration system), delivered incrementally by dependency and priority, each module an independent feature with explicit contracts, acceptance criteria and test coverage:
- Secure admin authentication with a single Admin role at launch and an extensible RBAC architecture.
- Customer service request inbox; lead management and status tracking.
- Quotation review, adjustment, approval and delivery (including branded PDF generation).
- Service catalog management (pillars, services, categories, quote eligibility).
- Portfolio and case-study management with permission-flagged optional proof fields (batch 1 rules).
- Media library and asset management.
- Company settings.
- Privacy-safe business and conversion analytics (first-party source of truth; optional consent-aware traffic provider).
- Website content management via a structured, database-backed, in-house CMS (no external headless CMS; routine updates require no deployment).
- Dynamic quotation question management (versioned schemas, conditional logic, wizard preview, submission snapshots).
- Configurable pricing rule management (three modes per service; manual review default at launch).

## Not included
Payment, signed contracts, guaranteed pricing, customer accounts, vendor marketplace, live chat, CRM dashboard, recruitment portal, blog, unrestricted drag-and-drop page builder, enterprise ERP/CRM, external headless CMS, microservices, currency conversion/tax/exchange-rate integrations, and online payments or electronic contract signing (v1, unless separately approved). No public exposure of unapproved work. Design system, typography, motion and WebGL architecture remain protected from content edits (content is separated from presentation using predefined, validated section schemas).

## Change control
Changes specify affected requirement IDs, owner approval, affected TDRs, task graph, risk and acceptance criteria before builders start. A new service can be content-only if it obeys the catalog schema. The expanded dashboard scope requires updates to PRD, architecture, database design, TDRs, task graph and acceptance criteria; implementation remains blocked until the revised specifications are formally approved.

## Reference basis
- [spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) - guidance, not copied content.
- [ExecPlans](https://github.com/openai/openai-cookbook/blob/main/articles/codex_exec_plans.md) - guidance, not copied content.
