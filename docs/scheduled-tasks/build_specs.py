"""Builds the Claude scheduled-task failover specs from prompts/*.txt (verbatim copies of the live tasks, captured 2026-12-19 00:40 PT
from list_triggers on the account that owns them). Output: claude-scheduled-tasks.json + full/<slug>.txt (primary prompt) + full/<slug>.failover.txt."""
import json, pathlib
H = pathlib.Path(__file__).parent
P = lambda n: (H / 'prompts' / n).read_text(encoding='utf-8').rstrip('\n')
STEP2 = 'NFL week N = the current 2026 regular-season week per public/schedule.json (the earliest week with games not yet final), unless this cadence says otherwise.'
XREF = ('Cross-reference Andy\'s 5 Yahoo fantasy leagues (data/fantasy/yahoo-live-rosters.json; team "Fat Lazy Americans" / "Fat Lazy AmAndicans" in RFI) and his open tickets '
        '(data/official-picks/user-placed-wagers-2026.json, rows without a settled result) wherever an injury, inactive or line move touches one of his players or bets - that is the most useful part.')
def tb(cad, body, step2=STEP2, xref=XREF):
    return P('_toolbox_header.txt').replace('{CAD}', cad).replace('{STEP2}', step2).replace('{XREF}', xref).replace('{BODY}', P(body))
TB_CONN = ['Google_Calendar', 'Claude_Docs', 'Supabase', 'Google_Drive', 'Gmail', 'Claude_Code_Remote', 'firecrawl']
def guard_report(cad):
    return f'logs/cadence-reports/2026-wNN-{cad}.md exists and was modified within the last 2 hours (the primary writes it in its Step 4)'
