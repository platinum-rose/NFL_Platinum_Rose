# Registers the weekly betbig.ai NFL paper-track captures in Windows Task Scheduler (times are this PC's local time = PT).
#   powershell -ExecutionPolicy Bypass -File scripts\betbig\register-betbig-capture.ps1 [-IncludeSaturday] [-Remove]
# Tasks (week number is inferred by the script from the date; Tuesday PT boundary):
#   BetBig-NFL-pre          Fri 6:00 PM   --label pre       (after TNF, before the weekend slate)
#   BetBig-NFL-kickoff-sun  Sun 9:15 AM   --label kickoff   (~45 min before the first Sunday kickoff: list churn)
#   BetBig-NFL-kickoff-sat  Sat 12:45 PM  --label kickoff   (-IncludeSaturday; late-season weeks with Saturday games)
# Output: data\betbig\nfl\<season>-wNN\raw\ ; log: scratch\betbig-capture.log. Paper only - never feeds a proposal.
param([switch]$IncludeSaturday, [switch]$Remove)
$repo = 'E:\dev\projects\NFL_Dashboard'
$jobs = @(
  @{ Name = 'BetBig-NFL-pre'; Day = 'Friday'; At = '6:00PM'; Label = 'pre' },
  @{ Name = 'BetBig-NFL-kickoff-sun'; Day = 'Sunday'; At = '9:15AM'; Label = 'kickoff' }
)
if ($IncludeSaturday) { $jobs += @{ Name = 'BetBig-NFL-kickoff-sat'; Day = 'Saturday'; At = '12:45PM'; Label = 'kickoff' } }
foreach ($j in $jobs) {
  if ($Remove) { Unregister-ScheduledTask -TaskName $j.Name -Confirm:$false -ErrorAction SilentlyContinue; Write-Output "removed $($j.Name)"; continue }
  $cmd = "/c cd /d $repo && node scripts\betbig\capture-betbig-nfl.mjs --label $($j.Label) >> scratch\betbig-capture.log 2>&1"
  $action = New-ScheduledTaskAction -Execute 'cmd.exe' -Argument $cmd -WorkingDirectory $repo
  $trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $j.Day -At $j.At
  $settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
  Register-ScheduledTask -TaskName $j.Name -Action $action -Trigger $trigger -Settings $settings -Description 'betbig.ai NFL prop picks paper-track capture (read-only)' -Force | Out-Null
  Write-Output "registered $($j.Name): $($j.Day) $($j.At) --label $($j.Label)"
}
