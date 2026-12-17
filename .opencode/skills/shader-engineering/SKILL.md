---
name: shader-engineering
description: Design, implement or audit bounded custom GPU materials/effects with reliable fallback and measurable cost.
---

# Shader Engineering

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Establish effect purpose (surface sweep, ribbon material, data transition) and required visual keyframes. Try a standard material first. Only use a shader when it provides distinct visual value within approved budget.
2. Define vertex/fragment responsibilities, uniforms (progress, time, resolution, palette), value ranges, textures, UV behavior and color-space assumptions. Keep stable inputs and deterministic seeds; no business data in GPU uniforms.
3. Prefer bounded math, modest texture samples and predictable loops. Avoid full-screen overdraw, expensive procedural noise layers and precision-dependent artifacts. Use consistent alpha/blending and avoid flicker or clipping of text overlays.
4. Compile and inspect error output in the approved renderer, across supported device profiles. Handle nonfinite values, aspect changes, texture readiness and context restore. Provide standard material/poster when shader compile or feature detection fails.
5. Compare actual keyframes and GPU timings with shader disabled/enabled. Reduce resolution, samples or complexity if cost exceeds budget. Release textures/materials/render targets explicitly on disposal.
6. Record inputs, source ownership/license, fallback, test environment, measured frame times and known compatibility gaps. No unreviewed copied shader snippets.

## Required output
Shader contract and original implementation/review evidence with compilation and profiling results.

## Acceptance / stop conditions
Approved material, bounded inputs, no persistent compile errors or resource leak, fallback readable. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
