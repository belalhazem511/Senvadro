# OPEN-SOURCE-REFERENCES

Status: Independent research deliverable | Revision: 0.1 | Date: 2026-12-17
Evidence: GitHub REST API and npm registry readings taken 2026-12-17 (point-in-time; stars and dates drift). License strings are as reported by the source API unless noted. Selection is by technical fit for the SENVADRO eight-scene brief, NOT by popularity.

Labels: [VERIFIED] = fetched this session; [RECOMMENDATION] = engineering judgment; [UNVERIFIED] = not confirmed this session.

## 1. Core runtime stack (recommended)

| Repo | Stars (2026-12-17) | Latest activity | License | Maintenance | Verdict |
|---|---|---|---|---|---|
| https://github.com/mrdoob/three.js | 121,416 | pushed 2026-12-17 | MIT | Very active (npm three 0.187.0 same day) | Adopt - rendering engine baseline |
| https://github.com/pmndrs/react-three-fiber | 34,447 | pushed 2026-12-08 | MIT | Active (npm 9.8.2) | Adopt - React integration (TDR-006 proposed) |
| https://github.com/pmndrs/drei | 10,287 | pushed 2026-12-08 | MIT | Active (npm 10.7.9) | Adopt selectively - helpers only, tree-shake |
| https://github.com/greensock/GSAP | 32,406 | pushed 2026-11-04 | GitHub API reports null; npm license field: "Standard no charge license: https://gsap.com/standard-license"; full text fetched [VERIFIED] | Active (npm 3.15.1) | Adopt - single choreography engine (TDR-005 proposed) |
| https://github.com/pmndrs/postprocessing | 3,101 | pushed 2026-12-16 | Zlib | Active (npm 6.39.6; @react-three/postprocessing 3.2.2 npm-verified, MIT) | Adopt only if POC proves needed - see perf notes |

### Detail notes
- three.js [VERIFIED]: MeshPhysicalMaterial carries anisotropy/clearcoat/iridescence/transmission/sheen; WebGLRenderer has transmissionResolutionScale; repo ships DRACO/KTX2/meshopt/Basis loader+decoder assets and RoomEnvironment. Patterns to reuse: PMREM environment prefilter, ACES tone mapping, per-scene disposal, `renderer.info` for draw-call evidence. Performance: transmission pass allocates a per-camera render target with at least 4x MSAA resolve - the single biggest runtime cost risk for the lime glass look. Reuse: almost everything; write no fork.
- react-three-fiber [VERIFIED]: npm 9.8.2 peer deps `react >=19 <19.4`, `three >=0.156`. Canvas supports `frameloop` always/demand/never, `dpr` as [min,max] range, `performance` options; docs describe on-demand rendering via `frameloop="demand"` + `invalidate()` and warn about synchronous animation jumps under demand rendering [VERIFIED docs/advanced/scaling-performance.mdx]. Patterns: reuse geometries/materials globally, useLoader cache, invalidate() as a flag. Perf: demand rendering is the offscreen/idle suspension lever.
- drei [VERIFIED]: `View` uses gl.scissor to cut one canvas into DOM-tracked viewports ("multiple views with a single, performant canvas"); requires R3F >^8.1.0 for non-fullscreen roots. `MeshTransmissionMaterial` documented as an extra render pass, recommends tiny roughness buffers (example 32x32) and offers shared `buffer`/transmissionSampler. `Environment` presets pull from HDRI Haven; for production ship local HDRIs instead of CDN presets [RECOMMENDATION - offline determinism and license manifest]. Also ships AdaptiveDpr, AdaptiveEvents, PerformanceMonitor, BVH helpers, Instances/Merged (README verified). Perf: adopt only what is used; drei is a large package - measure bundle impact.
- GSAP [VERIFIED]: repo dist contains ScrollTrigger, SplitText, Observer, ScrollToPlugin, Flip (Flip.min.js fetched, 200). Standard "No Charge" license text fetched: free for commercial and non-commercial use as long as end users are not charged a fee to use the product; charging end users an access/usage/license fee requires a Business membership. [RECOMMENDATION] SENVADRO marketing site and quotation flow do not charge end users to access the site, so the no-charge license appears to apply; have the owner/legal confirm before release, especially if GSAP code is ever reused inside a paid client deliverable. Patterns: one owner per animated property (TDR-005), ScrollTrigger scrub for scene rows, SplitText for kinetic headlines, Flip for shared elements, matchMedia for reduced motion.
- postprocessing [VERIFIED npm]: Zlib license (permissive, not MIT). Use only the effects that earn their cost (SMAA/FXAA, optional single bloom, optional vignette/grain) [RECOMMENDATION]. n8ao is a dependency of @react-three/postprocessing (npm verified) - ambient occlusion is expensive; desktop-only at most [RECOMMENDATION].

