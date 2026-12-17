# Design handoff protocol

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: reflects the completed Figma inspection (read-only MCP, 2026-12-17) and verified asset extraction. The Revision 0.1 statement "Design files not yet supplied" is superseded: both files were supplied, opened and inspected; node measurements, interactions, keyframes and assets are recorded in docs/design/FIGMA-MAP.md Rev 0.2 and docs/motion/ASSET-MANIFEST.md. This protocol now governs FUTURE handoffs and changes only.

## Completed inspection record (2026-12-17)
- Files: V5 (fileKey tpV67QPLwfhxaqTXXRFYzT) and V4 (fileKey 6Dsgvmd6NJkwJ6VE6yhAUz), opened read-only via Figma MCP sessions; no Figma file modified.
- Named frames inspected per route, viewport and state: V5 at 1440/1920/768/390, V4 at 1440; homepage hero/scroll keyframes captured (40-keyframe timeline, FIGMA-MAP section 3.1); quote/service/scope/review/error/success states captured (Brief component states 0/1/2/4, FIGMA-MAP section 3 variants).
- Token mappings recorded: verified palette and typography in DESIGN-SYSTEM.md Rev 0.2; Figma variable definitions captured in FIGMA-MAP section 1. Component variants (Gallery 0-3, Services 0-2, Configure/Brief) enumerated with node IDs. Prototype interaction wiring: gap 1 closed as a documented limitation - root frames and recorded interaction counts (26/29/22/25 for V5 desktop/mobile and V4 desktop/mobile) are in this record; trigger-level behavior (hover timings, swipe thresholds, toggle flows) is not specified pixel-by-pixel and is validated in POC-02/POC-03.
- Motion timelines recorded: start/end frames, triggers, durations, interruption and reduced-motion version per keyframe row in FIGMA-MAP section 3.1 and STORYBOARD Rev 0.2.
- Asset export naming and source: 43 files under assets/figma/ (13 screenshots, 13 v4, 17 v5) with manifest, SHA-256 dedup (zero duplicates) and ship/reference rules in ASSET-MANIFEST.md. Approved SVG/GLB/posters exported separately; original SVG wordmark preserved; rights noted in manifest.
- Approval record fields still owner-held: frame URL/version sign-off, approval date, changed requirements, open issues. Agent must not infer pixel-perfect approval from a moodboard - the Judge scores against FIGMA-MAP Rev 0.2, and the owner approves.

## Protocol for future handoffs
Create named frames per route, viewport and state; include homepage hero/scroll keyframes and quote service/scope/review/error/success. Define token mappings, component variants, constraints, asset export naming and actual source links. Record motion timelines with start/end frames, triggers, duration, interruption and reduced-motion version. Export approved SVG/GLB/posters separately, preserve rights. Approval record: frame URL/version, owner, date, changed requirements, open issues. Any change after approval is a new revision with its own record; FIGMA-MAP updates bump its revision.

## Reference basis
- docs/design/FIGMA-MAP.md Rev 0.2 (measured visual contract)
- docs/motion/ASSET-MANIFEST.md (exported assets)
- Original project proposal from the owner brief and prior planning discussion.
