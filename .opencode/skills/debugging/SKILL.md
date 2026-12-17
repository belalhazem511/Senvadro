---
name: debugging
description: Diagnose defects systematically and fix the smallest verified root cause within approved scope.
---

# Debugging

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Record exact SHA/environment, route/state, steps, input, expected and actual. Reproduce reliably or state intermittent conditions; preserve existing user changes and evidence.
2. Identify first failing boundary: request, validation, domain calculation, provider, rendering, lifecycle, browser event or GPU. Inspect logs and stack traces with secrets/PII redacted. Do not make speculative broad rewrites.
3. Form ranked hypotheses and one discriminating check per hypothesis. Change one variable at a time. For animation investigate property ownership, timeline cancellation, resize/scroll state and resource lifecycle; for quote check stale rules, duplicate requests and provider result.
4. Confirm root cause by observing failing condition and reproducing a correction. Write regression test or deterministic browser reproduction before patch when feasible. Escalate if fix crosses ownership or accepted contract.
5. Apply minimal fix, run targeted and surrounding tests, inspect diff. Retest original reproduction plus adjacent edge cases, including navigation/remount if relevant.
6. Report root cause, evidence, exact changes, test commands, residual uncertainty and any follow-up. Do not claim fixed if reproduction unavailable or verification fails.

## Required output
Root-cause report, minimal patch if authorized, regression evidence and status.

## Acceptance / stop conditions
Verified original failure resolved; no collateral change, hidden workaround or unsupported certainty. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
