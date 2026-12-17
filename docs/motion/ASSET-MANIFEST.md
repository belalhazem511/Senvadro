# Figma reference asset manifest

Status: Draft - owner review required | Revision: 0.2 | Date: 2026-12-17
Revision 0.2: corrected total asset count from 39 to 43 (13 screenshots, 13 v4, 17 v5) per filesystem verification; four Brief state screenshots included.
Purpose: provenance and usage rules for assets exported from the two read-only Figma reference files (V4 Flight, V5 Beyond) via the Figma MCP server on 2026-12-17. Companion to docs/design/FIGMA-MAP.md section 5.

## Rules (binding)
1. All files here are REFERENCE material for builders and the Judge. They are not production assets unless explicitly marked ship-eligible.
2. Figma raster exports are never 3D geometry. Raw PNGs depict rendered subjects; production must replace them with procedural meshes, authored GLB models or real photography per the asset pipeline (docs/motion/ASSET-PIPELINE.md).
3. Generated/extracted PNGs are poster and reference material only. Do not use them as scene geometry, normal maps or environment maps.
4. V4 animal-sculpture imagery must not ship (DESIGN-SYNTHESIS rule 1). V4 raws are retained for editorial-composition study only.
5. Original SENVADRO SVG logo assets are ship-eligible (owner-supplied identity; logo is not to be redesigned). Raster files under assets/brand/ remain reference only.
6. Never commit temporary Figma MCP URLs, screenshot URLs or API tokens. Only these locally downloaded files live in the repository.
7. Deduplicated: SHA-256 check across all 43 files on 2026-12-17 found zero exact duplicates (13 screenshots, 13 v4, 17 v5). SVGs with identical dimensions but different bytes are distinct variants (keep both until the Judge picks one).

## Inventory (verified 2026-12-17: size + dimensions)

### Brand SVG (ship-eligible, original identity)
| File | Dimensions (viewBox) | Paths | Identification |
|---|---|---|---|
| v4/svg/v4_2.svg | 159 x 21.9741 | 8 | SENVADRO wordmark, nav size (matches measured nav instance 159x21.974) |
| v5/svg/v5_1.svg | 159 x 21.9741 | 8 | SENVADRO wordmark, nav size (V5 copy) |
| v4/svg/v4_1.svg | 245 x 33.8594 | 8 | Wordmark, medium lockup |
| v4/svg/v4_4.svg | 280 x 38.6965 | 8 | Wordmark, large lockup |
| v5/svg/v5_4.svg | 244 x 33.7212 | 8 | Wordmark, medium lockup (V5) |
| v5/svg/v5_5.svg | 282 x 38.9729 | 8 | Wordmark, large lockup (V5) |
| v4/svg/v4_3.svg | 117 x 107.892 | 4 | Fold symbol (matches V4 Fold instance 2:127 at 117x107.89) |
| v4/svg/v4_5.svg | 110 x 101.437 | 4 | Fold symbol, smaller variant |
| v5/svg/v5_3.svg | 106 x 97.748 | 4 | Fold symbol (V5) |
| v5/svg/v5_2.svg | 89 x 82.0714 | 4 | Fold symbol, small variant (V5) |
| v5/svg/v5_6.svg | 89 x 82.0714 | 4 | Fold symbol, small variant copy - byte-distinct from v5_2; Judge selects final |

### Raw raster subjects (reference-only; production replacement required)
V4 raws (editorial study only; animals must not ship):
| File | Dimensions | Bytes |
|---|---|---|
| v4/raw/8f04ac627f13e9e9.png | 1536x864 | 1810 KB |
| v4/raw/dd7cbe7c3f75e4d0.png | 1536x864 | 2161.5 KB |
| v4/raw/9da4e06036d4f4b1.png | 1920x640 | 898.4 KB |
| v4/raw/6e5192c89ceb3358.png | 1536x864 | 2394 KB |
| v4/raw/84c213550fb24ec1.png | 1024x1024 | 956.7 KB |
| v4/raw/19c5f7c695058907.png | 1536x864 | 1158.6 KB |
| v4/raw/aef9389252462520.png | 1536x864 | 1960.5 KB |

