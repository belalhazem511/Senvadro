# Phase 00.1 report — harness hardening, remediation and continuity

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-17
Scope: infrastructure, documentation, configuration and workflow preparation only. No application code, no framework, no dependencies, no external scripts, no Git operations, no parallel implementation. Application implementation remains blocked.

---

## 1. Audit findings resolved

| ID | Finding | Status | Resolution (evidence) |
|---|---|---|---|
| B1 | Worktree location vs `external_directory: deny` | **RESOLVED** | In-tree worktrees `.worktrees/<TASK-ID>-<role>`; no permission exceptions granted. Recorded in `TDR-010` (rev 0.2), `AGENT-WORKFLOW.md`, `FILE-OWNERSHIP.md`, `INTEGRATION-STRATEGY.md`. Verified in temp fixture: nested `git worktree add` exit 0, `.worktrees/` ignored, config discovered from worktree cwd, duplicate branch rejected exit 128. |
| B2 | No Git repository / baseline SHA | **DOCUMENTED, OWNER-AWAITING** | Ordering resolved without circularity in `APPROVAL-GATES.md` §"Git baseline ordering": repo init is documentation bookkeeping, owner-authorized, does not accept any gate. `BLK-02`. Not initialized — no unauthorized Git operation performed. |
| B3 | Gates A–H Draft; 11/11 TDRs Proposed | **UNCHANGED BY DESIGN** | No gate or TDR marked accepted. `BLK-01`. |
| B4 | Config never runtime-tested | **RESOLVED (testable subset)** | Live probes this session: judge write denial, scoped evidence write, `/resume` command execution, config discovery, skill-by-ID loading, agent listing. Full multi-terminal workflow test still NOT RUN (`BLK-06`). |
| B5 | CI workflows / CODEOWNERS 0 bytes | **DOCUMENTED** | `BLK-04`: populate only inside T001 with owner-approved content. Unchanged. |
| B6 | 3 skills not advertised at runtime | **RESOLVED** | `seo-content` and `shader-engineering` load by exact ID (loaded successfully). Catalog advertisement is list-side only; both verified working. `code-to-design` investigated separately: it is a **global** user skill outside project governance — now explicitly excluded in `SKILL-ROUTER.md` §"Skills outside project governance" and in `AGENTS.md` Rules. |
| C1 | Worktree vs external permission | **RESOLVED** | See B1. |
| C2 | Worktree granularity (per-builder vs per-task) | **RESOLVED** | One worktree **per active task**, assigned to a builder terminal — recorded in all four workflow documents; preferred strategy per mission. |
| C3 | Upstream skill bodies contain curl/push/rm-rf/pip | **MITIGATED (unchanged files)** | Upstream files preserved byte-for-byte (verify exit 0). Router override at `SKILL-ROUTER.md:3,18` retained; `skill` permission now prompts for every load. |
| C4 | `brainstorming` "MUST use" vs progressive disclosure | **MITIGATED** | Router precedence retained; `AGENTS.md` item 5 fixes the context load order. |
| C5 | Role defaults vs task path allocations | **RESOLVED (owner confirms at Gate G)** | `FILE-OWNERSHIP.md` §"Ownership clarifications" items 2–4: T007/T009/T011/T016 exceptions recorded; task contract wins. |
| C6 | T017 cross-owner fix rights | **RESOLVED (owner confirms at Gate G)** | `FILE-OWNERSHIP.md` clarification 3: cross-owner paths require pre-approval in the plan, else the finding returns to the owning builder. |
| C7 | `/implement` unpinned | **RESOLVED** | `/implement` now declares builders-only in its body ("Authorized roles: builder-a and builder-b only"); enforcement is permission-based — planner/judge/finalizer are edit-denied. A single `agent:` pin cannot cover both builders, so ownership is enforced explicitly rather than pinned. |
| C8 | Duplicate `edit * deny` in finalizer | **RESOLVED** | Deduplicated; finalizer rules now 17 agent rules incl. `docs/**`, `evidence/**`, `context/**` scoped asks after the deny. |
| C9 | Stale upstream-installation statements | **RESOLVED** | `README.md` reference discipline rewritten; `NATIVE-SKILLS-VALIDATION.md` dated addendum (original text preserved as historical record). |
| C10 | `.skill-backup-20261217-000316/` cruft | **DOCUMENTED** | Not in any discovery path, no ID collision. Agents must not run destructive deletion; owner cleanup recommended at Gate F. Recorded in `NATIVE-SKILLS-VALIDATION.md` and the checkpoint. |
| M1–M2 | No accepted TDRs / gates | **TRACKED** | `BLK-01`. |
| M3–M5 | Open business/deployment/pricing decisions | **TRACKED** | `BLK-03`; `STAKEHOLDER-QUESTIONS.md` untouched (owner decisions preserved). |
| M6–M7 | No CI / no test harness | **TRACKED** | `BLK-04`, `BLK-05`. |
| M8 | No model pinning | **EVALUATED, DEFERRED WITH EVIDENCE** | `opencode models` lists only 11 free-tier `opencode/*` IDs (volatile). No stable model exists to pin; pinning a volatile free ID would fabricate stability. Recorded as `BLK-07` — checkpoints must record the model actually used. |
| M9 | Unenforced skill/network/subagent policy | **RESOLVED** | `opencode.jsonc`: `skill`, `webfetch`, `websearch`, `subagent` → `ask` (action names verified against official V2 permissions docs); `shell` → `ask` with read-only git allowlist (`git status/diff/log/worktree list`); `git push*` → `deny`; `external_directory*` → `deny`. |
| M10 | Skills not advertised | **RESOLVED** | See B6. |
| M11 | No repository baseline | **DOCUMENTED** | `BLK-02`, `APPROVAL-GATES.md` ordering. |
| M12 | Content/asset gaps | **TRACKED** | `BLK-03` / `RISK-REGISTER.md`; no content invented. |
| P0 1–5 | Worktree fix, smoke test, skill gap, enforcement, pinning | **DONE** (pinning deferred per M8 with evidence) | All evidence above. |
| P1 6–9 | Granularity, contract owner, stale docs, /implement + dedup | **DONE** | See C2, C5–C9. |
| P2 10–12 | Backup cruft, global-skill routing, CODEOWNERS in T001 | **DONE** (backup documented, not deleted) | See C10, B6, `BLK-04`. |
| P3 13–14 | Ledger discipline, stakeholder closure | **INSTITUTIONALIZED** | `CONTINUITY-PROTOCOL.md` sole-writer table; `NEXT-ACTIONS.md` steps 1–2. |

