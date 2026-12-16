"""M7 checks: (1) exact bracket vs Monte Carlo draws on a world sample, (2) book stake vs ledger, (3) hand-priced DEN-out path payouts.
Usage (repo root): python3 reports/futures/endgame-2026/m7/m7_check.py"""
import os, sys, json, glob, math, numpy as np
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026'); M7 = os.path.join(H, 'm7')
sys.path.insert(0, os.path.join(H, 'scripts')); sys.path.insert(0, os.path.join(R, 'scripts/futures'))
from tiebreakers import TEAMS as T32, IDX; import playoff_hedge_planner as php
meta = json.load(open(os.path.join(H, 'm2/game-probs.json')))['meta']; POW, HFA, SIG = meta['power'], meta['hfa'], meta['sigma']
CONF = {t: php.TEAMS[t][1] for t in T32}; Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
S = np.concatenate([np.load(f)['seeds'] for f in sorted(glob.glob(os.path.join(H, 'm2/sim/chunk-[1-4].npz')))]); Pcf = np.load(os.path.join(R, 'scratch/m7-worlds.npz'))['Pcf']
rng = np.random.default_rng(11); idx = rng.choice(len(S), 1500, replace=False); mc = np.zeros(32); K = 40
def play(h, a): return h if rng.random() < Phi((POW[h] - POW[a] + HFA) / SIG) else a
for s in idx:
    for c in ('AFC', 'NFC'):
        sd = sorted([t for t in T32 if CONF[t] == c and S[s, IDX[t]] > 0], key=lambda t: S[s, IDX[t]]); rk = {t: i for i, t in enumerate(sd)}
        for _ in range(K):
            w = [sd[0], play(sd[1], sd[6]), play(sd[2], sd[5]), play(sd[3], sd[4])]; w.sort(key=rk.get)
            d = sorted([play(w[0], w[3]), play(w[1], w[2])], key=rk.get); mc[IDX[play(d[0], d[1])]] += 1 / K
mc /= len(idx); ex = Pcf[idx].mean(0); top = np.argsort(-ex)[:8]
print('bracket exact vs MC (1500 worlds x 40):', ' '.join(f'{T32[i]} {ex[i]:.3f}/{mc[i]:.3f}' for i in top), '| max abs diff', round(float(np.abs(ex - mc).max()), 4))
L = json.load(open(os.path.join(R, 'data/futures-imports/andy-portfolio-ledger-2026.json'))); st = 0
for p in L['positions']:
    if p['status'] == 'open': st += sum(float(t['stake_usd']) for t in (p.get('tickets') or [p]) if t.get('result_status', 'pending') == 'pending')
B = json.load(open(os.path.join(M7, 'live-book.json'))); print('ledger pending stake', round(st, 2), '| live-book total', B['stake_total'], '| M5 base 554.89 + 40 + 35 + 14.45 + 17.39 =', round(554.89 + 40 + 35 + 14.45 + 17.39, 2))
Jn = json.load(open(os.path.join(M7, 'hedge-network.json'))); Lg = Jn['legs']; d = lambda k: Lg[k]['dec']
print('DEN-out path: N1', round(20 * d('DEN W16') * d('DEN W17') * d('DEN W18'), 2), 'N4', round(12 * d('CIN W16') * d('DEN W17') * d('DEN W18'), 2), 'legacy side', round(77.01 * d('DEN W16'), 2),
      '| N1 F2 max', round(20 * d('DEN W16') * d('CAR W17') * d('LAR W18'), 2), '| budget max', Jn['new_stake_max'], '(M6 11.60 + 20 + 4 + 12 + reserve 15 = 62.60)')
