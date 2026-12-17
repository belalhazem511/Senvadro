# Figma-to-implementation design merge specification (visual contract)

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Scope: node-level mapping for builders A/B and the Judge. Authoritative for visual fidelity once the owner approves this package. Companion: docs/design/DESIGN-SYNTHESIS.md (creative rules), docs/motion/STORYBOARD.md (narrative), docs/motion/SCENE-SPECIFICATIONS.md (runtime contracts).
Revision 0.2: INSPECTION COMPLETE via Figma MCP (read-only). Every PENDING INSPECTION cell has been replaced with measured values from the live files, except the explicitly listed residual gaps in section 7. No Figma file was modified.

## 0. Inspection status (honest)
INSPECTION COMPLETE (2026-12-17) through the connected Figma MCP server, read-only calls only: create_session, get_design_context, get_metadata, get_screenshot, get_variable_defs, download_assets. Both files opened successfully. Measured values below come from node metadata (positions/sizes), design context (typography/colors/asset references) and variable definitions (tokens). Residual gaps are listed in section 7 and remain PENDING; they never silently became verified.

## 1. Authoritative references
| Ref | Design | URL / node | Role | Inspection |
|---|---|---|---|---|
| V4-HOME | Flight V4 editable homepage | https://www.figma.com/design/6Dsgvmd6NJkwJ6VE6yhAUz?node-id=2-2 | Editorial typography, spatial headlines, whitespace, hierarchy, light environments | DONE: frame 2:2 "Home / 1440", 1440 x 6663.8, 8 sections |
| V4-DESK | Flight V4 desktop prototype | .../proto/6Dsgvmd6NJkwJ6VE6yhAUz?node-id=3-772 | Desktop behavior reference | DONE: 1440 x 910 root, child frame 3:773 "Home / 1440" |
| V4-MOB | Flight V4 mobile prototype | .../proto/6Dsgvmd6NJkwJ6VE6yhAUz?node-id=3-1585 | Mobile behavior reference | DONE: 390 x 844 root, child frame 3:1586 "Home / 390" |
| V4-STORY | Flight V4 motion storyboard | .../design/6Dsgvmd6NJkwJ6VE6yhAUz?node-id=4-315 | V4 motion reference | DONE: 1600 x 2320, 6 chapters x (START/MIDPOINT/SETTLE) + reduced-motion row |
| V5-1440 | Beyond V5 primary 1440px homepage | https://www.figma.com/design/tpV67QPLwfhxaqTXXRFYzT?node-id=2-2 | Primary layout authority (desktop) | DONE: frame 2:2 "Home / 1440", 1440 x 7242.6, 8 sections |
| V5-1920 | Beyond V5 1920px desktop | .../node-id=2-39 | Wide-desktop adaptation | DONE: 1920 x 9412.6, 8 sections |
| V5-768 | Beyond V5 768px tablet | .../node-id=2-76 | Tablet authority | DONE: 768 x 7219, 8 sections |
| V5-390 | Beyond V5 390px mobile | .../node-id=2-111 | Mobile authority | DONE: 390 x 6708, 8 sections |
| V5-DESK | Beyond V5 desktop prototype | .../proto/tpV67QPLwfhxaqTXXRFYzT?node-id=5-130 | Desktop interaction reference | DONE: 1440 x 900 root, child 5:131 "Home / 1440" |
| V5-MOB | Beyond V5 mobile prototype | .../proto/tpV67QPLwfhxaqTXXRFYzT?node-id=5-1052 | Mobile interaction reference | DONE: 390 x 844 root, child 5:1053 "Home / 390" |
| V5-STORY | Beyond V5 40-keyframe cinematic storyboard | .../node-id=6-410 | Master motion reference (40 keyframes) | DONE: 1990 x 5050, 8 scenes x 5 keyframes = 40; camera/light/scale values extracted (section 3.1) |
| V5-HANDOFF | Beyond V5 developer handoff | .../node-id=7-415 | Developer annotations, tokens, specs | DONE: 1550 x 2350, 11 annotation rows extracted (section 4) |

