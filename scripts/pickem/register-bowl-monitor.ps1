# scripts/pickem/register-bowl-monitor.ps1
# 2026-12-10 (Claude, Andy OK'd): registers the CFB Bowl Mania line monitor (scripts/pickem/cfb-bowl-line-monitor.mjs,
# read-only ESPN public API, no account, no browser, no git) 4x daily through the CFP final. Each run writes a snapshot,
# reports/cfb-bowls/line-monitor-latest.md and appends data/pickem/odds/monitor/alerts.jsonl.
# Usage (PowerShell, repo root):  powershell -ExecutionPolicy Bypass -File scripts\pickem\register-bowl-monitor.ps1
#   -Overwrite to replace an existing task; -Unregister to remove it after bowl season.
# Exit codes: 0 = registered/removed, 2 = task exists and no -Overwrite given (nothing changed), 1 = failure.
param(
    [string]$TaskName = "CFB_BowlMania_Line_Monitor",
    [string[]]$Times = @("07:05", "12:05", "17:05", "22:05"),
    [switch]$Overwrite = $false,
    [switch]$Unregister = $false
)
$ErrorActionPreference = 'Stop'
try {
    if ($Unregister) { Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false; Write-Host "[REMOVED] $TaskName" -ForegroundColor Yellow; exit 0 }
    $RepoRoot = (Get-Item $PSScriptRoot).Parent.Parent.FullName
    $NodePath = (Get-Command node).Source
    $ScriptPath = Join-Path $RepoRoot "scripts\pickem\cfb-bowl-line-monitor.mjs"
    if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
        if (-not $Overwrite) { Write-Warning "[PROTECTIVE LOCK] '$TaskName' already exists. Use -Overwrite to replace it. Nothing was changed."; exit 2 }
    }
    $Action = New-ScheduledTaskAction -Execute $NodePath -Argument "`"$ScriptPath`"" -WorkingDirectory $RepoRoot
    $End = (Get-Date "2027-01-26T00:00:00").ToString("s")
    $Triggers = @($Times | ForEach-Object { $t = New-ScheduledTaskTrigger -Daily -At $_; $t.EndBoundary = $End; $t })
    $Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 5)
    Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Triggers -Settings $Settings `
        -Description "CFB Bowl Mania line monitor (ESPN public API, read-only) - ends 2027-01-26" -Force | Out-Null
    Write-Host "[SUCCESS] Registered '$TaskName' daily at $($Times -join ', ') (local time) until 2027-01-26. Node: $NodePath" -ForegroundColor Green
    Write-Host "[INFO] Run once now: node scripts\pickem\cfb-bowl-line-monitor.mjs   |   Results: reports\cfb-bowls\line-monitor-latest.md" -ForegroundColor Yellow
    exit 0
} catch { Write-Host "[ERROR] $_" -ForegroundColor Red; exit 1 }
