# SCENE-FEASIBILITY

Status: Independent research deliverable | Revision: 0.1 | Date: 2026-12-17
Scope: technical recommendation for all eight homepage scenes from DESIGN-SYNTHESIS.md section 5, grounded in Figma V5 inspection (2026-12-17) and verified library capabilities. Priority POC scenes called out per docs/execution/POC-PHASE.md.

Labels: [VERIFIED] Figma/library evidence this session; [RECOMMENDATION] judgment; [RISK]; [UNVERIFIED].

## 0. Shared architecture (applies to all scenes) [RECOMMENDATION]

- One shared WebGL canvas for connected scenes 01-06 and 08 (TDR-004/006 direction), Scene 07 is DOM-only (FIGMA-MAP row 07: no immersive WebGL inside the wizard).
- One continuous camera rig driven by normalized page progress; per scene the verified start/end coordinates from CREATIVE-ENGINEERING-RESEARCH.md section 2.4 are used as rig keyframes (units: subject widths).
- One global light curve (32 -> 100 -> 90 -> 55 -> 59 -> 93 -> 52 -> 80 -> 40 percent) driving exposure, key light and environment intensity [VERIFIED values, RECOMMENDATION mechanism].
- DOM owns all content, navigation and CTAs; canvas is decorative and suspends offscreen; poster renders until scene ready; explicit disposal on route exit.
- Verification cross-cutting: progress 0/25/50/75/100, reverse scroll, fast jumps, resize, fallback, context loss (SCENE-SPECIFICATIONS shared contract).

## Scene 01 - Software in Motion (POC-01, POC-02) - HIGHEST PRIORITY

| Field | Recommendation |
|---|---|
| Rendering approach | Shared canvas, continuous rig; first scene establishes materials. Photoreal PBR with IBL; no post effects except optional grain/dither [RECOMMENDATION] |
| Required assets | Procedural ribbon geometry; brushed-metal material set; lime glass material; studio-dark HDRI (Poly Haven CC0); poster still [RECOMMENDATION] |
| Geometry | Swept ribbon (custom BufferGeometry along path with twist/bevel); fold states via vertex shader progress uniform [RECOMMENDATION] |
| Materials | MeshPhysicalMaterial: anisotropy + stripe map for brushed dark metal; transmission + attenuationColor lime for glass layer [VERIFIED features exist in three 0.187] |
| Lighting | One HDRI (PMREM) + single key light; light ramps 32% -> 100% across the row [VERIFIED storyboard] |
| Camera | (0,0.18,3.8) -> (0.35,0.1,2.2), zoom 1x -> 1.6x, yaw 0 -> 6 deg [VERIFIED] |
| Animation | Ribbon open fold / follow ridge / enter glass states scrubbed; headline lines choreographed in DOM (SplitText) keeping nav and CTA live [VERIFIED storyboard note: keep navigation live (truncated)] |
| Scroll sync | GSAP ScrollTrigger scrub over 0-13% of page, linear hint, 1.2 s equivalent [VERIFIED range] |
| Mobile | Poster-first; reduced geometry; fold moves 18 px then holds (verified storyboard mobile note, truncated); no pinning on phones [RECOMMENDATION] |
| Perf risks | Transmission pass per frame (verified three.js cost structure); anisotropy needs tangents; dark-scene banding; DPR on 4K displays [RISK] |
| Fallback | Static poster until ready; WebGL failure -> poster with headline/CTA intact (POC test 8); reduced-motion -> settled frame |
| Complexity | HIGH (geometry + materials + camera + typography) |
| Verification | POC-01 tests 1-8: screenshot vs Figma node 2:3, frame-time distribution, poster within the authoritative 220KB mobile budget (PERFORMANCE-BUDGET Rev 0.2 supersedes the older 200KB research figure; Judge finding F-19), reduced-motion path, context-loss recovery |

## Scene 02 - From First Idea to Live Product (POC-02) - dark-to-light transition

