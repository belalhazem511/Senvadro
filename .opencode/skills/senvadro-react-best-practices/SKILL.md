---
name: senvadro-react-best-practices
description: Review or implement React interfaces with explicit rendering boundaries, efficient data flow and measured performance.
---

# React Best Practices

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Confirm approved framework and installed versions before relying on framework-specific behavior. Inspect route rendering and data ownership; keep static/server-renderable content outside client islands where supported.
2. Keep state minimal and local. Compute derived values directly when cheap, avoid syncing identical state through effects, use stable IDs/keys and explicit state transitions. Lift state only to the nearest required owner; do not use global state for every animation frame.
3. Avoid serial independent data fetches and unnecessary duplicate requests. Define loading/error boundaries, cancel stale requests, avoid updating unmounted state, and validate server responses. Never leak secrets in client bundles.
4. Split heavyweight scene/gallery modules from critical route JS; load only when needed, provide a poster and usable DOM before hydration. Avoid module-level browser APIs during SSR. Verify hydration and route changes without warnings.
5. Keep components small by responsibility, use composition and typed contracts. Reuse existing tokens/UI. Avoid premature memoization; profile with representative data, then stabilize expensive computations/callbacks where evidence supports it.
6. Clean up listeners, timers, observers, RAF, GSAP timelines and GPU resources. Check strict-mode remounts, fast route switching, async failures and browser back/forward. Run type/lint/build and actual browser tests.

## Required output
React implementation/review, route boundary and bundle notes, measured evidence where applicable.

## Acceptance / stop conditions
No hydration errors, stale effects, secret leakage, unnecessary global state or unjustified performance claims. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