## 2. Findings still blocked

| Blocker | Why blocked | Owner of the unblock |
|---|---|---|
| `BLK-01` gates/TDRs | Only the human owner may accept | Human owner |
| `BLK-02` Git baseline | Requires explicit owner authorization | Human owner |
| `BLK-03` business decisions | Requires owner answers to `STAKEHOLDER-QUESTIONS.md` | Human owner |
| `BLK-06` four NOT RUN smoke tests | Need Git baseline / second terminal / live interruption / compaction event | Integration owner, after BLK-02 |
| `BLK-07` model volatility | Free-tier IDs only; no stable model to pin | Human owner (provider choice) |

No FAIL items. No agent may unblock these itself.

## 3. Files created and modified

**Created (14):** `docs/execution/CONTINUITY-PROTOCOL.md`, `docs/execution/PROJECT-STATE.md`, `docs/execution/context/CURRENT-STATE.md`, `docs/execution/context/NEXT-ACTIONS.md`, `docs/execution/context/BLOCKERS.md`, `docs/execution/context/checkpoints/PHASE-00.1--planner.md`, `docs/execution/context/handoffs/{planner,builder-a,builder-b,judge,finalizer}.md` (5), `docs/templates/CHECKPOINT-TEMPLATE.md`, `docs/templates/HANDOFF-TEMPLATE.md`, `.opencode/skills/context-management/SKILL.md`, `.opencode/skills/session-recovery/SKILL.md`, `.opencode/commands/{checkpoint,resume,handoff}.md` (3), this report. *(Checkpoints/handoffs directories created implicitly.)*

