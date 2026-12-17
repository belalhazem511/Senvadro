# CREATIVE-ENGINEERING-RESEARCH

Status: Independent research deliverable - for Planner and implementation agents | Revision: 0.1 | Date: 2026-12-17
Author: independent creative-engineering research session (parallel to primary Planner). Scope: research only; no code, no installs, no Figma edits, no gate decisions.

## 0. How to read this document

Evidence labels used throughout:
- [VERIFIED] - observed directly this session in fetched official documentation, repository source, npm/GitHub API, MDN, or Figma MCP inspection. Source named inline.
- [RECOMMENDATION] - engineering judgment of this research session; not yet approved; subject to POC validation and owner acceptance.
- [ASSUMPTION] - believed likely but not proven here.
- [UNVERIFIED] - stated honestly as unconfirmed; must be checked before relying on it.
- [RISK] - open risk that requires mitigation or a decision.

All facts were gathered on 2026-12-17. Star counts, versions and activity dates are point-in-time and will drift.

## 1. Executive summary

1. The Figma V5 file was successfully inspected this session with Figma MCP in read-only mode (session 4cf2dac7-fa8d-46ae-a992-68723250c64b, file tpV67QPLwfhxaqTXXRFYzT). This resolves the "INSPECTION BLOCKED" status recorded in docs/design/FIGMA-MAP.md section 0 for this session: node structure, section geometry and the complete 40-frame storyboard structure were read without modifying the file. See section 2 and SCENE-FEASIBILITY.md.
2. The V5 storyboard is titled "Eight scenes, one moving camera" and specifies, for every scene: a scroll range (0-100% of the page), a duration, an easing hint, five keyframes each with camera coordinates "in subject widths", a zoom multiplier, a yaw angle, a light percentage, a target/material note, a transition note and a mobile note. This is effectively a complete choreography contract for a single continuous camera rig. See section 3.
3. The artwork across all eight scenes is built from a small, consistent material vocabulary: brushed dark and satin silver metal, translucent electric-lime glass, copper/green accents, black steel, on dark or daylight environments. This is achievable with three.js MeshPhysicalMaterial plus one HDR environment and a small set of custom shaders - not with bespoke offline renders at runtime. See section 4.
4. The proposed stack (Next.js, three.js, React Three Fiber, GSAP + ScrollTrigger) is current, maintained and mutually compatible as of 2026-12-17 [VERIFIED via npm registry and GitHub API]. GSAP is under a verified "no charge" license that covers free-to-use sites. See OPEN-SOURCE-REFERENCES.md.
5. The primary motion reference (divulgacion.trioeclipses.es) is a Next.js site whose inspected chunks contain GSAP and ScrollTrigger and no three.js/WebGL fingerprint in the chunks fetched [VERIFIED with limitation: lazy chunks not fully enumerated]. The cinematic quality of that reference is therefore achievable primarily with DOM + GSAP scroll choreography; WebGL adds material realism on top. This de-risks the "content first" constraint in TDR-004.
6. Cross-document view transitions (shared-element page transitions across routes) reached Baseline in December 2026 per MDN [VERIFIED]. Same-origin requirement applies. This is timely for Scene 03 gallery to case-study transitions, with GSAP Flip as fallback.
7. WebGPU is explicitly "Limited availability - not Baseline" per MDN [VERIFIED], supporting TDR-006 decision to keep WebGL as the guaranteed baseline and evaluate WebGPU only after the POC.

## 2. Figma inspection evidence (read-only)

### 2.1 What was inspected
- V5 homepage frame 2:2 "Home / 1440" (1440 x 7242.6) - full section tree via get_metadata.
- V5 storyboard frame 6:410 "Cinematic timeline / 40 frames" (1990 x 5050) - full structure including per-keyframe annotations.
- Screenshots (read-only get_screenshot) of sections 2:3, 2:30, 3:56, 3:121, 4:62, 4:88, 4:146 and storyboard 6:410.

### 2.2 Verified section structure of V5-1440 (node id, name, y, height)
| Node | Section | y | height |
|---|---|---|---|
| 2:3 | 01 / Origin | 0 | 900 |
| 2:30 | 02 / Transformation | 900 | 771.84 |
| 3:51 | 03 / Product gallery | 1671.84 | 1121.76 |
| 3:116 | 04 / Services | 2793.60 | 878.40 |
| 4:62 | 05 / Engineering in motion | 3672 | 882 |
| 4:88 | 06 / Collaboration | 4554 | 896.40 |
| 4:110 | 07 / Configurator | 5450.40 | 867 |
| 4:146 | 08 / Resolution | 6317.40 | 925.20 |