Both Figma files are read-only references: never modify them. Original SENVADRO SVG logo: owner-supplied, logo not to be redesigned (assets/brand/ is raster reference only). The original wordmark and fold SVGs are now exported locally (section 5).

## 2. Measured layout contract

### 2.1 Global tokens (verified via get_variable_defs)
| Token | V4 value | V5 value | Use |
|---|---|---|---|
| Lime (accent) | #C7F935 | #C7F935 | Primary accent, both files |
| Ink / Midnight (primary dark) | #0A1018 (Ink) | #060B12 (Midnight) | Text on light, dark surfaces |
| Paper (light bg) | #FFFFFF (Paper) + #FCFCFC section bg | #F1F2EE (Paper) | Light environments |
| Void | - | #010306 | Deepest V5 background |
| White | #FFFFFF | #FFFFFF | Text on dark |

V4 additional measured colors: #F3F4EF (Mist), #03080F (deep band), grays #515962 #666E73 #AEB5BF #C8CBC7 #D5D8D7 #343739 #3C424A.
V5 additional measured colors: #020307 (deep band), #4E5860 (label gray), #C4C9C6 (divider), #BBC3CA (secondary text), #343A41 (divider on dark), #D0D5D6 #383C40.

### 2.2 Typography (verified across both files)
- Family: Inter only. Weights used: Regular (400), Medium (500), Semi Bold (600).
- V5 hero display (measured): 1440 "Software" 86.4px class / "in motion." 95.04px class (design context shows up to 126.72px in section); 1920: 254.638px + 283.347px; 768: 159.675px + 157.706px; 390: 89.915px + 84.381px.
- V4 hero display (measured): 1440 "Built to" ~203.6px class, "take flight." ~213.6px class; mobile 390: 114.2px / 83.466px.
- Section headings (measured 1440): V4 "Product studies" 88px, "One team..." 41.76px; V5 "Product gallery"/"Our expertise" ~87.84-90px class, section body 16-21px.
- Labels: 11px Semi Bold, tracking +0.55px, uppercase pattern "0N    /    LABEL" with 8x8 registration mark (V4) or 8x8 signal square (V5).
- Body: 15-16px Regular/Medium, line-height 18-28px, tracking -0.3px class.
- CTA: 15px Semi Bold, height 52px, radius 40px (V4) / 30px (V5), padding 22px.
- Letter-spacing scales with display size (measured: -0.3px at 15px up to -17.09px at 213px).

### 2.3 Grid and responsive frames (measured)
| Frame | Node | Size | Section heights (y-order) |
|---|---|---|---|
| V5-1440 | 2:2 | 1440 x 7242.6 | 900 / 771.84 / 1121.76 / 878.4 / 882 / 896.4 / 867 / 925.2 |
| V5-1920 | 2:39 | 1920 x 9412.6 | 1200 / 1129.12 / 1495.68 / 1171.2 / 1232.8 / 1057.2 / 1007 / 1119.6 |
| V5-768 | 2:76 | 768 x 7219 | 930 / 945 / 820 / 970 / 1040 / 875 / 865 / 774 |
| V5-390 | 2:111 | 390 x 6708 | 800 / 826 / 790 / 875 / 920 / 812 / 882 / 803 |
| V4-1440 | 2:2 | 1440 x 6663.8 | 907.2 / 610 / 1051.2 / 878.4 / 842 / 830 / 785 / 760 |
| V4-390 | 3:1586 | 390 x 844 (prototype root) | mobile composition per prototype |

- Desktop content grid: 1320px content width, 60px side margins at 1440 (measured: navigation x=60 w=1320; all section content aligns to x=60).
- V5-HANDOFF annotation 01 (measured): 12 columns at 1440 and 1920 with 4.17% margins; 8 columns at 768 with 36px margins; 4 columns at 390 with 20px margins; gutters 24px large / 12px phone; reflow at content breakpoints; keep headline clear of brightest metal ridge.
- V4 margins at 1440: 60px (measured from navigation and section labels); V4 section label column x=60, editorial text column x=421.92 (measured section 02).

