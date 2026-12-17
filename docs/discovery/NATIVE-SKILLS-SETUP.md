# Native skills setup (owner only)

The planning kit includes all 25 original SENVADRO-authored procedures, but not the external repositories. Network access was unavailable in the packaging environment. The installer clones official repositories once, copies selected native skill directories byte-for-byte (dereferencing internal Git symlinks into real local files), preserves license notices, records source commit and per-file hashes, and refuses name collisions. No downloaded scripts are executed. Spec Kit templates are references, not an initialized Spec Kit workflow.

## Windows / PowerShell
From the extracted SENVADRO root, with Git and Python 3.10+ installed:

```powershell
python scripts/skills/install_native.py
python scripts/skills/install_native.py --verify
```

Inspect `skills-lock.json`, licenses, native instructions, helper scripts and referenced files before use. The first download selects each repository's current default-branch commit; subsequent verification is offline. To repeat on a clean kit, copy the installed lockfile first: the installer will fetch those commits and compare hashes. No automatic updates. If a source changed layout or a skill is missing, installation fails before copying; review the manifest rather than guessing paths. Some upstream guidance assumes platform-specific tools or fetches remote material; use local references or SENVADRO procedures instead. No native skill is approved merely because it is installed.

The separate native setup operation does not authorize application implementation. After review, restart OpenCode and verify skill discovery with its native skill tool. Use only the lifecycle skill and 1–3 relevant specialist skills per task.
