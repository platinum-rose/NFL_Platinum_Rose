"""M2 steps 4-6 report: aggregate sim chunks -> odds table, leverage, public-odds gaps, buckets, bubble paths.
Usage (repo root): python3 reports/futures/endgame-2026/scripts/m2_analyze.py [chunk seeds...]  (default 1 2 3 4)
Out: m2/playoff-odds-2026-12-08.json, m2/PLAYOFF-ODDS.md"""
import os, sys, json, numpy as np, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tiebreakers import TEAMS, IDX, DIV_OF, CONF_OF
H = os.path.join(os.getcwd(), 'reports/futures/endgame-2026'); M2 = os.path.join(H, 'm2')
seeds_ = sys.argv[1:] or ['1', '2', '3', '4']
Z = [np.load(os.path.join(M2, f'sim/chunk-{s}.npz')) for s in seeds_]
S = np.concatenate([z['seeds'] for z in Z]); D = np.concatenate([z['divw'] for z in Z]); HS = np.concatenate([z['home_sign'] for z in Z])
N = len(S); PO = S > 0
P = json.load(open(os.path.join(M2, 'game-probs.json'))); GP = P['games']
st = json.load(open(os.path.join(M2, 'raw/standings.json')))
REC = {}
for c in st['children']:
    for e in c['standings']['entries']:
        v = {x['name']: x.get('displayValue') for x in e['stats']}; t = {'WSH': 'WAS'}.get(e['team']['abbreviation'], e['team']['abbreviation']); REC[t] = v['overall']
FPI = json.load(open(os.path.join(M2, 'raw/espn-fpi-2026-12-03.json')))['teams']
KM = json.load(open(os.path.join(M2, 'raw/kalshi-markets.json')))['markets']
kal = lambda s, t: next(((m['yes_bid'] + m['yes_ask']) / 2 for m in KM[s] if m['ticker'].split('-')[-1] in (t, {'JAX': 'JAC'}.get(t, t)) and m['yes_bid'] is not None), None)
POS = json.load(open(os.path.join(H, 'positions-reconciled.json')))['positions']
NICK = {'ARI': 'Cardinals', 'ATL': 'Falcons', 'BAL': 'Ravens', 'BUF': 'Bills', 'CAR': 'Panthers', 'CHI': 'Bears', 'CIN': 'Bengals', 'CLE': 'Browns', 'DAL': 'Cowboys',
        'DEN': 'Broncos', 'DET': 'Lions', 'GB': 'Packers', 'HOU': 'Texans', 'IND': 'Colts', 'JAX': 'Jaguars', 'KC': 'Chiefs', 'LV': 'Raiders', 'LAC': 'Chargers',
        'LAR': 'Rams', 'MIA': 'Dolphins', 'MIN': 'Vikings', 'NE': 'Patriots', 'NO': 'Saints', 'NYG': 'Giants', 'NYJ': 'Jets', 'PHI': 'Eagles', 'PIT': 'Steelers',
        'SF': '49ers', 'SEA': 'Seahawks', 'TB': 'Buccaneers', 'TEN': 'Titans', 'WAS': 'Commanders'}
expo = collections.Counter()
for p in POS:
    if p['status'] != 'open': continue
    for t, n in NICK.items():
        if n in p['selection'] or (p['market'] == 'superbowl_matchup' and t == 'CHI' and 'Chicago' in p['selection']) or (t == 'BUF' and 'Buffalo' in p['selection']): expo[t] += 1
