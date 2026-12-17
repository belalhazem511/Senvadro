# 3D and media pipeline

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

1. Receive approved vector, source project rights and fonts. 2. Create low-complexity logo mesh with correct normals/UVs and bevels; keep editable source separately. 3. Export GLB/glTF; evaluate mesh compression and texture compression on target devices. 4. Generate poster and mobile variants, responsive AVIF/WebP images and meaningful alt. 5. Check asset size, triangles, draw calls, texture memory, license and silhouette. 6. Lazy load enhancement after primary content; preload only proven critical poster/font. 7. Version manifest with source/license/checksum and approval. No stock “client” mockups. No production mesh supplied yet.

## Reference basis
- [Three.js](https://github.com/mrdoob/three.js) — guidance, not copied content.
- [R3F performance](https://r3f.docs.pmnd.rs/advanced/pitfalls) — guidance, not copied content.

## Revision 0.2 note (2026-12-17)
Exported Figma reference assets are inventoried with provenance, dimensions and ship/reference rules in docs/motion/ASSET-MANIFEST.md (43 verified files: 13 screenshots, 13 v4, 17 v5; zero duplicates, 2026-12-17). Temporary Figma MCP URLs are never committed; only locally downloaded files live in assets/figma/. The production replacement matrix (which raster must become procedural/GLB/PBR/KTX2 work) is in that manifest; V4 animal imagery must not ship.

## Research integration note (2026-12-17)
Verified command set and format matrix for gltf-transform (optimize, meshopt, draco, textureCompress), KTX2 and meshopt are recorded in docs/research/creative-engineering/3D-ASSET-PIPELINE.md. TDR-006 keeps WebGL as the baseline (WebGPU is not Baseline per MDN), with KTX2/DRACO/meshopt compression and adaptive tiers. License review evidence for KTX-Software (NOASSERTION) and any purchased model terms is required before release.
