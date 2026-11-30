param(
    [string]$DailyTime = "08:00",
    [int]$Port = 8787,
    [switch]$SkipServerTask,
    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$DailyTaskName = "TechPulseRadarDaily"
$ServerTaskName = "TechPulseRadarServer"
$StartupFolder = [Environment]::GetFolderPath("Startup")
$StartupVbsPath = Join-Path $StartupFolder "TechPulseRadarServer.vbs"

$PwshCmd = Get-Command pwsh.exe -ErrorAction SilentlyContinue
$PsExe = if ($PwshCmd) { $PwshCmd.Source } else { (Get-Command powershell.exe).Source }

if ($Uninstall) {
    foreach ($taskName in @($DailyTaskName, $ServerTaskName)) {
        $existing = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
        if ($existing) {
            Unregister-ScheduledTask -TaskName $taskName -Confirm:$false
            Write-Output ("Unregistered scheduled task: {0}" -f $taskName)
        }
    }
    if (Test-Path $StartupVbsPath) {
        Remove-Item -Path $StartupVbsPath -Force
        Write-Output ("Removed startup launcher: {0}" -f $StartupVbsPath)
    }
    Write-Output "TechPulse Radar Windows automation uninstalled."
    exit 0
}

$DailyScript = Join-Path $RepoRoot "scripts\run_daily.ps1"
$ServeScript = Join-Path $RepoRoot "scripts\serve_preview.ps1"
if (-not (Test-Path $DailyScript)) {
    throw "Missing script: $DailyScript"
}
if (-not (Test-Path $ServeScript)) {
    throw "Missing script: $ServeScript"
}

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

$ServerMode = "skipped"
if (-not $SkipServerTask) {
    $ServerArgs = "-NoProfile -NonInteractive -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$ServeScript`" -Port $Port"
    $ServerAction = New-ScheduledTaskAction -Execute $PsExe -Argument $ServerArgs -WorkingDirectory $RepoRoot
    $ServerTrigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
    $ServerSettings = New-ScheduledTaskSettingsSet `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -ExecutionTimeLimit ([TimeSpan]::Zero) `
        -MultipleInstances IgnoreNew

    try {
        Register-ScheduledTask `
            -TaskName $ServerTaskName `
            -Action $ServerAction `
            -Trigger $ServerTrigger `
            -Settings $ServerSettings `
            -Principal $Principal `
            -Description "Start TechPulse Radar local preview server on logon" `
            -Force | Out-Null
        if (Test-Path $StartupVbsPath) {
            Remove-Item -Path $StartupVbsPath -Force -ErrorAction SilentlyContinue
        }
        $ServerMode = "ScheduledTask ($ServerTaskName)"
    } catch {
        $VbsCommand = "`"`"$PsExe`"`" -NoProfile -NonInteractive -ExecutionPolicy Bypass -WindowStyle Hidden -File `"`"$ServeScript`"`" -Port $Port"
        $VbsContent = @(
            'Set shell = CreateObject("WScript.Shell")',
            ('shell.Run "{0}", 0, False' -f $VbsCommand)
        ) -join "`r`n"
        Set-Content -Path $StartupVbsPath -Value ($VbsContent + "`r`n") -Encoding ascii
        $ServerMode = "StartupVbs ($StartupVbsPath)"
    }
}

Write-Output ("Installed daily task: {0} (time={1})" -f $DailyTaskName, $DailyTime)
Write-Output ("Preview autostart mode: {0}" -f $ServerMode)

$InstalledTasks = @($DailyTaskName)
if ($ServerMode -like "ScheduledTask*") {
    $InstalledTasks += $ServerTaskName
}
foreach ($t in $InstalledTasks) {
    $task = Get-ScheduledTask -TaskName $t
    $info = Get-ScheduledTaskInfo -TaskName $t
    [PSCustomObject]@{
        TaskName       = $task.TaskName
        State          = $task.State
        NextRunTime    = $info.NextRunTime
        LastRunTime    = $info.LastRunTime
        LastTaskResult = $info.LastTaskResult
    } | Format-List
}
