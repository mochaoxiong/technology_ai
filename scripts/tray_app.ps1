param(
    [int]$Port = 8787,
    [switch]$OpenBrowser,
    [switch]$Stop
)

$ErrorActionPreference = "Stop"
$script:Port = $Port
$script:RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $script:RepoRoot

$script:LogsDir = Join-Path $script:RepoRoot "logs"
if (-not (Test-Path $script:LogsDir)) {
    New-Item -ItemType Directory -Path $script:LogsDir -Force | Out-Null
}
$script:TrayLog = Join-Path $script:LogsDir "tray.log"
$script:ServerOutLog = Join-Path $script:LogsDir "server.log"
$script:ServerErrLog = Join-Path $script:LogsDir "server.err.log"
$script:PublicUrl = "https://mochaoxiong.github.io/technology_ai/"
$script:LocalUrl = "http://127.0.0.1:$Port/"
$script:StopSignalFile = Join-Path $script:RepoRoot ("state\.tray_stop_{0}" -f $Port)
$script:PidFile = Join-Path $script:RepoRoot ("state\.tray_pid_{0}" -f $Port)

function Write-TrayLog {
    param([string]$Message)
    try {
        $ts = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss")
        [System.IO.File]::AppendAllText(
            $script:TrayLog,
            ("[$ts] $Message" + [Environment]::NewLine),
            [System.Text.UTF8Encoding]::new($false)
        )
    } catch { }
}

function Stop-PortServeProcesses {
    param([int]$TargetPort)
    try {
        $procs = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue | Where-Object {
            $cmd = $_.CommandLine
            if (-not $cmd) { return $false }
            ($cmd -match 'tech-radar|tech_radar') -and ($cmd -match '\bserve\b') -and (
                ($cmd -match ("--port\s+{0}\b" -f $TargetPort)) -or ($TargetPort -eq 8787 -and $cmd -notmatch '--port\b')
            )
        }
        foreach ($p in $procs) {
            try {
                Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
                Write-TrayLog ("Stopped server process PID={0}" -f $p.ProcessId)
            } catch { }
        }
    } catch { }
}

# Handle explicit -Stop command (gracefully signals running tray + cleans up server)
if ($Stop) {
    $stateDir = Join-Path $script:RepoRoot "state"
    if (-not (Test-Path $stateDir)) {
        New-Item -ItemType Directory -Path $stateDir -Force | Out-Null
    }
    Set-Content -Path $script:StopSignalFile -Value ([string](Get-Date).ToString("o")) -Encoding ascii
    Start-Sleep -Milliseconds 1800
    Stop-PortServeProcesses -TargetPort $script:Port
    # Fallback cleanup ONLY for the recorded tray PID (never match arbitrary shells)
    if (Test-Path $script:PidFile) {
        try {
            $rawPid = (Get-Content -Path $script:PidFile -Raw -ErrorAction SilentlyContinue).Trim()
            if ($rawPid -match '^\d+$') {
                $targetPid = [int]$rawPid
                if ($targetPid -ne $PID) {
                    $procInfo = Get-CimInstance Win32_Process -Filter ("ProcessId = {0}" -f $targetPid) -ErrorAction SilentlyContinue
                    if ($procInfo -and $procInfo.CommandLine -and ($procInfo.CommandLine -match '-File\s+"?[^"]*tray_app\.ps1"?') -and ($procInfo.CommandLine -notmatch '\s-Stop\b')) {
                        Stop-Process -Id $targetPid -Force -ErrorAction SilentlyContinue
                    }
                }
            }
        } catch { }
        Remove-Item -Path $script:PidFile -Force -ErrorAction SilentlyContinue
    }
    Remove-Item -Path $script:StopSignalFile -Force -ErrorAction SilentlyContinue
    Write-Output "TechPulse Radar tray and local server stopped."
    exit 0
}

# Single-instance guard via named Mutex
$MutexName = "Local\TechPulseRadarTray_Port_$Port"
$CreatedNew = $false
$script:Mutex = New-Object System.Threading.Mutex($true, $MutexName, [ref]$CreatedNew)
if (-not $CreatedNew) {
    Write-TrayLog "Another tray instance is already running on port $Port."
    if ($OpenBrowser) {
        try { Start-Process $script:LocalUrl } catch { }
    }
    $script:Mutex.Dispose()
    exit 0
}

