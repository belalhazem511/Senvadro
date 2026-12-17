---
name: figma-handoff
description: Translate approved Figma design and motion references into explicit implementation contracts and browser comparisons.
---

# Figma Handoff

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Identify exact approved file/page/frame/node/version and viewport. If only flattened artwork is available, distinguish visible geometry from unknown component structure, interactions and motion timing; ask for missing decisions.
2. Extract or record approved tokens, type styles, layout/grid, spacing, constraints, media crop, component variants and states. Resolve differences between desktop/tablet/mobile frames rather than guessing scaling.
3. Map frames to routes, semantic components and owned module paths. Define component props/variants, error/loading/empty and keyboard/touch states absent from art. Use shared tokens; do not hardcode every pixel or replace brand assets.
4. Capture interaction contracts: trigger, target state, duration/easing, scroll progress, interruption/focus, reduced-motion and mobile alternative. Static frames do not prove prototype reactions; mark unverified behavior explicitly.
5. Export only approved assets with correct rights, formats and resolution. Keep vector source separate from optimized output. Do not change Figma file without owner authorization.
6. Validate running browser at matching viewport and actual fonts/assets; capture screenshot comparison and deviations. Request approval for intentional differences.

## Required output
Frame-to-route/component map, tokens/state/motion contract, asset list and visual evidence.

## Acceptance / stop conditions
Exact reference version, missing behaviors flagged, no silent redesign or unapproved asset substitution. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
