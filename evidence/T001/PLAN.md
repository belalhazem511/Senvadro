# T001 Foundation — execution plan

Task ID: T001 | Base SHA: `3059489b723b4f30db80af73f4dcefcdc4752994` | Branch: main
Status: Planned and owner-authorized for foundation implementation (2026-12-17). Independent Judge review required after implementation; this session does not approve its own work.

## Requirements and references
- Requirements: NFR-04 (scoped modules, explicit contracts, typed domain logic, reproducible builds), FR-12 (content/pricing later; foundation only).
- References: T001 contract (`tasks/T001-foundation.md`), TDR-003 Rev 0.3 (sole version authority), ARCHITECTURE Rev 0.2, MODULE-BOUNDARIES Rev 0.2, FILE-OWNERSHIP, DEFINITION-OF-DONE, TEST-STRATEGY, PLACEHOLDER-REGISTER, APPROVAL-GATES Rev 0.2, decisions/INDEX Rev 0.3.

## Prerequisites (verified before edits)
- Gates A-H owner decisions recorded (APPROVAL-GATES Rev 0.2); relevant TDRs decided (INDEX Rev 0.3).
- Git baseline exists: `3059489b723b4f30db80af73f4dcefcdc4752994`; clean status; Gate F baseline smoke checks recorded.
- Documentation corrections F-02/F-03/F-06/F-07/F-13/F-17/F-18/F-19/F-20 applied; TDR-009 revised Rev 0.2.
- Owner explicitly authorized T001 foundation implementation.

## Owned paths
- Root framework configuration: `package.json`, `package-lock.json`, `tsconfig.json`, `next.config.ts`, `eslint.config.mjs`, `vitest.config.ts`, `playwright.config.ts`, `next-env.d.ts` (generated).
- Route root: `src/app/**` (minimal root layout and foundation placeholder page only).
- CI configuration: `.github/workflows/**`.
- Quality scripts: `scripts/quality/**` (verify script; performance/visual-qa remain for their assigned tasks).
- Task tests/evidence: `tests/unit/**`, `tests/contracts/**`, `tests/e2e/**`, `evidence/T001/**`.
- Read-only: existing placeholder files under `src/features/**`, `src/experience/**`; other docs/task contracts owned by their roles. `.github/CODEOWNERS` is NOT in T001 ownership and no owner handles exist; left untouched (BLK-04 partial).

## Approved dependency pins (TDR-003 Rev 0.3; re-verified 2026-12-17)
- Production: next 16.5.3, react 19.3.1, react-dom 19.3.1.
- Development: typescript 5.9.3, @types/react 19.3.4, @types/react-dom 19.3.0, @types/node 24.19.5 (Node 24 LTS type package; added only because TypeScript/Next types require Node types; flagged for Judge), eslint 10.17.0, eslint-config-next 16.5.3, vitest 5.1.2, @testing-library/react 16.3.3, @playwright/test 1.66.0.
- Deferred until their tasks (not installed in T001, per "do not add unnecessary animation frameworks"): gsap 3.15.1, three 0.187.0, @react-three/fiber 9.8.2, @react-three/drei 10.7.9, @types/three 0.187.0, lenis 1.3.31, playwright (driver package is bundled by @playwright/test).
- No jsdom: no unapproved package; Vitest tests run in node environment. Browser checks use Playwright.

## Ordered steps
1. Write package.json with exact pins and scripts: dev, build, start, lint, typecheck, test, test:e2e, verify.
2. Run `npm install` (creates package-lock.json; no `git push`; no deployment).
3. Configure TypeScript (`tsconfig.json` strict, `@/*` -> `src/*`), Next config, ESLint 10 flat config using eslint-config-next 16.5.3.
4. Create minimal `src/app/layout.tsx` (English `lang="en"`, metadata brand-only, no invented claims) and `src/app/page.tsx` foundation placeholder (no homepage/feature/backend/admin implementation).
5. Create Vitest config and foundation tests: unit pin test, contract test for module import boundaries (validates existing placeholder modules against MODULE-BOUNDARIES rules).
6. Create Playwright config and one foundation browser smoke test (page loads, heading visible, no console errors). Run with available browser if present.
7. Populate `.github/workflows/ci.yml` with lint/typecheck/test/build on push/PR (Node 24). Replace other 0-byte workflow placeholders with valid non-deploying workflow_dispatch stubs and record deferral. Do not touch CODEOWNERS.
8. Implement `scripts/quality/verify.ps1` to run the quality commands; leave performance/visual-qa placeholders for assigned tasks (record in evidence).
9. Run `npm run lint`, `npm run typecheck`, `npm run test`, `npm run build`, browser test, and `npm run verify`. Capture actual commands, exit codes and output excerpts in `evidence/T001/`.
10. Commit the T001 candidate locally on a task branch/worktree per workflow? TDR-010: worktree `.worktrees/T001-builder-a`. Sequential session may use a dedicated branch `T001-builder-a` from baseline; commit candidate; record candidate SHA; do not merge to main without owner/Judge approval; do not push.
11. Write `evidence/T001/` report, `checkpoints/T001--builder-a.md`, update ledger T001 to REVIEW, prepare independent Judge handoff. Stop; do not self-approve.

## Test matrix
- Unit: package version pins match TDR-003; TypeScript config strict.
- Contract: source import boundary validation (no domain imports of UI/infra; no admin imports from public features; no cycles in approved module map).
- Build/typecheck/lint: `tsc --noEmit`, `eslint .`, `next build`.
- Browser: Playwright smoke on built app (route renders; console clean). If browser cannot run, mark NOT RUN.
- Evidence: actual commands, exit codes, output excerpts under `evidence/T001/`.

## Edge cases and failure recovery
- ESLint 10 flat config only; react-hooks v7 rules may flag patterns.
- Next 16 Turbopack default; async params/cookies (not used in foundation).
- Node engine floor 22.13+/24; local Node v24.23.0.
- If install fails or peer conflict occurs, stop and record; do not force-install unapproved versions.
- Rollback: discard T001 branch/uncommitted files; baseline `3059489` remains untouched on main.

## Risks
- @types/node is not in the TDR-003 pin table; required for Next TypeScript build. Flag for Judge review as a tooling type package.
- Playwright browser availability for 1.66.0; if not available, run with system Chrome if supported or mark browser check NOT RUN.
- Foundation page is intentionally minimal; no design tokens, motion or homepage content (later tasks).