| Field | Recommendation |
|---|---|
| Rendering approach | Same canvas; this scene owns the dark-to-light changeover: animate clear color, fog (if any), toneMappingExposure and light intensity from one timeline; DOM section background kept identical at the seam [RECOMMENDATION] |
| Required assets | Reuse ribbon (separate segments state); light studio HDRI; caustics texture for floor [RECOMMENDATION] |
| Geometry | Same ribbon split into segments (Lift glass / Separate / Turn plane / Screen edge keyframes [VERIFIED]) |
| Materials | Satin silver + lime glass; caustics as animated projected texture (not real-time caustics) [RECOMMENDATION] |
| Lighting | 100% -> 90% [VERIFIED]; environment swaps dark-studio -> bright-studio via intensity/rotation blend [RECOMMENDATION] |
| Camera | (0.35,0.1,2.2) -> (0,0.22,2.0), zoom 1.6x -> 1x, yaw 6 -> 0 deg [VERIFIED] |
| Animation | Seam match with Scene 01 end frame (storyboard: Match seam); DOM text reveal 650-1000 ms band per FIGMA-MAP |
| Scroll sync | 13-24%, linear hint, 1.0 s [VERIFIED] |
| Mobile | Vertical crop below threshold (verified note, truncated); editorial block recomposed (V4 responsive principle) |
| Perf risks | Visible seam if DOM and canvas colors drift; exposure blend cost during changeover [RISK] |
| Fallback | Static light section; transition degrades to instant background change under reduced motion |
| Complexity | MEDIUM |
| Verification | POC-02: no seam at boundary frames, reverse scroll reproduces colors exactly, reduced-motion path |

## Scene 03 - Spatial Product Gallery (POC-03) - FLAGSHIP

| Field | Recommendation |
|---|---|
| Rendering approach | Hybrid [RECOMMENDATION]: real media stays DOM (img/picture, keyboard-focusable) with CSS 3D perspective + scroll parallax; canvas adds depth planes/parallax behind. Rationale: project imagery must be real and accessible (SCENE-SPECIFICATIONS QA), and shared-element transitions are DOM-native. Full-3D plane version only if hybrid fails fidelity review |
| Required assets | Project screenshots (genuine or clearly illustrative - ILLUSTRATIVE CONCEPT badges exist [VERIFIED]); environment backdrops; optional phone mockup GLB |
| Geometry | Two planes per state (Product + Next environment, verified) or DOM layers; four gallery states verified (Range/Phase + 2 more) |
| Materials | Unlit/texture materials in canvas mode; none in DOM mode |
| Lighting | Scene light 90% -> 55% (dark scene) [VERIFIED] |
| Camera | (0,0.22,2.0) -> (1,0.15,2.0), yaw 0 -> -5 -> 0, zoom 0.93-1.08 band [VERIFIED] - horizontal travel |
| Animation | Begin travel / Cross mask / Focus Phase / Full display; expansion to detail via shared element [VERIFIED keyframes] |
| Scroll sync | 24-40%, eased hint, 620 ms [VERIFIED]; plus drag/tap/keyboard enhancement (SCENE-SPECIFICATIONS) |
| Mobile | Swipe or tap Next (verified note); static accessible list fallback required |
| Perf risks | Large image textures; scroll jank from parallax on low-end phones; transition flicker at route change [RISK] |
| Fallback | Static list of projects, links work without WebGL/JS-motion; crossfade if view transitions unsupported |
| Complexity | MEDIUM-HIGH (interaction + transition fidelity) |
| Verification | POC-03: keyboard/touch navigation, shared-element fidelity vs Figma node 3:56, no layout shift from media, project route reachable |

## Scene 04 - Interactive Service Universe (POC-04)

