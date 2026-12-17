---
name: 3d-asset-optimization
description: Prepare and audit brand models, textures and visual assets for fast delivery and reliable rendering.
---

# 3D Asset Optimization

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Verify approved source geometry and usage rights; keep original source separate from delivery exports. Record asset owner, version and intended scene. Do not use a mock logo as production identity.
2. Inspect topology, scale, axes, origin, UVs, normals, material count, triangle count and animation tracks. Simplify invisible geometry and merge compatible primitives only if visual fidelity and editability are preserved.
3. Export approved GLB or equivalent; choose compression only after measuring bytes and decode cost with supported loaders. Size textures to actual screen usage; use appropriate color-space and compression profiles. Generate mobile/low-tier variants and poster.
4. Create manifest with logical ID, path, source/license, checksum, bytes, triangle/material/draw-call estimates, texture dimensions, decode dependencies and fallback. Verify file paths and missing textures.
5. Test loading on representative network, decoding and first render on named device. Compare silhouette, edge quality, reflections and colors against approved frames. Load heavy media after critical DOM; prevent layout shift with reserved dimensions.
6. Measure memory and repeated route changes; dispose resources safely, without destroying shared assets still used. Document trade-offs and rejected exports.

## Required output
Versioned asset manifest, optimized exports if authorized, visual comparison and performance evidence.

## Acceptance / stop conditions
Brand fidelity, rights verified, bounded bytes/decode, poster and mobile variant, no missing references. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
