# T001 Foundation — implementation evidence

Task: T001 Foundation | Base SHA: `3059489b723b4f30db80af73f4dcefcdc4752994` (main) | Branch: `T001-builder-a` | Worktree: `.worktrees/T001-builder-a`
Role: builder-a execution (sequential session under owner authorization) | Date: 2026-12-17
Status: Candidate ready for independent Judge review. NOT VERIFIED, NOT INTEGRATED, NOT MERGED. No self-approval.

## Scope delivered
- Next.js 16.5.3 App Router scaffold with React 19.3.1, TypeScript 5.9.3 and exact pinned foundation tooling from TDR-003 Rev 0.3.
- Reproducible commands in `package.json`: `dev`, `build`, `start`, `lint`, `typecheck`, `test`, `test:watch`, `test:e2e`, `verify`.
- Dependency lock: `package-lock.json` (lockfileVersion 3). No `node_modules` or build output committed.
- ESLint 10 flat config (`eslint.config.mjs`) using `eslint-config-next` 16.5.3 core-web-vitals + TypeScript configs; ignores build output, skills and upstream reference trees.
- TypeScript strict config (`tsconfig.json`) with `@/*` -> `src/*`; Next auto-updated `jsx` to `react-jsx` and added `.next/dev/types/**/*.ts` to includes during build.
- Minimal route layout: `src/app/layout.tsx` (English `lang="en"`, brand-only metadata, no invented claims) and `src/app/page.tsx` foundation placeholder (explicitly states homepage implementation has not started).
- Test harness: Vitest node environment (`vitest.config.mts`), unit tests (`tests/unit/foundation.test.ts`), module boundary contract tests (`tests/contracts/module-boundaries.test.ts`), Playwright config and browser smoke (`playwright.config.ts`, `tests/e2e/foundation.spec.ts`).
- CI configuration (valid YAML, no deployment): `.github/workflows/ci.yml` runs lint, typecheck, tests, build and browser smoke on push/PR with Node 24. `security.yml`, `visual-qa.yml`, `release.yml` converted from 0-byte placeholders to valid manual-only stubs; assigned tasks populate real checks. No deployment is configured.
- Quality script: `scripts/quality/verify.ps1` runs lint, typecheck, test, build and fails on non-zero exit.

## Not implemented (out of T001 scope)
- No homepage scenes/content, no design tokens, no motion or 3D libraries, no backend/admin/CMS/analytics, no deployment, no GitHub push.
- `scripts/quality/performance.ps1` and `scripts/quality/visual-qa.ps1` remain empty placeholders owned by later tasks (performance/visual QA).
- `.github/CODEOWNERS` not edited: not in T001 ownership and no authorized GitHub handles exist. BLK-04 partial; owner must supply handles.

## Dependency verification (re-verified 2026-12-17 before install)
| Package | Pin | Registry check |
|---|---|---|
| next | 16.5.3 | exists |
| eslint-config-next | 16.5.3 | exists; peers eslint >=9, typescript >=4.8.4 <6.1.0 |
| react / react-dom | 19.3.1 | exists |
| typescript | 5.9.3 | exists (inside eslint-config-next TS peer range) |
| eslint | 10.17.0 | exists |
| vitest | 5.1.2 | exists; engines node ^22.12 / ^24 / >=26 |
| @testing-library/react | 16.3.3 | exists; peers react ^18/^19 |
| @playwright/test | 1.66.0 | exists |
| @types/react / @types/react-dom | 19.3.4 / 19.3.0 | exists |

Added tooling type package not listed in TDR-003: `@types/node@24.19.5` (latest Node 24 LTS type package) — required for Next/TypeScript build. Flagged for Judge review as a tooling type dependency, not an application/runtime dependency. No jsdom was added. Deferred TDR-003 packages (gsap, three, @react-three/fiber, @react-three/drei, @types/three, lenis) were intentionally NOT installed in T001.

Environment: Node v24.23.0, npm 11.21.3, git 2.53.0.windows.1, Windows Git Bash.

## Actual commands and results (worktree `.worktrees/T001-builder-a`)
| Command | Exit | Result |
|---|---|---|
| `npm install --no-audit --no-fund` | 0 | 377 packages installed; lockfile generated |
| `npm run lint` | 0 | ESLint passed after ignoring `.opencode/**` and upstream reference trees |
| `npm run typecheck` | 0 | `tsc --noEmit` passed (also verified clean without `.next`) |
| `npm run test` | 0 | 2 files, 5 tests passed |
| `npm run build` | 0 | Next.js 16.5.3 (Turbopack) production build; routes `/` and `/_not-found` static |
| `npm run test:e2e` | 0 | 1 Playwright test passed (needed `npx playwright install chromium`, exit 0; browser cache outside repo) |
| `npm run verify` | 0 | lint + typecheck + test + build passed |
| `powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/quality/verify.ps1` | 0 | "All quality checks passed." |

Earlier failing attempts (fixed before final results):
1. First lint run exit 1: ESLint scanned vendored `.opencode/skills/brainstorming/scripts/*.js|cjs` -> added ignores.
2. First build/typecheck exit 1/2: TS2774 always-true condition in `tests/contracts/module-boundaries.test.ts` -> simplified rule check.
3. First e2e exit 1: Playwright 1.66 browser revision missing -> `npx playwright install chromium` exit 0, rerun exit 0.
4. Vitest config warning about ESM in `.ts` loaded as CJS -> renamed to `vitest.config.mts`.

## Deviations / notes for Judge
1. `@types/node@24.19.5` added (see above).
2. Vitest config file is `vitest.config.mts` (not `.ts`) to load as ESM.
3. CI workflows for security/visual-qa/release are valid non-deploying stubs; no claims of those checks.
4. `next-env.d.ts` is generated by Next build and committed (standard Next behavior).
5. `.github/CODEOWNERS` left empty; BLK-04 remains partially open pending owner-supplied handles.
6. `README.md` still describes Phase Zero "not runnable" state; not in T001 ownership, left for finalizer/owner update.

## Requirement mapping
- NFR-04 (scoped modules, explicit contracts, typed domain logic, reproducible builds): strict TypeScript, `@/*` alias, module boundary contract test, exact pinned lockfile, reproducible `verify` command.
- FR-12 (content/pricing governance): foundation only; no content/rules implemented in T001.

## Rollback
T001 branch/worktree is isolated from main baseline `3059489`. Discard worktree/branch to roll back; no changes were pushed or merged.
