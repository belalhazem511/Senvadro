# POC readiness - POC-01 through POC-05

Status: Final independent Judge recommendation | Revision: 0.2 | Date: 2026-12-17
Reviewer: independent Judge (final recovery). POC phase is NOT STARTED. No POC code exists. All POC evidence is NOT RUN. Application tests: NOT RUN (no harness, BLK-05).

## Shared readiness

POC-PHASE Rev 0.2 gives each POC an objective, scope, plan, acceptance and evidence rule. All five POCs are **ready to plan and execute after** owner gate/TDR acceptance, an authorized Git baseline, explicit implementation approval and the foundation tasks they depend on. No POC requires hosting, email, production analytics, a database provider or admin infrastructure.

Use Next 16.5.3 (TDR-003 Rev 0.3) rather than the stale 16.5.2 in POC-PHASE line 12 (F-03). Use the contract budgets 220KB mobile poster and <170KB initial JS (PERFORMANCE-BUDGET Rev 0.2), not the older research numbers (F-19). The test harness does not exist yet and is created in T001; that is not a reason to block foundation or POC planning.

## POC-01 - Photorealistic cinematic hero
- State: NOT STARTED. Ready to plan after T001/T002/T004/T005, gates and baseline.
- Feasibility: photoreal titanium and lime glass are supported by three.js 0.187 material features; procedural swept ribbon is recommended; camera path and light ramp are measured. Transmission cost (R1) and anisotropy/tangent behavior (R2) are the main risks.
- Inputs: FIGMA-MAP scene 01 and 40-keyframe timeline; handoff rows 4/8/10; SCENE-SPECIFICATIONS; material values roughness 0.28 and IOR 1.5; POC-PHASE tests 1-8.
- Evidence required: poster-state screenshot, keyframe screenshots at 0/25/50/75/100, frame-time distribution on named rig, bundle sizes, console log, reduced-motion and WebGL-off checks.
- Recommendation: **PROCEED after foundation and authorization.** Add banding/dither check (already in POC test 1). Use local Poly Haven CC0 HDR by default; test transmission and tangents here rather than resolving them on paper.

## POC-02 - Scroll-driven camera and object choreography
- State: NOT STARTED. Ready to plan after POC-01.
- Feasibility: GSAP + ScrollTrigger is the chosen single choreography engine; normalized scroll and continuous spline are specified. Reverse scroll, fast jump, resize and frame pacing are unproven and must be measured. Lenis is conditional and not required now.
- Inputs: FIGMA-MAP 3.1 scenes 01-02; STORYBOARD Rev 0.2; handoff rows 3/8/9.
- Evidence required: forward, reverse and fast-jump video; frame-time CSV; reduced-motion screenshots; console log.
- Recommendation: **PROCEED after POC-01.** Q1 easing hint "Lin/Ea/Li" is checked here; Q5 stays native-first unless evidence fails.

## POC-03 - Spatial project gallery
- State: NOT STARTED. Ready to plan after T003/T004/POC-01.
- Feasibility: hybrid DOM media plus canvas depth is the recommended comparison; four gallery states are measured; illustrative badges are required. Shared-element transition fidelity and browser support are the main risks; cross-document View Transitions are Baseline (December 2026) with crossfade fallback.
- Inputs: FIGMA-MAP scene 03; handoff row 5; ASSET-MANIFEST Brief/gallery references.
- Evidence required: per-state screenshots, keyboard/touch walkthrough, CLS measurement, transition path record, accessible list fallback.
- Recommendation: **PROCEED after POC-01.** Q4 (hybrid vs full 3D) is decided by this POC's fidelity/performance comparison.

## POC-04 - Interactive service scene transformation
- State: NOT STARTED. Ready to plan after T003/T004/POC-01.
- Feasibility: procedural service-instrument geometry with three states and DOM row selection is feasible; content works without WebGL. State/DOM desync and text overlap are the risks.
- Inputs: FIGMA-MAP scene 04; handoff rows 6/8; SCENE-SPECIFICATIONS.
- Evidence required: three state screenshots, interaction video, keyboard operation, no-WebGL screenshot.
- Recommendation: **PROCEED after POC-01.**

## POC-05 - Responsive performance and fallback behavior
- State: NOT STARTED. Ready to plan after POC-01.
- Feasibility: quality tiers at 1440/768/390, adaptive DPR, offscreen suspension, 22/33ms degradation, context loss and disabled-WebGL fallback are specified. Actual performance and transfer sizes are unmeasured.
- Inputs: FIGMA-MAP 2.3; RESPONSIVE-DESIGN Rev 0.2; PERFORMANCE-BUDGET Rev 0.2; handoff rows 8/9/10.
- Evidence required: per-breakpoint screenshots, frame-time runs per tier, network transfer report, context-loss video, reduced-motion run.
- Recommendation: **PROCEED after POC-01.** POC-05 gates T015 and T017.

