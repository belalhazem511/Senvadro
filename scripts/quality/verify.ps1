# Quality gate for the SENVADRO application.
# Runs lint, typecheck, unit/contract tests and production build.
$ErrorActionPreference = "Stop"

$commands = @(
  "lint",
  "typecheck",
  "test",
  "build"
)

foreach ($command in $commands) {
  Write-Host "==> npm run $command"
  & npm run $command
  if ($LASTEXITCODE -ne 0) {
    Write-Error "Quality command failed: npm run $command (exit $LASTEXITCODE)"
    exit $LASTEXITCODE
  }
}

Write-Host "All quality checks passed."
exit 0
