#!/usr/bin/env python3
"""Refresh the 2026 nflverse play files and the charting copy that the team analytics builder reads.

  python scripts/intel/refresh_nflverse_plays.py --week 15              # download, check, install
  python scripts/intel/refresh_nflverse_plays.py --week 15 --no-fetch   # rebuild the charting copy from data/nflverse/<season>/

1. Public nflverse releases (play-by-play, snap counts, FTN charting) -> scratch/nflverse-plays/ -> data/nflverse/<season>/.
   A file is installed only if its columns are intact and no earlier week lost a game or more than 2% of its rows.
2. data/vault-seed/nflverse/ftn_charting.csv + pbp_team_join.csv: the <season> rows are replaced (nflverse revises charting);
   other seasons are copied through unchanged. build-team-analytics-snapshots.js joins these two for motion / play-action /
   no-huddle. The join holds run and pass plays only for <season>: with kicks, punts and penalties in it, the league motion
   rate read 46% instead of 58% (older seasons in the file still hold every play, so do not compare rates across them). Before 2026-12-22 nothing refreshed them in-season, so every 2026 value was null.
The previous version of each file is kept as <file>.bak-weekly (one rolling copy).
Exit: 0 installed (a missing latest-week game is a WARN: FTN charts MNF late), 1 nothing usable or a check failed."""
import argparse, collections, csv, gzip, io, os, shutil, sys, urllib.request
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)
csv.field_size_limit(2**31 - 1)
BASE = 'https://github.com/nflverse/nflverse-data/releases/download'
SEED = 'data/vault-seed/nflverse'
JOIN_FIELDS = ['game_id', 'play_id', 'posteam', 'defteam', 'season', 'week']

def files(season):
    return {'pbp': (f'pbp/play_by_play_{season}.csv.gz', 'game_id'),
            'snaps': (f'snap_counts/snap_counts_{season}.csv', 'game_id'),
            'charting': (f'ftn_charting/ftn_charting_{season}.csv', 'nflverse_game_id')}

def opened(p):
    return io.TextIOWrapper(gzip.open(p), encoding='utf-8', newline='') if p.endswith('.gz') else open(p, encoding='utf-8', newline='')

def profile(p, game_key):
    with opened(p) as f:
        rd = csv.reader(f); head = next(rd); g, w = head.index(game_key), head.index('week')
        games, rows = collections.defaultdict(set), collections.Counter()
        for r in rd:
            if len(r) != len(head): raise ValueError(f'{p}: broken row (truncated download?)')
            games[int(r[w])].add(r[g]); rows[int(r[w])] += 1
    return head, {k: len(v) for k, v in games.items()}, rows

def problems(old, new):
    """Reasons not to replace old with new; [] = safe. Each is (columns, games by week, rows by week)."""
    out = [f'columns missing: {sorted(set(old[0]) - set(new[0]))}'] if set(old[0]) - set(new[0]) else []
    out += [f'week {w}: {old[1][w]} -> {new[1].get(w, 0)} games' for w in sorted(old[1]) if new[1].get(w, 0) < old[1][w]]
    out += [f'week {w}: {old[2][w]} -> {new[2][w]} rows' for w in sorted(old[2]) if new[2][w] < old[2][w] * 0.98]
    return out

def install(src, dst):
    if os.path.exists(dst): shutil.copy2(dst, dst + '.bak-weekly')
    os.replace(src, dst)

def replace_season(dst, season, season_rows, fields):
    """Copy dst without its <season> rows, then append season_rows. Returns (kept, added)."""
    tmp = dst + '.tmp'; kept = added = 0
    with open(dst, encoding='utf-8', newline='') as f, open(tmp, 'w', encoding='utf-8', newline='') as o:
        rd = csv.reader(f); head = next(rd); s = head.index('season')
        if head != fields: raise ValueError(f'{dst}: unexpected columns')
        w = csv.writer(o, lineterminator='\n'); w.writerow(head)
        for r in rd:
            if r[s] != str(season): w.writerow(r); kept += 1
        for r in season_rows: w.writerow([r[k] for k in fields]); added += 1
    if not added: os.remove(tmp); raise ValueError(f'{dst}: no {season} rows to add')
    install(tmp, dst); return kept, added

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--week', type=int, required=True)
    ap.add_argument('--season', type=int, default=2026); ap.add_argument('--no-fetch', action='store_true')
    a = ap.parse_args(); live = f'data/nflverse/{a.season}'; work = 'scratch/nflverse-plays'
    os.makedirs(work, exist_ok=True); os.makedirs(live, exist_ok=True); bad = 0
    for name, (rel, key) in files(a.season).items():
        dst = f'{live}/{os.path.basename(rel)}'
        try:
            if not a.no_fetch:
                tmp = f'{work}/{os.path.basename(rel)}'
                with urllib.request.urlopen(f'{BASE}/{rel}', timeout=120) as r, open(tmp, 'wb') as o: shutil.copyfileobj(r, o)
                new = profile(tmp, key); why = problems(profile(dst, key), new) if os.path.exists(dst) else []
                if why: raise ValueError('kept the old file; ' + '; '.join(why[:4]))
                install(tmp, dst)
            print(f'  {name}: week {a.week} games = {profile(dst, key)[1].get(a.week, 0)}')
        except (OSError, ValueError, EOFError) as e:
            bad += 1; print(f'  WARN {name}: {e}')
    chart, pbp = (f'{live}/{os.path.basename(files(a.season)[k][0])}' for k in ('charting', 'pbp'))
    try:
        with opened(chart) as f:
            rd = csv.DictReader(f); print('  ftn_charting.csv: kept %d, %d season rows' % replace_season(f'{SEED}/ftn_charting.csv', a.season, rd, list(rd.fieldnames)))
        with opened(pbp) as f:
            print('  pbp_team_join.csv: kept %d, %d season rows' % replace_season(f'{SEED}/pbp_team_join.csv', a.season, (r for r in csv.DictReader(f) if r['play_type'] in ('pass', 'run')), JOIN_FIELDS))
    except (OSError, ValueError, KeyError) as e:
        bad += 1; print(f'  WARN charting copy not updated: {e}')
    missing = profile(pbp, 'game_id')[1].get(a.week, 0) - profile(chart, 'nflverse_game_id')[1].get(a.week, 0) if os.path.exists(pbp) and os.path.exists(chart) else 0
    if missing > 0: print(f'  WARN charting is missing {missing} week {a.week} game(s) (usually MNF); re-run later in the week')
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main()
