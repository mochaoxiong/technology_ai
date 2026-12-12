param(
    [string]$RepoOwner = "mochaoxiong",
    [string]$RepoName = "technology_ai",
    [switch]$Private,
    [switch]$SkipDataSeed,
    [switch]$ForceDataSeed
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

# Load optional GITHUB_TOKEN from .env without overriding explicit environment variable
$Token = if ($env:GITHUB_TOKEN) { $env:GITHUB_TOKEN.Trim() } else { "" }
$EnvFile = Join-Path $RepoRoot ".env"
if (-not $Token -and (Test-Path $EnvFile)) {
    foreach ($line in (Get-Content -Path $EnvFile -Encoding UTF8)) {
        $trimmed = $line.Trim()
        if (-not $trimmed -or $trimmed.StartsWith("#")) { continue }
        if ($trimmed.StartsWith("GITHUB_TOKEN=")) {
            $Token = $trimmed.Substring(13).Trim().Trim("'`"")
            break
        }
    }
}

$RemoteUrl = "https://github.com/$RepoOwner/$RepoName.git"
git remote set-url origin $RemoteUrl | Out-Null

# 1. Verify or auto-create GitHub repository
$prevEap = $ErrorActionPreference
$ErrorActionPreference = "Continue"
$lsOut = git ls-remote $RemoteUrl HEAD 2>&1
$lsCode = $LASTEXITCODE
$ErrorActionPreference = $prevEap

if ($lsCode -ne 0) {
    if (-not $Token) {
        Write-Output "远端仓库 $RemoteUrl 尚未创建，且未检测到 GITHUB_TOKEN。"
        Write-Output "1. 打开 https://github.com/new 创建空仓库 $RepoName （Do NOT add README/license）"
        Write-Output "2. 重新运行: powershell -ExecutionPolicy Bypass -File scripts/publish_github.ps1"
        exit 2
    }

    Write-Output "正在通过 GitHub API 创建仓库 $RepoOwner/$RepoName ..."
    $headers = @{
        Authorization = "Bearer $Token"
        Accept = "application/vnd.github+json"
        "X-GitHub-Api-Version" = "2022-11-28"
    }
    $body = @{
        name = $RepoName
        description = "TechPulse Radar - Zero-server technical intelligence & trend radar"
        private = [bool]$Private
    } | ConvertTo-Json
    try {
        Invoke-RestMethod -Method Post -Uri "https://api.github.com/user/repos" -Headers $headers -Body $body -ContentType "application/json" | Out-Null
    } catch {
        Write-Error ("自动创建仓库失败，请手动打开 https://github.com/new 创建空仓库 {0} 后重试。" -f $RepoName)
        exit 2
    }
}

# 2. Push main branch
Write-Output "正在推送 main 分支到 $RemoteUrl ..."
git push -u origin main

# 3. Seed radar-data branch with local history & checkpoint (preserves 7-day rank diffs)
$ManifestPath = Join-Path $RepoRoot "site\data\manifest.json"
$CheckpointPath = Join-Path $RepoRoot "state\metrics_checkpoint.json"
if (-not $SkipDataSeed -and (Test-Path $ManifestPath) -and (Test-Path $CheckpointPath)) {
    $prevEap = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    git ls-remote --exit-code $RemoteUrl refs/heads/radar-data | Out-Null
    $dataExists = ($LASTEXITCODE -eq 0)
    $ErrorActionPreference = $prevEap

    if (-not $dataExists -or $ForceDataSeed) {
        $SeedWorktree = Join-Path $env:TEMP ("techpulse_radar_data_seed_" + [Guid]::NewGuid().ToString("N").Substring(0, 8))
        Write-Output "正在同步本地历史快照与检查点至 radar-data 分支..."
        try {
            git worktree add --detach $SeedWorktree HEAD | Out-Null
            Push-Location $SeedWorktree
            if ($dataExists) {
                git fetch origin radar-data:radar-data | Out-Null
                git checkout radar-data | Out-Null
            } else {
                git checkout --orphan radar-data | Out-Null
                git rm -rf . 2>&1 | Out-Null
            }
            New-Item -ItemType Directory -Path (Join-Path $SeedWorktree "site"), (Join-Path $SeedWorktree "state"), (Join-Path $SeedWorktree "reports\daily") -Force | Out-Null
            Copy-Item -Path (Join-Path $RepoRoot "site\*") -Destination (Join-Path $SeedWorktree "site") -Recurse -Force
            Copy-Item -Path $CheckpointPath -Destination (Join-Path $SeedWorktree "state\metrics_checkpoint.json") -Force
            $LocalDailyReports = Join-Path $RepoRoot "reports\daily"
            if (Test-Path $LocalDailyReports) {
                Copy-Item -Path (Join-Path $LocalDailyReports "*") -Destination (Join-Path $SeedWorktree "reports\daily") -Recurse -Force
            }
            git add -f site state/metrics_checkpoint.json reports/daily
            $hasChanges = git status --porcelain
            if ($hasChanges) {
                git commit -m "chore(radar): seed radar-data snapshot & checkpoint history" | Out-Null
                git push origin HEAD:refs/heads/radar-data
            }
            Pop-Location
        } finally {
            Set-Location $RepoRoot
            git worktree remove --force $SeedWorktree 2>&1 | Out-Null
            if (Test-Path $SeedWorktree) {
                Remove-Item -Path $SeedWorktree -Recurse -Force -ErrorAction SilentlyContinue
            }
        }
    } else {
        Write-Output "radar-data 分支已存在，跳过历史种子同步（如需覆盖可加 -ForceDataSeed）。"
    }
}

# 4. Enable GitHub Pages (GitHub Actions source) & trigger deploy-pages workflow when token available
if ($Token) {
    $headers = @{
        Authorization = "Bearer $Token"
        Accept = "application/vnd.github+json"
        "X-GitHub-Api-Version" = "2022-11-28"
    }
    $pagesBody = @{ build_type = "workflow" } | ConvertTo-Json
    try {
        Invoke-RestMethod -Method Post -Uri "https://api.github.com/repos/$RepoOwner/$RepoName/pages" -Headers $headers -Body $pagesBody -ContentType "application/json" | Out-Null
        Write-Output "已启用 GitHub Pages (Source: GitHub Actions)。"
    } catch {
        try {
            Invoke-RestMethod -Method Put -Uri "https://api.github.com/repos/$RepoOwner/$RepoName/pages" -Headers $headers -Body $pagesBody -ContentType "application/json" | Out-Null
            Write-Output "已更新 GitHub Pages 配置为 GitHub Actions。"
        } catch { }
    }
    try {
        $dispatchBody = @{ ref = "main" } | ConvertTo-Json
        Invoke-RestMethod -Method Post -Uri "https://api.github.com/repos/$RepoOwner/$RepoName/actions/workflows/deploy-pages.yml/dispatches" -Headers $headers -Body $dispatchBody -ContentType "application/json" | Out-Null
        Write-Output "已触发 deploy-pages.yml 工作流部署。"
    } catch { }
}

Write-Output ("完成！上线后访问地址: https://{0}.github.io/{1}/" -f $RepoOwner, $RepoName)