## Feasibility summary

| Target capability | Feasibility | Main POC evidence needed |
|---|---|---|
| Photoreal titanium / translucent lime | Feasible with three.js physical materials; transmission cost must be measured | POC-01 frame times and visual comparison |
| Procedural ribbon geometry | Recommended; no purchased model required for hero | POC-01 silhouette and keyframes |
| Shared WebGL rendering | Single continuous world camera is primary; drei View is alternative | POC-01/02 lifecycle and POC-05 disposal |
| GSAP + ScrollTrigger choreography | Feasible; license confirmation needed for release | POC-02 reverse/jump/frame pacing |
| Smooth camera movement | Measured spline path; ease at rest | POC-02 video and frame data |
| Eight-scene journey / 40 keyframes | Measured and independently corroborated | POC-01/02/03/04 scene subsets |
| Cinematic project gallery | Hybrid DOM + canvas recommended; transition fallback needed | POC-03 fidelity, keyboard, CLS |
| Interactive service explorer | Feasible; three states + DOM sync | POC-04 screenshots and keyboard |
| Progressive engineering assembly | Scene 05 procedural stack; reuse validated patterns later | POC-05/performance; full scene later |
| Responsive quality tiers | Tiers defined; actual device behavior unmeasured | POC-05 per-breakpoint runs |
| Accessible HTML and reduced motion | Explicit contract; DOM owns content | POC tests 7 and browser checks |
| WebGL failure handling | Poster plus full DOM fallback specified | POC test 8 context-loss injection |

## Q1-Q6 and R1-R7 disposition

| Item | Disposition | Before coding? |
|---|---|---|
| Q1 easing hint "Lin/Ea/Li" | Verify in POC-02 or read-only Figma check; likely Linear/Ease/Linear | No owner decision; no theoretical resolution needed |
| Q2 per-scene annotation text | Closed: FIGMA-MAP 3.1 and STORYBOARD capture target/mobile notes; gap 6 not a gap | No |
| Q3 GSAP license | Owner/legal confirmation before release and paid reuse policy | Not before POC; yes before production release |
| Q4 gallery rendering mode | Decide after POC-03 fidelity/performance comparison | No; POC decision |
| Q5 Lenis | Keep conditional per TDR-005; research favors native-first | No; only if POC-02 fails native quality bar |
| Q6 HDRI source | Default local Poly Haven CC0 studio HDR; avoid CDN preset/determinism risk | No; record provenance in POC-01 |
| R1 transmission cost | Test in POC-01 with actual frame times; tier-gate/fallback | No; POC |
| R2 anisotropic metal tangents | Test in POC-01; fall back to normal-map metal on lower tiers | No; POC |
| R3 dark-to-light seam | Test at 0/25/50/75/100 and reverse in POC-02 | No; POC |
| R4 shared-element transition matrix | POC-03 records which path ran; provide crossfade fallback | No; POC |
| R5 drei/postprocessing bundle size | Measure in POC-05; import selectively; post default off | No; POC |
| R6 shallow reference-site claims | Keep as hints only; do not upgrade to facts | No |
| R7 two-agent coordination | File ownership and sequential integration; no file overlap observed | No; process control |

## POC dependency gates (proposed, owner may reject individually)

- T006 additionally requires POC-01 + POC-02.
- T007 additionally requires POC-04.
- T009 additionally requires POC-03.
- T015 additionally requires POC-05.
- T017 additionally requires POC-05.
- POC-01 requires T001, T002, T004, T005; POC-02 requires T004, POC-01; POC-03/04 require T003, T004, POC-01; POC-05 requires T002, POC-01.

## Recommendation

POC documentation is complete and technically feasible. Execute POC-01 first after the foundation tasks. All POC evidence is currently NOT RUN; no performance, fidelity or acceptance claim is made. Failed items return to the owning builder; only owner acceptance after Judge review unlocks full homepage implementation.

## Reference basis
POC-PHASE Rev 0.2; TASK-GRAPH Rev 0.2; PARENT-PLANS PP-01; FIGMA-MAP Rev 0.2; SCENE-SPECIFICATIONS Rev 0.2; PERFORMANCE-BUDGET Rev 0.2; RESEARCH-HANDOFF; SCENE-FEASIBILITY; PERFORMANCE-STRATEGY; FINDINGS.md F-03/F-19.
