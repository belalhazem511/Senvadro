---
name: senvadro-test-driven-development
description: Use observable behavior and regression tests to drive approved feature implementation.
---

# Test Driven Development

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Translate each acceptance criterion into a testable scenario with inputs, expected outputs and negative case. Pick appropriate layer: pure domain unit, contract/integration, or browser E2E. Do not test implementation details unnecessarily.
2. Establish existing baseline. Write the smallest failing test for new behavior when feasible; verify failure is caused by missing/incorrect feature rather than a broken fixture or environment. Record actual output.
3. Implement minimal production change in owned paths to make behavior pass. Keep tests deterministic: fixed fixtures/time/seed, fake provider at contract boundary, no real personal data or live network unless explicitly authorized staging.
4. Run focused tests, then surrounding suite. Refactor only with green checks and within scope. Never delete, skip or loosen a failing test merely to pass. For visual work use approved deterministic keyframes and browser snapshots plus manual evaluation.
5. Quote coverage: no services, multiple services, incompatible/unknown IDs, stale rule version, manual review, rounding, invalid data, duplicate request, provider failure/retry. Motion coverage: reduced motion, resize, navigation and fallback.
6. Record red/green commands and results or justified alternative (e.g. existing regression test/visual baseline). Report unrun tests and why; ensure independent judge can reproduce.

## Required output
Requirement-test mapping, actual test results and regression evidence.

## Acceptance / stop conditions
Tests meaningful, repeatable and genuine; no hidden skips or invented green status. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
