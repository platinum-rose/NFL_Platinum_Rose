#!/usr/bin/env python3
"""Week line-movement tracker: every game-line snapshot we already capture for week N, in time order, one table.
Sources (whatever exists): Action Network openers (data/odds/actionnetwork-openers-2026-wNN.json), DK via ESPN snapshots
(reports/intel/wNN-model/dk-lines-*.json, public/schedule.json), BetOnline raw captures
(data/generated/props/betonline-live-*-weekN*.raw.txt; EVENT blocks -> Spread/Moneyline/Total, kept even when the props
gate fails), Bookmaker game lines (data/generated/props/bookmaker-gamelines-*-weekN.raw.txt).
Writes data/odds/line-movement/2026-wNN.json (all snapshots) and 2026-wNN.md (home spread + total per source/time).
usage: python3 scripts/odds/line_movement.py --week 13"""
import argparse, glob, json, os, re, datetime
ap = argparse.ArgumentParser(); ap.add_argument('--week', type=int, required=True); a = ap.parse_args(); W = a.week
NAME = {'Arizona Cardinals': 'ARI', 'Atlanta Falcons': 'ATL', 'Baltimore Ravens': 'BAL', 'Buffalo Bills': 'BUF', 'Carolina Panthers': 'CAR', 'Chicago Bears': 'CHI',
        'Cincinnati Bengals': 'CIN', 'Cleveland Browns': 'CLE', 'Dallas Cowboys': 'DAL', 'Denver Broncos': 'DEN', 'Detroit Lions': 'DET', 'Green Bay Packers': 'GB',
        'Houston Texans': 'HOU', 'Indianapolis Colts': 'IND', 'Jacksonville Jaguars': 'JAX', 'Kansas City Chiefs': 'KC', 'Las Vegas Raiders': 'LV',
        'Los Angeles Chargers': 'LAC', 'Los Angeles Rams': 'LAR', 'Miami Dolphins': 'MIA', 'Minnesota Vikings': 'MIN', 'New England Patriots': 'NE',
        'New Orleans Saints': 'NO', 'New York Giants': 'NYG', 'New York Jets': 'NYJ', 'Philadelphia Eagles': 'PHI', 'Pittsburgh Steelers': 'PIT',
        'San Francisco 49ers': 'SF', 'Seattle Seahawks': 'SEA', 'Tampa Bay Buccaneers': 'TB', 'Tennessee Titans': 'TEN', 'Washington Commanders': 'WAS'}
FIX = {'WSH': 'WAS', 'LA': 'LAR'}; fx = lambda t: FIX.get(t, t)
def gid(aw, hm): return f'{fx(aw)}@{fx(hm)}'
def num(s):
    s = s.strip().replace('½', '.5')
    if s.upper() in ('PK', 'EV', 'EVEN'): return 0.0 if s.upper() == 'PK' else 100.0
    return float(s)
snaps = []  # {source, at (UTC iso), games{gid:{home_line,total,...}}}
p = f'data/odds/actionnetwork-openers-2026-w{W}.json'
if os.path.exists(p):
    d = json.load(open(p)); g = {}
    for k, v in (d.get('games') or {k: v for k, v in d.items() if '@' in k}).items():
        aw, hm = k.split('@'); g[gid(aw, hm)] = dict(home_line=v['sp'].get(hm), total=v.get('tot'), ml_home=(v.get('ml') or {}).get(hm), ml_away=(v.get('ml') or {}).get(aw))
    snaps.append(dict(source='AN open', at=d.get('cutoff_utc'), file=p, games=g))
for p in sorted(glob.glob(f'reports/intel/w{W}-model/dk-lines-*.json')):
    d = json.load(open(p)); snaps.append(dict(source='DK', at=d['captured_at'], file=p, games={gid(*k.split('@')): dict(home_line=v['line'], total=v['total']) for k, v in d['games'].items()}))
sched = [x for x in json.load(open('public/schedule.json', encoding='utf-8')) if x['week'] == W and x.get('spread') is not None]
if sched:
    snaps.append(dict(source='DK', at=sched[0].get('odds_fetched_at'), file='public/schedule.json', games={gid(x['visitor'], x['home']): dict(home_line=x['spread'], total=x['total']) for x in sched}))
