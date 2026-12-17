# Handoff template

Copy to `docs/execution/context/handoffs/<role>.md`, overwriting the previous handoff of that role. Sole writer: the role that owns the file. A receiving agent acknowledges by writing its own checkpoint that cites this path.

```markdown
# Handoff — <role>

- From session: <session id or UNAVAILABLE>
- Timestamp: <ISO date and time>
- Task ID: <T0xx>
- Receiving owner: <exact role and expected workspace>
- Workspace: <absolute path>
- Branch / worktree: <name / path, or UNAVAILABLE — repository not initialized>
- Base SHA / current SHA: <sha, or UNAVAILABLE — repository not initialized>

## Persisted checkpoint
- <path to the checkpoint this handoff depends on>

## Unfinished changes
- <file and state, including uncommitted work>

## Blocking review findings
- <severity and id, or NONE>

## Next executable step
- <one step a replacement agent can run immediately>

## Verification performed before stopping
- <command and exit code, or NOT RUN — reason>

## Stop record
- Previous session stopped without further edits: <yes/no>

## Acknowledgement
- Receiving agent: <role, session id, timestamp>
- Actual workspace state verified against checkpoint: <yes/no, discrepancies listed>
```

Transfer sequence: persist checkpoint → record unfinished changes → name owner and workspace → record blocking findings → record next step → stop previous session → receiving agent acknowledges → verify actual workspace state before continuing. Duplicate ownership and concurrent execution of one task are forbidden.