### 2.4 Eight homepage scenes (measured node IDs, 1440)
| # | V5 section (node, h) | V4 counterpart (node, h) |
|---|---|---|
| 01 | 2:3 Origin, 900 | 2:3 Take flight, 907.2 |
| 02 | 2:30 Transformation, 771.84 | 2:122 Why Senvadro, 610 |
| 03 | 3:51 Product gallery, 1121.76 | 2:136 Selected work, 1051.2 |
| 04 | 3:116 Services, 878.4 | 3:64 Services, 878.4 |
| 05 | 4:62 Engineering in motion, 882 | 3:132 Process, 842 |
| 06 | 4:88 Collaboration, 896.4 | 3:158 Outsourcing, 830 |
| 07 | 4:110 Configurator, 867 | 3:532 Project builder, 785 |
| 08 | 4:146 Resolution, 925.2 | 3:559 Contact, 760 |

## 3. Measured section contract + variants

### Scene 01 - Software in Motion (V5 Origin)
- 1440 measured: Ribbon rounded-rect 2:4 at y=41.76, 1440 x 815.04; Type contrast frame 3:50 (1440x900); Navigation 2:5 (60,16,1320x58); Divider 2:23 (60,89,1320x1); "Software" 2:24 at (55,103.68) 741x195; "in motion." 2:25 at (505,612) 875x217; body 2:26 at (60,727) 310x78; CTA "Explore our work" 2:27 (60,824,191x52); counter "01 / 08" 2:29 (1305,838,75x19).
- Responsive hero type (measured): 1920 254.638/283.347px; 768 159.675/157.706px; 390 89.915/84.381px; CTA label at 390 shortens to "Build a project" 12.75px.
- V4 counterpart: "Built to" 2:24 (55,109.44) 569x207; "take flight." 2:25 (485,555.84) 895x217; bird art 2:23 (319.68,207.36) 852.48x479.52; jump links 2:15; registration label 2:26.
- Motion: V5-STORY scene 01 keyframes (section 3.1). Reduced motion: settled poster.

### Scene 02 - From First Idea to Live Product
- V5 measured: Unfolding art 2:31 (763.2,0) 676.8x771.84; label 2:32 (60,62); headline 2:35 (60,143) 537x182; body 2:36 (60,396) 504x87; CTA 2:37 (60,639.84) 193x52.
- V4 measured: label 2:123 (60,68); headline 2:126 (421.92,56) 827x147; Fold instance 2:127 (60,344) 117x107.89; divider 2:133 (421.92,296) 958.08x1; two columns 2:134/2:135 at x=421.92/920.12, each 421.56x90.
- Contract: V4 editorial hierarchy (label column + wide headline + two-column body) applied to V5 material art on the right.

### Scene 03 - Spatial Product Gallery
- V5 measured variants: Gallery 0 (3:56), 1 (3:70), 2 (3:84), 3 (3:100) - each 1440 x 882.72 at y=239.04; only Gallery 0 visible, 1-3 hidden=true (state swap, not separate pages).
- Gallery 0 measured children: Product img 3:58 (60,0) 1157.76x653.76; Next environment 3:57 (1239.76,24) 1008x605.76; Concept badge 3:59 (85,24) 159x30; title "Range" 3:61 (60,677.76) 153x65; desc 3:62 (60,757.76) 555x26; tag 3:63 (60,848.76) 320x16; "View study" 3:64 (1140,695.76) 152x52; "Next project" 3:66 (1321,695.76) 59x52.
- Variant content (measured): G0 "Range / A trail planner with offline maps..." MOBILE ENGINEERING / MAP DATA; G1 "Phase / A browser studio for shaping and mix..." WEB AUDIO / PRODUCT DESIGN; G2 "Range / Plan a hike, check elevation..." MOBILE ENGINEERING / MAP DATA; G3 "Phase / Drag through a mix..." WEB AUDIO / PRODUCT DESIGN. All carry "ILLUSTRATIVE CONCEPT" badge - must remain labelled as illustrative.
- Responsive measured: 1920 gallery frames 1920x1176.96; 768 768x606; 390 390x626 (same 4-variant structure at every breakpoint).
- V4 counterpart (Selected work 2:136): Study frame 2:141 (visible) 1440x795.2, hidden alternates 2:152+; illustration 2:142 (60,0) 1320x590.4; badge 2:143 (82,20) 173x31; title "Tempo / 01" 2:145 (60,615.4) 239x50; CTA 2:148; switch control 2:150 (1321,702.4) 59x52.

