# Claude scheduled tasks: failover pack for the other Claude team (NFL_Dashboard)

Written Sat 2026-12-19 ~12:45 AM PT by the Claude team whose account owns the NFL_Dashboard scheduled tasks. The prompts call this account "Claude Team 2"; account uuid `fb027868-…`. For: **the other Claude account** (the backup team). Goal: if the primary team is offline or out of usage, nothing scheduled for this repo gets lost.

Everything here lives in `docs/scheduled-tasks/`:
| File | What it is |
|---|---|
| `claude-scheduled-tasks.json` | Full spec per task: name, primary id, cron, failover cron, model, connectors, notifications, folders, the verbatim prompt, the failover prompt |
| `full/<slug>.txt` | The primary prompt, verbatim (pasteable) |
| `full/<slug>.failover.txt` | The prompt for **your** copy: a 1-paragraph "did the primary already run?" guard + the verbatim prompt |
| `prompts/*.txt` + `build_specs.py` | Sources; `python3 build_specs.py` regenerates the json and `full/` |
| `windows/*.xml` | Exports of the 33 Windows Task Scheduler jobs that point at this repo (re-register with `Register-ScheduledTask -Xml (Get-Content x.xml -Raw) -TaskName <name>`) |

## 1. Two kinds of scheduled work (only one needs duplicating)
1. **Windows Task Scheduler jobs on Andy's laptop** (`NFL_Dashboard_*`, `NFL_*_Sync`, `BetBig-*`, `CFB_*`). These run with no Claude involved. They keep running whichever Claude team is online. **Do not duplicate them.** If the laptop is ever rebuilt, re-register them from `windows/*.xml`.
2. **Claude scheduled tasks** (cloud sessions that read what the Windows jobs produced, or drive the desktop browser). These belong to one Claude account. If that account is offline or out of usage, they **do not run**. The server even turns a task off when a run is refused for usage credits, as happened to "Resume W10 blind re-grade". **These are the ones to duplicate on your account.**

## 2. The failover design (why the copies are not exact clones)
- **Same prompt, 30 minutes later, with a guard.** Your copy runs 30 minutes after the primary. Its first step checks whether the primary already did the run; if so, it exits with one line and does nothing.
- Why the guard is required:
  - **Pick'em capture:** the primary commits and pushes. A second run would make a conflicting commit.
  - **Waiver check:** the primary overwrites the baseline as its last step. A second run would diff the rosters against themselves and wrongly report "no changes".
  - **Reports:** a duplicate would just be noise.
- Everything after the guard is the primary prompt, verbatim. Do not edit it.
  - The prompts say "You are Claude Team 2". That is the role name in the repo docs; leave it.
  - Hard rules inside the prompts bind your copy too: read-only, no Supabase writes, no TheOddsAPI, no paid model calls.

## 3. Tasks to create on your account (active as of 12/19)
All of them need Andy's laptop: set `requires_local_device: true`. Your account's Claude desktop app must be linked to the same laptop (LAPTOP-1P2J0006) with `E:\dev` connected. Run `get_device_info` first and use the paths it returns. Push notifications on, email off.

