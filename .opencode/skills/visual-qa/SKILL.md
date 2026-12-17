---
name: visual-qa
description: Independently verify approved visual design and cinematic behavior in a real browser.
---

# Visual Qa

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Lock reference/frame version, route/state, candidate SHA, browser, viewport, fonts, device scale and test fixtures. Wait for stable assets; avoid arbitrary sleeps where explicit readiness available. Use deterministic scene seed/progress.
2. Capture desktop, tablet and mobile at approved widths; include first fold, each major section, nav open, quote steps, validation errors, loading/empty/success, reduced motion and no-WebGL poster. Inspect typography, spacing, alignment, crop, contrast and overflow.
3. For cinematic scenes capture progress 0/25/50/75/100 and compare silhouette, text safe zones, camera composition and transitions against approved storyboard. Record forward/reverse scrolling, rapid interruptions, route transitions and resize as video when available.
4. Use screenshot comparisons with narrowly justified tolerances for platform antialiasing or dynamic regions. Never blanket-update baselines or mask actual layout/brand defects. Manually inspect differences before accepting.
5. Check browser console, failed assets and performance evidence; visual pass does not imply accessibility or functionality pass. Test with real keyboard and touch emulation where useful.
6. Record path, state, viewport, expected/actual, screenshot/video and severity for each issue. Re-capture after changes on exact SHA; owner approves intentional visual departures.

## Required output
Screenshot/keyframe/video report, findings and comparison evidence.

## Acceptance / stop conditions
Approved references matched or deviations approved; mobile, fallback, dynamic states and motion verified. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