Other verified structural facts:
- Scene 01 contains a "Ribbon" rounded-rectangle (image fill, 1440 x 815) behind editorial type "Software" / "in motion.", a nav bar (Services/Work/Outsourcing/About + "Build your project" CTA) and a "01 / 08" counter [VERIFIED].
- Scene 03 contains four hidden gallery variants (Gallery 0-3, nodes 3:56/3:70/3:84/3:100) each with "Product" and "Next environment" image planes, an "ILLUSTRATIVE CONCEPT" badge, and hidden "Close study" states - i.e. the design already specifies in-place expansion states for the gallery [VERIFIED].
- Scene 04 contains three hidden service variants (Services 0-2, nodes 3:121/3:141/3:161) each with an "Instrument" image (597.6 x 549.79) and an active-item state - the design specifies per-pillar scene states [VERIFIED].
- Scene 05 has an "Architecture" image (557.28 square) plus four DOM stages: Discover / Design / Build / Launch & evolve [VERIFIED].
- Scene 06 has "Bridge" + "Exposure" images and exactly four engagement rows (Staff augmentation, Dedicated team, Fixed scope, Ongoing support) [VERIFIED].
- Scene 07 is DOM configurator content plus a "Fold" preview instance; an instance "Brief / 1440" (5:984) sits at the configurator position [VERIFIED].
- Scene 08 has "Return fold" + "Exposure" images, the headline "Lets build whats next." and the full footer [VERIFIED].

### 2.3 Visual content of each scene (from screenshots this session)
- 01 Origin: near-black background; photoreal dark brushed-metal ribbon with fine anisotropic grooves sweeping diagonally; translucent electric-lime glass layer beneath with internal glow; white editorial type; lime pill CTA [VERIFIED by screenshot].
- 02 Transformation: light cream studio; intertwined satin-silver ribbon and lime glass ribbon with visible caustic light patterns on the floor; dark type on light [VERIFIED].
- 03 Product gallery: dark scene; phone device mockup floating at an angle over a photoreal canyon environment image; next project peeking from the right edge; ILLUSTRATIVE CONCEPT badge [VERIFIED].
- 04 Services: dark scene; left list (Software engineering active in lime, AI & data, IT outsourcing); right an "instrument": metallic dock base with vertical translucent lime glass fins and a dark screen plane [VERIFIED].
- 05 Engineering in motion: daylight background; exploded stack of four layers (dark glass top cover, lime translucent layer, circuit-board layers, brushed aluminum chassis); four DOM stages at right [VERIFIED].
- 06 Collaboration: dark; two black heatsink-like fin arrays connected by glowing green fiber strands ("bridge"); engagement table below [VERIFIED].
- 08 Resolution: dark macro shot of brushed metal fold with lime glass inside; headline and footer [VERIFIED].
- 07 Configurator: DOM only in the design (no immersive artwork) [VERIFIED].

### 2.4 Storyboard annotations (6:410) - verified data
Header: "Beyond Flight - Eight scenes, one moving camera"; "Each row maps local scroll from 0 to 100%"; "Camera coordinates in subject widths" [VERIFIED].

| Scene | Scroll range | Duration | Ease hint | Camera start -> end (subject widths) | Zoom | Yaw | Light |
|---|---|---|---|---|---|---|---|
| 01 Origin | 00-13% | 1.2 s | Lin | (0, 0.18, 3.8) -> (0.35, 0.1, 2.2) | 1x -> 1.6x | 0 -> 6 deg | 32% -> 100% |
| 02 Transformation | 13-24% | 1.0 s | Lin | (0.35, 0.1, 2.2) -> (0, 0.22, 2.0) | 1.6x -> 1x | 6 -> 0 deg | 100% -> 90% |
| 03 Product gallery | 24-40% | 620 ms | Ea | (0, 0.22, 2.0) -> (1, 0.15, 2.0) | 1x (0.93-1.08 band) | 0 -> -5 -> 0 deg | 90% -> 55% |
| 04 Service universe | 40-53% | 480 ms | Ea | (1, 0.15, 2.0) -> (0.2, 0.25, 2.4) | 0.94-1x | 0 to +/-4 deg | 55% -> 59% |
| 05 Engineering in motion | 53-65% | 1.4 s | Lin | (0.2, 0.25, 2.4) -> (0.04, 0.58, 2.65) | 1x | 0 -> 4 deg | 59% -> 93% |
| 06 Collaboration | 65-77% | 900 ms | Li | (0.04, 0.58, 2.65) -> (0.35, 0.1, 2.1) | 1x -> 1.32x | 4 -> 0 deg | 93% -> 52% |
| 07 Build your project | 77-89% | 240/480 ms | - | camera static (0.35, 0.1, 2.1) | 1x | 0 deg | 52% -> 80% |
| 08 Resolution | 89-100% | 1.1 s | Li | (0.35, 0.1, 2.1) -> (0, 0.18, 3.8) | 1.6x -> 1x | 0 deg | 80% -> 40% |