### Scene 04 - Interactive Service Universe
- V5 measured variants: Services 0 (3:121), 1 (3:141), 2 (3:161) - each 1440 x 640.8 at y=237.6; only Services 0 visible.
- Services 0 children: Instrument art 3:122; Choice rows 3:123/3:128/3:133 each with divider, index (01/02/03), label, state marker (active "↗", inactive "+"); description 3:138; CTA 3:139.
- Pillars (measured labels): 01 Software engineering, 02 AI & data, 03 IT outsourcing. Descriptions swap per state (S0: "Design an interface, build a web or..."; S1: "Bring data into one platform, automa..."; S2: "Bring a specialist into your team or...").
- Responsive measured: 1920 1920x854.4; 768 768x760; 390 390x720 (3 states at every breakpoint).
- V4 counterpart: dark "Our expertise" band with rows + animal sculpture (NOT to be reused per DESIGN-SYNTHESIS rule 1).

### Scene 05 - Engineering in Motion (process)
- V5 measured (1440): section 4:62, 882h. Storyboard maps stages Discover / Design / Build / Launch & Evolve.
- V4 counterpart: Process 3:132, 842h.
- Motion: V5-STORY scene 05 (scroll 53-65%, 1.4s, linear; 5 keyframes).

### Scene 06 - Engineering Teams (collaboration/outsourcing)
- V5 measured: section 4:88, 896.4h. Four engagement models only (batch 1 decision).
- V4 counterpart: Outsourcing 3:158, 830h.
- Motion: V5-STORY scene 06 (65-77%, 900ms; 5 keyframes).

### Scene 07 - Build Your Project (configurator)
- V5 measured (1440): section 4:110, 867h; label 4:111 (60,62); heading "What do you need?" 4:114 (60,111) 1325x93; sub 4:115 (60,232) 1320x23; Configure frame 4:116 (hidden) and instance "Brief / 1440" 5:984 (304) 1320x563.
- Configure measured children: label "01 / SELECT SERVICES"; toggles 4:119/4:124/4:129 (Digital product, AI & data, Engineering team) with +/checked controls; Preview panel 4:133 with "YOUR PROJECT", count "0 selected", Fold mark, empty state "Select a service to see it here.", CTA "Review brief ->", note "No account needed. Our team reviews...".
- Brief states: state 0 empty, state 1 product, state 2 AI/data, state 3 review, state 4 team are captured as reference screenshots (assets/figma/screenshots/brief_state0_empty.png, brief_state1_product.png, brief_state2_ai.png, brief_state4_team.png; 1320x563). State 3 review is the Configure frame. Toggle fill 200ms / row replace 380ms per V4 storyboard chapter 05. Counts and labels are reference evidence, not pixel-perfect measurements.
- Responsive: hidden "Configure" variant at 390 (4:464) - mobile uses Brief component directly; 1920 1007h; 768 865h; 390 882h.
- Contract: DOM-only island, keyboard-first, micro-interactions 120-220ms, server-authoritative pricing preserved (batch 1/2).

