param([string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path)
$ErrorActionPreference = "Stop"
Push-Location -LiteralPath $Root
try {
    & python scripts/check_codex_skills.py
    $code = $LASTEXITCODE
    if ($code -eq 0) {
        & python scripts/check_nature_skills.py
        $code = $LASTEXITCODE
    }
    if ($code -eq 0) {
        & python -m unittest discover -s tests -v
        $code = $LASTEXITCODE
    }
} finally {
    Pop-Location
}
exit $code
