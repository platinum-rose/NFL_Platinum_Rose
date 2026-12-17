"""W15 game leverage on the futures book (V = book net per world, 12/15 sims) + hedge side + Kalshi 20261216-1310 price. Read-only."""
import os, json, glob, numpy as np
H = 'reports/futures/endgame-2026'; V = np.load('scratch/m7-worlds.npz')['V'].astype(float)
ch = [np.load(f) for f in sorted(glob.glob(H + '/m2/sim/chunk-[1-4].npz'))]; HS = np.concatenate([c['home_sign'] for c in ch])
GP = json.load(open(H + '/m2/game-probs.json'))['games']; Q = json.load(open(H + '/m7/raw/kalshi-quotes-20261216-1310.json'))['quotes']; KC = {'JAX': 'JAC'}; c = lambda t: KC.get(t, t)
rows = []
for k, g in enumerate(GP):
    if g['week'] != 15: continue
    hw = HS[:, k] == 1; dh = V[hw].mean() - V[~hw].mean(); hedge = g['away'] if dh > 0 else g['home']
    ph = hw.mean(); ev = c(g['away']) + c(g['home'])
    m = {kk.split('-')[-1]: v for kk, v in Q.items() if kk.startswith('KXNFLGAME-') and str(v['event']).endswith(ev)}
    q = m.get(c(hedge)); qs = f"{q['yes_bid']}/{q['yes_ask']}" if q else '-'
    ps = 1 - ph if hedge == g['home'] and False else (ph if hedge == g['home'] else 1 - ph)
    rows.append((abs(dh), f"{g['away']}@{g['home']}", hedge, round(ps, 2), qs, round(V[HS[:, k] == (1 if hedge == g['home'] else -1)].mean()), round(V[HS[:, k] != (1 if hedge == g['home'] else -1)].mean())))
for r in sorted(rows, reverse=True): print(f"{r[1]:9} swing ${r[0]:5.0f} | hedge side {r[2]:3} model {r[3]} kalshi {r[4]:6} | book if hedge side wins {r[5]:5} / loses {r[6]:5}")