**Modified (16):** `opencode.jsonc`, `.opencode/agents/{judge,finalizer}.md`, `.opencode/commands/implement.md`, `.opencode/SKILL-ROUTER.md`, `AGENTS.md`, `.opencode/skills/{planning,implementation,code-review,finalizing}/SKILL.md`, `docs/execution/{AGENT-WORKFLOW,FILE-OWNERSHIP,INTEGRATION-STRATEGY,APPROVAL-GATES}.md`, `docs/decisions/TDR-010-agent-isolation.md`, `README.md`, `NATIVE-SKILLS-VALIDATION.md`, `.gitignore`.

**Untouched:** all 19 upstream skill packages (verify exit 0 proves byte-identity), `skills-lock.json`, all 22 task contracts, `TASK-GRAPH.md`, `LEDGER.md`, `APPROVAL-GATES` states, TDR states, brand/business specs, `src/`, `.github/`, `scripts/` (except none), stakeholder inputs.

## 4. Updated agent permission matrix (observed via `opencode debug agents`, V2.5.1)

| Agent | Mode | Rules | edit | shell | git push | ext. dir | evidence/checkpoint write | Source write |
|---|---|---|---|---|---|---|---|---|
| planner | primary (default) | 22 | deny (agent) | ask + git allowlist | deny | deny | **no write — emits structured checkpoint output for the integration owner to persist** | **DENIED** |
| builder-a | primary | 22 | ask | ask + git allowlist | deny | deny | own checkpoint: ask | ask (authorized builder) |
| builder-b | primary | 22 | ask | ask + git allowlist | deny | deny | own checkpoint: ask | ask (authorized builder) |
| judge | primary | 24 | deny → `evidence/**` ask, `checkpoints/**` ask | ask + git allowlist | deny | deny | own checkpoint + evidence: ask | **DENIED (live-probed)** |
| finalizer | primary | 25 | deny → `docs/**`, `evidence/**`, `context/**` ask | ask + git allowlist | deny | deny | yes | **DENIED** |

Global additions in `opencode.jsonc`: `skill`/`webfetch`/`websearch`/`subagent` → `ask`; `git push*` → `deny`; `external_directory*` → `deny`; read-only git inspection → `allow`. Last-match-wins ordering preserved (broad first, specifics last). `default_agent: "planner"`. Redundant finalizer rule removed.

## 5. Worktree strategy (TDR-010 rev 0.2, still Proposed)

- **One worktree per active task** at `.worktrees/<TASK-ID>-<role>` inside the canonical repository; `.worktrees/` git-ignored (`.gitignore`).
- Each OpenCode instance launches with cwd = its assigned workspace → everything stays inside the Location boundary → **no `external_directory` exception ever needed** (least privilege preserved).
- Judge reviews in a detached worktree `.worktrees/<TASK-ID>-judge`.
- Git enforces one checkout per branch (duplicate rejected, exit 128 — fixture-verified); never two implementation agents in one tree.
- Verified against OpenCode V2.5.1 (config discovery from worktree cwd) and Git 2.53.0 (branch/detached/ignore behavior) in a temporary fixture; fixture removal is itself correctly denied by `external_directory` (owner may delete it manually; synthetic data only).

## 6. Persistent context architecture

Authoritative sources (one home per fact, `CONTINUITY-PROTOCOL.md`): `LEDGER.md` = task status (sole writer: integration owner); TDRs = decisions; task contracts = requirements; `APPROVAL-GATES.md` = gate state (owner only). Checkpoints/handoffs **reference** these, never copy them.

