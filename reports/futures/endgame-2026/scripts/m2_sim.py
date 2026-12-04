"""M2 step 4: Monte Carlo of the remaining 2026 REG games (rest of W13 + W14-18) through tiebreakers.py.
Usage (repo root): python3 reports/futures/endgame-2026/scripts/m2_sim.py N_SIMS SEED [workers]  -> m2/sim/chunk-SEED.npz
Per game: margin ~ Normal(fair_home_margin, 13.5) (game-probs.json); a 0.3% tie rate (approx. NFL OT-era rate) overrides;
non-tie margins rounded to >= 1; scores = split of the market total (44 if none) so PF/PA/net-points tiebreakers are live.
Net touchdowns are not simulated (that step is skipped -> coin toss)."""
import os, sys, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tiebreakers import Standings, IDX, TEAMS, add_game, DIV_OF
H = os.path.join(os.getcwd(), 'reports/futures/endgame-2026')
G = json.load(open(os.path.join(H, 'm2/games-2026.json')))['games']
P = json.load(open(os.path.join(H, 'm2/game-probs.json')))['games']
base = [np.zeros((32, 32)), np.zeros((32, 32)), np.zeros((32, 32)), np.zeros(32), np.zeros(32)]
for g in G:
    if g['completed']: add_game(*base, IDX[g['away']], IDX[g['home']], g['away_score'], g['home_score'])
A = np.array([IDX[p['away']] for p in P]); Hh = np.array([IDX[p['home']] for p in P])
MU = np.array([p['fair_home_margin'] for p in P]); TOT = np.array([float(p['market_total'] or 44.0) for p in P])
SIGMA, TIE = 13.5, 0.003


def run(args):
    n, seed = args; rng = np.random.default_rng(seed)
    m = rng.normal(MU, SIGMA, size=(n, len(P))); tie = rng.random((n, len(P))) < TIE
    mg = np.where(tie, 0, np.sign(m) * np.maximum(1, np.rint(np.abs(m)))).astype(int)
    hp = np.maximum(np.rint((TOT + mg) / 2), np.maximum(mg, 0)).astype(int); ap = hp - mg
    seeds = np.zeros((n, 32), dtype=np.int8); divw = np.zeros((n, 32), dtype=bool)
    for s in range(n):
        mats = [x.copy() for x in base]
        for k in range(len(P)): add_game(*mats, A[k], Hh[k], ap[s, k], hp[s, k])
        st = Standings(mats=mats, rng=rng)
        for conf in ('AFC', 'NFC'):
            o = st.seed(conf)
            for k, t in enumerate(o['seeds']): seeds[s, t] = k + 1
            for t in o['div_winners']: divw[s, t] = True
    return seeds, divw, np.sign(mg).astype(np.int8)


if __name__ == '__main__':
    N, SEED = int(sys.argv[1]), int(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    parts = [(N // W + (1 if i < N % W else 0), SEED * 1000 + i) for i in range(W)]
    with Pool(W) as pool: res = pool.map(run, parts)
    seeds = np.concatenate([r[0] for r in res]); divw = np.concatenate([r[1] for r in res]); res_sign = np.concatenate([r[2] for r in res])
    os.makedirs(os.path.join(H, 'm2/sim'), exist_ok=True)
    np.savez_compressed(os.path.join(H, f'm2/sim/chunk-{SEED}.npz'), seeds=seeds, divw=divw, home_sign=res_sign)
    print('saved', seeds.shape, 'P(playoffs) BUF', (seeds[:, IDX['BUF']] > 0).mean())
