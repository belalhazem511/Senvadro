# TDR-005 - Motion engine

Status: Owner accepted with conditions (2026-12-17) | Revision 0.2 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT WITH CONDITIONS per independent Judge TDR review; conditions recorded in docs/decisions/INDEX.md.

## Context and drivers
Cinematic choreography, cleanup, reduced motion, license. Project vision and PRD are authoritative. Revision 0.2: the owner brief requires evaluating Three.js, React Three Fiber, GSAP, ScrollTrigger, GLSL shaders, Lenis, Motion, native CSS animations, WebGL and applicable WebGPU options, choosing the smallest coherent set with no redundant animation engines and exactly one owner per animated property.

## Alternatives considered
CSS/native only (rejected: cannot express the 40-keyframe cinematic storyboard choreography at quality); GSAP plus ScrollTrigger (chosen for orchestrated timelines and scroll synchronization); Motion as a second engine (rejected: redundant with GSAP for this scope - would create two owners of the same properties); Lenis smooth scroll (conditional: native scroll stays authoritative; evaluate only if the POC shows native scroll cannot meet choreography quality, per MOTION-SYSTEM principle); WebGPU renderer (deferred: evaluate after POC, keep WebGL baseline for compatibility). Compare cost, complexity, operational risks, user impact and reversibility.

## Proposed outcome (not accepted)
GSAP with ScrollTrigger as the single choreography engine for timelines and scroll-linked sequences; native CSS transitions/animations for micro-interactions (120 to 220ms band); Three.js/React Three Fiber own all canvas-space motion; DOM content motion and WebGL motion never animate the same property; native scroll remains authoritative with no mandatory smooth-scroll library (Lenis only on documented POC evidence and owner confirmation). Reduced-motion path replaces scrubbed choreography with settled states.

## Consequences
Affected tasks: T004, POC-02, T006, T014, T015. Record trade-offs, version/contract changes, and any rejected alternatives when owner signs off. No silent implementation before acceptance.

## Confirmation
License check, reverse scroll and resize correctness, reduced-motion path, cleanup of timelines/observers/RAF on unmount, frame profile captured in POC-02 with actual numbers. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, or measurable quality regression.

## Research integration note (2026-12-17)
GSAP Standard No-Charge license is free while end users pay no access/usage fee; owner/legal confirmation is required if GSAP code is reused in paid deliverables. The primary reference site appears DOM + GSAP driven in inspected chunks (no three.js/WebGL fingerprint; lazy chunks not fully enumerated), which slightly favors native-first scroll and de-risks content-first rendering. Lenis remains conditional per TDR-005; research found no evidence the primary reference site uses smooth-scroll libraries.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
- [GSAP](https://gsap.com/docs/v3/) - guidance, not copied content.