T = [
 dict(slug='toolbox-monday', name='NFL toolbox report: Monday night', primary_id='trig_01XMiBGw2wrNe3Tvj9YstZt5', cron='CRON_TZ=America/Los_Angeles 55 22 * * 1',
      failover_cron='CRON_TZ=America/Los_Angeles 25 23 * * 1', model='claude-opus-5-5', connectors=TB_CONN, push=True, email=False, requires_local_device=True, folders=[],
      windows_job='NFL_Dashboard_Toolbox_Monday (Mon 10:30 PM)',
      prompt=tb('monday', 'body-monday.txt', step2='NFL week N = the week whose Monday game is tonight (do NOT roll forward to next week even if public/schedule.json does).',
                xref="Cross-reference Andy's open tickets (data/official-picks/user-placed-wagers-2026.json, rows without a settled result)."),
      already_ran=guard_report('monday')),
 dict(slug='toolbox-tuesday', name='NFL toolbox report: Tuesday', primary_id='trig_01JNFcQ2ixNB5mZerQurZogL', cron='CRON_TZ=America/Los_Angeles 40 10 * * 2',
      failover_cron='CRON_TZ=America/Los_Angeles 10 11 * * 2', windows_job='NFL_Dashboard_Toolbox_Tuesday (Tue 10:00 AM)', prompt=tb('tuesday', 'body-tuesday.txt'), already_ran=guard_report('tuesday')),
 dict(slug='toolbox-wednesday-am', name='NFL toolbox report: Wednesday AM', primary_id='trig_0125w8mkkdDDgCnhFxo8ETdw', cron='CRON_TZ=America/Los_Angeles 15 10 * * 3',
      failover_cron='CRON_TZ=America/Los_Angeles 45 10 * * 3', windows_job='NFL_Dashboard_Toolbox_Wednesday (Wed 9:00 AM)', prompt=tb('wednesday', 'body-wednesday.txt'), already_ran=guard_report('wednesday')),
 dict(slug='toolbox-wednesday-pm', name='NFL toolbox report: Wednesday PM', primary_id='trig_01ViMcNtqQCAmcXKK9t4VYEc', cron='CRON_TZ=America/Los_Angeles 40 15 * * 3',
      failover_cron='CRON_TZ=America/Los_Angeles 10 16 * * 3', windows_job='NFL_Dashboard_Toolbox_WednesdayPM (Wed 3:00 PM)', prompt=tb('wednesday-pm', 'body-wednesday-pm.txt'), already_ran=guard_report('wednesday-pm')),
 dict(slug='toolbox-thursday', name='NFL toolbox report: Thursday', primary_id='trig_01FrYgiHttFeFoVAWCfAWD89', cron='CRON_TZ=America/Los_Angeles 10 15 * * 4',
      failover_cron='CRON_TZ=America/Los_Angeles 40 15 * * 4', windows_job='NFL_Dashboard_Toolbox_Thursday (Thu 2:30 PM)', prompt=tb('thursday', 'body-thursday.txt'), already_ran=guard_report('thursday')),
 dict(slug='toolbox-friday', name='NFL toolbox report: Friday', primary_id='trig_01ArDbozjsVJrJT6pYMbTFCj', cron='CRON_TZ=America/Los_Angeles 40 15 * * 5',
      failover_cron='CRON_TZ=America/Los_Angeles 10 16 * * 5', windows_job='NFL_Dashboard_Toolbox_Friday (Fri 3:00 PM)', prompt=tb('friday', 'body-friday.txt'), already_ran=guard_report('friday')),
 dict(slug='pickem-capture', name="Weekly pick'em pool capture", primary_id='trig_01EHz7Aqek1uuTRyceTLHLDY', cron='CRON_TZ=America/Los_Angeles 5 7 * * 2',
      failover_cron='CRON_TZ=America/Los_Angeles 35 7 * * 2', model='claude-opus-5-5', connectors=TB_CONN, push=True, email=False, requires_local_device=True, folders=[],
      windows_job='(none; this task drives the desktop browser pane itself)', prompt=P('pickem-capture.txt'),
      already_ran=("data/pickem/cbs-bukbuk-2026-wNN.json AND data/pickem/simplysportsware-duma2-2026-wNN.json both exist for week N and were modified within the last 3 hours, "
                   "OR `git -c core.fsmonitor=false log -3 --since='4 hours ago' --format=%s` shows a pick'em capture commit (the primary commits and pushes; a second run would create a conflicting commit)")),
 dict(slug='waiver-check', name='Weekly fantasy waiver results check', primary_id='trig_01Bd9zqWrPADW41XeG12q2E8', cron='CRON_TZ=America/Los_Angeles 0 5 * * 3',
      failover_cron='CRON_TZ=America/Los_Angeles 30 5 * * 3', model='claude-sonnet-5', connectors=['Claude_Code_Remote'], push=True, email=False, requires_local_device=True,
      folders=['E:\\dev', 'E:\\data'], windows_job='NFL Fantasy Waiver Sync (Wed 3:15 AM, refreshes the files this reads)', prompt=P('waiver-check.txt'),
      already_ran=("data/fantasy/.waiver-check-baseline.json was modified within the last 3 hours (the primary overwrites it in its last step; if it is fresh, a second run would diff the "
                   "rosters against themselves and wrongly report 'no changes')")),
 dict(slug='cfb2-ttu-miami-oneshot', name='Resolve TTU-Miami CFB-2 at final CFP report', primary_id='trig_019VJSBpQoKmCUiT9av3qwA7', cron=None,
      run_once_at='2026-12-19T15:05:00[America/Los_Angeles]', failover_run_once_at='2026-12-19T15:35:00[America/Los_Angeles]', model='(default)', connectors=[], push=True, email=False,
      requires_local_device=True, folders=['E:\\dev'], windows_job='(none)', prompt=P('cfb2-ttu-miami-oneshot.txt'),
      note='One-shot. The primary is bound to an existing chat session (it wakes that session); the failover is a standalone run. Kick 4:30 PM PT, so a 3:35 PM failover still leaves time.',
      already_ran='reports/cfb-bets/2026-12-18-19-cfb-proposals.md was modified after 3:00 PM PT today and records a CFB-2 resolution (or STATE.md has a 12/19 afternoon CFB-2 entry)'),
]
for t in T:  # toolbox defaults
    for k, v in dict(model='claude-opus-5-5', connectors=TB_CONN, push=True, email=False, requires_local_device=True, folders=[]).items(): t.setdefault(k, v)
GUARD = ('FAILOVER COPY. This is the backup copy of the scheduled task "{name}". The primary copy runs on the other Claude account 30 minutes earlier. '
         'Before anything else, check whether the primary already did this run: {already_ran}. If it did, end the run at once with the one line '
         '"Primary already ran - nothing to do" and do nothing else (no files, no commits, no notification). If it did not (the primary team is offline or out of usage), '
         'do the full task below exactly as written.\n\n---\n\n')
(H / 'full').mkdir(exist_ok=True)
for t in T:
    t['failover_prompt'] = GUARD.format(**t) + t['prompt']
    (H / 'full' / f"{t['slug']}.txt").write_text(t['prompt'] + '\n', encoding='utf-8')
    (H / 'full' / f"{t['slug']}.failover.txt").write_text(t['failover_prompt'] + '\n', encoding='utf-8')
(H / 'claude-scheduled-tasks.json').write_text(json.dumps(dict(schema='claude_scheduled_tasks_failover_v1', captured_at='2026-12-19T00:40:00-08:00',
    owner_note='Primary copies live on the Claude account that ran this capture (the prompts call it "Claude Team 2"). Failover copies go on the OTHER Claude account.',
    tasks=T), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(len(T), 'tasks;', sum(len(t['prompt']) for t in T), 'prompt chars')
