# Creative engineering proof-of-concept phase

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Purpose: validate the critical creative engineering approach in a real browser BEFORE any full homepage implementation. Owner brief section 12. This phase is not started; it requires explicit owner implementation approval and accepted gates. No framework initialization or dependency installation occurs in planning sessions.
Revision 0.2: each POC expanded into an execution cube (scope, inputs, plan, acceptance, evidence) per the task contract template; inputs now cite the measured FIGMA-MAP Rev 0.2 rows and pinned versions (TDR-003 Rev 0.3).

## Rule
The POC is NOT satisfied by Figma screenshots, static raster artwork or ordinary CSS fades. Each POC item must be executable in a browser and produce recorded evidence (screenshots/video, frame-time data, console logs) reviewed by the Judge. Dependency gates are defined per task in docs/execution/TASK-GRAPH.md Rev 0.2 (the dependency authority; this document must never state them differently): T006 additionally requires POC-01 and POC-02; T007 additionally requires POC-04; T009 additionally requires POC-03; T015 additionally requires POC-05; T017 additionally requires POC-05. All other tasks follow their base dependencies in that graph. The gates are proposals; the owner may reject them individually.

## Shared cube header (all five POCs)
- Status: NOT STARTED - blocked on owner implementation approval, gates A-H acceptance and authorized Git baseline.
- Environment: one approved isolated worktree per TDR-010; pinned stack from TDR-003 Rev 0.3 (Next 16.5.3, React 19.3.1, TypeScript 5.9.3, GSAP 3.15.1, three 0.187.0, R3F 9.8.2, drei 10.7.9); Node 22.13+/24 (local v24.23.0 verified).
- Builder: Terminal A (creative engineering). Reviewer: Terminal C (Judge). Owner decides acceptance.
- Evidence root: evidence/poc/<POC-ID>/ with screenshots, video, frame-time CSV/JSON, console logs and a findings README.

## POC-01 - Photorealistic cinematic hero
Objective: prove a real-time 3D hero that reads as the V5 Origin scene, not a static image.
Scope in: titanium ribbon geometry (procedural or authored GLB), PBR materials to measured values (roughness 0.28, glass IOR 1.5 - handoff row 4), one broad studio key plus edge light, environment reflections, camera from (0,0.18,3.8) to (0.35,0.1,2.2) with scale/light ramps (FIGMA-MAP 3.1 scene 01), typography choreography over the sculpture (headline clear of the brightest metal ridge), poster fallback shown until ready.
Scope out: other seven scenes, gallery/services content, CMS, production asset pipeline.
Plan: scaffold in POC worktree -> geometry + materials -> lighting/env -> camera spline -> type overlay -> poster path -> capture evidence.
Acceptance: Judge screenshot vs V5-1440 scene 01 node 2:3 with deviations listed; poster (at most 220KB) renders before JS; content and CTA usable with canvas removed; frame-time median reported on the named rig; no console errors.
Evidence: screenshot set (poster state, keyframes at scroll 0/25/50/75/100 of scene 01), frame-time distribution, bundle sizes.
Related: T005/T006; FIGMA-MAP rows scene 01, handoff rows 4/8/10.

## POC-02 - Scroll-driven camera and object choreography
Objective: prove GSAP + ScrollTrigger can scrub the measured camera spline across scene boundaries with correct reverse behavior.
Scope in: normalized native scroll input per chapter (handoff row 3), continuous spline with ease at rest, boundary keyframe matching (scene N 100% equals scene N+1 0%), object transforms for scenes 01-02, pointer clamp plus/minus 2deg on fine pointers, no idle rotation, reduced-motion path replacing scrub with settled posters, Lenis evaluation only if native scroll fails the quality bar (TDR-005 conditional; if tested, use the lenis package 1.3.31 with lenis.on scroll wired to ScrollTrigger.update).
Scope out: full eight-scene roster, gallery/services DOM states.
Plan: scroll driver -> spline interpolation -> scene 01-02 keyframe tables from FIGMA-MAP 3.1 -> reverse/jump handling -> reduced-motion branch -> capture.
Acceptance: recorded video of forward, reverse and fast-jump scroll with no jumps/stalls/pops at boundaries; reverse reproduces states; frame pacing within targets (median ~16.7ms, no sustained above 33ms); input never dropped during scrub.
Evidence: video, frame-time CSV over the key segment, reduced-motion screenshots.
Related: T004/T006; FIGMA-MAP 3.1 scenes 01-02, handoff rows 3/8/9.

## POC-03 - Spatial project gallery
Objective: prove the four-state spatial gallery with an accessible fallback.
Scope in: 4 gallery states (Gallery 0-3, FIGMA-MAP scene 03) with measured layout (1157.76x653.76 product image at 1440, badge, title/desc/tag, View study and Next controls), Next/swipe/arrow-key navigation, View study expands and Close returns to origin, ILLUSTRATIVE CONCEPT badges preserved, shared-element transition to a detail view, static accessible list fallback, reserved image ratios (no layout shift).
Scope out: real case-study pages and approved work content (needs owner assets); production CMS.
Plan: DOM structure first (list fallback) -> state machine -> spatial presentation layer -> transition -> keyboard/touch wiring -> capture.
Acceptance: Judge screenshot vs V5-1440 node 3:51 variants; keyboard-only operation of all four states; canvas/DOM enhancement removal leaves a readable list; no CLS from media; badges visible in every state.
Evidence: screenshots per state, keyboard walkthrough video, CLS measurement.
Related: T009; FIGMA-MAP scene 03, handoff row 5.

