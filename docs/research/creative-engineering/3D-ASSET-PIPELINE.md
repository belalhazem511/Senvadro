# 3D-ASSET-PIPELINE

Status: Independent research deliverable | Revision: 0.1 | Date: 2026-12-17
Question answered: how can the Figma V5 raster artwork become production-ready 3D scenes, what can be generated programmatically, what needs professional modeling, and which free/commercial sources are legitimate.

Labels: [VERIFIED] fetched this session; [RECOMMENDATION] judgment; [ASSUMPTION]; [UNVERIFIED] not confirmed.

## 0. Ground rule (project contract)
Figma raster artwork is reference and poster material only, never geometry (FIGMA-MAP.md section 0/4). Every runtime asset must be real geometry, a real texture, or a real DOM/media element. No renamed screenshots.

## 1. Asset inventory derived from Figma inspection (2026-12-17)

| Asset | Scene(s) | Nature in design | Build route |
|---|---|---|---|
| Folded ribbon sculpture ("Ribbon", "Unfolding", "Return fold") | 01, 02, 08 | Photoreal brushed metal + lime glass ribbon | Procedural geometry [RECOMMENDATION] |
| "Instrument" (dock + glass fins + screen plane) | 04 | Product-like hero object | Procedural primitives + PBR [RECOMMENDATION] |
| Exploded stack: cover / lime layer / PCB / chassis ("Architecture") | 05 | Exploded-view assembly | Procedural layers or small GLB [RECOMMENDATION] |
| Fin arrays + fiber strands ("Bridge") | 06 | Instanced fins, glowing strands | InstancedMesh + curves [RECOMMENDATION] |
| Device mockup (phone) + project screenshots | 03 | Real media planes | DOM/CSS-3D or textured planes; device mockup GLB [RECOMMENDATION] |
| Environment images (canyon, navy, studio) | 03 | Photographic backdrops | Image textures (WebP/AVIF/KTX2) [RECOMMENDATION] |
| "Fold" preview icon | 07 | Small brand mark | SVG/CSS or tiny GLB; scene 07 is DOM-only [RECOMMENDATION] |
| Posters for every scene | all | LCP + fallback | Pre-rendered stills from Blender or from the real scene [RECOMMENDATION] |

## 2. What can realistically be generated programmatically vs modeled

Programmatically (recommended, no external modeling needed) [RECOMMENDATION]:
1. Ribbon sculpture: a swept ribbon (custom BufferGeometry along a Catmull-Rom/CubicBezier path with Frenet frames, constant-width cross-section with slight bevel, twist parameter). Fold states = vertex-shader deformation driven by a single progress uniform, so the "open fold / follow ridge / enter glass" keyframes are shader states, not separate meshes. Same geometry serves Scenes 01/02/08 (shared element, verified design reuse).
2. Instrument: rounded metallic base (lathe/extrude), 3-5 vertical glass fins (boxes with transmission), dark screen plane with a texture. All primitives.
3. Exploded stack: four rounded slabs + a few instanced screws/chips; parts are transform-animated (no rig).
4. Fin arrays: InstancedMesh of fin boxes (verified heatsink look); strands: TubeGeometry or line ribbons along curves with emissive shader.
5. Gallery: textured planes; the "device" can be a textured rounded-box or a DOM phone frame with a screenshot.
6. Environments/lighting: HDRI from Poly Haven (CC0) prefiltred via PMREM.

Requires professional or semi-professional modeling [RECOMMENDATION]:
1. If the owner requires the exact Figma-approved "S contour" silhouette to be hit precisely, budget a Blender modeling pass with silhouette-matching against the Figma export (iterative, reviewable). Procedural first, artist fix-up only if approval fails.
2. Photoreal device mockups for Scene 03 if CSS/planar mockups do not meet the fidelity bar: a licensed phone GLB (commercial marketplace) or a CC0 model - both [UNVERIFIED] license-wise this session; verify before purchase/download.
3. Photographic project imagery: must be genuine or clearly illustrative (design already carries ILLUSTRATIVE CONCEPT badges) - this is content work, not 3D work.

Rigs: none of the eight scenes needs a character/skeletal rig [RECOMMENDATION]. Assembly animation = transforms; ribbon = shader deformation.

## 3. Recommended toolchain (no installs performed)

Stage 1 - authoring:
- Blender (free, GPL software; verify asset-policy note in OPEN-SOURCE-REFERENCES.md) for posters, silhouette fix-ups, baked texture maps (brushed-metal normal/roughness, caustics), and final still renders of fallback posters [RECOMMENDATION].
- Procedural generation in three.js/R3F for everything that must animate (ribbon, fins, stack, strands) [RECOMMENDATION].

Stage 2 - export and optimization (glTF-Transform CLI, commands verified in its README [VERIFIED]):
- `gltf-transform optimize input.glb output.glb --texture-compress webp` (general optimize)
- `gltf-transform draco in.glb out.glb --method edgebreaker` (geometry, alternative)
- `gltf-transform meshopt in.glb out.glb --level medium` (geometry + morph + animation; preferred with three.js meshopt decoder [RECOMMENDATION])
- KTX2/Basis path for textures via textureCompress + KTX2 (README: "improve VRAM usage and performance with KTX2 and Basis Universal" [VERIFIED]).
- `KhronosGroup/glTF-Validator` as a CI gate later [RECOMMENDATION].

