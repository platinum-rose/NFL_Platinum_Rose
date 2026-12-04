"""M2 step 1b: cross-check ESPN games vs public/schedule.json and nflverse games csv; rebuild standings from results and compare to ESPN standings.
Out: m2/schedule-check.md"""
import json, os, collections
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.dirname(os.path.dirname(os.path.dirname(H)))
E = json.load(open(os.path.join(H, 'm2/games-2026.json')))['games']
S = json.load(open(os.path.join(R, 'public/schedule.json')))
import csv
NV = [r for r in csv.DictReader(open(os.path.join(R, 'data/nflverse/games/games-2026-12-02.csv'))) if r['season'] == '2026' and r['game_type'] == 'REG']
fx = lambda t: {'LA': 'LAR', 'WSH': 'WAS'}.get(t, t)
key = lambda w, a, h: (int(w), fx(a), fx(h))
e = {key(g['week'], g['away'], g['home']): g for g in E}
s = {key(g['week'], g['visitor'], g['home']): g for g in S}
n = {key(r['week'], r['away_team'], r['home_team']): r for r in NV}
L = ['# M2 schedule & standings cross-check', f'ESPN games: {len(e)}; public/schedule.json: {len(s)}; nflverse games csv (2026-12-02): {len(n)}', '']
for nm, other in (('public/schedule.json', s), ('nflverse', n)):
    miss = sorted(set(e) - set(other)); extra = sorted(set(other) - set(e))
    L.append(f'- ESPN vs {nm}: missing in {nm} {len(miss)} {miss[:10]}; extra in {nm} {len(extra)} {extra[:10]}')
# scores
bad = []
for k, g in e.items():
    if g['completed'] and k in s and s[k]['status'] == 'post':
        if (s[k]['visitorScore'], s[k]['homeScore']) != (g['away_score'], g['home_score']): bad.append((k, g['away_score'], g['home_score'], s[k]['visitorScore'], s[k]['homeScore']))
    if g['completed'] and k in s and s[k]['status'] != 'post': bad.append((k, 'ESPN final, schedule.json status=' + s[k]['status']))
L.append(f'- Score/status mismatches ESPN vs schedule.json: {len(bad)}'); L += [f'  - {b}' for b in bad[:20]]
# standings
rec = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
for g in E:
    if not g['completed']: continue
    a, h, sa, sh = g['away'], g['home'], g['away_score'], g['home_score']
    for t, pf, pa in ((a, sa, sh), (h, sh, sa)):
        r = rec[t]; r[3] += pf; r[4] += pa; r[0 if pf > pa else 1 if pf < pa else 2] += 1
st = json.load(open(os.path.join(H, 'm2/raw/standings.json'))); mm = []
for c in st['children']:
    for en in c['standings']['entries']:
        t = fx(en['team']['abbreviation']); v = {x['name']: x.get('value') for x in en['stats']}
        esp = [int(v['wins']), int(v['losses']), int(v['ties']), int(v['pointsFor']), int(v['pointsAgainst'])]
        if esp != rec[t]: mm.append((t, esp, rec[t]))
L.append(f'- Standings rebuilt from ESPN results vs ESPN standings feed (W-L-T-PF-PA): {32 - len(mm)}/32 match'); L += [f'  - {m}' for m in mm]
L.append(''); L.append('Remaining games by week (ESPN): ' + ', '.join(f"W{w}:{sum(1 for g in E if g['week']==w and not g['completed'])}" for w in range(13, 19)))
open(os.path.join(H, 'm2/schedule-check.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
