# RESEARCH-HANDOFF

Status: Independent research deliverable | Revision: 0.1 | Date: 2026-12-17
Audience: primary Planner, integration owner, future implementation agents (builders/judge).
Rule honored: this session modified nothing outside docs/research/creative-engineering/. All proposed changes to shared documents below are DESCRIPTIONS only - the sole writers apply them.

## 1. What this session produced

| Deliverable | Content |
|---|---|
| CREATIVE-ENGINEERING-RESEARCH.md | Method, evidence labels, Figma inspection evidence, storyboard-derived choreography analysis, material/shader findings, motion/transition findings, reference-site observations, top recommendations |
| OPEN-SOURCE-REFERENCES.md | 20+ repos with stars/activity/license/maintenance/compat/perf/patterns/reuse notes (API readings 2026-12-17), rejected candidates with reasons |
| 3D-ASSET-PIPELINE.md | Asset inventory from Figma, procedural vs modeled split, toolchain with verified gltf-transform commands, formats, sources (Poly Haven CC0 verified), validation checklist |
| SCENE-FEASIBILITY.md | All 8 scenes x 13 fields (approach/assets/geometry/materials/lighting/camera/animation/scroll/mobile/perf/fallback/complexity/verification), POC mapping, build order |
| PERFORMANCE-STRATEGY.md | Tier table, adaptive techniques grounded in verified R3F/drei/three capabilities, loading strategy, mobile GPU rules, measurement protocol, risk table |
| CHECKPOINT.md | Session state for resume |

## 2. Independent corroboration of the Planner Rev 0.2 inspection (Judge-relevant)

This session inspected Figma node 6:410 and 2:2 INDEPENDENTLY (read-only MCP, session 4cf2dac7-fa8d-46ae-a992-68723250c64b) before reading the updated shared docs, and obtained values that MATCH the Planner Rev 0.2 measurements:
- Eight scenes with ranges 00-13 / 13-24 / 24-40 / 40-53 / 53-65 / 65-77 / 77-89 / 89-100 percent (matches STORYBOARD.md Rev 0.2).
- Camera coordinates at each row boundary, e.g. scene 01 (0,0.18,3.8) -> (0.35,0.1,2.2); scene 08 ends back at (0,0.18,3.8) - loop closure; boundary keyframes match between scenes (matches STORYBOARD Rev 0.2 statement that scene N 100% equals scene N+1 0%).
- Light percentages 32 -> 100 -> 90 -> 55 -> 59 -> 93 -> 52 -> 80 -> 40; zoom and yaw bands per scene.
- Section structure of 2:2 (8 frames, heights 900 / 771.84 / 1121.76 / 878.40 / 882 / 896.40 / 867 / 925.20) matches FIGMA-MAP Rev 0.2 rows.
Value: two independent passes agree - usable as corroboration evidence for the Judge. Both sessions were read-only; neither modified the Figma files.

## 3. New inputs this research adds (beyond the Rev 0.2 inspection)

1. Material feasibility: three.js 0.187 MeshPhysicalMaterial verified to carry anisotropy/clearcoat/iridescence/transmission/sheen; WebGLRenderer.transmissionResolutionScale verified; transmission render target cost structure verified from source (PERFORMANCE-STRATEGY section 3, CREATIVE-ENGINEERING section 4).
2. GSAP license nuance: full Standard No-Charge license text fetched - free while end users pay no access/usage fee; owner/legal confirmation recommended if GSAP code is ever reused in paid deliverables (OPEN-SOURCE-REFERENCES section 1).
3. View Transitions: cross-document @view-transition is Baseline as of December 2026 per MDN (same-origin required) - directly relevant to Scene 03 gallery -> case study; GSAP Flip verified present in GSAP dist as fallback (CREATIVE-ENGINEERING section 5.4).
4. WebGPU: MDN marks it Limited availability / not Baseline - independent support for TDR-006 WebGL baseline.
5. Reference-site evidence: divulgacion.trioeclipses.es inspected chunks contain GSAP + ScrollTrigger and no three.js/WebGL fingerprint (homepage script set; lazy chunks not fully enumerated) - the primary motion reference appears DOM + GSAP driven, which de-risks content-first rendering (CREATIVE-ENGINEERING section 6, with explicit limitation).
6. Shared-canvas options with verified mechanisms: drei <View> (gl.scissor multi-view, R3F >8.1.0 requirement) and single-continuous-world camera rig - the storyboard title "Eight scenes, one moving camera" argues for the latter (CREATIVE-ENGINEERING sections 3, 5.2).
7. Scene-level feasibility table with complexity and risk ranking (SCENE-FEASIBILITY): Scene 01 HIGH, Scene 03 MEDIUM-HIGH, others MEDIUM or lower; Scene 07 confirmed DOM-only.
8. Banding risk on dark scenes (32-55% light) - recommend dither/grain BEFORE visual fidelity review so banding is not misread as a material defect (PERFORMANCE-STRATEGY section 8).
9. Concrete pipeline commands (gltf-transform optimize/meshopt/draco/textureCompress) and format matrix (3D-ASSET-PIPELINE sections 2-4).

## 4. Proposed changes to existing documents (DESCRIPTION ONLY - not applied by this session)