## 2. Scroll and smoothing

| Repo | Stars | Latest activity | License | Notes |
|---|---|---|---|---|
| https://github.com/darkroomengineering/lenis | 17,866 | pushed 2026-12-16 | MIT | npm `lenis` 1.3.31 active; old `@studio-freight/lenis` 1.0.42 is legacy. [RECOMMENDATION] Keep conditional per TDR-005: native scroll authoritative; adopt only on documented POC evidence. |

## 3. Text in 3D / DOM

| Repo | Stars | Latest activity | License | Notes |
|---|---|---|---|---|
| https://github.com/protectwise/troika | 2,018 | pushed 2026-11-28 | MIT | troika-three-text npm 0.54.0. Use only for in-canvas micro text; headlines stay DOM [RECOMMENDATION]. |

## 4. Asset pipeline tooling

| Repo | Stars | Latest activity | License | Notes |
|---|---|---|---|---|
| https://github.com/donmccurdy/glTF-Transform | 2,177 | pushed 2026-12-10 | MIT | npm 4.5.1. CLI verified in README: `gltf-transform optimize`, `draco`, `meshopt --level medium`, `textureCompress` (WebP via Sharp), KTX2/Basis Universal path. Primary pipeline tool [RECOMMENDATION]. |
| https://github.com/zeux/meshoptimizer | 9,531 | pushed 2026-12-13 | MIT | Encoder for meshopt + simplifier; three.js ships `meshopt_decoder.module.js` [VERIFIED tree]. |
| https://github.com/google/draco | 7,590 | pushed 2026-12-02 | Apache-2.0 | three.js ships DRACOLoader + gltf decoder libs [VERIFIED tree]. Alternative to meshopt - pick one at runtime [RECOMMENDATION]. |
| https://github.com/BinomialLLC/basis_universal | 3,173 | pushed 2026-12-07 | Apache-2.0 | Basis/KTX2 texture codec; three.js ships basis transcoder [VERIFIED tree]. |
| https://github.com/KhronosGroup/KTX-Software | 1,429 | pushed 2026-12-14 | API reports NOASSERTION - verify before redistribution [UNVERIFIED] | ktx2 tools. |
| https://github.com/CesiumGS/gltf-pipeline | 2,139 | pushed 2026-06-23 | Apache-2.0 | Optional Node pipeline helper; less active than gltf-transform. |
| https://github.com/KhronosGroup/glTF-Validator | 502 | pushed 2026-11-24 | Apache-2.0 | Asset QA gate in CI later [RECOMMENDATION]. |
| https://github.com/pmndrs/gltfjsx | 5,909 | pushed 2024-11-04 | MIT | Stale (last push >2 years). Use only as a dev-time JSX generator; do not depend on it at runtime [RECOMMENDATION]. |

## 5. Spatial/perf helpers