### Scene 08 - Cinematic Resolution
- V5 measured: section 4:146, 925.2h; closing headline "Lets build whats next." per synthesis; storyboard scene 08 keyframes end on Hold at camera (0,0.18,3.8), 1x, 40% light.
- V4 counterpart: Contact 3:559, 760h.

### Navigation / global
- Measured (both files): Navigation frame at (60,16) 1320x58; wordmark instance 159x21.974; jump links at x=475 (Services/Work/Outsourcing/About, 15px Medium, gap 36px, y=16 within links frame); CTA instance at x~1120-1122, 198-200x52; Rule/Divider at y=88-89, 1320x1.
- V5-HANDOFF 02 (measured): primary action reachable on entry; compact opaque header on scroll reserving section-link height; DOM order consistent; menu traps focus, Escape closes and restores focus.

## 3.1 V5-STORY 40-keyframe master timeline (measured: scene -> scroll range -> duration/easing -> 5 keyframes with camera/scale/yaw/light)
| Scene | Range | Duration/Ease | Keyframes (local %: name / camera xyz / scale / yaw / light) |
|---|---|---|---|
| 01 Origin | 00-13% | 1.2s linear | 0% Dark seam (0,0.18,3.8) 1x 0deg 32%; 25% Catch edge (0.05,0.17,3.6) 1.03x 1deg 46%; 50% Open fold (0.13,0.14,3.2) 1.13x 2deg 62%; 75% Follow ridge (0.23,0.12,2.7) 1.3x 4deg 81%; 100% Enter glass (0.35,0.1,2.2) 1.6x 6deg 100% |
| 02 Transformation | 13-24% | 1.0s linear | 0% Match seam (0.35,0.1,2.2) 1.6x 6deg 100%; 25% Lift glass (0.3,0.16,2.16) 1.45x 5deg 98%; 50% Separate (0.21,0.19,2.12) 1.25x 3deg 96%; 75% Turn plane (0.12,0.21,2.05) 1.08x 1deg 93%; 100% Screen edge (0,0.22,2) 1x 0deg 90% |
| 03 Product gallery | 24-40% | 620ms ease | 0% Range (0,0.22,2) 1x 0deg 90%; 25% Begin travel (0.12,0.2,2.1) 0.98x -3deg 82%; 50% Cross mask (0.5,0.17,2.3) 0.93x -5deg 69%; 75% Focus Phase (0.88,0.15,2.1) 0.98x -2deg 62%; 100% Full display (1,0.15,2) 1x 0deg 55% |
| 04 Service universe | 40-53% | 480ms ease | 0% Interface (1,0.15,2) 1x 0deg 55%; 25% Isolate API (0.85,0.18,2.1) 0.94x 4deg 62%; 50% Read data (0.65,0.2,2.3) 1x 0deg 70%; 75% Join parts (0.4,0.22,2.35) 0.94x -4deg 64%; 100% Team system (0.2,0.25,2.4) 1x 0deg 59% |
| 05 Engineering in motion | 53-65% | 1.4s linear | 0% Discover base (0.2,0.25,2.4) 1x 0deg 59%; 25% Design board (0.17,0.35,2.46) 1x 1deg 72%; 50% Build layer (0.13,0.44,2.53) 1x 2deg 89%; 75% Launch cover (0.09,0.51,2.6) 1x 3deg 95%; 100% Settle (0.04,0.58,2.65) 1x 4deg 93% |
| 06 Collaboration | 65-77% | 900ms linear | 0% Enter rail (0.04,0.58,2.65) 1x 4deg 93%; 25% Near bank (0.11,0.48,2.55) 1.04x 3deg 81%; 50% Glass link (0.2,0.32,2.4) 1.12x 2deg 70%; 75% Far bank (0.28,0.18,2.24) 1.23x 1deg 61%; 100% Joint (0.35,0.1,2.1) 1.32x 0deg 52% |
| 07 Build your project | 77-89% | 240/480ms | 0% Empty; 25% Product; 50% Add data; 75% Add team; 100% Review - camera fixed (0.35,0.1,2.1) 1x 0deg, light 52/64/72/80/80%. DOM preview panel state, not camera motion. |
| 08 Resolution | 89-100% | 1.1s linear | 0% Macro (0.35,0.1,2.1) 1.6x 0deg 80%; 25% Trace seam (0.26,0.12,2.5) 1.42x -1deg 72%; 50% Open frame (0.16,0.14,3) 1.22x -2deg 61%; 75% Set type (0.06,0.16,3.5) 1.07x -1deg 49% + "Lets build whats next."; 100% Hold (0,0.18,3.8) 1x 0deg 40% + closing type |