Notes:
- Keyframe names per scene (verified): 01: Dark seam / Catch edge / Open fold / Follow ridge / Enter glass. 02: Match seam / Lift glass / Separate / Turn plane / Screen edge. 03: Range / Begin travel / Cross mask / Focus Phase / Full display. 04: Interface / Isolate API / Read data / Join parts / Team system. 05: Discover base / Design board / Build layer / Launch cover / Settle. 06: Enter rail / Near bank / Glass link / Far bank / Joint. 07: Empty / Product / Add data / Add team / Review. 08: Macro / Trace seam / Open frame / Set type / Hold.
- Easing hint strings are truncated in the metadata ("Lin", "Ea", "Li"); the full words were not recovered [UNVERIFIED - likely Linear / Ease / Linear, must be confirmed at inspection].
- Per-scene material/target notes are truncated (e.g. "Target / ribbon crest Silver edg...", "Target / inner laminate Lime ref...", "Target / active display Copper c...", "Target / bridge seam Brushed all...", "Target / chassis center Daylight...", "Target / preview center Black st...", "Target / inside return Satin sil...") [VERIFIED as present, truncated in output].
- Mobile notes are present per scene but truncated, e.g. "Mobile Move the fold 18 px. Hold ...", "Mobile Use a vertical crop below ...", "Mobile Swipe or tap Next ...", "Mobile Use stills above tap rows.", "Mobile Use step highlighting only ...", "Mobile Use a short crop with stat...", "Mobile Preview below choices. Ann...", "Mobile Use one locked closing sho..." [VERIFIED as present, truncated].
- Scene direction notes are present per scene but truncated, e.g. "Keep navigation live. Let the headli...", "Follow the illuminated seam into whi...", "Carry the screen edge into the galle...", "The screen becomes a panel. Selectio...", "Match the joint to the chassis. Seat...", "Match the top edge to the rails. Mov...", "Stop camera movement at the first in...", "Return from the module edge to the o..." [VERIFIED as present, truncated].

[RISK] The truncated annotation text (material targets, mobile rules, transition direction) is contract-grade detail. Proposed recovery path is listed in RESEARCH-HANDOFF.md; this session did not extract full text because it requires additional Figma tooling passes.

## 3. What the storyboard implies technically (analysis)

[RECOMMENDATION] Treat the eight rows as one continuous camera-and-lighting timeline rather than eight independent scenes:
1. Camera continuity: every scene starts exactly where the previous ended (verified by matching coordinates in section 2.4). A single camera rig driven by one normalized page progress (0-1) satisfies "one moving camera" with no seams.
2. Light is a global curve: 32% -> 100% -> 90% -> 55% -> 59% -> 93% -> 52% -> 80% -> 40%. This single exposure/light-intensity timeline produces the dark-to-light-to-dark narrative and must drive renderer exposure, key-light intensity and environment intensity together [RECOMMENDATION].
3. "Subject widths" units mean camera positions scale with the sculpture size, which makes the rig resolution-independent; implement the camera as offsets relative to the current subject bounding box [RECOMMENDATION].
4. Scene 07 has a static camera and DOM-only content: the shared canvas should idle (or hold a frozen frame) during 77-89% to save GPU [RECOMMENDATION].
5. The easing hints (Lin for 01/02/05, Ease for 03/04) suggest linear scrub for physical camera moves and eased scrub for UI-like moves; confirm at inspection [ASSUMPTION].

## 4. Material and rendering findings

