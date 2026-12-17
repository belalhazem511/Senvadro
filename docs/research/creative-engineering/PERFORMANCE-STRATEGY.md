# PERFORMANCE-STRATEGY

Status: Independent research deliverable | Revision: 0.1 | Date: 2026-12-17
Scope: mobile GPU optimization, adaptive rendering quality, asset compression/loading, measurement method and reduced-motion behavior for the eight-scene cinematic homepage. All budgets below are PROPOSALS inherited from docs/motion/PERFORMANCE-BUDGET.md (Draft, ratifiable after T005) plus research recommendations; none are measurements. Application tests: NOT RUN (no framework installed).

Budget supersession note (Judge finding F-19, 2026-12-17): the authoritative performance contract is docs/motion/PERFORMANCE-BUDGET.md Rev 0.2 and POC-PHASE.md Rev 0.2. Its targets (mobile poster at most 220KB; initial compressed JS under 170KB) supersede the advisory research figures used below (poster 200KB; critical JS 180KB gzip). Where this research document differs, the contract wins; use 220KB/170KB for POC acceptance.

Labels: [VERIFIED] source capability confirmed this session; [RECOMMENDATION]; [RISK].

## 1. Budgets to preserve (from PERFORMANCE-BUDGET.md, Draft)

- Field targets: LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1 at p75.
- Lab: 60 fps on the named mid-range desktop rig during the key scroll segment; median frame time ~16.7 ms; avoid sustained > 33 ms.
- Transfer: hero poster <= 200 KB; critical route JS <= 180 gzip (excluding deferred 3D); initial 3D <= 1.5 MB after content.
- DPR capped ~1.5-2 desktop, lower on weak devices.
- Capture 3 repeat runs with recorded network/CPU settings, WebGL capabilities, bundle report, memory after repeated navigation. Never claim field performance from Lighthouse alone.

## 2. Device quality tiers [RECOMMENDATION]

| Tier | Trigger (approx) | DPR | Geometry | Materials | Post | Scene behavior |
|---|---|---|---|---|---|---|
| T0 High | Desktop 1440/1920, strong GPU | 1.5-2.0 (clamped) | Full ribbon + components | Transmission on (scaled), anisotropy on, real-time shadow | Optional grain/dither, optional bloom (scene 06 only) | Continuous camera, full keyframes |
| T1 Medium | Tablet 768, mid desktop | 1.0-1.5 | Reduced segment counts | Transmission with reduced transmissionResolutionScale [VERIFIED capability], anisotropy off if needed | Grain only | Same choreography, fewer particles/passes |
| T2 Low | Mobile 390, weak GPU | 1.0 (or 0.75 under stress) | Simplified geometry, fewer instances | Opaque glossy approximation instead of transmission | None | Poster-first, reduced motion, still frames per storyboard mobile notes |
| T3 Fail | No WebGL / context loss / user setting | n/a | n/a | n/a | n/a | Static poster + full DOM content |

Tier selection: feature detection + quick capability probe at runtime, refined by measured frame-time feedback [RECOMMENDATION]; screen width alone is not a proxy for GPU power (RISK).

## 3. Adaptive rendering techniques [RECOMMENDATION, grounded in verified capabilities]

1. Adaptive DPR: R3F Canvas accepts `dpr` as a [min, max] range and `performance` options [VERIFIED docs/API/canvas.mdx]. drei ships AdaptiveDpr, AdaptiveEvents and PerformanceMonitor [VERIFIED README]. Use one mechanism (drei PerformanceMonitor + Canvas dpr range), not several.
2. On-demand rendering: `frameloop="demand"` + `invalidate()` when scenes can rest [VERIFIED docs/advanced/scaling-performance.mdx]. During active scroll segments the canvas runs `always` for the in-view section and demand/idle elsewhere [RECOMMENDATION]. Watch the documented caveat: synchronous animations under demand rendering can jump - schedule invalidate() before starting the animation [VERIFIED doc warning].
3. Offscreen suspension: stop rendering when the experience layer leaves the viewport (IntersectionObserver) and on route exit; dispose GPU resources (TDR-006 confirmation criteria).
4. Transmission budget: at most one transmission pass per frame; lower `renderer.transmissionResolutionScale` on T1/T2 [VERIFIED]; drei MeshTransmissionMaterial uses an extra scene pass and recommends tiny buffers (32x32 for roughness blur) [VERIFIED]; consider `transmissionSampler` mode when several transmissive materials share one sample [VERIFIED].
5. Draw-call control: InstancedMesh for fins/strips/chips (scene 05/06), merged geometries (drei Merged), shared materials across scenes (two-material system), frustum culling on.
6. Shadow discipline: one shadow-casting light at most, small shadow map, disabled on T2 [RECOMMENDATION].
7. Post-processing: default OFF; if enabled, one SMAA/FXAA pass plus at most one bloom (scene 06 strands) plus grain; ambient occlusion (n8ao) desktop-only if at all [RECOMMENDATION - cost caution].
8. Banding control: dark scenes (32-55% light) band at 8-bit; add subtle dither/grain - cheap and prevents false material-defect reports [RECOMMENDATION].
9. Texture memory: KTX2 [VERIFIED tooling], max texture size by tier (2048 desktop / 1024 mobile [RECOMMENDATION]), mipmaps on, dispose on exit.
10. Memory: no leaked render targets after route changes; verify with renderer.info and heap snapshots in the POC (TDR-006 confirmation).