for p in sorted(glob.glob(f'data/generated/props/betonline-live-*-week{W}*.raw.txt')):
    L = open(p, encoding='utf-8').read().split('\n'); g = {}; at = None; i = 0
    while i < len(L):
        if L[i].startswith('EVENT|'):
            f = L[i].split('|'); at = at or f[3]; aw, hm = [NAME.get(x.strip()) for x in f[1].split(' @ ')]
            j = i + 1
            while j < len(L) and not L[j].startswith('EVENT|') and L[j].strip() != 'Game Period': j += 1
            t = [x.strip() for x in L[j:j + 60] if x.strip()]
            try:
                k = t.index('Total') + 1  # away name, spread, price, ML, O tot, price, home name, spread, price, ML, U tot, price
                a_, h_ = t[k:k + 6], t[k + 6:k + 12]
                if aw and hm and a_[4].startswith('O ') and h_[4].startswith('U '):
                    g[gid(aw, hm)] = dict(home_line=num(h_[1]), home_spread_odds=num(h_[2]), away_spread_odds=num(a_[2]), ml_home=num(h_[3]), ml_away=num(a_[3]),
                                         total=num(a_[4][2:]), over_odds=num(a_[5]), under_odds=num(h_[5]))
            except (ValueError, IndexError): pass
            i = j
        else: i += 1
    if g: snaps.append(dict(source='BOL', at=at, file=p, games=g))
for p in sorted(glob.glob(f'data/generated/props/bookmaker-gamelines-*-week{W}.raw.txt')):
    g = {}
    for l in open(p, encoding='utf-8'):
        m = re.match(r'^([A-Z]{2,3})@([A-Z]{2,3}) \S+ \S+ \S+ \| \S+ ([+-]?[\d.]+) \S+ \| o([\d.]+)', l.strip())
        if m: g[gid(m.group(1), m.group(2))] = dict(home_line=float(m.group(3)), total=float(m.group(4)))
    if g:
        md = re.search(r'(\d{4}-\d{2}-\d{2})', p).group(1)
        snaps.append(dict(source='BKR', at=datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc).isoformat(timespec='seconds'), file=p, date=md, games=g))
# Capture files get overwritten (e.g. BOL pregate raw keeps one name per day), so keep every snapshot recorded by earlier runs.
OUTJ = f'data/odds/line-movement/2026-w{W}.json'
if os.path.exists(OUTJ):
    seen = {(s['source'], s['at']) for s in snaps}
    snaps += [s for s in json.load(open(OUTJ))['snapshots'] if (s['source'], s['at']) not in seen]
snaps.sort(key=lambda s: s['at'] or '')
os.makedirs('data/odds/line-movement', exist_ok=True)
json.dump(dict(week=W, built_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), snapshots=snaps), open(f'data/odds/line-movement/2026-w{W}.json', 'w'), indent=1)
PT = datetime.timezone(datetime.timedelta(hours=-8))
def lab(s):
    t = datetime.datetime.fromisoformat(s['at'].replace('Z', '+00:00')).astimezone(PT); return f"{s['source']} {t:%a %-I:%M%p}".replace('AM', 'a').replace('PM', 'p')
games = []
for s in snaps:
    for k in s['games']:
        if k not in games: games.append(k)
def cell(v, key):
    x = v.get(key) if v else None
    return '' if x is None else (f'{x:+g}' if key == 'home_line' else f'{x:g}')
out = [f'# W{W} line movement (home spread / total), built {datetime.datetime.now(PT):%a %m/%d %-I:%M %p} PT', '',
       'Spread is the HOME line. Δ = latest snapshot minus the first one that has the game. Sources in time order.', '',
       '| Game | ' + ' | '.join(lab(s) for s in snaps) + ' | Δ spread | Δ total |', '|---|' + '---|' * (len(snaps) + 2)]
for k in games:
    have = [s['games'][k] for s in snaps if k in s['games']]
    ds = have[-1]['home_line'] - have[0]['home_line'] if len(have) > 1 and have[0].get('home_line') is not None else 0
    dt = have[-1]['total'] - have[0]['total'] if len(have) > 1 and have[0].get('total') is not None else 0
    out.append(f'| {k} | ' + ' | '.join(f"{cell(s['games'].get(k), 'home_line')} / {cell(s['games'].get(k), 'total')}" if k in s['games'] else '' for s in snaps)
               + f" | {'**' if abs(ds) >= 1 else ''}{ds:+g}{'**' if abs(ds) >= 1 else ''} | {'**' if abs(dt) >= 1.5 else ''}{dt:+g}{'**' if abs(dt) >= 1.5 else ''} |")
open(f'data/odds/line-movement/2026-w{W}.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(snaps), 'snapshots:', ', '.join(f"{lab(s)}={len(s['games'])}" for s in snaps))