Stage 3 - runtime:
- three.js GLTFLoader + (meshopt_decoder OR DRACOLoader) + KTX2Loader + transcoder wasm (all present in three.js repo [VERIFIED tree]).
- PMREM environment prefilter once at load; dispose on route exit.

## 4. Compression and format decisions [RECOMMENDATION]

| Data | Format | Rationale |
|---|---|---|
| Ribbon/stack/instrument geometry | Procedural (no file) or meshopt-compressed GLB if modeled | Zero transfer for procedural; meshopt decodes fast [RECOMMENDATION] |
| Static meshes (if any) | GLB + meshopt, quantization medium | Smaller, fast decode; DRACO alternative only if ratio wins (measure, do not assume) |
| PBR textures | KTX2 (UASTC for hero quality, ETC1S for generic) + WebP fallback | VRAM-friendly, GPU-sampled; WebP/AVIF for DOM images |
| Environment | .hdr or .exr, prefiltered once to PMREM cube | Shipped locally, not via drei CDN presets [RECOMMENDATION] |
| Project imagery | AVIF/WebP responsive sizes | Matches ASSET-PIPELINE.md step 4 |
| Posters | AVIF/WebP <=200 KB (target from PERFORMANCE-BUDGET.md) | LCP + WebGL fallback |

Budget alignment (superseded note, Judge finding F-19): the authoritative docs/motion/PERFORMANCE-BUDGET.md Rev 0.2 sets mobile poster at most 220KB and initial compressed JS under 170KB; those contract values supersede the older research figures (200KB poster, 180KB gzip). Initial 3D transfer target <=1.5 MB after content remains advisory until POC-05 measurement.

## 5. Material generation [RECOMMENDATION]
- Brushed metal: bake a tangent-space normal map (fine parallel grooves) + roughness variation in Blender, OR generate the stripe map procedurally in shader; pair with MeshPhysicalMaterial anisotropy on desktop tier.
- Lime glass: transmission material with attenuationColor; bake caustics texture for the Scene 02 floor (real-time caustics out of budget).
- Single shared material set across scenes for coherence (DESIGN-SYNTHESIS material vocabulary: brushed titanium, lime glass, satin silver, copper accent, black steel, daylight).
- All maps authored in linear workflow; color management on (three.js ColorManagement enabled by default post-r150) [RECOMMENDATION].

## 6. Legitimate asset sources

Free (license verified this session):
- Poly Haven - CC0 HDRI/texture/models [VERIFIED: polyhaven.com/license states all assets CC0]. Primary source for studio HDRIs and PBR base maps.

Free (license NOT verified this session) [UNVERIFIED - verify before use]:
- ambientCG (reported CC0), Kenney (reported CC0), Quaternius (reported CC0), Khronos glTF Sample Models (per-model licenses).

Commercial (verify terms before purchase):
- Phone/device mockup GLB marketplaces (e.g. Sketchfab store, TurboSquid, BlenderKit subscription) - licenses vary per asset; record in the asset manifest with checksum per ASSET-PIPELINE.md step 7.
- HDRi sites other than Poly Haven (e.g. hdrihaven successor links via drei presets point to Poly Haven anyway [VERIFIED from drei environment docs]).

Do not: copy geometry, textures or shaders from reference sites or proprietary portfolios (DESIGN-SYNTHESIS section 7; AGENTS.md no unreviewed external code).

## 7. Animation rigs and shader-based transformation
- Ribbon deformation: vertex shader (progress uniform) - reversible, resolution-independent, zero per-frame CPU [RECOMMENDATION].
- Exploded view: GSAP timeline over part transforms, scrubbed by ScrollTrigger; deterministic from progress (reverse-safe) [RECOMMENDATION].
- Service states: crossfade/morph between three configurations via scale/opacity + material swap, or morph targets if geometry differs (morph targets supported by meshopt compression [VERIFIED from gltf-transform README wording "morph targets and keyframe animation"]) [RECOMMENDATION].
- No skeletal animation planned; if ever needed, glTF animation + meshopt keeps it in budget.

## 8. Image-sequence and video fallbacks [RECOMMENDATION]
For devices where WebGL fails or reduced-motion applies:
1. Primary fallback = static poster per scene (project rule; cheapest, matches POC test 8).
2. Optional richer fallback = short MP4/WebP animation of the ribbon (only if posters prove insufficient); cost: bandwidth, no interactivity; do not ship as default.
3. Image sequences (WebP frame sets) are the last resort: high transfer cost, only for one hero moment if the owner insists; must not block LCP.

## 9. Pipeline validation checklist (for later tasks)
1. Every asset: source URL, license, checksum, approval recorded (ASSET-PIPELINE.md step 7).
2. glTF-Validator passes; triangle counts and texture memory recorded per scene.
3. Load test: 3D payload within budget; poster shown until ready; no layout shift.
4. Dispose test: repeated route navigation does not grow GPU/CPU memory (TDR-006 confirmation criteria).
5. License review: GSAP no-charge boundary, KTX-Software NOASSERTION, Blender policy, any purchased model terms.

## Reference basis
Figma MCP inspection (nodes 2:2, 6:410, section screenshots); glTF-Transform README (fetched 2026-12-17); three.js repo tree; drei environment docs; polyhaven.com/license; docs/motion/ASSET-PIPELINE.md; docs/motion/PERFORMANCE-BUDGET.md; docs/design/FIGMA-MAP.md sections 4-5.