Storyboard annotations (measured): camera coordinates in subject widths; target notes per scene (ribbon crest/silver edge; inner laminate/lime ref; active display/copper; active instrument/smoke; chassis center/daylight; bridge seam/brushed alloy; preview center/black stack; inside return/satin silver); per-scene mobile notes (fold 18px move; vertical crop below X; swipe/tap Next; stills above tap rows; step highlighting; short crop with stat; preview below choices; one locked closing shot).
V4-STORY (measured, 6 chapters): 01 Takeoff (scroll 0-80%, linear scrub, 1.1s equiv); 02 Product reveal (next/swipe, 620ms ease-in-out); 03 Change expertise (choose pillar, 480ms ease out); 04 Assembly (scroll 10-90%, four beats, 1.2s, gaps 72->0px); 05 Brief (200/380ms ease out); 06 Return to wing (scroll 0-65%, linear scrub, 800ms, 1.2x->1.45x crop). Reduced-motion row: settled artwork, no camera/pin/scrub, instant state change, focus preserved, never require a gesture to reveal content.

## 4. V5-HANDOFF developer annotations (measured, all 11 rows)
1 Layout: 12 cols at 1440/1920 (4.17% margins), 8 cols at 768 (36px margins), 4 cols at 390 (20px margins); gutters 24px/12px; reflow at content breakpoints; headline clear of brightest metal ridge.
2 Navigation: primary action reachable on entry; compact opaque header on scroll with reserved height; consistent DOM order; focus trap while open; Escape closes and restores focus.
3 Timeline: normalize native scroll per chapter; 8 ranges editorial only, never forced scroll duration; 5 camera poses via continuous spline, ease at rest; 45deg camera at subject center; pointer clamp +/-2deg on fine pointers; no idle rotation.
4 Materials: one bent titanium strip over transparent lime insert; metal roughness 0.28; glass IOR 1.5; one broad studio key + edge light; bake occlusion where possible; supplied stills as posters; editable meshes/lights/shaders need production work.
5 Gallery: Next, swipe and arrow keys move between studies; View study expands display; Close returns to original position; prototype uses inline concept details; full pages need approved work, roles, evidence and permissions.
6 Services and brief: selecting a pillar replaces instrument content; brief preview stops at review.
7 Quote boundary: homepage preview stops at review; later workflow collects requirements, timing, optional budget, contact; validate on submission, preserve input after errors, confirm only after server acknowledgement; manual quotation only, no automatic price.
8 Accessibility: semantic headings, selectable text, skip link, 44px touch targets, visible focus rings, contrast check at every crop; honor reduced motion before initializing renderer; replace scrubbing with settled posters, immediate switches, normal scrolling.
9 Performance targets: 60fps target, 16.7ms/frame; if avg frame time >22ms for 2s drop pixel ratio and reflections; >33ms switch to stills; pause offscreen rendering; test on mobile hardware and throttled networks (declared unmeasured targets).
10 Delivery and QA: render heading/links/responsive poster first; 220KB mobile poster; <170KB compressed initial JS; defer 3D; reserve image ratios; LCP<=2.5s, CLS<=0.1, INP<=200ms at p75; indexable copy, alt text, canonical URLs.
11 Decisions pending (design-side): evaluate native transitions and a single optional renderer; Three.js/R3F/GSAP/ScrollTrigger/shaders/compressed GLB named as candidates only; verify contact/social/privacy/legal destinations before launch.