rows = {}
for t in TEAMS:
    i = IDX[t]; r = dict(team=t, conf=CONF_OF[i], div=DIV_OF[i], record=REC[t], p_playoffs=PO[:, i].mean(), p_div=D[:, i].mean(), p_seed1=(S[:, i] == 1).mean(),
                         p_seed={k: (S[:, i] == k).mean() for k in range(1, 8)}, fpi_playoffs=FPI[t][0] / 100, fpi_div=FPI[t][1] / 100,
                         kalshi_playoffs=(kal('KXNFLPLAYOFF', t) or 0) / 100, kalshi_div=(kal('KXNFL' + DIV_OF[i].replace(' ', '').upper(), t) or 0) / 100,
                         positions=expo[t])
    p = r['p_playoffs']
    r['bucket'] = 'SAFE' if p >= 0.90 else 'BUBBLE' if p >= 0.20 else 'LONGSHOT' if p >= 0.01 else 'DEAD'
    r['gaps'] = [f'{lab} {100 * (p - x):+.1f}' for lab, x in (('FPI', r['fpi_playoffs']), ('Kalshi', r['kalshi_playoffs'])) if abs(p - x) > 0.08]
    r['gaps'] += [f'div vs {lab} {100 * (r["p_div"] - x):+.1f}' for lab, x in (('FPI', r['fpi_div']), ('Kalshi', r['kalshi_div'])) if abs(r['p_div'] - x) > 0.08]
    rows[t] = r
# leverage
lev = []; cond = {}
for k, g in enumerate(GP):
    hw, aw = HS[:, k] > 0, HS[:, k] < 0
    d = PO[hw].mean(0) - PO[aw].mean(0); dd = D[hw].mean(0) - D[aw].mean(0); d1 = (S[hw] == 1).mean(0) - (S[aw] == 1).mean(0)
    cond[k] = (d, dd, d1)
    top = sorted(range(32), key=lambda i: -abs(d[i]))[:3]
    lev.append(dict(week=g['week'], game=f"{g['away']}@{g['home']}", p_home=g['p_home'], swing_spots=round(float(np.abs(d).sum() / 2), 3),
                    swing_div=round(float(np.abs(dd).sum() / 2), 3), swing_seed1=round(float(np.abs(d1).sum() / 2), 3),
                    top=[(TEAMS[i], round(float(d[i]) * 100, 1)) for i in top]))
lev_sorted = sorted(lev, key=lambda x: -x['swing_spots'])
# bubble paths
def team_games(t): return [(k, g) for k, g in enumerate(GP) if t in (g['away'], g['home'])]
bub = {}
for t, r in rows.items():
    if r['bucket'] not in ('BUBBLE', 'LONGSHOT') and not (r['bucket'] == 'SAFE' and r['p_playoffs'] < 0.97): continue
    i = IDX[t]; own = []; wins = np.zeros(N, int)
    for k, g in team_games(t):
        sgn = HS[:, k] * (1 if g['home'] == t else -1); won = sgn > 0; wins += won
        pw = won.mean(); po_w = PO[won, i].mean() if won.any() else float('nan'); po_l = PO[sgn < 0, i].mean() if (sgn < 0).any() else float('nan')
        own.append(dict(week=g['week'], game=f"{g['away']}@{g['home']}", p_win=round(float(pw), 3), po_if_win=round(float(po_w), 3), po_if_loss=round(float(po_l), 3),
                        must_win=bool(po_l < 0.5 * r['p_playoffs'] or po_l < 0.15)))
    by_w = {int(w): (round(float(PO[wins == w, i].mean()), 3), int((wins == w).sum())) for w in np.unique(wins)}
    help_ = collections.defaultdict(list)
    for k, g in enumerate(GP):
        if t in (g['away'], g['home']): continue
        dlt = cond[k][0][i]
        if abs(dlt) >= 0.02: help_[g['week']].append((g['away'] + '@' + g['home'], g['home'] if dlt > 0 else g['away'], round(float(abs(dlt)) * 100, 1)))
    bub[t] = dict(own=own, po_by_remaining_wins=by_w, outside_help={w: sorted(v, key=lambda x: -x[2])[:3] for w, v in sorted(help_.items())})
