"""M4 step 1: playoff-bracket Monte Carlo on top of the M2 regular-season sims -> who wins each conference / the SB,
and Andy's futures P/L in each world (SB-winner + SB-matchup tickets via playoff_hedge_planner.Portfolio, incl. Kalshi).
Usage (repo root): python3 reports/futures/endgame-2026/scripts/m4_bracket.py [seed]
Bracket: 1 seed bye; WC 2v7, 3v6, 4v5; DIV 1 vs lowest remaining; higher seed hosts through the CCG; SB neutral.
Game model: home margin = power[home] - power[away] + HFA (0 at SB), P = Phi(margin/13.5); power/HFA from m2/game-probs.json meta.
Out: m4/bracket-sim.json (+ printed summary). Not included: the BUF wins O10.5 and GB make-playoffs tickets (regular-season markets)
and the legacy/2026 open-spot parlays (no fills yet)."""
import os, sys, json, math, glob, numpy as np
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026')
sys.path.insert(0, os.path.join(H, 'scripts')); sys.path.insert(0, os.path.join(R, 'scripts/futures'))
from tiebreakers import TEAMS as T32, IDX
import playoff_hedge_planner as php
meta = json.load(open(os.path.join(H, 'm2/game-probs.json')))['meta']
POW, HFA, SIG = meta['power'], meta['hfa'], meta['sigma']
CONF = {t: php.TEAMS[t][1] for t in php.TEAMS}
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
rng = np.random.default_rng(seed)
S = np.concatenate([np.load(f)['seeds'] for f in sorted(glob.glob(os.path.join(H, 'm2/sim/chunk-*.npz')))])
N = len(S); names = list(T32)

def play(h, a, neutral=False):
    p = Phi((POW[h] - POW[a] + (0 if neutral else HFA)) / SIG)
    return h if rng.random() < p else a

def conf_bracket(sd):  # sd: dict seed->team
    w = [sd[1], play(sd[2], sd[7]), play(sd[3], sd[6]), play(sd[4], sd[5])]
    rank = {t: k for k, t in sd.items()}; w.sort(key=lambda t: rank[t])
    d1, d2 = play(w[0], w[3]), play(w[1], w[2])
    h, a = sorted([d1, d2], key=lambda t: rank[t]); return play(h, a), rank

pf = php.Portfolio()
out = dict(nfc=[], afc=[], sb=[], net=[], nfc_seed1=[])
for s in range(N):
    sd = {'AFC': {}, 'NFC': {}}
    for i, t in enumerate(names):
        k = int(S[s, i])
        if k: sd[CONF[t]][k] = t
    afc, _ = conf_bracket(sd['AFC']); nfc, _ = conf_bracket(sd['NFC'])
    win = play(afc, nfc, neutral=True)
    out['afc'].append(afc); out['nfc'].append(nfc); out['sb'].append(win); out['net'].append(pf.net(afc, nfc, win)); out['nfc_seed1'].append(sd['NFC'][1])
net = np.array(out['net']); nfc = np.array(out['nfc']); afc = np.array(out['afc']); sb = np.array(out['sb']); s1 = np.array(out['nfc_seed1'])
def share(a): u, c = np.unique(a, return_counts=True); return {t: round(float(x) / N, 4) for t, x in sorted(zip(u, c), key=lambda z: -z[1])}
def stats(mask):
    m = net[mask]; return dict(p=round(float(mask.mean()), 4), ev=round(float(m.mean()), 2) if len(m) else None,
                               p_profit=round(float((m > 0).mean()), 4) if len(m) else None, worst=round(float(m.min()), 2) if len(m) else None)
sf = nfc == 'SF'
res = dict(n=N, seed=seed, total_stake=round(pf.total_stake, 2), ledger_as_of=pf.as_of,
           nfc_champ=share(nfc), afc_champ=share(afc), sb_winner=share(sb),
           all=stats(np.ones(N, bool)), sf_wins_nfc=stats(sf), sf_not_nfc=stats(~sf),
           sf_seed1_and_wins_nfc=stats(sf & (s1 == 'SF')),
           net_by_nfc_champ={t: stats(nfc == t) for t in share(nfc)},
           net_by_sb_pair={f'{n}-{a}': dict(p=round(float(((nfc == n) & (afc == a)).mean()), 4),
                                            net_if_nfc_wins=round(pf.net(a, n, n), 2), net_if_afc_wins=round(pf.net(a, n, a), 2))
                           for n in ['SF', 'GB', 'DET', 'CHI', 'SEA', 'LAR'] for a in ['BUF', 'KC', 'DEN', 'JAX', 'PIT', 'CIN']})
pairs = {}
for n_, a_ in zip(nfc, afc): pairs[(n_, a_)] = pairs.get((n_, a_), 0) + 1
res['all_pairs'] = sorted([dict(pair=f'{n_}-{a_}', p=round(c / N, 4), net_if_nfc_wins=round(pf.net(a_, n_, n_), 2), net_if_afc_wins=round(pf.net(a_, n_, a_), 2))
                           for (n_, a_), c in pairs.items()], key=lambda x: -x['p'])
json.dump(res, open(os.path.join(H, 'm4/bracket-sim.json'), 'w'), indent=1)
print('N', N, 'stake', res['total_stake'], 'all', res['all'])
print('SF wins NFC', res['sf_wins_nfc'], '| not', res['sf_not_nfc'])
print('NFC', list(res['nfc_champ'].items())[:8]); print('AFC', list(res['afc_champ'].items())[:6]); print('SB', list(res['sb_winner'].items())[:8])
for t, v in list(res['net_by_nfc_champ'].items())[:8]: print(' NFC champ', t, v)
