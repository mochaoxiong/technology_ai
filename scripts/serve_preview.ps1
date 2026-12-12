param(
    [int]$Port = 8787
)

$ErrorActionPreference = "Stop"
$Utf8NoBom = [System.Text.UTF8Encoding]::new($false)
try {
    [Console]::InputEncoding = $Utf8NoBom
    [Console]::OutputEncoding = $Utf8NoBom
} catch { }
$OutputEncoding = $Utf8NoBom
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $RepoRoot

$env:PYTHONUNBUFFERED = "1"
$env:PYTHONIOENCODING = "utf-8"

$Existing = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue | Where-Object {
    $cmd = $_.CommandLine
    if (-not $cmd) { return $false }
    ($cmd -match 'tech-radar') -and ($cmd -match '\bserve\b') -and (
        ($cmd -match ("--port\s+{0}\b" -f $Port)) -or ($Port -eq 8787 -and $cmd -notmatch '--port\b')
    )
}
if ($Existing) {
    Write-Output ("TechPulse Radar preview server already running on port {0}." -f $Port)
    exit 0
}

$LogsDir = Join-Path $RepoRoot "logs"
if (-not (Test-Path $LogsDir)) {
    New-Item -ItemType Directory -Path $LogsDir -Force | Out-Null
}
$ServerLog = Join-Path $LogsDir "server.log"

$VenvExe = Join-Path $RepoRoot ".venv\Scripts\tech-radar.exe"
if (Test-Path $VenvExe) {
    $RunnerExe = $VenvExe
    $RunnerArgs = @("serve", "--port", [string]$Port)
} else {
    $RunnerExe = "uv"
    $RunnerArgs = @("run", "tech-radar", "serve", "--port", [string]$Port)
}

& $RunnerExe @RunnerArgs >> $ServerLog 2>&1
exit $LASTEXITCODE
