---
name: quotation-engineering
description: Implement or review the multi-service quotation wizard and request pipeline without invented rates or untrusted client pricing.
---

# Quotation Engineering

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Read QUOTATION-SPEC, PRD, API contracts and TDR-011. Confirm approved service IDs, conditional questions, currency, rate/rule version, scope boundaries and manual-review policy. If rates are absent, present custom quote request; never invent an estimate.
2. Keep catalog, validation, pricing and request submission as separate responsibilities. Use typed normalized selections and pure calculation; use integer minor units for approved monetary amounts, explicit currency and version. Define rounding, bundle overlap and incompatible options from approved rules.
3. Wizard state supports service multi-selection, conditional requirements, timeline, engagement model, review, contact and confirmation. Preserve valid answers when navigating back; prune stale conditional fields when dependencies change. Do not persist PII in local draft or URL.
4. Revalidate and recompute on server; client totals are advisory only. Reject unknown IDs, invalid counts, bounds, incompatible combos and stale versions with a clear correction path. Distinguish priced estimate, partial/unpriced and manual review; never represent a nonbinding estimate as final contract.
5. Collect only needed contact information after configuration. Use approved storage/provider, server validation, rate limit, idempotency, timeout/retry and safe errors. Confirmation must reflect actual provider result, never fake successful submission. Prevent PII leakage in analytics/logs.
6. Test multi-service, empty, back/edit, invalid/unknown inputs, stale rules, tampered client total, rounding, duplicate submission, provider failure and retry. Cover keyboard/mobile/accessibility. Run staging with synthetic contact data only.

## Required output
Domain rules and tests, API validation evidence, wizard E2E and staging submission evidence; unresolved pricing flagged.

## Acceptance / stop conditions
No invented pricing; authoritative server, clear manual route, duplicate-safe submission, privacy and recovery verified. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
