# V1.2 validation

- All 25 local skill IDs unique; 19 planned upstream IDs do not conflict.
- Installer Python syntax and CLI help checked.
- Internal link resolution and path escape rejection tested using a synthetic fixture.
- Original application scaffold verified byte-for-byte unchanged.
- Live repository download and OpenCode runtime discovery NOT TESTED: network unavailable. Upstream skill files are NOT included in this ZIP.

## Addendum — Phase 00.1 (2026-12-17)

The statement above records the original V1.2 ZIP validation and is now historical. Current verified state: the 19 upstream skills **are installed** under `.opencode/skills/`, pinned in `skills-lock.json` (`status: installed`, 5 source repos at fixed commits), and pass offline integrity verification — `python scripts/skills/install_native.py --verify` → exit 0, "Verified all locked upstream files (offline)." Runtime discovery of project skills is confirmed (`opencode debug agents` and skill loading by exact ID, e.g. `seo-content`, `shader-engineering`). For current counts and routing, `.opencode/SKILL-ROUTER.md` is authoritative.

Known leftover: `.skill-backup-20261217-000316/` at the repository root contains 4 superseded skill copies from an earlier install run (including an old `react-practices`-style ID distinct from the installed `vercel-react-best-practices`). It is not in any skill discovery path (`.opencode/skills`, `.claude/skills`, `.agents/skills`), so it causes no ID collision; agents must not delete it (destructive command) — owner cleanup is recommended at Gate F.
