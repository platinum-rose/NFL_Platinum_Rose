# scripts/props/register-public-lines-cron.ps1
# Registers NFL_Public_Lines_Sync: Bookmaker + DraftKings Predictions public game lines, daily at 7:45, 11:45, 15:45, 19:45 local.
# Runs only while Andy is signed in to Windows (the DKP step opens a brief minimized Chrome window). Log: logs/public-lines.log.
# Re-running does nothing if the task exists; pass -Overwrite to replace it.
param([string]$TaskName = "NFL_Public_Lines_Sync", [switch]$Overwrite)
$ErrorActionPreference = 'Stop'
$Root = (Get-Item $PSScriptRoot).Parent.Parent.FullName
if ((Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) -and -not $Overwrite) {
    Write-Warning "'$TaskName' already exists. Use -Overwrite to replace it. Nothing was changed."; exit 2
}
$Action = New-ScheduledTaskAction -Execute "wscript.exe" -Argument "`"$Root\scripts\windows\run-hidden.vbs`" `"$Root\scripts\windows\hidden-tasks\public-lines.cmd`"" -WorkingDirectory $Root
$Trigger = '07:45', '11:45', '15:45', '19:45' | ForEach-Object { New-ScheduledTaskTrigger -Daily -At $_ }
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 5)
Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -Description "Bookmaker + DraftKings Predictions public NFL game lines (no login)" -Force:$Overwrite | Out-Null
Get-ScheduledTask -TaskName $TaskName | Select-Object TaskName, State | Format-Table -AutoSize