### 4.1 Verified capability baseline (three.js 0.187.0, MIT)
- MeshPhysicalMaterial supports: anisotropy (+ anisotropyRotation, anisotropyMap with RG direction in tangent space and B strength), clearcoat (+ maps), iridescence (+ IOR/thickness), transmission (+ transmissionMap), sheen, dispersion-related thickness controls [VERIFIED from src/materials/MeshPhysicalMaterial.js on dev branch].
- WebGLRenderer exposes `transmissionResolutionScale` ("normalized resolution scale for the transmission render target") for MeshPhysicalMaterial transmission [VERIFIED from src/renderers/WebGLRenderer.js].
- The transmission pass allocates a render target per camera with `samples: Math.max(4, capabilities.samples)` to avoid feedback loops [VERIFIED from same source]. [RISK] transmission is one of the most expensive features per frame; it must be budgeted per scene tier.
- Built-in support files exist in the repo: examples/jsm/environments/RoomEnvironment.js, loaders/KTX2Loader.js, loaders/DRACOLoader.js, libs/meshopt_decoder.module.js, libs/basis/ transcoder [VERIFIED from repo tree].

### 4.2 Brushed titanium / satin metal [RECOMMENDATION, grounded in verified material features]
- Base: MeshPhysicalMaterial, metalness 1.0, roughness 0.25-0.45, color near-white/graphite.
- Anisotropic groove look: anisotropy 0.6-1.0 + anisotropyRotation aligned to the ribbon direction + a fine stripe anisotropyMap (non-color data) OR a baked tangent-space normal map of micro-grooves. Requires geometry tangents (computeTangents or explicit tangents) [RECOMMENDATION].
- Env lighting: one studio HDRI through PMREM; rotate environment per scene instead of adding lights.
- Cheaper alternative if anisotropy costs too much on mobile: normal-map-only variant at the low tier [RECOMMENDATION].

### 4.3 Translucent lime glass [RECOMMENDATION]
- Standard path: MeshPhysicalMaterial transmission 1, ior ~1.45-1.5, thickness for refraction depth, attenuationColor = electric lime, attenuationDistance tuned so thick parts read saturated, roughness 0.05-0.2, slight clearcoat.
- drei MeshTransmissionMaterial is documented as: better visuals (sees other transmissive objects, chromatic aberration, noise blur) but "causes an additional render pass of the scene... Low samples and low resolution will make it faster. If you use roughness consider using a tiny resolution, for instance 32x32 pixels" [VERIFIED from drei docs/shaders/mesh-transmission-material.mdx]. It also supports a shared `buffer` texture and the three.js `transmissionSampler` mode for multiple transmissive materials [VERIFIED same source].
- Caustic patterns visible on the Scene 02 floor: real-time caustics are out of budget [RECOMMENDATION]; fake with an animated projected texture or baked caustics map [RECOMMENDATION].
- Tier gating: desktop = transmission on; tablet = transmission with reduced resolution scale; mobile = opaque glossy approximation (metalness/glass via env reflection + opacity) or MeshTransmissionMaterial-free path [RECOMMENDATION].

### 4.4 Refraction and reflections [RECOMMENDATION]
- Reflections: environment IBL (PMREM) covers 90% of the look; add one planar reflection only if a scene demands a floor mirror (drei MeshReflectorMaterial is expensive - render target per frame).
- Refraction: transmission as above; screen-space refraction is not built into three.js and should not be hand-rolled for v1 [RECOMMENDATION].
- Post: optional bloom only for emissive strands (Scene 06); avoid stacking post effects (see PERFORMANCE-STRATEGY.md).

### 4.5 Custom GLSL usage policy [RECOMMENDATION, aligned with .opencode/skills/shader-engineering]
Use standard PBR first; add custom GLSL only where it adds distinct value within budget:
1. Vertex fold/deform shader for ribbon opening (Scene 01/02/08) - bounded math, progress uniform only.
2. Emissive pulse along fiber strands (Scene 06).
3. Animated caustics/glow plane (Scene 02) as texture-projected effect.
4. Full-screen grain/dither pass (or CSS noise overlay) to prevent banding in the dark cinematic gradients [RECOMMENDATION - dark 8-bit gradients band visibly].
Every shader needs: fallback standard material on compile failure, disposal of textures/render targets, and GPU-timing evidence with effect on/off per the shader-engineering skill acceptance rules.

## 5. Motion, scroll and interaction findings

