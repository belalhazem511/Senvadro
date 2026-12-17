---
name: animation-engineering
description: Build cinematic, reversible scroll and interaction choreography without obstructing content or navigation.
---

# Animation Engineering

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Read approved storyboard, motion/transition specs, scene contracts and budgets. Map each sequence to intent, trigger, start/end, progress mapping, easing, property owner, interruption behavior and fallback.
2. Reserve CSS/native transitions for simple feedback and use the approved timeline engine for coordinated scene animation. Assign exactly one writer per animated property; do not let CSS, GSAP and render loop fight over transform/opacity.
3. Prefer normalized progress [0,1] and deterministic keyframes for scroll-scrubbed scenes. Separate input sampling, timeline state and rendering. Avoid frame-rate-dependent accumulation. Maintain native scrolling, anchors and touch; no scroll hijacking.
4. For route/menu transitions define entering/exiting/cancelled states, focus restoration and input behavior. Do not hide the main CTA while a loader plays; ensure direct links work. For interactive motion, cap pointer parallax and disable on coarse pointers.
5. Honor reduced motion before starting animations and on runtime preference change. Swap to static poster/short non-spatial transitions. Disable offscreen/hidden loops; cancel timelines, observers and listeners on unmount. Handle viewport resize and font/media readiness without jumps.
6. Verify at progress 0/25/50/75/100, rapid forward/back, scroll reversal, interruption, resize, tab hide/show, navigation and low-tier fallback. Record screen video, frame timing and browser errors on named devices.

## Required output
Timeline/scene contract, working choreography or review evidence, video/keyframes and performance results.

## Acceptance / stop conditions
Reversible and interruptible; no scroll trap, blocking intro, flicker or motion-only content; fallback verified. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
