---
name: accessibility
description: Audit and implement accessible routes, forms, navigation, visual effects and reduced-motion behavior.
---

# Accessibility

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Use the approved accessibility target and component rules. Check landmarks, heading order, document language, descriptive page titles, links/buttons, form labels and semantic relationships. Prefer native controls.
2. Navigate solely by keyboard: logical order, visible focus, no traps, skip link, menu/dialog focus containment and restoration, Escape where expected. Ensure hover-dependent information has focus/touch equivalent.
3. Inspect contrast (normal text 4.5:1, large text 3:1, applicable controls/focus 3:1 as baseline WCAG AA criteria), reflow at narrow widths and zoom, readable text, error identification without color alone and suitable touch targets.
4. For quote wizard announce step changes and errors appropriately, preserve input on retry, associate errors with fields, provide summary and focus management. Test screen-reader announcement of pending/success without excessive live updates.
5. Decorative 3D canvas should be hidden from accessibility tree; equivalent meaningful information belongs in DOM. Respect reduced motion, avoid flashing and forced scroll. Verify static/low-motion experience delivers same actions.
6. Run local automated checks where installed, then manual keyboard and screen-reader spot checks. Record rule/criterion, route/state, severity and actual evidence. Automated pass is not proof of full compliance.

## Required output
Accessibility findings, manual/automated results, unresolved criteria and remediation evidence.

## Acceptance / stop conditions
No keyboard trap or inaccessible primary CTA; reduced motion and form recovery verified; no blanket compliance claim. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
