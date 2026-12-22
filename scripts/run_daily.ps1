param(
    [switch]$NoLlm,
    [switch]$NoNotify,
    [switch]$NoToast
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
[System.IO.File]::AppendAllText($LogFile, $Banner + [Environment]::NewLine, $Utf8NoBom)

# Wait briefly for Windows Modern Standby wake-up DNS / network interface readiness
for ($probe = 1; $probe -le 4; $probe++) {
    try {
        [void][System.Net.Dns]::GetHostAddresses("api.github.com")
        break
    } catch {
        if ($probe -lt 4) {
            Start-Sleep -Seconds 5
        }
    }
}

$ExitCode = 0
$OutputLines = @()
$StdoutJsonLines = @()
$prevEap = $ErrorActionPreference
$ErrorActionPreference = "Continue"
for ($attempt = 1; $attempt -le 2; $attempt++) {
    $attemptStdout = @()
    $attemptLines = & $RunnerExe @RunnerArgs 2>&1 | ForEach-Object {
        if ($_ -is [System.Management.Automation.ErrorRecord]) {
            "[stderr] " + $_.ToString()
        } else {
            $line = [string]$_
            $attemptStdout += $line
            $line
        }
    }
    $ExitCode = $LASTEXITCODE
    if ($attemptLines) {
        $OutputLines += $attemptLines
    }
    $StdoutJsonLines = $attemptStdout
    # Retry once after 30s if cold network/proxy caused PublishGate REJECTED (exit=2)
    if ($ExitCode -ne 2 -or $attempt -ge 2) {
        break
    }
    $retryMsg = "=== Transient publish rejection (exit=2); waiting 30s before automatic retry ==="
    $OutputLines += $retryMsg
    Start-Sleep -Seconds 30
}
$ErrorActionPreference = $prevEap

if ($OutputLines.Count -gt 0) {
    $LogBlock = ($OutputLines -join [Environment]::NewLine) + [Environment]::NewLine
    [System.IO.File]::AppendAllText($LogFile, $LogBlock, $Utf8NoBom)
    $OutputLines | ForEach-Object { Write-Output $_ }
}

$EndTime = Get-Date
$DurationSec = [Math]::Round(($EndTime - $StartTime).TotalSeconds, 2)
$EndBanner = "=== TechPulse Radar Daily Run Finished: {0} (duration={1}s, exit={2}) ===" -f $EndTime.ToString("yyyy-MM-dd HH:mm:ss zzz"), $DurationSec, $ExitCode
[System.IO.File]::AppendAllText($LogFile, $EndBanner + [Environment]::NewLine, $Utf8NoBom)

# Refresh local Research & Labs static AST index (offline, <1s, non-fatal to Radar exit code)
try {
    $HubVenvExe = Join-Path $RepoRoot ".venv\Scripts\tech-hub.exe"
    if (Test-Path $HubVenvExe) {
        & $HubVenvExe build --include-local | Out-Null
    } else {
        & uv run tech-hub build --include-local | Out-Null
    }
    if ($LASTEXITCODE -eq 0) {
        [System.IO.File]::AppendAllText($LogFile, "=== TechPulse Hub local index refreshed ===" + [Environment]::NewLine, $Utf8NoBom)
    } else {
        [System.IO.File]::AppendAllText($LogFile, ("=== TechPulse Hub index refresh exited with code {0} ===" -f $LASTEXITCODE) + [Environment]::NewLine, $Utf8NoBom)
    }
} catch {
    [System.IO.File]::AppendAllText($LogFile, ("=== TechPulse Hub index refresh skipped: {0} ===" -f $_.Exception.Message) + [Environment]::NewLine, $Utf8NoBom)
}

# Keep only recent 30 days of daily logs
$Cutoff = (Get-Date).AddDays(-30)
Get-ChildItem -Path $LogsDir -Filter "daily_*.log" -File -ErrorAction SilentlyContinue |
    Where-Object { $_.LastWriteTime -lt $Cutoff } |
    Remove-Item -Force -ErrorAction SilentlyContinue

# Best-effort Windows desktop Toast alert when daily update finishes cleanly
if ($ExitCode -eq 0 -and -not $NoNotify -and -not $NoToast) {
    try {
        $ReasonText = "点击或访问 http://127.0.0.1:8787/ 查看最新榜单"
        if ($StdoutJsonLines.Count -gt 0) {
            try {
                $OutcomeObj = ($StdoutJsonLines -join "`n") | ConvertFrom-Json -ErrorAction Stop
                if ($OutcomeObj.publish_reason) {
                    $ReasonText = "$($OutcomeObj.publish_reason) · 访问 http://127.0.0.1:8787/"
                }
            } catch { }
        }
        $TitleEsc = [System.Security.SecurityElement]::Escape("TechPulse Radar 今日技术早报已更新")
        $BodyEsc = [System.Security.SecurityElement]::Escape($ReasonText)
        $ToastXmlStr = "<toast><visual><binding template='ToastGeneric'><text>$TitleEsc</text><text>$BodyEsc</text></binding></visual></toast>"
        [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
        [Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null
        $XmlDoc = New-Object Windows.Data.Xml.Dom.XmlDocument
        $XmlDoc.LoadXml($ToastXmlStr)
        $Toast = [Windows.UI.Notifications.ToastNotification]::new($XmlDoc)
        $Notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("Windows.SystemToast.BackgroundTask")
        $Notifier.Show($Toast)
    } catch { }
}

exit $ExitCode
