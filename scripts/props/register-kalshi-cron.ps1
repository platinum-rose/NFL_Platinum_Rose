# scripts/props/register-kalshi-cron.ps1
# 2026-12-10 (Claude, Andy OK'd): registers the Kalshi NFL player-prop capture (scripts/props/kalshi-props-capture.py,
# read-only public API, no account, no browser) on the shared weekly prop cadence, so price_movement.py gets Kalshi
# snapshots every capture window. Same safety rules as register-dkp-cron.ps1.
# Exit codes: 0 = registered, 2 = task exists and no -Overwrite/-Force given (nothing changed), 1 = failure.
param(
    [string]$TaskName = "NFL_Kalshi_Props_Sync",
    [ValidateRange(0, 59)]
    [int]$OffsetMinutes = 30,
    [switch]$Overwrite = $false,
    [switch]$Force = $false
)
$ErrorActionPreference = 'Stop'
try {
    . (Join-Path $PSScriptRoot 'prop-scrape-schedule.ps1')
    $RepoRoot = (Get-Item $PSScriptRoot).Parent.Parent.FullName
    $PyPath = Join-Path $env:TEMP 'py312b\Scripts\python.exe'
    if (-not (Test-Path $PyPath)) { $PyPath = (Get-Command python).Source }
    $ScriptPath = Join-Path $RepoRoot "scripts\props\kalshi-props-capture.py"
    Write-Host "[SETUP] Registering Windows Scheduled Task: $TaskName" -ForegroundColor Cyan
    Write-Host "[PYTHON] $PyPath" -ForegroundColor Gray
    $ExistingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
    if ($ExistingTask -and -not ($Overwrite -or $Force)) {
        Write-Warning "[PROTECTIVE LOCK] Scheduled task '$TaskName' already exists. Use -Overwrite or -Force to replace it. Nothing was changed."
        exit 2
    }
    $Action = New-ScheduledTaskAction -Execute $PyPath -Argument "`"$ScriptPath`"" -WorkingDirectory $RepoRoot
    $Trigger = @(New-PropScrapeTriggers -OffsetMinutes $OffsetMinutes)
    $Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
    Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings `
        -Description "Kalshi NFL player-prop capture (read-only public API) for NFL Dashboard price movement" -Force | Out-Null
    $Registered = Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
    Write-Host "[SUCCESS] Registered scheduled task '$($Registered.TaskName)' (state: $($Registered.State)) on the weekly cadence: $(Get-PropScrapeCadenceSummary -OffsetMinutes $OffsetMinutes)." -ForegroundColor Green
    Write-Host "[INFO] To run manually at any time: 'kalshi' from the repo root" -ForegroundColor Yellow
    exit 0
} catch {
    Write-Host "[ERROR] Failed to register scheduled task: $_" -ForegroundColor Red
    exit 1
}