### 5.1 Scroll-driven camera [RECOMMENDATION]
- GSAP ScrollTrigger scrub (1 or true) maps page progress to the camera rig; scene rows use the verified scroll ranges (section 2.4).
- Reverse-scroll correctness: derive camera/light state purely from progress (no incremental accumulation) so reverse and fast jumps are deterministic [RECOMMENDATION].
- Native scroll stays authoritative (TDR-005). Lenis (MIT, v1.3.31, active) remains conditional: only if POC-02 proves native scroll cannot meet quality [RECOMMENDATION consistent with TDR-005].

### 5.2 Shared canvas options [VERIFIED capabilities + RECOMMENDATION]
Option A - single continuous world + one camera (matches storyboard): all scenes live in one three.js scene; camera flies the verified path; DOM sections scroll above.
Option B - single renderer with scissor viewports: drei <View> uses gl.scissor to cut the viewport into segments tied to tracking DOM elements, "multiple views with a single, performant canvas" [VERIFIED from drei docs/portals/view.mdx]. Views take over the render loop; R3F newer than ^8.1.0 required for non-fullscreen roots [VERIFIED].
Option C - one canvas per section: rejected by TDR-004 Rev 0.2 direction (shared rendering experience).
[RECOMMENDATION] Prototype A (with B as the fallback mechanism for sections that must be DOM-anchored) in POC-02. Option A directly satisfies "eight scenes, one moving camera" and makes dark-to-light transitions a single exposure curve.

### 5.3 Dark-to-light transitions [RECOMMENDATION]
Drive four properties from one timeline: renderer clear/background color, scene.fog color (if used), toneMappingExposure (plus key-light intensity), and the DOM section background behind the canvas. Keep the canvas transparent where DOM content owns the background so there is never a visible seam [RECOMMENDATION]. Add dither/grain to defeat banding. Verify at 0/25/50/75/100 progress per SCENE-SPECIFICATIONS QA.

### 5.4 Spatial project gallery [RECOMMENDATION]
- Depth planes: environment backdrop plane + device plane + parallax from pointer/scroll (verified design has exactly these two image layers per gallery state).
- Movement: scroll-linked horizontal travel (verified storyboard "Begin travel / Cross mask / Focus Phase / Full display") plus drag/tap enhancement; keyboard arrows and focusable DOM controls always available.
- Shared-element transition to case study: cross-document view transitions are Baseline as of December 2026 per MDN (@view-transition at-rule, same-origin required) [VERIFIED]. Same-document startViewTransition covers in-page expansion (the hidden "Close study" states) [ASSUMPTION of support: widely available since 2024 - verify at build time]. GSAP Flip plugin exists in the GSAP dist (dist/Flip.min.js, 200 OK) as a fallback and for DOM-level shared elements [VERIFIED].
- Content rule: never present illustrative projects as real client work (verified ILLUSTRATIVE CONCEPT badges exist in the design).

### 5.5 Interactive service universe [RECOMMENDATION]
Three pillar states already exist as hidden variants in Figma. Implement as one procedural "instrument" mesh group with three material/geometry configurations; animate transitions with GSAP timelines (240-480 ms band per storyboard Scene 04/07 timings); DOM list is the source of truth for selection so services remain usable without WebGL [RECOMMENDATION, required by SCENE-SPECIFICATIONS].

### 5.6 Exploded-view assembly (Scene 05) [RECOMMENDATION]
Parts are a vertical stack (cover, lime layer, PCB, chassis - verified visually). Pre-assembled positions + per-part exploded offsets; a single scrubbed timeline staggers part positions, camera rises along the verified path, light rises 59% -> 93%. Mobile: step highlighting only (verified storyboard note). No character rigs are needed anywhere in the eight scenes [RECOMMENDATION].

### 5.7 Kinetic typography [RECOMMENDATION]
- Keep headlines as DOM text (SEO, a11y, crisp rendering) and choreograph with GSAP + SplitText. SplitText ships in the GSAP dist (dist/SplitText.js verified) and GSAP is under the verified "no charge" license.
- Patterns: per-line masked reveals, scroll-scrubbed line offsets, staggered word entrances for "Software / in motion.", settle-to-rest on reduced motion.
- Do not render headline text in WebGL; only decorative micro-type inside scenes (if any) via troika-three-text (MIT, v0.54.0, active).

