param(
    [string]$ProjectPath,
    [switch]$Submission,
    [switch]$SelfTest
)
$ErrorActionPreference = "Stop"
if ($SelfTest) {
    Push-Location (Join-Path $PSScriptRoot "..")
    try {
        & python -m unittest discover -s tests -p "test_manuscript.py"
        $code = $LASTEXITCODE
    } finally {
        Pop-Location
    }
    exit $code
}
if ([string]::IsNullOrWhiteSpace($ProjectPath)) {
    throw "ProjectPath is required unless -SelfTest is used."
}
$arguments = @((Join-Path $PSScriptRoot "manuscript.py"), $ProjectPath)
if ($Submission) { $arguments += "--submission" }
& python @arguments
exit $LASTEXITCODE
