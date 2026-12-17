# TDR-003 - Framework and tooling

Status: Owner accepted with conditions (2026-12-17) | Revision 0.4 | Date: 2026-12-17
Owner decision (2026-12-17): ACCEPT WITH CONDITIONS per independent Judge TDR review; conditions recorded in docs/decisions/INDEX.md. Revision 0.4 (owner accepted 2026-12-17, after independent T001 Judge review): `@types/node 24.19.5` added to the approved tooling pin table (Judge J-02); ESLint 10 nested-plugin peer warning recorded as an accepted tooling risk (Judge J-01). No package version or dependency-resolution change was made.

## Context and drivers
SEO, small initial payload, interactive quote, 3D, hosting. Project vision and PRD are authoritative. Revision 0.2: the marketing-only framing is superseded - the approved scope now includes a first-class admin platform (12 modules: auth with TOTP 2FA, request lifecycle, quotation management, CMS with versioning, pricing rules, analytics) requiring server rendering, authenticated server routes, session handling, database access, PDF generation, transactional email and background jobs. Revision 0.3: package versions are now pinned after official-doc research on 2026-12-17 (owner brief section 10); the pinning placeholder from Revision 0.2 is resolved.

## Alternatives considered
Astro with React islands (strong content-first SEO and small payload, but the admin platform and server endpoints push complexity into adapters and second runtimes); Next.js App Router (SSR/SSG for public pages, route handlers for API and auth, one runtime for site and admin, React ecosystem compatibility for R3F and the design system); Vite SPA (rejected: no server rendering, SEO and initial content rendering requirements unmet); separate admin application (rejected: two deployments and duplicated auth/config without demonstrated benefit - modular monolith preferred). Compare cost, complexity, operational risks, user impact and reversibility.

## Proposed outcome (not accepted)
Next.js App Router with React and TypeScript as a modular monolith: server-rendered public pages for SEO and first content, route handlers for the quotation/request/auth/CMS/analytics APIs, an authenticated admin section in the same application, and a single deployment. Engineering stack for the creative layer is recorded in TDR-004/005/006.

## Pinned versions (researched 2026-12-17, official sources only)
This TDR is the sole version authority for package pins. Other documents must reference these versions or state that they are historical. Next.js 16.5.3 and eslint-config-next 16.5.3 are the current pins (stale 16.5.2 references corrected 2026-12-17, Judge finding F-03).
| Package | Version | Verified source | Notes |
|---|---|---|---|
| next | 16.5.3 | nextjs.org/docs/app/guides/upgrading/version-16; npm registry (verified 2026-12-17) | Min Node 20.9.0; Turbopack default (custom webpack config needs --webpack); sync params/cookies() removed (await them); next lint removed; middleware renamed proxy |
| react, react-dom | 19.3.1 | react.dev/blog/2026/09/09/react-19-3; npm registry | App Router executes the React canary bundled inside Next; package.json React serves tooling/tests (RTL runs 19.3.1). Stay below 19.4 (R3F peer cap) |
| typescript | 5.9.3 | npm registry (latest typescript@5) | TS 7.0.2 is current latest but violates eslint-config-next peer typescript >=4.8.4 <6.1.0; 5.9.3 is the highest compatible line |
| gsap (incl. ScrollTrigger) | 3.15.1 | gsap.com/docs/v3; npm registry | GSAP 100% free incl. former club plugins; ScrollTrigger ships in main package and must be registered; use useGSAP() for React cleanup |
| three | 0.187.0 | threejs.org; npm registry | ESM browser library |
| @react-three/fiber | 9.8.2 | docs.pmnd.rs/react-three-fiber; npm registry | Peers react >=19 <19.4, three >=0.156; Canvas must be client-only under Next (dynamic ssr:false); consider transpilePackages three |
| @react-three/drei | 10.7.9 | docs.pmnd.rs; npm registry | Peers react ^19, three >=0.159, fiber ^9; uses three-stdlib |
| @types/three | 0.187.0 | npm registry | Keep in lockstep with three |
| @types/react | 19.3.4 | npm registry | TS >=5.6 |
| @types/react-dom | 19.3.0 | npm registry | peer @types/react ^19.3.0 |
| @types/node | 24.19.5 | npm registry (verified 2026-12-17) | Dev-only tooling types (exact pin, matches Node 24 floor; TS >=5.6). Added to pin table in Rev 0.4 per Judge J-02; required by Node API imports in tests |
| lenis | 1.3.31 | github.com/darkroomengineering/lenis; npm registry | Current package name is lenis; @studio-freight/lenis is deprecated. Conditional adoption only (TDR-005): native scroll stays authoritative unless POC evidence says otherwise |
| eslint | 10.17.0 | npm registry | Flat config only (eslint.config.mjs); Node ^20.19 / ^22.13 / >=24 |
| eslint-config-next | 16.5.3 | npm registry (verified 2026-12-17) | Version-locked to next; peer eslint >=9 (v16.4+ supports ESLint 10); bumps react-hooks rules to v7 |
| vitest | 5.1.2 | vitest.dev; npm registry | Node ^22.12 / ^24 / >=26; requires Vite >=6.4.0 |
| @testing-library/react | 16.3.3 | npm registry | peers react ^18 or ^19 |
| playwright, @playwright/test | 1.66.0 | playwright.dev; npm registry | Node >=20; docs list Node 22/24/26 |