- `PROJECT-STATE.md` = durable identity/phase; `context/CURRENT-STATE.md` = live snapshot; `NEXT-ACTIONS.md` = ordered next steps; `BLOCKERS.md` = BLK-01…07.
- Checkpoints: `context/checkpoints/<ID>--<role>.md`, sole writer per role, built from `CHECKPOINT-TEMPLATE.md` (all mandated fields; `UNAVAILABLE` before Git init; `NOT RUN` for unobserved results; no secrets; no fabricated SHAs).
- Handoffs: `context/handoffs/<role>.md`, sole writer per role, `HANDOFF-TEMPLATE.md`, receiver acknowledges with its own checkpoint citing the handoff.
- Builders checkpoint inside their worktree so state travels with the task branch; a role that cannot write emits structured output for the authorized writer.
- Context budget: progressive disclosure order fixed in `AGENTS.md` item 5; milestone-based checkpoints when token usage is unobservable; `compaction.auto: true` enabled (schema-verified) — compaction is supplementary, repository checkpoints remain the recovery mechanism.

## 7. Session recovery protocol

`session-recovery` skill + `CONTINUITY-PROTOCOL.md` §Session recovery: read `AGENTS.md` → identify role → `LEDGER.md` → task contract → latest handoff/checkpoint → verify branch/worktree/actual files (Git status/diff when Git exists) → list discrepancies → reload only needed skills → acknowledge handoff → resume at first incomplete authorized step. Actual repository state outranks stale checkpoints; never repeat completed steps, discard uncommitted changes, reset branches, delete worktrees, or trust a prior summary — revalidate. Commands: `/checkpoint` (current-role, permission-enforced sole writer), `/resume` (pinned planner, read-only report), `/handoff` (pinned finalizer, persists transfers verbatim, requires acknowledgement).

## 8. Skill discovery results

- **46 project skills** (44 preserved + `context-management`, `session-recovery`), all IDs unique, all `SKILL.md` frontmatter valid; router inventory updated (27 native entries + governance note).
- **10 commands** (7 original + `/checkpoint`, `/resume`, `/handoff`).
- `seo-content`, `shader-engineering`: load by exact ID — PASS. `code-to-design`: global skill, excluded from project governance and now documented as such.
- **Offline upstream integrity: PASS** — `python scripts/skills/install_native.py --verify` → exit 0 after all changes (262 locked files unchanged).
- No skill body loaded unnecessarily; no external skill fetched or executed; global/built-in skills not loaded for project tasks.

## 9. Configuration validation evidence

- `opencode.jsonc` edited only after fetching the official `https://opencode.ai/config.json` schema and `https://opencode.ai/docs/permissions/`: `default_agent` (string), `compaction.auto` (boolean), permission actions `skill`/`webfetch`/`websearch`/`subagent` (official V2 action table) — all verified present before writing.
- `opencode debug config` → parses, project document discovered. `opencode debug agents` → all 5 agents load with expected modes and post-change rule counts (22/22/24/25/22).
- `opencode run --auto "/resume PHASE-00.1"` → slash command executes on V2.5.1, loads `session-recovery` by ID, follows the procedure, handles `git rev-parse` exit 128 as `UNAVAILABLE`.

## 10. Smoke test results

