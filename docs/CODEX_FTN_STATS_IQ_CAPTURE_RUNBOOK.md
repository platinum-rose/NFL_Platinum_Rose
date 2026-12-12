# FTN Stats IQ weekly capture — runbook for Codex

Written 2026-11-20 by Claude from the Week 11 capture, which succeeded. Use it when the
`ftn-stats-iq-weekly-synthesis-context-latest.json` context has to be refreshed for a new week.
This is statistical context only. Nothing here is a betting recommendation.

## 0. Guardrails (non-negotiable)

- Work locally only. Do not place wagers or change sportsbook, account, ledger or Supabase data. No paid APIs. Do not publish, commit or push unless Andy asks.
- Never `git add -A`, reset or clean. The checkout is intentionally dirty. Add files by path only, if asked to commit at all.
- Never modify or delete existing FTN evidence folders (`data/research-intel/source-evidence/*-ftn-*`) or older context backups.
- FTN is browser-authenticated research. Only read and export. **Never type Andy's FTN password or touch account settings.** If the pages are gated, stop and ask Andy to sign in himself.
- Do not rebuild Master Intel, cards or recommendations as part of this task.
- Never fabricate or hand-edit a CSV. If a table cannot be exported, report it as missing with the exact reason.

## 1. When a capture is needed

Open `data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json` and its evidence folder's `capture-manifest.json`. A capture is needed when either of these holds:

- `intended_statistics_through_week` in the manifest is less than (prep week - 1). For example, a Week 12 build needs stats through Week 11, including MNF.
- `table_count` is not 36, `unmapped_record_count` is not 0, or the manifest's `validation.issues` is not empty.

FTN usually reflects MNF by Tuesday or Wednesday. A quick freshness check needs no sign-in: on the public page https://stats.ftnfantasy.com/stats/team-offense/overview, the GP column should equal each team's completed games.

## 2. Prerequisites

- Chrome with Andy signed in to stats.ftnfantasy.com. Signed in, the header shows "Open account menu" instead of "Log in". Signed out, only `team-offense/overview` and `team-defense/overview` export. Every other page shows a "Create an account / Sign in" overlay, and its export button reads "Export requires additional access".
- Your browser automation must drive **Andy's signed-in Chrome profile** (for example the Claude in Chrome / extension session, or Playwright attached to his existing profile over CDP). A fresh headless profile will be signed out.
- Downloads land in `C:\Users\andre\Downloads`.
- Repo: `E:\dev\projects\NFL_Dashboard`. Node is on the Windows PATH. Run the builder from Windows PowerShell so the provenance path is a real `E:\` path.

## 3. The 39 required tables

The base URL is `https://stats.ftnfantasy.com/stats/<category>/<subpage>`. The default filters must stay as they are: season = current year, REG, and no week, team, opponent or position filter. Exported filename: `stats-iq-<category>-<subpage>.csv`.

| Category | Subpages |
|---|---|
| passing | overview, efficiency, analytics, pressure, air-yards |
| rushing | overview, efficiency, analytics, usage |
| receiving | overview, efficiency, analytics, usage, air-yards |
| coverage | overview, analytics, air-yards |
| pass-rush | overview, analytics |
| rush-defense | overview, efficiency, defensive-personnel |
| pass-protection | overview, analytics |
| team-offense | overview, efficiency, tempo, passing-analytics, rushing-analytics, tendencies, pass-protection |
| team-defense | overview, efficiency, passing-analytics, rush-analytics, pass-rush, coverage |
| receiving (added 2026-11-24) | coverage-types, coverage-quality |

This list is the same as `REQUIRED_EXPORTS` in `scripts/build-ftn-stats-weekly-context.js`. If the two ever differ, the script is authoritative.

## 3b. Export format changed (2026-11-24)

FTN now exports `ftn_<category>_<subpage>_2026_REG.csv` with `RANK,NAME,POS,TEAM` and group-prefixed columns (team tables put the team in NAME). Convert before validating or building:
`python3 scripts/normalize-ftn-export.py <download_or_intake_dir> data/research-intel/source-evidence/<date>-ftn-stats-iq` (writes canonical `stats-iq-*.csv`, keeps raw copies in `raw/`, preserves mtimes). DVOA/DYAR columns export empty (premium); nothing depends on them. In a session without access to Downloads, Andy runs the export in the Claude in Chrome side panel and drops the files in `data/intake-drop/`.

## 4. Export procedure

Record the start time first (`Get-Date`). You need it later to pick out this run's downloads.

For each of the 36 URLs:

1. Navigate to the page.
2. Wait until the table has rendered, then click the export button. Run this in the page context; it waits up to about 30 s:

