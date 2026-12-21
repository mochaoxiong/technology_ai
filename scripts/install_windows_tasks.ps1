param(
    [string]$DailyTime = "08:00",
    [int]$Port = 8787,
    [switch]$SkipServerTask,
    [switch]$StartNow,
    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$DailyTaskName = "TechPulseRadarDaily"
$LegacyServerTaskName = "TechPulseRadarServer"
$StartupFolder = [Environment]::GetFolderPath("Startup")
$ProgramsFolder = [Environment]::GetFolderPath("Programs")
$LegacyStartupVbsPath = Join-Path $StartupFolder "TechPulseRadarServer.vbs"
$LegacyTrayStartupShortcut = Join-Path $StartupFolder "TechPulse Radar.lnk"
$StartMenuShortcut = Join-Path $ProgramsFolder "TechPulse Radar.lnk"
$RunRegPath = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run"
$RunRegName = "TechPulseRadarTray"
$TrayPsScript = Join-Path $RepoRoot "scripts\tray_app.ps1"
$TrayVbsLauncher = Join-Path $RepoRoot "scripts\launch_tray.vbs"
$TrayIconFile = Join-Path $RepoRoot "scripts\techpulse.ico"

$PwshCmd = Get-Command pwsh.exe -ErrorAction SilentlyContinue
$PsExe = if ($PwshCmd) { $PwshCmd.Source } else { (Get-Command powershell.exe).Source }
$WscriptExe = Join-Path $env:SystemRoot "System32\wscript.exe"

function New-ShortcutFile {
    param(
        [string]$ShortcutPath,
        [string]$TargetPath,
        [string]$Arguments,
        [string]$WorkingDirectory,
        [string]$Description,
        [string]$IconPath
    )
    $wsh = New-Object -ComObject WScript.Shell
    $sc = $wsh.CreateShortcut($ShortcutPath)
    $sc.TargetPath = $TargetPath
    $sc.Arguments = $Arguments
    $sc.WorkingDirectory = $WorkingDirectory
    $sc.Description = $Description
    if ($IconPath -and (Test-Path $IconPath)) {
        $sc.IconLocation = "$IconPath,0"
    }
    $sc.Save()
}

if ($Uninstall) {
    if (Test-Path $TrayPsScript) {
        try {
            & $PsExe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File $TrayPsScript -Port $Port -Stop | Out-Null
        } catch { }
    }
    foreach ($taskName in @($DailyTaskName, $LegacyServerTaskName)) {
        $existing = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
        if ($existing) {
            try { Stop-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue } catch { }
            Unregister-ScheduledTask -TaskName $taskName -Confirm:$false
            Write-Output ("Unregistered scheduled task: {0}" -f $taskName)
        }
    }
    Remove-ItemProperty -Path $RunRegPath -Name $RunRegName -ErrorAction SilentlyContinue
    foreach ($p in @($LegacyStartupVbsPath, $LegacyTrayStartupShortcut, $StartMenuShortcut)) {
        if (Test-Path $p) {
            Remove-Item -Path $p -Force
            Write-Output ("Removed shortcut/launcher: {0}" -f $p)
        }
    }
    Write-Output "TechPulse Radar Windows automation & tray shortcuts uninstalled."
    exit 0
}

$DailyScript = Join-Path $RepoRoot "scripts\run_daily.ps1"
if (-not (Test-Path $DailyScript)) {
    throw "Missing script: $DailyScript"
}
if (-not (Test-Path $TrayPsScript) -or -not (Test-Path $TrayVbsLauncher)) {
    throw "Missing tray scripts under scripts\"
}

# 1. Keep daily 08:00 scheduled data refresh independent of tray state
$DailyArgs = "-NoProfile -NonInteractive -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$DailyScript`""
$DailyAction = New-ScheduledTaskAction -Execute $PsExe -Argument $DailyArgs -WorkingDirectory $RepoRoot
$DailyTrigger = New-ScheduledTaskTrigger -Daily -At $DailyTime
$DailySettings = New-ScheduledTaskSettingsSet `
    -StartWhenAvailable `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 30) `
    -MultipleInstances IgnoreNew `
    -RestartCount 2 `
    -RestartInterval (New-TimeSpan -Minutes 10)
$Principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

Register-ScheduledTask `
    -TaskName $DailyTaskName `
    -Action $DailyAction `
    -Trigger $DailyTrigger `
    -Settings $DailySettings `
    -Principal $Principal `
    -Description "Daily TechPulse Radar update (no LLM required unless API key is configured)" `
    -Force | Out-Null