| Field | Recommendation |
|---|---|
| Rendering approach | One procedural instrument mesh group in the shared canvas; three configuration states (verified hidden variants Services 0-2) [RECOMMENDATION] |
| Required assets | Procedural base + glass fins + screen texture per pillar; no external models |
| Geometry | Rounded metallic dock, 3-5 glass fins, dark screen plane; state = fin spacing/height/color-tint/screen texture swap |
| Materials | Brushed metal + lime glass (shared set); screen texture per pillar |
| Lighting | 55% -> 59% (near-constant dark) [VERIFIED] |
| Camera | (1,0.15,2.0) -> (0.2,0.25,2.4), small yaw swings [VERIFIED] |
| Animation | Interface / Isolate API / Read data / Join parts / Team system keyframes [VERIFIED]; selection transforms scene + DOM content coherently (240-480 ms band) |
| Scroll sync | 40-53%, eased hint, 480 ms [VERIFIED]; service selection is user-driven on top of scroll |
| Mobile | Still frames above tap rows (verified note); scene simplification per tier; content never hidden |
| Perf risks | Transmission cost across 3 states; morph/swap popping; state desync between DOM selection and scene [RISK] |
| Fallback | Static preview image per service; DOM service links always usable (SCENE-SPECIFICATIONS) |
| Complexity | MEDIUM |
| Verification | POC-04: three pillars each selectable independently, DOM updates without WebGL, screenshot vs Figma node 3:121 |

## Scene 05 - Engineering in Motion (exploded assembly)

| Field | Recommendation |
|---|---|
| Rendering approach | Shared canvas; scrubbed exploded-view timeline; daylight environment [RECOMMENDATION] |
| Required assets | Procedural stack: dark cover, lime translucent layer, 2 PCB layers, aluminum chassis (matches verified screenshot); optional baked textures for PCB detail |
| Geometry | Rounded slabs + instanced small components; parts grouped for transform animation |
| Materials | Brushed aluminum, smoked glass, lime glass, PCB (texture or simple emissive traces) |
| Lighting | 59% -> 93% (Daylight target note [VERIFIED truncated]) |
| Camera | (0.2,0.25,2.4) -> (0.04,0.58,2.65), yaw 0 -> 4 deg, camera rises as stack assembles [VERIFIED] |
| Animation | Discover base / Design board / Build layer / Launch cover / Settle [VERIFIED]; four DOM stages (Discover/Design/Build/Launch and evolve) highlight in sync |
| Scroll sync | 53-65%, linear hint, 1.4 s [VERIFIED]; reversible assembly (SCENE-SPECIFICATIONS) |
| Mobile | Step highlighting only (verified note); reduced geometry |
| Perf risks | Many small meshes (draw calls) - use instancing; shadow cost in daylight scene [RISK] |
| Fallback | Static exploded poster + stage list (DOM already independent) |
| Complexity | MEDIUM |
| Verification | Stage labels map exactly to the four DOM stages; arbitrary motion rejected (FIGMA-MAP row 05); reverse scroll re-explodes |

## Scene 06 - Engineering Teams (collaboration bridge)

| Field | Recommendation |
|---|---|
| Rendering approach | Shared canvas; instanced fin arrays + emissive strands; optional single bloom for strands only [RECOMMENDATION] |
| Required assets | Procedural fins (InstancedMesh), strand curves, dark HDRI |
| Geometry | Two fin banks (boxes, instanced), 8-16 tube/line strands with curve animation |
| Materials | Black anodized metal; emissive lime/green strands (custom shader pulse allowed per shader policy) |
| Lighting | 93% -> 52% (descend to dark) [VERIFIED] |
| Camera | (0.04,0.58,2.65) -> (0.35,0.1,2.1), zoom 1x -> 1.32x [VERIFIED] - moves toward bridge seam (verified target note, truncated) |
| Animation | Enter rail / Near bank / Glass link / Far bank / Joint [VERIFIED]; four engagement rows in DOM unchanged |
| Scroll sync | 65-77%, hint Li, 900 ms [VERIFIED] |
| Mobile | Short crop with static strands (verified note, truncated); no fake statistics - content rules: no invented counts/locations/guarantees |
| Perf risks | Bloom cost; many transparent strands (overdraw) [RISK] |
| Fallback | Static network/bridge poster; all four engagement models visible without WebGL |
| Complexity | MEDIUM-LOW |
| Verification | Screenshot vs Figma node 4:88; DOM table complete without canvas; reduced-motion static |

## Scene 07 - Build Your Project (configurator) - NO WEBGL

