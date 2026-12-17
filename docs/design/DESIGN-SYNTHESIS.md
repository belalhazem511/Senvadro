# SENVADRO final design synthesis - Figma Flight V4 + Beyond Flight V5

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Owner decision recorded: the combined V4/V5 creative direction (approximately 70% V5, 30% V4) is approved as the basis for further planning only - it is not approval of any technical decision, gate or TDR. Authoritative references: docs/design/FIGMA-MAP.md (node-level contract), docs/motion/STORYBOARD.md (scene narrative).

## 1. Synthesis rule
One coherent final direction. V5 supplies the primary visual metaphor (engineering-inspired artwork); V4 supplies editorial discipline. Do not independently mix unrelated layouts during implementation, and do not reuse the V4 animal sculptures merely because they are attractive. The weighting is creative guidance, not a numerical layout requirement.

## 2. Preserved from Flight V4
- Exceptional editorial typography and bold spatial headline compositions.
- Comfortable whitespace, clean navigation, clear content hierarchy.
- Product-in-context portfolio imagery; minimal visual clutter.
- Deliberate responsive compositions; strong light editorial environments.

## 3. Preserved from Beyond Flight V5
- Dark cinematic opening; the software-in-motion hero concept.
- Photorealistic materials: brushed titanium, translucent electric lime glass, realistic reflections and shadows.
- Brand-inspired folded geometry; spatial project gallery; interactive engineering service scenes.
- Progressive 3D assembly; cinematic outsourcing environment; interactive project configurator.
- Closing brand transformation; detailed motion choreography.

## 4. Original brand (unchanged)
Use the original SENVADRO SVG logo and Instagram brand campaign supplied by the owner. Do not redesign the logo. The local raster reference is assets/brand/senvadro-identity-reference.webp (visual input only, not a vector master - see docs/brand/BRAND-IDENTITY.md). Both Figma files must remain unchanged.

## 5. Homepage journey (authoritative scene list)
| Scene | Name | Creative source | Notes |
|---|---|---|---|
| 01 | Software in Motion | V5 dark opening + V4 spatial typography | Immersive brand-inspired engineering sculpture; realistic 3D geometry, controlled reflections, camera movement, typography choreography, scroll-linked transformation; navigation and "Build your project" always accessible; no mandatory long loading sequence |
| 02 | From First Idea to Live Product | V4 editorial hierarchy + V5 material continuity | Dark opening transitions into a light editorial environment; end-to-end engineering capability |
| 03 | Spatial Product Gallery | V5 gallery architecture + V4 product-in-context | Flagship feature: cinematic previews, multiple projects, realistic device presentations, product-specific environments, spatial browsing, scroll-linked or user-controlled movement, shared-element transitions, dedicated case studies, accessible navigation, mobile-specific behavior; never present illustrative projects as real client work |
| 04 | Interactive Service Universe | V5 | Three pillars, each with a distinct but visually coherent interactive engineering scene; changing services transforms scene, content and capabilities; every service independently discoverable and selectable |
| 05 | Engineering in Motion | V5 progressive assembly | Discover, Design, Build, Launch and Evolve; scroll-linked animation with meaningful stages, not arbitrary movement; NEW scene (no existing placeholder) |
| 06 | Engineering Teams | V5 interconnected geometry | Four engagement models; no invented counts, locations, guarantees or staffing claims |
| 07 | Build Your Project | V5 configurator concept | Public interactive configurator: multi-service selection, dynamic visual previews, project summaries, transition into the full quotation workflow; preserves all batch 1/2 pricing, budget, quotation and submission rules; restrained visuals, no immersive WebGL inside the wizard |
| 08 | Cinematic Resolution | V5 closing transformation | Return to original brand-inspired geometry; close on "Lets build whats next"; strong final conversion moment without compromising footer usability |

Scene naming is authoritative in the table above and in docs/motion/STORYBOARD.md Rev 0.2 (Origin, Transformation, Product gallery, Service universe, Engineering in motion, Collaboration, Build your project, Resolution). Any older skeleton names (genesis, brand-formation, capabilities, network, finale) are superseded and must not be used in new documents or code identifiers. Contracts with measured camera anchors: docs/motion/SCENE-SPECIFICATIONS.md Rev 0.2 (revision complete).

## 6. Visual quality target
The site must feel contemporary, sophisticated, cinematic and exceptionally well engineered; a continuous premium digital journey that itself demonstrates SENVADRO capability.

Rejected patterns (never ship): generic SaaS landing templates; repetitive card grids; ordinary 2019-style compositions; oversized logos without purpose; random futuristic objects; excessive gradients and glow; meaningless floating particles; cheap-looking 3D materials; basic fade-up as the primary motion language; unrelated decorative scenes; static product mockups presented as interactive experiences; cluttered layouts; visual effects that reduce usability.

## 7. Research references and measurable criteria
Primary immersive reference: https://divulgacion.trioeclipses.es/ - study continuous spatial storytelling, scroll choreography, camera movement, environmental transitions, immersive navigation. Creative engineering: lusion.co, activetheory.net, rejouice.com, unseen.co, burocratik.com, locomotive.ca. Product presentation: apple.com, work.co, clay.global. Positioning: arg.software, almosthuman.tech, graffico.it, pixelmatters.com, netguru.com, ventionteams.com. Local research: docs/discovery/MARKET-RESEARCH.md, COMPETITOR-BENCHMARK.md, REFERENCE-LIBRARY.md.
Rules: never copy a reference site; never invent claims about the technologies those sites use. References establish measurable criteria only, converted into testable acceptance checks in POC-PHASE and PERFORMANCE-BUDGET (scroll choreography continuity, camera easing quality, frame pacing, shared-element transition fidelity, typographic rhythm, whitespace discipline, material realism, conversion-path clarity).

## 8. Creative engineering position (input to Batch 3)
Shared rendering experience for connected scenes rather than one continuously running canvas per section; smallest coherent technology set; no redundant animation engines; usability, SEO and initial content rendering are never sacrificed for 3D; static poster or lightweight motion fallbacks where devices cannot sustain the experience. Full stack decision: TDR-003/004/005/006 (TDR-003 at Rev 0.3 with pinned versions) plus new TDR-012/013, all Proposed pending owner acceptance after independent Judge review.

## 9. What this document does not do
It does not accept gates, TDRs or tasks; it does not contain node-level measurements (FIGMA-MAP.md Rev 0.2 is complete and authoritative for those); it does not authorize implementation - the POC phase requires explicit owner approval per docs/execution/POC-PHASE.md.

## Reference basis
Owner brief (Design Synthesis and Engineering Execution Plan, 2026-12-17); docs/brand/BRAND-IDENTITY.md; docs/discovery/REFERENCE-LIBRARY.md.
