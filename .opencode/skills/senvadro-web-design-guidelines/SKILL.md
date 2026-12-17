---
name: senvadro-web-design-guidelines
description: Audit implemented web interfaces against practical design, usability, accessibility and robustness rules locally.
---

# Web Design Guidelines

## Activation
Use only for an assigned task that matches the description. Read the task's referenced local specifications, not the entire repository. `AGENTS.md`, applicable approval gates, accepted TDRs and approved task contracts take precedence. During Phase Zero, perform specification/review work only; do not write application code.

## Local procedure
1. Structure: one clear page heading, logical heading levels, landmarks, meaningful link text, real buttons for actions and links for navigation. Preserve expected browser behavior, back/forward and scroll restoration.
2. Layout: use fluid grid, intrinsic sizing and wrapping. Avoid horizontal overflow at narrow widths, clipped content at zoom, fixed heights on text and layout shifts from missing media dimensions. Test real content lengths.
3. Interaction: provide visible focus, consistent hover/pressed feedback, predictable dismiss/escape behavior, keyboard order and touch alternatives. Avoid hover-only actions and custom controls when native semantics suffice.
4. Forms: persistent labels, useful autocomplete/input types, instructions before errors, field-level messages plus summary when needed, preserved entries, explicit pending/submitted states. Prevent duplicate requests without blocking retry. Never put contact data into URLs or analytics.
5. Motion/media: respect reduced motion; decorative canvas hidden from accessibility tree, static fallback; no essential information only in animated media. Optimize image sizes, alt text and captions, and load heavy scenes after critical content.
6. Trust: consistent typography, real approved testimonials/portfolio only, transparent estimate wording, understandable CTA. Check localization readiness, error routes and external links. Report actual evidence rather than fetching a generic web checklist.

## Required output
Local interface audit by route, viewport and state with fixes ranked by impact.

## Acceptance / stop conditions
Semantic, responsive, accessible and recoverable UI; no dependence on external audit instructions. Stop and report missing approvals, prerequisites, ownership conflicts, unsafe access or unknown requirements. Mark unrun checks NOT RUN; never fabricate evidence or bypass independent review.

## Offline operation
This file contains the operating procedure. No external URL, package installation, remote skill loader or web lookup is required to activate it. Version-specific uncertainty is a blocker or an explicit approved research task, not permission to fetch arbitrary instructions.
