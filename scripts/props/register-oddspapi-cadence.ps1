# scripts/props/register-oddspapi-cadence.ps1
# Registers two Windows Scheduled Tasks for the OddsPapi NFL prop pull (scripts/props/oddspapi-cadence.py):
#   NFL_OddsPapi_Props_Daily  Thu-Mon 9:07 AM local: props for games kicking off in the next 36 h (no Tue/Wed: Andy 12/2)
#   NFL_OddsPapi_Props_Island every 15 min: if an island game (TNF/SNF/MNF/stand-alone) kicks off in ~80 min, pull that game
# Free tier is 250 requests/month; this cadence uses ~37/week and oddspapi-props.py stops at 200/month.
# Run from an elevated or normal PowerShell:  powershell -ExecutionPolicy Bypass -File scripts\props\register-oddspapi-cadence.ps1

param(
    [string]$DailyTime = "9:07AM"
)

$RepoRoot = (Get-Item $PSScriptRoot).Parent.Parent.FullName
$Py = (Get-Command python -ErrorAction SilentlyContinue).Source
if (-not $Py) { $Py = (Get-Command py -ErrorAction SilentlyContinue).Source }
if (-not $Py) { Write-Error "Python not found on PATH"; exit 1 }
$Script = Join-Path $RepoRoot "scripts\props\oddspapi-cadence.py"

$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 20)

# Daily: Thu, Fri, Sat, Sun, Mon
$DailyAction = New-ScheduledTaskAction -Execute $Py -Argument "`"$Script`" daily" -WorkingDirectory $RepoRoot
$DailyTrigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Thursday, Friday, Saturday, Sunday, Monday -At $DailyTime

# Island ticker: every 15 minutes, indefinitely (no API request unless an island game is 80 min out)
$TickAction = New-ScheduledTaskAction -Execute $Py -Argument "`"$Script`" tick" -WorkingDirectory $RepoRoot
$TickTrigger = New-ScheduledTaskTrigger -Once -At (Get-Date).Date.AddMinutes(5) -RepetitionInterval (New-TimeSpan -Minutes 15) -RepetitionDuration (New-TimeSpan -Days 3650)

foreach ($t in @(
        @{ Name = "NFL_OddsPapi_Props_Daily"; Action = $DailyAction; Trigger = $DailyTrigger; Desc = "OddsPapi NFL props (DK/Bovada/BetOnline), games in next 36 h, Thu-Mon" },
        @{ Name = "NFL_OddsPapi_Props_Island"; Action = $TickAction; Trigger = $TickTrigger; Desc = "OddsPapi NFL props for island games, 80 min before kickoff" })) {
    try {
        Unregister-ScheduledTask -TaskName $t.Name -Confirm:$false -ErrorAction SilentlyContinue
        Register-ScheduledTask -TaskName $t.Name -Action $t.Action -Trigger $t.Trigger -Settings $Settings -Description $t.Desc | Out-Null
        Write-Host "[SUCCESS] $($t.Name) registered" -ForegroundColor Green
    } catch {
        Write-Error "Failed to register $($t.Name): $_"
    }
}
Write-Host "[INFO] Log: data\external\oddspapi\cadence.log  Manual: python scripts\props\oddspapi-cadence.py daily" -ForegroundColor Yellow