## POC-04 - Interactive service scene transformation
Objective: prove pillar selection transforms geometry and DOM coherently while services stay independently selectable.
Scope in: 3 states (Services 0-2, FIGMA-MAP scene 04) with measured rows (index/label/state marker, active arrow, inactive plus), instrument geometry change per state, description swap timing 480ms class (V4 chapter 03), keyboard selection, no hidden service text, DOM content independent of frame callbacks.
Scope out: full service pages, quote integration.
Plan: DOM rows + descriptions (works without 3D) -> state machine -> instrument geometry per state -> sync -> capture.
Acceptance: Judge screenshots of all three states vs nodes 3:121/3:141/3:161; services usable with renderer removed; row selection by keyboard and pointer; no text overlap or layout shift on swap.
Evidence: three state screenshots, interaction video, no-WebGL screenshot.
Related: T007; FIGMA-MAP scene 04, handoff rows 6/8.

## POC-05 - Responsive performance and fallback behavior
Objective: prove quality tiers, adaptive degradation and failure fallbacks across breakpoints.
Scope in: quality tiers at 1440/768/390 (measured section heights and grid from FIGMA-MAP 2.3 / RESPONSIVE-DESIGN Rev 0.2), adaptive DPR (cap 1.5-2 desktop, lower on weak devices), offscreen suspension, degradation rules (above 22ms for 2s drop pixel ratio/reflections; above 33ms switch to stills), WebGL context-loss and disabled-WebGL fallback to poster with all content and CTAs intact, reduced-motion behavior, touch and keyboard interaction, mobile poster at most 220KB, initial JS under 170KB compressed before deferred 3D.
Scope out: field LCP claims without measurement; production monitoring.
Plan: tier definitions -> DPR adapter -> degradation watchdog -> failure injection tests -> breakpoint captures -> transfer audit.
Acceptance: all eight shared objective tests (below) pass at 1440/768/390; simulated context loss falls back cleanly; throttled-network run shows poster-first rendering; measured sizes within budgets with actual numbers reported.
Evidence: per-breakpoint screenshots, frame-time runs per tier, network transfer report, context-loss video.
Related: T015/T017; handoff rows 8/9/10.

## Objective acceptance tests (per POC, evidence required)
1. Visual fidelity: browser screenshot compared against the referenced Figma node (FIGMA-MAP.md row) by the Judge; deviations listed. Dark scenes (32-55% light) are checked for banding before fidelity scoring; dither/grain is applied and recorded so banding is not misread as a material defect.
2. Motion continuity: recorded video of full scroll; no visible jumps, stalls or pops at scene boundaries; reverse scroll reproduces states.
3. Frame pacing: measured frame-time distribution over the key segment (target median ~16.7ms, no sustained above 33ms) on the named test rig; report actual numbers, never claims. The hero segment also reports transmission/render cost against the 22ms and 33ms degradation rules.
4. Asset loading: no layout shift from media; poster shown until scene ready; no blocking of primary content; transfer sizes within PERFORMANCE-BUDGET Rev 0.2 targets.
5. Interaction responsiveness: pointer/touch/keyboard input acts within the timing bands of MOTION-SYSTEM.md; input never dropped during scroll animation.
6. Mobile behavior: device-tier run at 390px width; poster or reduced tier sustains acceptable UX; no overheating-tier sustained GPU load.
7. Accessibility: content and navigation fully usable with the canvas removed; focus order intact; reduced-motion honored (prefers-reduced-motion path tested).
8. WebGL failure handling: simulated context loss / disabled WebGL falls back to static poster with all content and CTAs intact.

## Exit criteria
- All five POC items pass tests 1-8 with recorded evidence in evidence/poc/ and a Judge checkpoint.
- Failed items return to the owning builder with findings; no partial acceptance.
- Judge recommendation (accept approach / require rework) goes to the owner; only owner approval unlocks full homepage implementation.

## Non-goals
No production pages, no full scene roster, no CMS/dashboard work, no dependency installation before gate acceptance. POC code lives in an approved isolated worktree per TDR-010 once implementation is authorized.

## Research integration note (2026-12-17)
Research handoff P3 additions are folded in as acceptance detail: banding/dither check in test 1, transmission frame-time budget in test 3, and license review evidence (GSAP no-charge boundary, KTX-Software NOASSERTION, purchased model terms) recorded before release rather than as a POC gate.

## Reference basis
Owner brief section 12; docs/motion/PERFORMANCE-BUDGET.md Rev 0.2; docs/design/FIGMA-MAP.md Rev 0.2; docs/decisions/TDR-003 Rev 0.3; docs/execution/AGENT-WORKFLOW.md; docs/research/creative-engineering/RESEARCH-HANDOFF.md.