V5 raws (subject reference for the titanium ribbon / scenes; replace with real-time 3D or KTX2 poster per scene):
| File | Dimensions | Bytes |
|---|---|---|
| v5/raw/12244229b9005ca8.png | 1536x864 | 2122.1 KB |
| v5/raw/de729684abbeacdb.png | 1024x1280 | 2004.7 KB |
| v5/raw/b5e88679d51c8d39.png | 1536x864 | 1619.8 KB |
| v5/raw/f831153b44fc8336.png | 1280x1024 | 1336.3 KB |
| v5/raw/0eb08cf695f9094d.png | 1536x864 | 1699.8 KB |
| v5/raw/0dde878c98010431.png | 1792x768 | 1775.7 KB |
| v5/raw/95101c9c0d4850c7.png | 1024x1024 | 1420.7 KB |
| v5/raw/3867f91b516bcadf.png | 1536x864 | 1458.2 KB |
| v5/raw/8be1cbfd70e40741.png | 1280x1024 | 970.9 KB |
| v5/raw/aac4cfd7b181408f.png | 1280x1024 | 1266.4 KB |

### Full-page exports (layout reference for Judge comparison)
| File | Dimensions | Bytes |
|---|---|---|
| v4/export/v4_home_full.png | 886x4096 (scaled from 1440x6663.8) | 1785.8 KB |
| v5/export/v5_home_full.png | 815x4096 (scaled from 1440x7242.6) | 2376 KB |

### Screenshots (visual QA baselines; short-lived URL at capture time, stored locally)
| File | Dimensions | Captures |
|---|---|---|
| screenshots/v4_home_1440.png | 312x1440 | V4 homepage 1440 (scaled) |
| screenshots/v4_home_390.png | 390x844 | V4 mobile prototype frame 3:1586 |
| screenshots/v4_storyboard.png | 1380x2000 | V4 6-chapter storyboard (scaled from 1600x2320) |
| screenshots/v5_home_1440.png | 287x1440 | V5 homepage 1440 (scaled) |
| screenshots/v5_home_1920.png | 294x1440 | V5 homepage 1920 (scaled) |
| screenshots/v5_home_768.png | 154x1440 | V5 homepage 768 (scaled) |
| screenshots/v5_home_390.png | 94x1600 | V5 homepage 390 (scaled) |
| screenshots/v5_storyboard.png | 789x2000 | V5 40-keyframe storyboard (scaled from 1990x5050) |
| screenshots/v5_handoff.png | 1320x2000 | V5 developer handoff (scaled from 1550x2350) |
| screenshots/brief_state0_empty.png | 1320x563 | Brief state 0 empty (configurator preview empty state) |
| screenshots/brief_state1_product.png | 1320x563 | Brief state 1 product selected |
| screenshots/brief_state2_ai.png | 1320x563 | Brief state 2 AI & data selected |
| screenshots/brief_state4_team.png | 1320x563 | Brief state 4 team/engineering selected |

Note: maxDimension capping means several screenshots are scaled, not 1:1. For pixel-accurate Judge comparisons, re-capture with get_screenshot at the reference width or use the full-page exports. The four Brief state screenshots close FIGMA-MAP residual gap 2; labels and counts are reference evidence, not pixel-perfect measurements.

## Production replacement matrix (what must be built, never exported)
| Scene | Figma raster | Production replacement |
|---|---|---|
| 01 Origin / 08 Resolution | Ribbon render PNGs | Procedural/GLB titanium strip + lime insert, PBR roughness 0.28, glass IOR 1.5, HDR env |
| 02 Transformation | Layered fold PNG | Real-time layered geometry + materials |
| 03 Product gallery | Device/scene PNGs | Genuine approved work imagery or explicitly labelled illustrative concepts; reserved aspect ratios |
| 04 Services | Instrument PNG | Procedural service-instrument geometry (3 states) |
| 05 Engineering in motion | Assembly PNG | Procedural assembly geometry (4 stages) |
| 06 Collaboration | Network PNG | Interconnected node/bridge geometry |
| 07 Configurator | none (DOM) | DOM-only; poster fallback stills |
| All | Posters | KTX2-compressed poster per scene, <=220KB mobile (handoff row 10) |

## Reference basis
Figma MCP download_assets + get_screenshot, read-only, 2026-12-17; SHA-256 dedup verification 2026-12-17; docs/design/FIGMA-MAP.md section 5; docs/motion/ASSET-PIPELINE.md.
