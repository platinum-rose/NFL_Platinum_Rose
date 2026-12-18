# Registers the daily CFB bowl-season article archive in Windows Task Scheduler (times are this PC's local time = PT).
#   powershell -ExecutionPolicy Bypass -File scripts\cfb-bets\register-cfb-article-archive.ps1 [-At 7:25AM] [-Remove]
# Task CFB-Bowl-Articles-daily: runs scripts/cfb-bets/cfb-article-archive.mjs --max 40 once a day (default 7:25 AM, after the
# 07:05 bowl line monitor) and stops itself after the national title game (trigger ends 2027-01-27).
# Output: data\cfb-bets\articles\2026-bowls\ + reports\cfb-bets\article-intel-latest.md ; log: scratch\cfb-article-archive.log.
# Read-only (Supabase SELECT, public article pages via r.jina.ai); no paid calls. Andy approved 2026-12-18.
param([string]$At = '7:25AM', [switch]$Remove)
$repo = 'E:\dev\projects\NFL_Dashboard'
$name = 'CFB-Bowl-Articles-daily'
if ($Remove) { Unregister-ScheduledTask -TaskName $name -Confirm:$false -ErrorAction SilentlyContinue; Write-Output "removed $name"; exit 0 }
$cmd = "/c cd /d $repo && node scripts\cfb-bets\cfb-article-archive.mjs --max 40 >> scratch\cfb-article-archive.log 2>&1"
$action = New-ScheduledTaskAction -Execute 'cmd.exe' -Argument $cmd -WorkingDirectory $repo
$trigger = New-ScheduledTaskTrigger -Daily -At $At
$trigger.EndBoundary = '2027-01-27T23:59:00'
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 15) -DeleteExpiredTaskAfter (New-TimeSpan -Days 7)
Register-ScheduledTask -TaskName $name -Action $action -Trigger $trigger -Settings $settings -Description 'CFB bowl-season article intel (read-only), ends 2027-01-27' -Force | Out-Null
Write-Output "registered ${name}: daily $At, ends 2027-01-27"