Remove-Item -Path $script:StopSignalFile -Force -ErrorAction SilentlyContinue
$stateDir = Join-Path $script:RepoRoot "state"
if (-not (Test-Path $stateDir)) {
    New-Item -ItemType Directory -Path $stateDir -Force | Out-Null
}
Set-Content -Path $script:PidFile -Value ([string]$PID) -Encoding ascii

# Enable DPI awareness for crisp tray icon & context menu on HiDPI Windows displays
try {
    if (-not ("TechPulseNative.DpiUtil" -as [type])) {
        Add-Type -Namespace TechPulseNative -Name DpiUtil -MemberDefinition @"
[System.Runtime.InteropServices.DllImport("user32.dll")]
public static extern bool SetProcessDPIAware();
"@ -ErrorAction SilentlyContinue | Out-Null
    }
    [void][TechPulseNative.DpiUtil]::SetProcessDPIAware()
} catch { }

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

function New-TechPulseIcon {
    param([string]$Status = "ok")
    $size = 32
    $bmp = [System.Drawing.Bitmap]::new([int]$size, [int]$size)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    $g.Clear([System.Drawing.Color]::Transparent)

    $bgColor = switch ($Status) {
        "updating" { [System.Drawing.Color]::FromArgb(255, 217, 119, 6) }
        "stopped"  { [System.Drawing.Color]::FromArgb(255, 107, 114, 128) }
        default    { [System.Drawing.Color]::FromArgb(255, 37, 99, 235) }
    }
    $path = [System.Drawing.Drawing2D.GraphicsPath]::new()
    $r = [float]7
    $d = [float]($r * 2)
    $path.AddArc([float]1, [float]1, $d, $d, [float]180, [float]90)
    $path.AddArc([float]($size - $d - 2), [float]1, $d, $d, [float]270, [float]90)
    $path.AddArc([float]($size - $d - 2), [float]($size - $d - 2), $d, $d, [float]0, [float]90)
    $path.AddArc([float]1, [float]($size - $d - 2), $d, $d, [float]90, [float]90)
    $path.CloseFigure()

    $bgBrush = [System.Drawing.SolidBrush]::new($bgColor)
    $g.FillPath($bgBrush, $path)

    $font = [System.Drawing.Font]::new("Segoe UI", [float]12.5, [System.Drawing.FontStyle]::Bold, [System.Drawing.GraphicsUnit]::Pixel)
    $fgBrush = [System.Drawing.SolidBrush]::new([System.Drawing.Color]::White)
    $sf = [System.Drawing.StringFormat]::new()
    $sf.Alignment = [System.Drawing.StringAlignment]::Center
    $sf.LineAlignment = [System.Drawing.StringAlignment]::Center
    $rect = [System.Drawing.RectangleF]::new([float]0, [float]1, [float]$size, [float]($size - 1))
    $g.DrawString("TP", $font, $fgBrush, $rect, $sf)

    # Status indicator dot in bottom-right corner
    $dotColor = switch ($Status) {
        "updating" { [System.Drawing.Color]::FromArgb(255, 253, 224, 71) }
        "stopped"  { [System.Drawing.Color]::FromArgb(255, 248, 113, 113) }
        default    { [System.Drawing.Color]::FromArgb(255, 52, 211, 153) }
    }
    $ringBrush = [System.Drawing.SolidBrush]::new([System.Drawing.Color]::FromArgb(255, 17, 24, 39))
    $dotBrush = [System.Drawing.SolidBrush]::new($dotColor)
    $g.FillEllipse($ringBrush, [float]21, [float]21, [float]10, [float]10)
    $g.FillEllipse($dotBrush, [float]22.5, [float]22.5, [float]7, [float]7)

    $hIcon = $bmp.GetHicon()
    $icon = [System.Drawing.Icon]::FromHandle($hIcon).Clone()

    try {
        if (-not ("TechPulseNative.IconUtil" -as [type])) {
            Add-Type -Namespace TechPulseNative -Name IconUtil -MemberDefinition @"
[System.Runtime.InteropServices.DllImport("user32.dll", SetLastError=true)]
public static extern bool DestroyIcon(System.IntPtr hIcon);
"@ | Out-Null
        }
        [void][TechPulseNative.IconUtil]::DestroyIcon($hIcon)
    } catch { }
    $ringBrush.Dispose()
    $dotBrush.Dispose()
    $sf.Dispose()
    $fgBrush.Dispose()
    $font.Dispose()
    $bgBrush.Dispose()
    $path.Dispose()
    $g.Dispose()
    $bmp.Dispose()
    return $icon
}