### 5.8 Reduced motion [RECOMMENDATION, required by project rules]
- prefers-reduced-motion: replace scrubbed choreography with settled poster states (SCENE-SPECIFICATIONS contract), instant or short CSS transitions only, no pinned experiences.
- GSAP matchMedia drives the reduced-motion context; one owner per animated property (TDR-005).
- Verification: OS-level reduced-motion emulation in the POC evidence run (POC test 7).

## 6. Reference site observations (evidence, no claims about their internals beyond what was observed)

| Site | Observed this session | Evidence quality |
|---|---|---|
| divulgacion.trioeclipses.es (primary motion reference) | Next.js app (turbopack chunks, /_next/static). Chunk 13uavgoeecrll.js contains GSAP + ScrollTrigger source (verified strings: "GSAP target ... not found", ScrollTrigger.create). No three.js/WebGLRenderer/WebGPU fingerprint in the 16 homepage scripts fetched; "three" hits were i18n keys (section_three). | [VERIFIED with limitation: lazily loaded chunks beyond the homepage set were not enumerated] |
| activetheory.net | Static shell HTML, single GTM script, "webgl" appears in content/inline code; no library fingerprint in initial HTML. | [VERIFIED, shallow] |
| unseen.co | WordPress custom theme (unseen/public/scripts/{manifest,vendor,theme}.js), a <canvas> element present, "webgl" string present. | [VERIFIED, shallow] |
| rejouice.com | Nuxt 3 (_nuxt chunks, _payload.json) + Prismic CMS; no WebGL fingerprint in initial HTML. | [VERIFIED, shallow] |
| lusion.co | Connection refused from this environment; no data. | [UNVERIFIED - unavailable] |

[RISK] Do not claim what any reference site uses internally beyond the observed strings; DESIGN-SYNTHESIS.md section 7 already forbids inventing claims about reference technologies.

## 7. Top actionable recommendations (for owner/Planner decision)

1. Inspect and pin the storyboard annotations: extract full text of the truncated material/mobile/transition notes and map all 40 keyframes to scroll ranges in FIGMA-MAP section 3 (see RESEARCH-HANDOFF.md proposed changes).
2. Build the POC around one continuous camera rig with a global light curve (section 3), not eight separate scenes; use drei <View> only where DOM-anchored views are required.
3. Budget transmission explicitly: one transmission pass max per frame, gated by quality tier, with transmissionResolutionScale reduced on weak devices [VERIFIED capability].
4. Standardize a two-material system (brushed metal + lime glass) shared by Scenes 01/02/04/05/06/08 - this is the single biggest lever for visual coherence and asset cost.
5. Adopt meshopt + KTX2 for runtime assets via gltf-transform CLI (verified commands in 3D-ASSET-PIPELINE.md); keep DRACO as an alternative, do not ship both.
6. Use View Transitions (Baseline Dec 2026) for gallery -> case study with GSAP Flip fallback; verify same-document expansion support in the POC browser matrix.
7. Keep WebGL baseline + poster fallback; WebGPU evaluation only after POC (MDN: WebGPU not Baseline).
8. Add a dither/grain strategy for dark scenes before judging visual quality in the POC - banding will otherwise be mistaken for a material defect.

## 8. Explicit non-claims
- No application code was written, no dependencies installed, no framework initialized, no file outside docs/research/creative-engineering/ was modified, no Figma content was changed, no Git operation performed, no gate/TDR/task/ledger touched.
- No performance numbers are claimed: application tests are NOT RUN (no framework installed). All frame-time statements here are targets or budgets, not measurements.
- Star counts and versions are point-in-time API readings from 2026-12-17.

## Reference basis
Figma MCP read-only inspection (file tpV67QPLwfhxaqTXXRFYzT, nodes 2:2, 6:410 and section screenshots); three.js dev source (MeshPhysicalMaterial.js, WebGLRenderer.js, repo tree); pmndrs/react-three-fiber docs (canvas.mdx, scaling-performance.mdx) and npm metadata; pmndrs/drei docs (view.mdx, mesh-transmission-material.mdx, environment.mdx, README); GSAP repo tree + gsap.com/community/standard-license; MDN (@view-transition, WebGPU_API); npm registry latest metadata; GitHub REST API repository metadata; docs/design/FIGMA-MAP.md; docs/design/DESIGN-SYNTHESIS.md; docs/motion/*; docs/decisions/TDR-004/005/006; docs/execution/POC-PHASE.md.