Runtime floor for the whole stack: Node.js 22.13+ or 24 LTS (Next allows 20.9, Vitest requires 22.12, ESLint 10 requires 20.19/22.13/24, Playwright docs list 22/24/26). Verified local machine: Node v24.23.0, npm 11.21.3 (2026-12-17) - satisfies the floor.

Research risks to re-check at implementation start:
- Next 16 breaking changes: Turbopack default, async params/cookies, middleware to proxy, next lint removed.
- Next 16 no longer overrides scroll-behavior during navigation - relevant to Lenis/GSAP; wire lenis.on scroll to ScrollTrigger.update plus gsap.ticker if Lenis is adopted.
- ESLint 10 flat config only; react-hooks v7 rules (e.g. set-state-in-effect) may fail code that passed on Next 15.
- **Accepted tooling risk (Judge J-01, owner accepted 2026-12-17):** `eslint@10.17.0` is peer-invalid against nested `eslint-plugin-import@2.32.0`, `eslint-plugin-jsx-a11y@6.10.2` and `eslint-plugin-react@7.37.5` installed by `eslint-config-next@16.5.3` (their peer ranges stop at ESLint 9). `npm ci` exits 0 with `ERESOLVE overriding peer dependency` warnings; `npm ls --all` exits 1 with `ELSPROBLEMS`; `npm run lint` exits 0 and rules are active. Do not downgrade ESLint or change dependency resolution without an owner decision. Monitor upstream plugin support and re-check at the revisit trigger.
- R3F peer caps react <19.4 - a future React 19.4 breaks fiber until a peer update.
- three and @types/three must move in lockstep; drei depends on three-stdlib which may lag brand-new three APIs.
- Re-verify all pins against official sources at T001; versions are dated evidence, not eternal truth.

## Consequences
Affected tasks: T001 and every server-side task (T020, T022, T023, T025, T028, T032, T035, T037). Record trade-offs, version/contract changes, and any rejected alternatives when owner signs off. No silent implementation before acceptance.

## Confirmation
Prototype server-rendered public page, quote endpoint, admin session login with TOTP, hydration boundary for 3D islands, route layout, hosting fit; record selected versions. Record owner, date, evidence and chosen option here before marking Accepted.

## Revisit trigger
New scope, failed prototype, changed provider/requirements, measurable quality regression, or a new minor/major release of a pinned package that changes the documented risks above.

## Revision history
- Revision 0.4 (2026-12-17): added `@types/node 24.19.5` to approved tooling pins (J-02) and recorded the accepted ESLint 10 nested-plugin peer metadata risk (J-01); no version changed.
- Revision 0.3 (2026-12-17): package pins researched and recorded.

## Reference basis
- [MADR](https://github.com/adr/madr/blob/develop/template/adr-template.md) - guidance, not copied content.
- [Next.js](https://nextjs.org/docs) - guidance, not copied content.
- [Next.js 16 upgrade guide](https://nextjs.org/docs/app/guides/upgrading/version-16) - version evidence.
- [React 19.3](https://react.dev/blog/2026/09/09/react-19-3) - version evidence.
- [R3F docs](https://docs.pmnd.rs/react-three-fiber) and [drei docs](https://docs.pmnd.rs) - peer evidence.
- [GSAP docs](https://gsap.com/docs/v3/) and [GSAP pricing](https://gsap.com/pricing/) - version/licensing evidence.
- [Lenis repository](https://github.com/darkroomengineering/lenis) - package name evidence.
- [Vitest](https://vitest.dev/guide/), [Playwright](https://playwright.dev/docs/intro), [TypeScript](https://www.typescriptlang.org/) - version evidence.
- npm registry metadata (registry.npmjs.org) for each pinned package, retrieved 2026-12-17.