| Repo | Stars | Latest activity | License | Notes |
|---|---|---|---|---|
| https://github.com/gkjohnson/three-mesh-bvh | 3,650 | pushed 2026-12-16 | MIT | BVH raycasting for cheap picking on dense meshes; useful if service-scene raycasting gets heavy [RECOMMENDATION]. |
| https://github.com/yomotsu/camera-controls | 2,465 | pushed 2026-10-21 | MIT | Smooth camera transitions; note: camera is storyboard-owned, so only adopt if pointer-parallax damping needs it [RECOMMENDATION]. |
| https://github.com/pmndrs/math (formerly maath) | 1,363 | pushed 2026-12-16 | MIT | Drei depends on it; math/easing helpers. |
| https://github.com/pmndrs/three-stdlib | 863 | pushed 2026-06-26 | MIT | Bundled three examples for non-R3F use; prefer three.js examples directly. |

## 6. Tooling / authoring (not runtime)

| Repo | Stars | Latest activity | License | Notes |
|---|---|---|---|---|
| https://github.com/blender/blender | 23,791 | pushed 2026-12-17 | API reports NOASSERTION; Blender is known to be GPL - [UNVERIFIED] this session | Asset authoring tool. Using GPL software to produce and export independent assets does not make the assets GPL [ASSUMPTION - confirm policy]. |
| https://github.com/theatre-js/theatre | 13,330 | pushed 2024-08-14 | Apache-2.0 | Motion editor; stale (last push 2024). [RECOMMENDATION] Skip for v1: GSAP timelines + Figma storyboard cover authoring; revisit only if choreography editing becomes a pain point. |
| https://github.com/gkjohnson/three-gpu-pathtracer | 2,171 (search API, 2026-12-17) | not fetched | not fetched [UNVERIFIED] | Possible offline tool for pre-baked hero stills/posters if real-time photorealism needs a higher-quality poster. License/activity must be checked before use. |

## 7. Considered and rejected (with reason)

| Candidate | Reason |
|---|---|
| pmndrs/react-spring (29,391 stars, MIT, active) | Redundant second animation engine; TDR-005 requires exactly one owner per animated property. Popularity is not a reason to violate that. |
| Motion (framer-motion) | Same redundancy reason (explicitly rejected in TDR-005 alternatives). |
| A second 3D engine (Babylon.js etc.) | TDR-006 scope: one engine; no dual-stack. |
| WebGPU-first renderer | MDN: WebGPU API is "Limited availability - not Baseline" [VERIFIED]; TDR-006 defers evaluation until after POC. |
| Theatre.js | Stale since 2024; authoring overlap with GSAP. |
| Per-section canvases | Rejected by TDR-004 shared-renderer direction. |

## 8. Asset sources (license-first; detail in 3D-ASSET-PIPELINE.md)

- Poly Haven (HDRIs, textures, models): "Our assets are all licensed as CC0, which is effectively Public Domain" [VERIFIED from polyhaven.com/license fetched 2026-12-17]. Recommended default for studio HDRIs and PBR texture bases.
- Other sources (ambientCG, Kenney, Quaternius, commercial marketplaces) were NOT license-verified this session [UNVERIFIED] - verify before use.

## 9. Maintenance and risk summary [RECOMMENDATION]
- Core five (three, R3F, drei, GSAP, lenis-if-used) are all actively pushed within days of 2026-12-17 - low abandonment risk.
- Pin exact versions at install time (no ^ drift) and record them in the lockfile + asset manifest, per ASSET-PIPELINE.md step 7.
- Watch items: R3F peer range `react >=19 <19.4` (React version must stay inside that window) [VERIFIED]; drei bundle size; postprocessing Zlib license compatibility (permissive, low risk) [RECOMMENDATION - confirm with owner]; GSAP no-charge license boundary for any future paid-product reuse.
- No library here is adopted for popularity alone; each maps to a specific scene requirement in SCENE-FEASIBILITY.md.

## Reference basis
GitHub REST API /repos and /git/trees (fetched 2026-12-17); npm registry latest metadata (fetched 2026-12-17); raw file fetches from repo default branches; gsap.com/community/standard-license; polyhaven.com/license; docs/design/DESIGN-SYNTHESIS.md; docs/decisions/TDR-004/005/006.