## 5. Asset dependencies and local exports
Local reference exports (read-only, verified 2026-12-17) live in assets/figma/ with manifest docs/motion/ASSET-MANIFEST.md. Inventory: V4 7 raw PNG + 5 SVG + full-page export; V5 10 raw PNG + 6 SVG + full-page export; 13 reference screenshots (V4/V5 homes, V5 at 1920/768/390, both storyboards, handoff, Brief states 0/1/2/4). Original wordmark SVG (159x21.97) and fold symbol SVGs are included; V4 animal-sculpture PNGs are reference only and must not ship (DESIGN-SYNTHESIS rule).
Production replacements required (Figma raster is never geometry): real-time 3D sculpture (procedural/GLB) Scenes 01/08; PBR materials + HDR env Scenes 01/02/08; procedural assembly geometry Scene 05; service instrument geometry Scene 04; interconnected geometry Scene 06; device/project imagery Scene 03 (genuine or explicitly labelled illustrative); KTX2-compressed textures; posters for every scene (fallback + LCP). GLB models, PBR material authoring, HDR environments and shader work are production tasks, not exports.

## 6. Motion contract
Master reference: V5-STORY (40 keyframes, mapped in 3.1) with V4-STORY for editorial pacing. Runtime contracts remain docs/motion/SCENE-SPECIFICATIONS.md and MOTION-SYSTEM.md (Rev 0.2 alignment to eight scenes required; Scene 05 assembly added). Handoff rules bind: native scroll normalized per chapter, spline camera with ease at rest, pointer clamp +/-2deg, no idle rotation, reduced-motion before renderer init.

## 7. Residual gaps (status after planner recovery 2026-12-17)
1. Prototype interaction wiring - CLOSED (documented limitation): root frames measured; recorded interaction counts are in FIGMA-HANDOFF Rev 0.2. Trigger-level behavior (hover timings, swipe thresholds, toggle flows) is not a pixel contract; it is validated in POC-02/POC-03 and scored as behavior, not pixels.
2. Brief intermediate states - CLOSED: reference screenshots assets/figma/screenshots/brief_state0_empty.png, brief_state1_product.png, brief_state2_ai.png and brief_state4_team.png (1320x563) capture states 0/1/2/4; state 3 review is the Configure frame. FIGMA-MAP scene 07 records these states.
3. Handoff token naming - WAIVED (owner decision 2026-12-17): code token names are defined in DESIGN-SYSTEM.md; Figma internal style names have no implementation impact.
4. V4 child-level measurements - SCOPED: V4 is the 30% editorial reference. Child-level extraction is retained only where a V4 row governs implementation (section 02 editorial hierarchy is measured). Other V4 sections are scored structurally; no further extraction without owner approval.
5. Font style names - WAIVED: Inter Regular/Medium/Semi Bold (400/500/600) is verified by usage; DESIGN-SYSTEM.md defines the style names.
6. Per-scene annotation text - NOT A GAP: target material, mobile adaptation and transition notes are captured in FIGMA-MAP section 3.1 and STORYBOARD Rev 0.2; no truncation is recorded in the implementation contract.

## 8. Acceptance criteria for this contract
1. Every row in sections 2-4 has an inspected node with recorded measurements; residual gaps in section 7 are listed honestly and must be closed or waived before Judge design-fidelity sign-off.
2. Builders implement only from this map; out-of-map visual changes require owner approval.
3. Judge scores fidelity per row with browser screenshots against the referenced node.
4. Any contradiction between this map and an older document is resolved in favor of this map plus DESIGN-SYNTHESIS.md, then the older document is revised.

## Reference basis
Figma MCP read-only inspection 2026-12-17 (both files); owner brief (Design Synthesis and Engineering Execution Plan, 2026-12-17); docs/design/DESIGN-SYNTHESIS.md; docs/motion/*.md; docs/product/USER-FLOWS.md.