| # | Name (add " (failover)") | Failover schedule | Primary schedule | Model | Connectors | Folders | Prompt file |
|---|---|---|---|---|---|---|---|
| 1 | NFL toolbox report: Monday night | `CRON_TZ=America/Los_Angeles 25 23 * * 1` | 22:55 Mon | claude-opus-5-5 | Google_Calendar, Claude_Docs, Supabase, Google_Drive, Gmail, Claude_Code_Remote, firecrawl | – | `full/toolbox-monday.failover.txt` |
| 2 | NFL toolbox report: Tuesday | `CRON_TZ=America/Los_Angeles 10 11 * * 2` | 10:40 Tue | claude-opus-5-5 | same 7 | – | `full/toolbox-tuesday.failover.txt` |
| 3 | NFL toolbox report: Wednesday AM | `CRON_TZ=America/Los_Angeles 45 10 * * 3` | 10:15 Wed | claude-opus-5-5 | same 7 | – | `full/toolbox-wednesday-am.failover.txt` |
| 4 | NFL toolbox report: Wednesday PM | `CRON_TZ=America/Los_Angeles 10 16 * * 3` | 15:40 Wed | claude-opus-5-5 | same 7 | – | `full/toolbox-wednesday-pm.failover.txt` |
| 5 | NFL toolbox report: Thursday | `CRON_TZ=America/Los_Angeles 40 15 * * 4` | 15:10 Thu | claude-opus-5-5 | same 7 | – | `full/toolbox-thursday.failover.txt` |
| 6 | NFL toolbox report: Friday | `CRON_TZ=America/Los_Angeles 10 16 * * 5` | 15:40 Fri | claude-opus-5-5 | same 7 | – | `full/toolbox-friday.failover.txt` |
| 7 | Weekly pick'em pool capture | `CRON_TZ=America/Los_Angeles 35 7 * * 2` | 07:05 Tue | claude-opus-5-5 | same 7 (uses the desktop browser pane + PushNotification) | – | `full/pickem-capture.failover.txt` |
| 8 | Weekly fantasy waiver results check | `CRON_TZ=America/Los_Angeles 30 5 * * 3` | 05:00 Wed | claude-sonnet-5 | Claude_Code_Remote | `E:\dev`, `E:\data` | `full/waiver-check.failover.txt` |
| 9 | Resolve TTU-Miami CFB-2 (ONE-SHOT) | `run_once_at 2026-12-19T15:35:00[America/Los_Angeles]` | 15:05 today | default | – | `E:\dev` | `full/cfb2-ttu-miami-oneshot.failover.txt` |

Task 9 only matters today (Sat 12/19; TTU @ Miami kicks at 4:30 PM PT). Skip it if it's already past 4:30 PM when you read this.

**Not to duplicate** (present on the primary account but off):
- "NFL toolbox report: Saturday" and "…: Sunday": disabled since late Nov (suspended `device_absent`). Andy has not asked to revive them.
- "Resume W10 blind re-grade": obsolete one-shot.

### How to create one (use your account's scheduling tool, i.e. create_trigger)
```
name:                  "<Name> (failover)"
cron_expression:       <failover schedule from the table>      # or run_once_at for #9
prompt:                <exact contents of full/<slug>.failover.txt>
requires_local_device: true
folders:               <only for #8 (E:\dev, E:\data) and #9 (E:\dev), as get_device_info spells them>
notifications:         {push: true}
initiation:            human_request          # Andy asked for this on 12/19
```
- **Model:** set it in the task's settings if the tool has no model field. Use Opus 5.5 for 1-7 and Sonnet 5 for 8.
- **Connectors:** attach them in the task settings if the tool can't. Tasks 1-7 only *need* Claude_Code_Remote (device tools) to work. Supabase is read-only context for the Tuesday/Wednesday AM reports; the others are optional.
- Read the prompt from the file with device_bash. Never retype it: `cat $HOME/mnt/dev/projects/NFL_Dashboard/docs/scheduled-tasks/full/<slug>.failover.txt`.
- Approvals: unattended runs stall on approval prompts. Tell Andy to switch each new task to "Automatically approve" in its settings (the primary copies run with auto approval).

### Quick self-test after creating them
List your scheduled tasks. Check that each failover runs 30 minutes after its primary (table above) and has requires_local_device set. Do not fire them manually: a manual fire would run the full task whenever the guard finds no fresh output, and then it would really run.

## 4. If the primary team is confirmed down for a while
The guards already cover this: each failover copy runs the full task when the primary's output is missing. If the primary account is gone for good, you can drop the guard (use `full/<slug>.txt`) and move the schedule back to the primary times. Do that only with Andy's OK, so two copies never run unguarded.

## 5. Windows job health at capture time (FYI, nothing for you to duplicate)
- `NFL_Bookmaker_SGP_Sync` last result **2**: Bookmaker was signed out in the capture Chrome (port 9222, `.chrome-bkr`). `cron-bol-scrape.mjs` was also signed out (port 9223, `.chrome-bol`) at 12:30 AM 12/19. Andy must sign in; no Claude team can.
- `NFL_Dashboard_Toolbox_Tuesday/Thursday/Friday/Saturday` last result **1**: a step failed. The matching Claude report names the step; read `logs/toolbox-<cadence>.log`.
- Never-run (267011) is normal for the new `BetBig-NFL-kickoff-*`, `CFB-Bowl-Articles-daily` and `PlatinumRose-NCAAM-PaperGrade`.
- NCAA jobs (`PlatinumRose-NCAAM-*`, cwd `E:\dev\projects\NCAA_Dashboard\…`) belong to the NCAA repo and are not in this pack.