# 2. Replace legacy invisible TechPulseRadarServer task with native Tray app shortcuts
$legacyTask = Get-ScheduledTask -TaskName $LegacyServerTaskName -ErrorAction SilentlyContinue
if ($legacyTask) {
    try { Stop-ScheduledTask -TaskName $LegacyServerTaskName -ErrorAction SilentlyContinue } catch { }
    Unregister-ScheduledTask -TaskName $LegacyServerTaskName -Confirm:$false
    Write-Output ("Replaced legacy hidden server task: {0}" -f $LegacyServerTaskName)
}
foreach ($oldPath in @($LegacyStartupVbsPath, $LegacyTrayStartupShortcut)) {
    if (Test-Path $oldPath) {
        Remove-Item -Path $oldPath -Force -ErrorAction SilentlyContinue
    }
}

$ServerMode = "skipped"
if (-not $SkipServerTask) {
    # Standard HKCU\...\Run autostart: launches silently into system tray at Windows logon
    if (-not (Test-Path $RunRegPath)) {
        New-Item -Path $RunRegPath -Force | Out-Null
    }
    $runCmd = ('"{0}" "{1}" --port {2}' -f $WscriptExe, $TrayVbsLauncher, $Port)
    Set-ItemProperty -Path $RunRegPath -Name $RunRegName -Value $runCmd

    # Start Menu shortcut: starts tray (if closed) and opens http://127.0.0.1:<Port>/
    New-ShortcutFile `
        -ShortcutPath $StartMenuShortcut `
        -TargetPath $WscriptExe `
        -Arguments ('"{0}" --port {1} --open' -f $TrayVbsLauncher, $Port) `
        -WorkingDirectory $RepoRoot `
        -Description "打开 TechPulse Radar 本地技术情报面板" `
        -IconPath $TrayIconFile

    $ServerMode = "RegistryRun ($RunRegPath\$RunRegName)"
}

if ($StartNow) {
    # Cleanly hand off any old hidden server process to the new tray app
    & $PsExe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File $TrayPsScript -Port $Port -Stop | Out-Null
    if ($Port -eq 8787) {
        # Launch via explorer.exe so the tray survives even if invoked from a short-lived console/Job Object
        Start-Process -FilePath "explorer.exe" -ArgumentList ('"{0}"' -f $TrayVbsLauncher)
    } else {
        Start-Process -FilePath $WscriptExe -ArgumentList ('"{0}" --port {1}' -f $TrayVbsLauncher, $Port) -WorkingDirectory $RepoRoot
    }
    Write-Output ("Launched TechPulse Radar tray app on port {0}." -f $Port)
}

Write-Output ("Installed daily task: {0} (time={1})" -f $DailyTaskName, $DailyTime)
Write-Output ("Tray autostart mode: {0}" -f $ServerMode)
if (-not $SkipServerTask) {
    Write-Output ("Start Menu shortcut: {0}" -f $StartMenuShortcut)
}

$task = Get-ScheduledTask -TaskName $DailyTaskName
$info = Get-ScheduledTaskInfo -TaskName $DailyTaskName
[PSCustomObject]@{
    TaskName       = $task.TaskName
    State          = $task.State
    NextRunTime    = $info.NextRunTime
    LastRunTime    = $info.LastRunTime
    LastTaskResult = $info.LastTaskResult
} | Format-List
