---
name: performance-audit
description: Measure and improve rendering, loading and animation performance with repeatable device-specific evidence.
---

# Performance Audit

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Establish production-like build, exact SHA, browser/version, hardware, network profile and viewport. Run repeated cold/warm navigations. Use the approved performance budget; do not treat a single fast local run as proof.
2. Measure LCP/CLS and interaction timing in lab; distinguish field INP from lab proxies. Inspect waterfall, server latency, font/media timing, route JS size, main-thread tasks and hydration. The semantic hero/CTA must be available without 3D.
3. Profile cinematic scene separately: CPU/GPU frame time, draw calls, triangles, texture/render-target memory, device pixel ratio and long frames. Test scroll, pointer interaction, transitions, resize and route exit.
4. Prioritize bottlenecks by measured impact. Optimize critical media/fonts, defer heavy bundles/assets, reduce overdraw or postprocessing, cap resolution and pause hidden/offscreen. Do not sacrifice readable content or interaction to improve a score.
5. Verify low-tier device, reduced motion and WebGL failure poster. Re-run same conditions after each major change; report median/range and any regressions. Distinguish desktop 60 FPS target from achieved results.
6. Record raw evidence, budget status, exception owner and next action. Do not claim production Core Web Vitals without field data.

## Required output
Repeatable performance report with before/after results, device matrix and budget violations.

## Acceptance / stop conditions
Measured not guessed; critical content independent of scene; budget exceptions explicitly approved. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