out = dict(n_sims=int(N), chunks=seeds_, generated='2026-12-08 (PT) after W13 MNF, before W14 TNF (Claude Team 2 lane 2)', rows=rows, leverage=lev_sorted, bubble=bub, probs_meta=P['meta'])
json.dump(out, open(os.path.join(M2, 'playoff-odds-2026-12-08.json'), 'w'), indent=1, default=float)
# ---- markdown
pc = lambda x: f'{100 * x:.1f}'
L = ['# Playoff odds — futures endgame M2 (2026-12-08, after W13, before W14 TNF)', '',
     f'{N:,} Monte Carlo seasons of the 79 remaining games (W14-18) through the official NFL tiebreaker engine (`scripts/tiebreakers.py`, 10/10 tests incl. 2025 seeds).',
     'Game probabilities: `m2/game-probs.json` (fair-line model shrunk 50% to DraftKings lines for W14; model-only W15-18; sigma 13.5). Sources per game are recorded there.',
     'Buckets: SAFE >= 90% playoffs · BUBBLE 20-90% · LONGSHOT 1-20% · DEAD < 1%. CLINCHED: none — the ESPN standings feed shows no clinch/elimination markers as of the 12/8 fetch.',
     'Gap flags: |ours - public| > 8 pts. FPI = ESPN FPI projections page (12/3 snapshot, STALE: predates W13 results). Kalshi = mid of yes bid/ask, fetched 12/8 ~11:55 AM PT. NYT/Upshot simulator: no public 2026 page found (interactive/paywalled) - not compared.', '']
for conf in ('AFC', 'NFC'):
    L += [f'## {conf}', '', '| team | rec | bucket | playoffs | division | #1 seed | seeds 1/2/3/4/5/6/7 | FPI po / div | Kalshi po / div | gaps > 8 | Andy pos |', '|' + '---|' * 11]
    for r in sorted([r for r in rows.values() if r['conf'] == conf], key=lambda r: -r['p_playoffs']):
        sd = '/'.join(f"{100 * r['p_seed'][k]:.0f}" for k in range(1, 8))
        L.append(f"| {r['team']} | {r['record']} | {r['bucket']} | {pc(r['p_playoffs'])} | {pc(r['p_div'])} | {pc(r['p_seed1'])} | {sd} | {pc(r['fpi_playoffs'])} / {pc(r['fpi_div'])} | "
                 f"{pc(r['kalshi_playoffs'])} / {pc(r['kalshi_div'])} | {'; '.join(r['gaps']) or '-'} | {r['positions'] or ''} |")
    L.append('')
L += ['## Highest-leverage games (expected playoff spots swung = sum over teams of |P(po | home W) - P(po | away W)| / 2)', '',
      '| wk | game | P(home) | spots swung | div swung | #1 swung | biggest movers (playoff pts, + = helped by home win) |', '|---|---|---|---|---|---|---|']
for x in lev_sorted[:20]:
    L.append(f"| {x['week']} | {x['game']} | {x['p_home']:.2f} | {x['swing_spots']:.2f} | {x['swing_div']:.2f} | {x['swing_seed1']:.2f} | {', '.join(f'{a} {b:+.0f}' for a, b in x['top'])} |")
L += ['', '## Bubble paths (BUBBLE + LONGSHOT, plus SAFE teams under 97%)', '',
      'must-win = playoff odds after a loss fall below half the current odds, or below 15%. Outside help = other games that move this team >= 2 pts; "root for" names the result that helps.', '']
for t, b in sorted(bub.items(), key=lambda kv: -rows[kv[0]]['p_playoffs']):
    r = rows[t]; L += [f"### {t} ({r['record']}) — {r['bucket']} {pc(r['p_playoffs'])}% playoffs, {pc(r['p_div'])}% division"]
    L.append('Own games: ' + '; '.join(f"W{o['week']} {o['game']} (win {100 * o['p_win']:.0f}%: po {pc(o['po_if_win'])} if W / {pc(o['po_if_loss'])} if L{', **MUST-WIN**' if o['must_win'] else ''})" for o in b['own']))
    L.append('Playoff % by remaining wins: ' + ', '.join(f"{w}W {100 * v[0]:.0f}% (n={v[1]})" for w, v in sorted(b['po_by_remaining_wins'].items())))
    L.append('Outside help: ' + ' | '.join(f"W{w}: " + ', '.join(f"{g} root {who} ({d:.0f})" for g, who, d in v) for w, v in b['outside_help'].items()))
    L.append('')
open(os.path.join(M2, 'PLAYOFF-ODDS.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[:60]))