function Get-ManifestStatusText {
    $manifestPath = Join-Path $script:RepoRoot "site\data\manifest.json"
    if (-not (Test-Path $manifestPath)) {
        return "尚未生成本地数据"
    }
    try {
        $m = Get-Content -Path $manifestPath -Raw -Encoding utf8 | ConvertFrom-Json
        $cur = $m.releases | Where-Object { $_.run_id -eq $m.current_run_id } | Select-Object -First 1
        if (-not $cur) { $cur = $m.releases | Select-Object -First 1 }
        if ($cur) {
            $dtText = $cur.report_date
            try {
                $dt = [DateTimeOffset]::Parse($cur.as_of_utc).ToOffset([TimeSpan]::FromHours(8))
                $dtText = $dt.ToString("MM-dd HH:mm")
            } catch { }
            return ("最新 {0} · {1} 条信号" -f $dtText, $cur.entity_count)
        }
    } catch { }
    return "本地数据就绪"
}

$script:ServerProc = $null
$script:UpdateProc = $null
$script:IsExiting = $false
$script:RestartFailures = 0

function Start-LocalServer {
    if ($script:ServerProc -and (-not $script:ServerProc.HasExited)) {
        return $true
    }
    # Take clean ownership if an old orphan server is still holding the port
    Stop-PortServeProcesses -TargetPort $script:Port

    $venvExe = Join-Path $script:RepoRoot ".venv\Scripts\tech-radar.exe"
    if (Test-Path $venvExe) {
        $exePath = $venvExe
        $argList = @("serve", "--port", [string]$script:Port)
    } else {
        $exePath = "uv"
        $argList = @("run", "tech-radar", "serve", "--port", [string]$script:Port)
    }

    try {
        $env:PYTHONUNBUFFERED = "1"
        $env:PYTHONIOENCODING = "utf-8"
        $proc = Start-Process `
            -FilePath $exePath `
            -ArgumentList $argList `
            -WorkingDirectory $script:RepoRoot `
            -WindowStyle Hidden `
            -RedirectStandardOutput $script:ServerOutLog `
            -RedirectStandardError $script:ServerErrLog `
            -PassThru
        $script:ServerProc = $proc
        Write-TrayLog ("Started local server PID={0} on port {1}" -f $proc.Id, $script:Port)
        return $true
    } catch {
        Write-TrayLog ("Failed to start local server: {0}" -f $_.Exception.Message)
        return $false
    }
}

function Stop-LocalServer {
    if ($script:ServerProc) {
        try {
            if (-not $script:ServerProc.HasExited) {
                $script:ServerProc.Kill()
                [void]$script:ServerProc.WaitForExit(2500)
                Write-TrayLog ("Stopped managed server PID={0}" -f $script:ServerProc.Id)
            }
        } catch {
            try { Stop-Process -Id $script:ServerProc.Id -Force -ErrorAction SilentlyContinue } catch { }
        }
        try { $script:ServerProc.Dispose() } catch { }
        $script:ServerProc = $null
    }
    # Also clean up child python process spawned by tech-radar.exe wrapper
    Stop-PortServeProcesses -TargetPort $script:Port
}

$script:RunRegPath = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run"
$script:RunRegName = "TechPulseRadarTray"

function Test-AutoStartEnabled {
    try {
        $prop = Get-ItemProperty -Path $script:RunRegPath -Name $script:RunRegName -ErrorAction SilentlyContinue
        return ($null -ne $prop -and [bool]$prop.($script:RunRegName))
    } catch {
        return $false
    }
}

function Set-AutoStartEnabled {
    param([bool]$Enable)
    if (-not $Enable) {
        Remove-ItemProperty -Path $script:RunRegPath -Name $script:RunRegName -ErrorAction SilentlyContinue
        return
    }
    $vbsPath = Join-Path $script:RepoRoot "scripts\launch_tray.vbs"
    $wscriptExe = Join-Path $env:SystemRoot "System32\wscript.exe"
    $cmdVal = ('"{0}" "{1}" --port {2}' -f $wscriptExe, $vbsPath, $script:Port)
    if (-not (Test-Path $script:RunRegPath)) {
        New-Item -Path $script:RunRegPath -Force | Out-Null
    }
    Set-ItemProperty -Path $script:RunRegPath -Name $script:RunRegName -Value $cmdVal
}

# Build icons
$script:IconOk = New-TechPulseIcon -Status "ok"
$script:IconUpdating = New-TechPulseIcon -Status "updating"
$script:IconStopped = New-TechPulseIcon -Status "stopped"

# Build Tray NotifyIcon & ContextMenuStrip
$script:NotifyIcon = New-Object System.Windows.Forms.NotifyIcon
$script:NotifyIcon.Icon = $script:IconOk
$script:NotifyIcon.Text = "TechPulse Radar · 运行中"
$script:NotifyIcon.Visible = $true

$script:Menu = New-Object System.Windows.Forms.ContextMenuStrip

$script:ItemStatus = New-Object System.Windows.Forms.ToolStripMenuItem("状态：正在启动...")
$script:ItemStatus.Enabled = $false

$script:ItemOpenLocal = New-Object System.Windows.Forms.ToolStripMenuItem("打开本地页面 (127.0.0.1:$Port)")
$script:ItemOpenLocal.Font = [System.Drawing.Font]::new($script:ItemOpenLocal.Font, [System.Drawing.FontStyle]::Bold)

$script:ItemOpenPages = New-Object System.Windows.Forms.ToolStripMenuItem("打开外网版 (GitHub Pages)")
$script:ItemUpdateNow = New-Object System.Windows.Forms.ToolStripMenuItem("立即更新今日数据")
$script:ItemRebuildHub = New-Object System.Windows.Forms.ToolStripMenuItem("重建调研/实验索引（离线）")
$script:ItemRestart = New-Object System.Windows.Forms.ToolStripMenuItem("重启本地服务")
$script:ItemOpenLogs = New-Object System.Windows.Forms.ToolStripMenuItem("查看运行日志")

$script:ItemAutoStart = New-Object System.Windows.Forms.ToolStripMenuItem("开机自动启动")
$script:ItemAutoStart.CheckOnClick = $true
$script:ItemAutoStart.Checked = (Test-AutoStartEnabled)

$script:ItemExit = New-Object System.Windows.Forms.ToolStripMenuItem("退出（停止本地服务）")

[void]$script:Menu.Items.Add($script:ItemStatus)
[void]$script:Menu.Items.Add((New-Object System.Windows.Forms.ToolStripSeparator))
[void]$script:Menu.Items.Add($script:ItemOpenLocal)
[void]$script:Menu.Items.Add($script:ItemOpenPages)
[void]$script:Menu.Items.Add((New-Object System.Windows.Forms.ToolStripSeparator))
[void]$script:Menu.Items.Add($script:ItemUpdateNow)
[void]$script:Menu.Items.Add($script:ItemRebuildHub)
[void]$script:Menu.Items.Add($script:ItemRestart)
[void]$script:Menu.Items.Add($script:ItemOpenLogs)
[void]$script:Menu.Items.Add($script:ItemAutoStart)
[void]$script:Menu.Items.Add((New-Object System.Windows.Forms.ToolStripSeparator))
[void]$script:Menu.Items.Add($script:ItemExit)

$script:NotifyIcon.ContextMenuStrip = $script:Menu

function Update-TrayVisualState {
    $isUpdating = ($script:UpdateProc -and (-not $script:UpdateProc.HasExited))
    $isRunning = ($script:ServerProc -and (-not $script:ServerProc.HasExited))

    if ($isUpdating) {
        $script:NotifyIcon.Icon = $script:IconUpdating
        $script:NotifyIcon.Text = "TechPulse Radar · 正在采集更新..."
        $script:ItemUpdateNow.Text = "正在更新今日数据..."
        $script:ItemUpdateNow.Enabled = $false
    } elseif ($isRunning) {
        $script:NotifyIcon.Icon = $script:IconOk
        $script:NotifyIcon.Text = ("TechPulse Radar · 运行中 (:{0})" -f $script:Port)
        $script:ItemUpdateNow.Text = "立即更新今日数据"
        $script:ItemUpdateNow.Enabled = $true
    } else {
        $script:NotifyIcon.Icon = $script:IconStopped
        $script:NotifyIcon.Text = "TechPulse Radar · 服务已停止"
        $script:ItemUpdateNow.Text = "立即更新今日数据"
        $script:ItemUpdateNow.Enabled = $true
    }
}

$script:Menu.Add_Opening({
    $isRunning = ($script:ServerProc -and (-not $script:ServerProc.HasExited))
    $srvState = if ($isRunning) { "运行中" } else { "已停止" }
    $script:ItemStatus.Text = ("状态：{0} · {1}" -f $srvState, (Get-ManifestStatusText))
    $script:ItemAutoStart.Checked = (Test-AutoStartEnabled)
    Update-TrayVisualState
})

$OpenLocalAction = {
    if (-not ($script:ServerProc -and (-not $script:ServerProc.HasExited))) {
        [void](Start-LocalServer)
        Start-Sleep -Milliseconds 400
    }
    try { Start-Process $script:LocalUrl } catch { }
}

$script:ItemOpenLocal.Add_Click($OpenLocalAction)
$script:NotifyIcon.Add_DoubleClick($OpenLocalAction)
$script:NotifyIcon.Add_BalloonTipClicked($OpenLocalAction)

$script:ItemOpenPages.Add_Click({
    try { Start-Process $script:PublicUrl } catch { }
})

$script:ItemRebuildHub.Add_Click({
    try {
        $hubExe = Join-Path $script:RepoRoot ".venv\Scripts\tech-hub.exe"
        if (Test-Path $hubExe) {
            $proc = Start-Process -FilePath $hubExe -ArgumentList @("build", "--include-local") -WorkingDirectory $script:RepoRoot -WindowStyle Hidden -Wait -PassThru
        } else {
            $proc = Start-Process -FilePath "uv" -ArgumentList @("run", "tech-hub", "build", "--include-local") -WorkingDirectory $script:RepoRoot -WindowStyle Hidden -Wait -PassThru
        }
        if ($proc.ExitCode -eq 0) {
            Write-TrayLog "Offline TechPulse Hub index rebuilt successfully."
            $script:NotifyIcon.ShowBalloonTip(2500, "TechPulse Hub", "调研与实验索引已重建，刷新网页即可查看。", [System.Windows.Forms.ToolTipIcon]::Info)
        } else {
            Write-TrayLog ("Offline Hub rebuild failed (exit={0})" -f $proc.ExitCode)
            $script:NotifyIcon.ShowBalloonTip(3500, "TechPulse Hub", ("索引校验未通过（退出码 {0}），请运行 tech-hub validate 检查。" -f $proc.ExitCode), [System.Windows.Forms.ToolTipIcon]::Warning)
        }
    } catch {
        Write-TrayLog ("Offline Hub rebuild exception: {0}" -f $_.Exception.Message)
        $script:NotifyIcon.ShowBalloonTip(3500, "TechPulse Hub", "重建索引失败，请查看 logs\tray.log。", [System.Windows.Forms.ToolTipIcon]::Error)
    }
})

$script:ItemRestart.Add_Click({
    Stop-LocalServer
    $ok = Start-LocalServer
    $script:RestartFailures = 0
    Update-TrayVisualState
    $msg = if ($ok) { "本地预览服务已重启 ($($script:LocalUrl))" } else { "本地服务重启失败，请查看 logs\tray.log" }
    $script:NotifyIcon.ShowBalloonTip(2500, "TechPulse Radar", $msg, [System.Windows.Forms.ToolTipIcon]::Info)
})

$script:ItemOpenLogs.Add_Click({
    try { Start-Process "explorer.exe" -ArgumentList $script:LogsDir } catch { }
})

$script:ItemAutoStart.Add_Click({
    try {
        Set-AutoStartEnabled -Enable $script:ItemAutoStart.Checked
    } catch {
        Write-TrayLog ("Toggle autostart failed: {0}" -f $_.Exception.Message)
    }
})

$script:ItemUpdateNow.Add_Click({
    if ($script:UpdateProc -and (-not $script:UpdateProc.HasExited)) {
        return
    }
    $dailyScript = Join-Path $script:RepoRoot "scripts\run_daily.ps1"
    $pwshCmd = Get-Command pwsh.exe -ErrorAction SilentlyContinue
    $psExe = if ($pwshCmd) { $pwshCmd.Source } else { (Get-Command powershell.exe).Source }

    try {
        $script:UpdateProc = Start-Process `
            -FilePath $psExe `
            -ArgumentList @("-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-WindowStyle", "Hidden", "-File", $dailyScript, "-NoToast") `
            -WorkingDirectory $script:RepoRoot `
            -WindowStyle Hidden `
            -PassThru
        Write-TrayLog ("Manual daily update started PID={0}" -f $script:UpdateProc.Id)
        Update-TrayVisualState
        $script:NotifyIcon.ShowBalloonTip(2500, "TechPulse Radar", "已开始采集并更新今日数据（约 30～60 秒）...", [System.Windows.Forms.ToolTipIcon]::Info)
    } catch {
        Write-TrayLog ("Manual daily update failed to start: {0}" -f $_.Exception.Message)
        $script:NotifyIcon.ShowBalloonTip(3500, "TechPulse Radar", "无法启动更新任务，请查看日志。", [System.Windows.Forms.ToolTipIcon]::Error)
    }
})