## 4. Asset loading strategy [RECOMMENDATION]

1. Critical path: HTML/CSS/font/poster only. Poster (<= 200 KB) paints immediately; LCP measured on poster or content, never on WebGL.
2. Deferred: 3D bundle + HDRI + GLB (if any) load after first content render; <= 1.5 MB initial 3D target.
3. Compression: meshopt geometry (preferred; gltf-transform `meshopt --level medium` [VERIFIED command]) or DRACO - ship one decoder only; KTX2 for textures with WebP fallback; AVIF/WebP for DOM images.
4. Preload only proven-critical assets (poster, primary font) - matches ASSET-PIPELINE.md step 6.
5. Env/PMREM computed once at load; never per frame.
6. Streaming: scene modules lazy-loaded per connected-scene group so Scene 03/04 work does not block Scene 01 [RECOMMENDATION].
7. Cache headers immutable for hashed assets; version manifest with checksum (ASSET-PIPELINE.md step 7).

## 5. Mobile GPU specifics [RECOMMENDATION]

- Tile-based GPUs (Mali/Adreno/Apple) tolerate MSAA better than full-screen post passes; avoid stacked full-screen passes (RISK).
- Transmission and real-time reflections are the top mobile killers; gate them to T0/T1 [VERIFIED cost structure].
- Touch: no hover-dependent scene behavior; tap targets >= 44 px; storyboard already prescribes stills and short crops on mobile [VERIFIED notes].
- No pinned scroll sections on phones (STORYBOARD.md rule); keep conversion path short.
- Overheating guard: if frame time stays > 33 ms for a sustained window, drop a tier immediately (POC test 6) [RECOMMENDATION].
- Battery: pause rendering when the tab is hidden (visibilitychange) [RECOMMENDATION].

## 6. Reduced motion and failure fallbacks [RECOMMENDATION, required by contracts]

- prefers-reduced-motion: settled states instead of scrubbed choreography (SCENE-SPECIFICATIONS); GSAP matchMedia context; CSS micro-transitions only in the 120-220 ms band.
- WebGL failure/context loss: poster + full DOM; POC test 8 simulates context loss; listen for webglcontextlost/restored and re-init or fall back permanently [RECOMMENDATION].
- JS disabled: content, navigation, links and contact path fully usable (RENDERING-STRATEGY.md).
- Poster shown until scene ready; no layout shift (reserve sizes) - POC test 4.

## 7. Measurement protocol (evidence rules for POC) [RECOMMENDATION]

1. Frame-time distribution (median, p95, max) over the key scroll segment - report actual numbers, never claims (POC test 3).
2. Three repeat runs per rig; record GPU/browser/OS, DPR, tier, network throttling, WebGL renderer string (UNMASKED_RENDERER_WEBGL).
3. Transfer sizes per route (bundle report) vs budget table (section 1).
4. GPU memory proxy: renderer.info (geometries/textures/render targets) before/after 10 route navigations.
5. Interaction latency: input-to-next-frame during scrub (POC test 5).
6. Mobile: 390 px run with tier log; sustained > 33 ms = fail (POC test 6).
7. All results recorded in evidence/ with screenshots/video per POC-PHASE; Judge reviews, owner approves. This session produced NO measurements.

## 8. Top risks and mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Transmission pass cost dominates hero | High | Scale resolution, gate by tier, consider transmissionSampler, fallback opaque glass on T2 |
| Dark-scene banding mistaken for defects | Medium | Dither/grain before visual review |
| DPR blow-up on 4K/retina | Medium | Hard DPR clamp 1.5-2 (budget) + adaptive downgrade |
| Bundle bloat from drei/postprocessing | Medium | Import only used helpers; measure bundle in POC; postprocessing default off |
| Seam artifacts at dark-to-light boundary | Medium | Single timeline drives canvas + DOM colors; test at 0/25/50/75/100 |
| Tier misdetection on unusual devices | Medium | Frame-time feedback loop, not UA/width alone |
| Memory leak across routes | Medium | Explicit disposal checklist; renderer.info evidence |

## Reference basis
docs/motion/PERFORMANCE-BUDGET.md (Draft); docs/execution/POC-PHASE.md; docs/motion/RESPONSIVE-MOTION.md (not re-read this session - [UNVERIFIED]); R3F docs (canvas.mdx, scaling-performance.mdx) fetched 2026-12-17; drei README/View/MeshTransmissionMaterial docs; three.js WebGLRenderer source (transmissionResolutionScale, transmission render target); glTF-Transform README; docs/decisions/TDR-004/005/006 Rev 0.2 (Proposed).