```js
let out = 'TIMEOUT ' + location.pathname;
for (let i = 0; i < 60; i++) {
  const b = [...document.querySelectorAll('button')].find(x => x.getAttribute('aria-label') === 'Download CSV');
  const n = document.querySelectorAll('[role=row]').length;
  if (b && !b.disabled && n > 1) { await new Promise(r => setTimeout(r, 1000)); b.click(); out = location.pathname + ' clicked rows=' + n; break; }
  await new Promise(r => setTimeout(r, 500));
}
await new Promise(r => setTimeout(r, 1500));
out;
```

3. Treat `TIMEOUT` as a failure for that table. Retry it once, then stop and report it.

Lessons from the 11/20 run:

- Use **top-level `await`** (as above). Wrapping the loop in an async IIFE returns a pending promise straight away. The runner then navigates before the click, and nothing downloads.
- The table is a div grid. Use `[role=row]`; `tbody tr` matches nothing.
- The page shows only about 10–20 rows (it has a "Load More" button), but the CSV export contains the **full** table: 32 teams, or every qualifying player. Do not click Load More.
- Exporting all 36 tables takes about 6 minutes at 4–5 s per page.

## 5. Collect the downloads into a new dated evidence folder

Chrome adds ` (1)`, ` (2)` and so on when an older file of the same name is already in Downloads. **Do not move or delete the older files in Downloads.** For each table, take the newest copy written after the start time, and save it under its canonical name. Keep its original timestamp: the builder infers the week from file modification times.

```powershell
$start = [datetime]'YYYY-MM-DD HH:MM'   # local time you began exporting
$dst = 'E:\dev\projects\NFL_Dashboard\data\research-intel\source-evidence\YYYY-MM-DD-ftn-stats-iq'
if (Test-Path $dst) { throw "exists: $dst (pick a new suffix, never overwrite evidence)" }
New-Item -ItemType Directory $dst | Out-Null
$files  = Get-ChildItem C:\Users\andre\Downloads -Filter 'stats-iq-*.csv' | Where-Object { $_.LastWriteTime -gt $start }
$groups = $files | Group-Object { $_.BaseName -replace ' \(\d+\)$','' }
$log = foreach ($g in $groups) {
  $f = $g.Group | Sort-Object LastWriteTime | Select-Object -Last 1
  $t = Join-Path $dst ($g.Name + '.csv')
  Copy-Item $f.FullName $t; (Get-Item $t).LastWriteTime = $f.LastWriteTime
  [pscustomobject]@{ table=$g.Name; source=$f.FullName; copies=$g.Count; mtime=$f.LastWriteTime.ToUniversalTime().ToString('o'); bytes=$f.Length }
}
$log | ConvertTo-Json | Set-Content (Join-Path $dst 'download-collection-log.json') -Encoding utf8
"collected=$($groups.Count)"   # must be 36
```

Set `$start` to after any signed-out test exports, so that those are excluded.

## 6. Validate before building

Run the validator below from the repo root with Python 3. Arguments: the new folder, the previous good capture folder, and the last completed week. It writes `coverage-validation.json` into the new folder.

```python
# usage: python ftn_validate.py <new_dir> <prior_dir> <through_week>
import csv, json, hashlib, os, sys, collections, datetime
new, old, wk = sys.argv[1], sys.argv[2], int(sys.argv[3])
sched = json.load(open('public/schedule.json'))
gp = collections.Counter(); notpost = []
for g in sched:
    if g['week'] <= wk:
        if g['status'] == 'post': gp[g['visitor']] += 1; gp[g['home']] += 1
        else: notpost.append(g['game_id'])
name2ab = {}
for g in sched: name2ab[g['visitorName']] = g['visitor']; name2ab[g['homeName']] = g['home']
specs = json.load(open(os.path.join(old, 'capture-manifest.json')))['required_specs']
tables, tot, issues = [], 0, []
for s in specs:
    fn = 'stats-iq-' + s.replace('/', '-') + '.csv'; p = os.path.join(new, fn)
    if not os.path.exists(p): issues.append('MISSING ' + fn); continue
    raw = open(p, 'rb').read(); rows = list(csv.reader(raw.decode('utf-8-sig').splitlines()))
    hdr, body = rows[0], rows[1:]
    oldp = os.path.join(old, fn); oldraw = open(oldp, 'rb').read() if os.path.exists(oldp) else b''
    oldhdr = next(csv.reader(oldraw.decode('utf-8-sig').splitlines())) if oldraw else None
    ti = hdr.index('Team') if 'Team' in hdr else None
    teams = {r[ti] for r in body if ti is not None and len(r) > ti}
    unm = sorted(t for t in teams if t and t not in name2ab and '/' not in t)
    mal = sum(1 for r in body if len(r) != len(hdr))
    mism = []
    if s.startswith('team-'):
        gi = hdr.index('GP')
        mism = [(name2ab.get(r[ti], r[ti]), r[gi], gp.get(name2ab.get(r[ti]))) for r in body if str(gp.get(name2ab.get(r[ti]))) != r[gi]]
    tables.append(dict(spec=s, file=fn, sha256=hashlib.sha256(raw).hexdigest(), row_count=len(body), headers=hdr,
        malformed_rows=mal, schema_matches_prior=(hdr == oldhdr), identical_to_prior=(raw == oldraw),
        teams_present=len(teams), unrecognized_team_values=unm, team_gp_mismatches=mism))
    tot += len(body)
    if not body: issues.append('EMPTY ' + fn)
    if mal: issues.append(f'MALFORMED {fn} {mal}')
    if hdr != oldhdr: issues.append('SCHEMA_CHANGED ' + fn)
    if raw == oldraw: issues.append('IDENTICAL_TO_PRIOR ' + fn)
    if unm: issues.append(f'UNMAPPED_TEAMS {fn} {unm}')
    if mism: issues.append(f'GP_MISMATCH {fn} {mism}')
out = dict(checked_at=datetime.datetime.utcnow().isoformat() + 'Z', through_week=wk, table_count=len(tables),
    required=len(specs), record_count=tot, schedule_games_not_final=notpost, completed_gp_by_team=dict(sorted(gp.items())),
    issues=issues, tables=tables)
json.dump(out, open(os.path.join(new, 'coverage-validation.json'), 'w'), indent=1)
print('tables', len(tables), 'rows', tot, 'not_final', notpost); print('issues', issues)
```