| Test | Status | Evidence |
|---|---|---|
| Normal checkpoint creation | **PASS** | `checkpoints/PHASE-00.1--planner.md` created from template, all mandatory fields |
| New agent reading an existing handoff | **PASS** | Fresh `opencode run --agent planner` read handoff + checkpoint, extracted next step, reported T001 BLOCKED |
| Stale checkpoint detection | **PASS** | Independent verification `TOTAL=35 MISSING=0` — checkpoint vs filesystem, 0 discrepancies |
| Judge source-write denial | **PASS** | Live probe: root write → `Permission denied: edit`; `evidence/` write → succeeded (scoped ask). Probe file removed |
| Authorized checkpoint writing | **PASS** | Role-owned checkpoint/handoff files written only by their owning role; judge's scoped write path demonstrated |
| Local skill discovery | **PASS** | New skills advertised at runtime; `seo-content`/`shader-engineering`/`session-recovery` load by exact ID |
| Offline upstream integrity | **PASS** | `install_native.py --verify` → exit 0 (twice: before and after all changes) |
| Command syntax (V2.5.1) | **PASS** | `/resume` executed; `/checkpoint`, `/handoff` share the validated frontmatter shape (`description`, optional `agent`) |
| Config/agent/worktree mechanics | **PASS** | `debug config`, `debug agents`, fixture worktree suite (incl. duplicate-branch rejection exit 128, in-tree ignore, cwd config discovery) |
| Duplicate task ownership prevention (live, two terminals) | **NOT RUN** | Requires a second terminal; control documented in protocol/handoff templates |
| Context compaction recovery | **NOT RUN** | Requires a real compaction event; `compaction.auto` enabled as prerequisite |
| Interrupted session recovery (live) | **NOT RUN** | Requires a genuine interruption; procedure exercised indirectly by `/resume` |
| Uncommitted change preservation | **NOT RUN** | Requires Git baseline (`BLK-02`); all Phase 00.1 edits remain uncommitted and intact |
| Skill/webfetch/subagent `ask` runtime prompt | **NOT RUN** (config-verified) | Rules confirmed in effective agent configs; live prompt requires an interactive approval flow |
| Application tests | **NOT RUN** | No harness exists (`BLK-05`) — by design |
| Anything | **FAIL** | — none — |

## 11. Required owner decisions

1. Accept/reject gates A–H and TDR-001…TDR-011 (with date, revision, evidence) — `APPROVAL-GATES.md`, `decisions/INDEX.md`.
2. Authorize the Git baseline per the ordering in `APPROVAL-GATES.md`.
3. Answer `docs/discovery/STAKEHOLDER-QUESTIONS.md` (markets, brand assets, proof, pricing semantics, hosting/privacy).
4. Confirm Gate G ownership clarifications in `FILE-OWNERSHIP.md` (quotation contract → T020; T007/T009/T011/T016 path exceptions; T017 pre-approval rule).
5. Choose a model/provider policy (`BLK-07`) — no stable ID currently exists to pin.
6. Optional cleanup: delete `.skill-backup-20261217-000316/` and the temp fixture `wt-fixture` (agent deletion is blocked by design).

## 12. Remaining approval gates

A discovery · B vision/PRD/quote · C brand · D storyboard · E architecture/TDRs · F agent workflow/permissions (now has its smoke-test evidence draft) · G tasks/graph/ownership (clarifications drafted) · H QA/ops — **all still Draft; owner-only.**

## 13. Exact next steps

1. Owner reviews this report + `BLOCKERS.md` → answers step 11.1–11.4.
2. Owner authorizes baseline → integration owner runs `git init`, `.gitignore` check, initial commit, records the SHA in `CURRENT-STATE.md`/ledger (replacing `UNAVAILABLE`).
3. Gate F sign-off with this report's §4/§9/§10 as evidence; Gate G sign-off with `FILE-OWNERSHIP.md` clarifications.
4. Re-run the four NOT RUN continuity tests (`BLK-06`).
5. Only then: `/plan T001` → plan approval → `.worktrees/T001-builder-a` → implementation. **No application code before all gates are accepted.**

---

**VERDICT: READY FOR OWNER SPECIFICATION APPROVAL.**

All remediation authorized by Phase 00.1 is complete and every runnable verification passed (no FAILs). The pack is ready for owner review and specification approval. It is **not** ready for application implementation: gates A–H remain Draft, TDRs unaccepted, and the Git baseline is unauthorized — by design, awaiting the owner.
