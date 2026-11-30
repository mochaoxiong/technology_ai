param(
    [switch]$NoLlm,
    [switch]$NoNotify
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $RepoRoot

$env:PYTHONUNBUFFERED = "1"
$env:PYTHONIOENCODING = "utf-8"

$LogsDir = Join-Path $RepoRoot "logs"
$StateDir = Join-Path $RepoRoot "state"
if (-not (Test-Path $LogsDir)) {
    New-Item -ItemType Directory -Path $LogsDir -Force | Out-Null
}
if (-not (Test-Path $StateDir)) {
    New-Item -ItemType Directory -Path $StateDir -Force | Out-Null
}

$Today = Get-Date -Format "yyyy-MM-dd"
$LogFile = Join-Path $LogsDir ("daily_{0}.log" -f $Today)
$CheckpointFile = Join-Path $StateDir "metrics_checkpoint.json"

$CliArgs = @("run", "--checkpoint-out", "state\metrics_checkpoint.json")
if (Test-Path $CheckpointFile) {
    $CliArgs += @("--checkpoint-in", "state\metrics_checkpoint.json")
}
if ($NoLlm) {
    $CliArgs += "--no-llm"
}
if ($NoNotify) {
    $CliArgs += "--no-notify"
}

$VenvExe = Join-Path $RepoRoot ".venv\Scripts\tech-radar.exe"
if (Test-Path $VenvExe) {
    $RunnerExe = $VenvExe
    $RunnerArgs = $CliArgs
} else {
    $RunnerExe = "uv"
    $RunnerArgs = @("run", "tech-radar") + $CliArgs
}

$StartTime = Get-Date
$Banner = "=== TechPulse Radar Daily Run Started: {0} ===" -f $StartTime.ToString("yyyy-MM-dd HH:mm:ss zzz")
Add-Content -Path $LogFile -Value $Banner -Encoding utf8

$ExitCode = 0
$prevEap = $ErrorActionPreference
$ErrorActionPreference = "Continue"
$OutputLines = & $RunnerExe @RunnerArgs 2>&1 | ForEach-Object {
    $line = if ($_ -is [System.Management.Automation.ErrorRecord]) { $_.ToString() } else { [string]$_ }
    $line
}
$ExitCode = $LASTEXITCODE
$ErrorActionPreference = $prevEap

if ($OutputLines) {
    Add-Content -Path $LogFile -Value $OutputLines -Encoding utf8
    $OutputLines | ForEach-Object { Write-Output $_ }
}

$EndTime = Get-Date
$DurationSec = [Math]::Round(($EndTime - $StartTime).TotalSeconds, 2)
$EndBanner = "=== TechPulse Radar Daily Run Finished: {0} (duration={1}s, exit={2}) ===" -f $EndTime.ToString("yyyy-MM-dd HH:mm:ss zzz"), $DurationSec, $ExitCode
Add-Content -Path $LogFile -Value $EndBanner -Encoding utf8

# Keep only recent 30 days of daily logs
$Cutoff = (Get-Date).AddDays(-30)
Get-ChildItem -Path $LogsDir -Filter "daily_*.log" -File -ErrorAction SilentlyContinue |
    Where-Object { $_.LastWriteTime -lt $Cutoff } |
    Remove-Item -Force -ErrorAction SilentlyContinue

exit $ExitCode
