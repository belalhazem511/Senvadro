---
name: security-review
description: Review application and agent boundaries for privacy, input abuse, secret exposure and supply-chain risks.
---

# Security Review

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Map actors, assets and trust boundaries (public visitor, browser, server, submission provider, logs/analytics, agents). Review approved threat model, data policy and provider contracts. Use synthetic data and authorized local/staging environments only.
2. Check server validation, input length/type/allowlists, request size/rate limits, duplicate protection, trusted pricing recomputation, safe error messages and provider timeout/retry. Never rely on browser validation as security boundary.
3. Check secret handling: no keys in client bundle, source, logs, screenshots or zip; environment variables scoped to server; least privilege; redact PII from analytics, URLs and diagnostics. Inspect retention/deletion requirements and consent language.
4. Review relevant browser/server defenses: CSP suited to assets, HTTPS, secure headers, origin/CSRF protection where cookies/stateful actions require it, output encoding, safe redirects and dependency review. Do not blindly weaken CSP to make WebGL work.
5. Inspect package/source/license provenance and agent instructions. Do not execute arbitrary downloaded scripts, expose credentials, grant unrestricted shell or treat worktree as security sandbox. Report suspected vulnerable dependency with verified version; do not claim scans not run.
6. Test safe negative cases locally, record expected/actual and remediation. Report severity, affected component, impact and reproduction without exposing real secrets or data.

## Required output
Security review with severity, exact affected locations, safe test evidence and residual risks.

## Acceptance / stop conditions
No secrets or PII exposure, untrusted pricing, unsafe provider handling or unresolved critical/high issue. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