function Invoke-TrayCleanupAndExit {
    if ($script:IsExiting) { return }
    $script:IsExiting = $true
    Write-TrayLog "Tray exiting; stopping local server..."
    try { $script:WatchTimer.Stop(); $script:WatchTimer.Dispose() } catch { }
    try {
        $script:NotifyIcon.Visible = $false
        $script:NotifyIcon.Dispose()
    } catch { }
    Stop-LocalServer
    Remove-Item -Path $script:PidFile -Force -ErrorAction SilentlyContinue
    try {
        $script:IconOk.Dispose()
        $script:IconUpdating.Dispose()
        $script:IconStopped.Dispose()
    } catch { }
    try { $script:Mutex.ReleaseMutex(); $script:Mutex.Dispose() } catch { }
    [System.Windows.Forms.Application]::Exit()
}

$script:ItemExit.Add_Click({ Invoke-TrayCleanupAndExit })

# Periodic watchdog (every 1.2s): check stop signal, update completion, and server health
$script:WatchTimer = New-Object System.Windows.Forms.Timer
$script:WatchTimer.Interval = 1200
$script:WatchTimer.Add_Tick({
    if ($script:IsExiting) { return }

    # Graceful external stop signal (from tray_app.ps1 -Stop or Uninstall)
    if (Test-Path $script:StopSignalFile) {
        Remove-Item -Path $script:StopSignalFile -Force -ErrorAction SilentlyContinue
        Invoke-TrayCleanupAndExit
        return
    }

    # Check async manual update completion
    if ($script:UpdateProc -and $script:UpdateProc.HasExited) {
        $rc = $script:UpdateProc.ExitCode
        try { $script:UpdateProc.Dispose() } catch { }
        $script:UpdateProc = $null
        Update-TrayVisualState
        if ($rc -eq 0) {
            Write-TrayLog "Manual daily update succeeded."
            $script:NotifyIcon.ShowBalloonTip(
                3500,
                "TechPulse Radar 今日数据已更新",
                ("点击打开查看（{0}）" -f (Get-ManifestStatusText)),
                [System.Windows.Forms.ToolTipIcon]::Info
            )
        } else {
            Write-TrayLog ("Manual daily update exited with code {0}" -f $rc)
            $script:NotifyIcon.ShowBalloonTip(
                4000,
                "TechPulse Radar 更新未通过",
                ("退出码 {0}，请右键查看运行日志。" -f $rc),
                [System.Windows.Forms.ToolTipIcon]::Warning
            )
        }
    }

    # Auto-recover server once if it exits unexpectedly (capped at 3 retries to prevent tight loop)
    if ($script:ServerProc -and $script:ServerProc.HasExited -and $script:RestartFailures -lt 3) {
        $script:RestartFailures += 1
        Write-TrayLog ("Local server exited unexpectedly (code={0}); auto-restarting ({1}/3)..." -f $script:ServerProc.ExitCode, $script:RestartFailures)
        try { $script:ServerProc.Dispose() } catch { }
        $script:ServerProc = $null
        [void](Start-LocalServer)
        Update-TrayVisualState
    }
})

# Start server immediately on launch
[void](Start-LocalServer)
Update-TrayVisualState
$script:WatchTimer.Start()

if ($OpenBrowser) {
    Start-Sleep -Milliseconds 450
    try { Start-Process $script:LocalUrl } catch { }
}

# Handle Windows logoff / shutdown cleanly so no orphan server survives
try {
    [Microsoft.Win32.SystemEvents]::add_SessionEnding({
        Invoke-TrayCleanupAndExit
    })
} catch { }

Write-TrayLog "Tray application message loop started."
[System.Windows.Forms.Application]::Run()
