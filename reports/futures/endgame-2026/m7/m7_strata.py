"""M7 step 2b: split the book into GB-dependent and rest, and find the bad-world scenarios inside each GB stratum
(GB out = 81% base world; GB in = 19%), with positions hurt, per-game leverage inside the stratum, and defining W16-W18 result sets.
Usage (repo root, after m7_scenarios.py): python3 reports/futures/endgame-2026/m7/m7_strata.py
Out: m7/strata-map.json. Prints <= 40 lines."""
import os, sys, json, glob, numpy as np
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026'); M7 = os.path.join(H, 'm7')
sys.path.insert(0, os.path.join(H, 'scripts')); from tiebreakers import TEAMS as T32, IDX
W = np.load(os.path.join(R, 'scratch/m7-worlds.npz')); V, Psb, Ppr = W['V'].astype(float), W['Psb'], W['Ppr']; PAIRS = [tuple(p.split('-')) for p in W['pairs']]
ch = [np.load(f) for f in sorted(glob.glob(os.path.join(H, 'm2/sim/chunk-[1-4].npz')))]
S = np.concatenate([c['seeds'] for c in ch]); DW = np.concatenate([c['divw'] for c in ch]); HS = np.concatenate([c['home_sign'] for c in ch]); N = len(S)
GP = json.load(open(os.path.join(H, 'm2/game-probs.json')))['games']
book = json.load(open(os.path.join(M7, 'live-book.json')))['book']
grp = {}
for b in book:
    k = b['key']; lab = ('SB ' + k[1]) if k[0] == 'SB' else (f'{k[1]}-{k[2]}' if k[0] == 'PAIR' else f'{k[0]} {k[1]}')
    if k[0] == 'SB': r = b['ret'] * Psb[:, IDX[k[1]]]
    elif k[0] == 'PAIR': r = b['ret'] * Ppr[:, PAIRS.index((k[1], k[2]))]
    elif k[0] == 'PLAYOFFS': r = b['ret'] * (S[:, IDX['GB']] > 0)
    else: r = np.full(N, b['ret'])
    g = grp.setdefault(lab, dict(stake=0.0, r=np.zeros(N))); g['stake'] += b['stake']; g['r'] = g['r'] + r
gbdep = [l for l in grp if 'GB' in l.split()[-1].split('-') or l in ('SB GB', 'PLAYOFFS GB')]
VGB = sum(grp[l]['r'] for l in gbdep) - sum(grp[l]['stake'] for l in gbdep)
gbin = S[:, IDX['GB']] > 0
def events():
    for t in T32:
        sd = S[:, IDX[t]]
        for nm, m in [('out', sd == 0), ('in', sd > 0), ('#1 seed', sd == 1), ('not #1', sd != 1), ('div', DW[:, IDX[t]]), ('no div', ~DW[:, IDX[t]]),
                      ('top 2', (sd >= 1) & (sd <= 2)), ('not top 2', (sd == 0) | (sd >= 3)), ('wild card', sd >= 5)]:
            yield t, nm, m
res = {}
for sname, strat in [('gb_out', ~gbin), ('gb_in', gbin)]:
    v = V[strat]; mu = v.mean(); sh = np.maximum(0, mu - v); B = sh.mean(); ev = []
    for t, nm, m in events():
        m = m[strat]; p = m.mean()
        if p < 0.01 or p > 0.9: continue
        hurt = mu - v[m].mean()
        if hurt <= 0: continue
        drops = sorted(((float(grp[l]['r'][strat][m].mean() - grp[l]['r'][strat].mean()), l) for l in grp), key=lambda x: x[0])[:3]
        ev.append(dict(team=t, event=nm, p=round(float(p), 4), hurt=round(float(hurt), 1), captured=round(float(p * hurt), 2),
                       bad_share=round(float((sh * m).mean() / B), 3), hurts=[f'{l} {d:+.1f}' for d, l in drops if d < -0.5]))
    ev.sort(key=lambda e: -e['captured'])
    lev = []
    for k, gp in enumerate(GP):
        if gp['week'] < 16: continue
        mh, ma = (HS[:, k] == 1)[strat], (HS[:, k] == -1)[strat]; d = v[mh].mean() - v[ma].mean()
        lev.append(dict(week=gp['week'], game=f"{gp['away']}@{gp['home']}", p_home=round(float(mh.mean()), 3), delta=round(float(d), 1), hedge_side=gp['away'] if d > 0 else gp['home']))
    lev.sort(key=lambda x: -abs(x['delta']))
    res[sname] = dict(p=round(float(strat.mean()), 4), mu=round(float(mu), 1), bad_world_loss=round(float(B), 2), events=ev[:40], leverage_w16_18=lev[:24])
res['gb_dependent_groups'] = gbdep; res['vgb_mu'] = round(float(VGB.mean()), 1); res['vrest_mu'] = round(float((V - VGB).mean()), 1)
res['groups'] = {l: dict(stake=round(g['stake'], 2), e_ret=round(float(g['r'].mean()), 2), e_ret_gb_out=round(float(g['r'][~gbin].mean()), 2), e_ret_gb_in=round(float(g['r'][gbin].mean()), 2)) for l, g in grp.items()}
json.dump(res, open(os.path.join(M7, 'strata-map.json'), 'w'), indent=1)
for s in ('gb_out', 'gb_in'):
    r = res[s]; print(f"== {s} p {r['p']} E[V] {r['mu']} bad-world loss {r['bad_world_loss']}")
    for e in r['events'][:9]: print(f"  {e['team']} {e['event']:9} p {e['p']:.3f} hurt {e['hurt']:6.1f} share {e['bad_share']:.2f} | {'; '.join(e['hurts'][:2])}")
    print('  lev:', ' | '.join(f"W{x['week']} {x['game']} {x['delta']:+.0f}->{x['hedge_side']}" for x in r['leverage_w16_18'][:7]))