P1. docs/motion/SCENE-SPECIFICATIONS.md - currently Revision 0.1 with the superseded seven-row roster (genesis/brand-formation/transformation/capabilities/project-gallery/network/finale). MOTION-SYSTEM Rev 0.2 already declares that naming superseded, and FIGMA-MAP section 6 says "Rev 0.2 alignment to eight scenes required; Scene 05 assembly added". Proposed: Revision 0.2 rewriting the table to the eight measured V5 scenes with their scroll ranges from STORYBOARD Rev 0.2, keeping the existing shared contract paragraph and QA column (add Scene 07 = no WebGL, Scene 05 = assembly). Owner/sole writer applies.
P2. docs/design/FIGMA-MAP.md section 7 residual gaps - consider adding: "6. Node 6:410 annotation text (per-scene Target material notes, Mobile adaptation notes, transition direction notes) was truncated in metadata output for this session; full text extraction not confirmed in section 3.1 scope." Only if the Planner did not already capture those notes in 3.1/STORYBOARD Rev 0.2 - verify first, do not duplicate.
P3. docs/execution/POC-PHASE.md acceptance tests - optional additions suggested by research (owner decides): (a) banding/dither check in test 1 visual fidelity; (b) explicit transmission/frame-time budget line in test 3 for the hero segment; (c) license review evidence (GSAP no-charge boundary, KTX-Software NOASSERTION, purchased model terms) before release, not as a POC test.
P4. docs/decisions/TDR-004/005/006 Rev 0.3 inputs - the verified facts in section 3 above are candidates for the "Alternatives considered/outcome" text when the owner next revises these Proposed TDRs (e.g. transmissionResolutionScale as the mechanism behind adaptive quality; single-continuous-world camera as the shared-renderer implementation). No TDR was edited.
P5. docs/motion/ASSET-PIPELINE.md - optional cross-reference to the verified gltf-transform/KTX2/meshopt command set in docs/research/creative-engineering/3D-ASSET-PIPELINE.md (still Draft; owner may fold it in at consolidation).
P6. docs/discovery/REFERENCE-LIBRARY.md - optional entry for the observed reference-site evidence (with the shallow-inspection caveat) if the reference library tracks technical observations, not only visual ones.

## 5. Open questions for the owner / Planner

Q1. Easing hints "Lin / Ea / Li" in node 6:410 - confirm exact easing names (likely Linear / Ease / Linear) at next inspection; SCENE-FEASIBILITY marked this [UNVERIFIED].
Q2. Full text of the per-scene Target/Mobile/direction notes - captured anywhere? If not, one read-only get_design_context or use_figma text-extraction pass on nodes 6:461/6:462/6:463 (and siblings) closes it (FIGMA-MAP residual gap candidate P2).
Q3. GSAP license: confirm with owner/legal that the Standard No-Charge license covers the public marketing site + quotation flow, and set a policy for reusing GSAP in paid client work.
Q4. Gallery rendering mode: hybrid DOM-media + canvas parallax (recommended) vs full-3D planes - decide after POC-03 fidelity comparison.
Q5. Lenis: keep conditional per TDR-005? Research found no evidence the primary reference site uses smooth-scroll libraries (GSAP/ScrollTrigger only in inspected chunks), which slightly favors staying native-first.
Q6. HDRI source: local Poly Haven CC0 studio HDRIs shipped with the site (recommended) vs drei presets (CDN fetch - avoid for determinism).

## 6. Unresolved risks carried forward

R1. Transmission cost could dominate the hero frame budget - mitigation and tier gating in PERFORMANCE-STRATEGY; must be proven in POC-01 with actual frame times (currently NOT RUN).
R2. Anisotropic brushed metal needs correct tangents; if tangents or anisotropyMap misbehave, fall back to normal-map-only metal at lower tiers.
R3. Dark-to-light seam between scenes 01/02 and 02/03 - single timeline for canvas + DOM colors; verify at 0/25/50/75/100 and reverse.
R4. Shared-element transition fidelity depends on browser matrix; cross-document view transitions are Baseline only since December 2026 - older browsers need the crossfade fallback (POC-03 must record which path ran).
R5. Bundle size of drei + postprocessing vs the 180 KB critical JS budget - measure in POC, import selectively.
R6. Reference-site technique claims stay shallow by design (no internal reverse engineering); do not upgrade them to facts.
R7. Two-agent coordination: no file overlap occurred (this session wrote only docs/research/creative-engineering/), but the Planner updated FIGMA-MAP/STORYBOARD/MOTION-SYSTEM/CAMERA-CHOREOGRAPHY during this session - re-read those before acting on any of section 4.

## 7. Resume instructions (for another agent)

1. Read AGENTS.md, then this file, then CHECKPOINT.md in this directory.
2. Evidence lives in the six sibling documents; do not redo the GitHub/npm/Figma inspections unless data has drifted (recorded date 2026-12-17).
3. Figma session id used: 4cf2dac7-fa8d-46ae-a992-68723250c64b (file tpV67QPLwfhxaqTXXRFYzT, read-only). Create a new session for new work per Figma MCP rules if needed.
4. Do not modify files outside docs/research/creative-engineering/; propose changes through section 4 of this file.
5. Application tests remain NOT RUN; no claims about performance may be made until POC evidence exists.

## 8. Constraint compliance statement

No application code, no framework initialization, no dependency installation, no downloads of assets, no Figma edits, no TDR/task-graph/ledger/gate changes, no Git operations, no shared checkpoint/handoff edits. Skills used selectively: shader-engineering (project skill) plus read-only Figma MCP guidance. Figma was accessed in read-only mode only.
