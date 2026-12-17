"""Candidate W15 futures-defense builds, evaluated in the 12/15 40k worlds. Price = Kalshi 1310 mid + 4.5% hold per leg (ESTIMATED). Read-only."""
import json, glob, numpy as np
H = 'reports/futures/endgame-2026'; V = np.load('scratch/m7-worlds.npz')['V'].astype(float)
ch = [np.load(f) for f in sorted(glob.glob(H + '/m2/sim/chunk-[1-4].npz'))]; HS = np.concatenate([c['home_sign'] for c in ch])
GP = json.load(open(H + '/m2/game-probs.json'))['games']; Q = json.load(open(H + '/m7/raw/kalshi-quotes-20261216-1310.json'))['quotes']; KC = {'JAX': 'JAC'}; c = lambda t: KC.get(t, t)
def leg(t):
    k, g = [(i, g) for i, g in enumerate(GP) if g['week'] == 15 and t in (g['home'], g['away'])][0]; sd = 1 if g['home'] == t else -1; o = g['away'] if sd == 1 else g['home']
    m = {kk.split('-')[-1]: v for kk, v in Q.items() if kk.startswith('KXNFLGAME-') and str(v['event']).endswith(c(g['away']) + c(g['home']))}
    pa = (m[c(t)]['yes_bid'] + m[c(t)]['yes_ask']) / 2; pb = (m[c(o)]['yes_bid'] + m[c(o)]['yes_ask']) / 2; p = pa / (pa + pb)
    return HS[:, k] == sd, 1 / (p + 0.0225)
B = {'CHI': ['CHI'], 'MIA': ['MIA'], 'JAX': ['JAX'], 'CHI+DEN': ['CHI', 'DEN'], 'CHI+JAX': ['CHI', 'JAX'], 'CHI+DEN+JAX': ['CHI', 'DEN', 'JAX'], 'CHI+LAR': ['CHI', 'LAR'], 'CHI+DEN+LAR': ['CHI','DEN','LAR']}
for nm, ts in B.items():
    hit = np.ones(len(V), bool); d = 1.0
    for t in ts: h, x = leg(t); hit &= h; d *= x
    am = f"+{round((d-1)*100)}"; gap = V[~hit].mean() - V[hit].mean(); st = gap / d  # stake that equalizes E[book] hit vs miss
    print(f"{nm:12} est {am:6} P(hit) {hit.mean():.2f} | E[book] if hit {V[hit].mean():6.0f} / miss {V[~hit].mean():5.0f} | flatten stake ${st:5.1f} | EV per $10 {10*(d*hit.mean()-1):+.2f}")