Pass criteria: 36 tables, `issues == []`, and `schedule_games_not_final == []`.

- **GP mismatch, check the schedule first.** `public/schedule.json` can be stale. On 11/20 it was dated 11/17 and still listed Thursday's game as `pre`. If FTN GP is one higher than the schedule for exactly the teams that played a later game (for example a Week N+1 TNF), FTN has ingested that game. Report it. Do not silently accept it.
- **GP one lower** means FTN has not finished ingesting the week (for example MNF is missing). Wait and re-export. Do not build.
- **`IDENTICAL_TO_PRIOR`** on a table usually means FTN had not updated yet, or the browser served a cached file.
- **30–31 teams on passing and rushing is normal.** Those tables only list qualifying players. All team tables must show 32.

## 7. Write the capture manifest

Put a `capture-manifest.json` in the new folder, with the same schema as `data/research-intel/source-evidence/2026-11-20-ftn-stats-iq/capture-manifest.json` (`ftn_stats_iq_browser_capture_v1`). Set:

- `preparation_week` and `intended_statistics_through_week`
- `captured_by` (which agent and browser, and when Andy signed in)
- the start and end capture times
- `statistics_coverage_status`, noting any later-week game that FTN does not yet include
- the `validation` block, copied from step 6
- a per-table entry with `spec`, `source_url`, `file`, `sha256`, `row_count`, `headers`, `browser_download_path` and `visible_filters`

The next run's validator reads `required_specs` from this manifest.

## 8. Rebuild the canonical context

From Windows PowerShell in the repo root:

```powershell
Copy-Item data\research-intel\review\ftn-stats-iq-weekly-synthesis-context-latest.json `
          data\research-intel\review\ftn-stats-iq-weekly-synthesis-context-latest.json.bak-codex-YYYYMMDD-pre-wNN
node scripts/build-ftn-stats-weekly-context.js --week NN --input-dir data/research-intel/source-evidence/YYYY-MM-DD-ftn-stats-iq 2>&1 |
  Tee-Object data\research-intel\source-evidence\YYYY-MM-DD-ftn-stats-iq\build-context-log.txt
```

- `--week NN` is the **prep** week (the week being bet), not the stats-through week.
- The builder takes the week from the newest CSV's modification time. It refuses with "FTN export capture is Week X, but --week NN was requested" if the files are old. That error means the exports are stale. Re-export; do not touch file timestamps.
- Expected output: `FTN weekly context: 36 tables, ~4,700 rows, 32 mapped teams.`

## 9. Post-build checks

In the rebuilt context, confirm all of the following:

- `week == NN`, `season_type == 'REG'`, `table_count == required_table_count == 36`, and `unmapped_record_count == 0`.
- `input_directory` points at the new evidence folder.
- `team_context` has 32 teams.
- Every `tables[].sha256` matches the manifest.

## 10. Report back

Report each of these:

- whether the evidence was fresh before the capture
- the capture tool used
- the raw evidence folder
- tables, rows and coverage result
- the canonical context path and `generated_at`
- any missing or blocked tables, with the exact reason
- the files changed locally

## Reference: last good run (Week 11 prep, 2026-11-20)

- Folder `data/research-intel/source-evidence/2026-11-20-ftn-stats-iq/`: 36/36 tables, 4,726 rows, 0 unmapped, 0 malformed. Team GP matched the schedule through Week 10 for all 32 teams.
- Exports ran 21:34:30Z to 21:40:00Z. The context was generated at 2026-11-20T21:41:03Z.
- The Week 11 TNF game (IND@HOU) was not yet in FTN at capture time.