| Field | Recommendation |
|---|---|
| Rendering approach | DOM-only quotation island per TDR-004/FIGMA-MAP; shared canvas holds a frozen frame or idles (verified storyboard: camera static, light 52% -> 80%) [RECOMMENDATION] |
| Required assets | Fold preview mark (SVG/CSS or tiny GLB if used elsewhere); no scene assets |
| Geometry | None in WebGL |
| Materials | N/A |
| Lighting | Light rises 52% -> 80% as ambient hold [VERIFIED] |
| Camera | Static (0.35,0.1,2.1) [VERIFIED] |
| Animation | Micro-interactions 120-220 ms (FIGMA-MAP); Empty / Product / Add data / Add team / Review preview states (verified) |
| Scroll sync | 77-89%, 240/480 ms timings [VERIFIED] |
| Mobile | Preview below choices (verified note); fully responsive DOM; keyboard-first |
| Perf risks | Accidental WebGL spend during a DOM section; quotation server-authoritative rules untouched [RISK] |
| Fallback | Native DOM behavior; wizard usable with JS-motion disabled (FIGMA-MAP acceptance) |
| Complexity | LOW (scene), MEDIUM (wizard - separate quotation scope) |
| Verification | Keyboard path, no price invention, server-authoritative pricing intact, no PII in analytics (project rules) |

## Scene 08 - Cinematic Resolution (POC-01 material reuse)

| Field | Recommendation |
|---|---|
| Rendering approach | Shared canvas; macro re-visit of ribbon (shared geometry with Scene 01) [RECOMMENDATION] |
| Required assets | Same ribbon + materials as Scene 01 (shared element per FIGMA-MAP row 08) |
| Geometry | Ribbon macro state |
| Materials | Brushed metal + lime glass (verified screenshot) |
| Lighting | 80% -> 40% (Satin silver target note, truncated) |
| Camera | (0.35,0.1,2.1) -> (0,0.18,3.8), zoom 1.6x -> 1x [VERIFIED] - returns to Scene 01 origin (loop closure) |
| Animation | Macro / Trace seam / Open frame / Set type / Hold [VERIFIED]; headline sets at 75% |
| Scroll sync | 89-100%, hint Li, 1.1 s [VERIFIED] |
| Mobile | One locked closing shot (verified note, truncated); footer usable at 390 px |
| Perf risks | Canvas must never cover footer/CTA (conversion rule); over-spend at page end [RISK] |
| Fallback | Static closing poster; CTA + footer reachable immediately after settle (FIGMA-MAP acceptance) |
| Complexity | MEDIUM-LOW (reuses Scene 01 work) |
| Verification | Loop closure frame matches Scene 01 origin frame; keyboard/mobile CTA unaffected; footer reachable |

## POC mapping and build order [RECOMMENDATION]

1. POC-01 = Scene 01 (materials + hero fidelity) - hardest visual risk first.
2. POC-02 = Scenes 01-02 (continuous camera + dark-to-light + reverse scroll).
3. POC-04 = Scene 04 (state machine) - smaller than POC-03; do before gallery if capacity allows, otherwise keep POC order.
4. POC-03 = Scene 03 (gallery + shared-element transition).
5. POC-05 = cross-cutting tiers/fallback (1440/768/390, DPR, suspension, context loss, reduced motion).
Scenes 05/06/08 reuse validated patterns from 01/02/04 and should not be prototyped before the four gated POCs pass (POC-PHASE rule).

## Complexity summary

| Scene | Complexity | Primary risk |
|---|---|---|
| 01 | HIGH | transmission + anisotropy fidelity |
| 02 | MEDIUM | dark-to-light seam |
| 03 | MEDIUM-HIGH | shared-element transition fidelity |
| 04 | MEDIUM | state/DOM desync |
| 05 | MEDIUM | draw calls / instancing |
| 06 | MEDIUM-LOW | overdraw + bloom |
| 07 | LOW (scene) | scope discipline (no WebGL) |
| 08 | MEDIUM-LOW | footer/CTA protection |

## Reference basis
Figma MCP inspection 2026-12-17 (nodes 2:2, 6:410, section screenshots); docs/design/DESIGN-SYNTHESIS.md section 5; docs/design/FIGMA-MAP.md section 2; docs/motion/SCENE-SPECIFICATIONS.md; docs/motion/STORYBOARD.md; docs/execution/POC-PHASE.md; three.js 0.187 material and renderer source; drei docs (View, MeshTransmissionMaterial).
