"""M6 step 3: P(GB misses the playoffs | GB wins W15-W18). Exhaustive over the 13 remaining non-GB games among the only NFC clubs that
can finish at/above GB's 11-6 as a non-division-winner (CHI, DET, MIN, SEA, LAR) -> all 2^13 outcomes; the other 47 games are sampled
(common random numbers across outcomes) because they only enter through SOV/SOS/points steps. Full NFL tiebreakers via scripts/tiebreakers.py.
Excluded by proof (see GB-NOFAULT-HEDGE.md): SF always wins the West (12 wins, swept SEA); NYG/CAR can reach .647 only as division winners.
Probabilities: model = m2/game-probs.json p_home (W15 fair-line model 12/15; 50% shrink to DK where DK posted); market = DK W15 de-vigged
moneylines (dk-lines-2026-12-15-1750.json), W16 DK look-ahead spreads via ESPN, W17-18 ESTIMATED from market-implied ratings
(ridge fit to the 32 DK W15-16 spreads, model ratings as prior, lambda 1).
Usage (repo root): python3 reports/futures/endgame-2026/m6/m6_nofault.py [K1 K2 workers]   Out: m6/nofault-enum.npz, m6/nofault-meta.json"""
import os, sys, json, math, time, collections, numpy as np
from multiprocessing import Pool
R0 = os.getcwd(); H = os.path.join(R0, 'reports/futures/endgame-2026'); M6 = os.path.join(H, 'm6'); sys.path.insert(0, os.path.join(H, 'scripts'))
from tiebreakers import Standings, IDX, TEAMS, add_game, norm, EPS
SIGMA, TIE = 13.5, 0.003
K1, K2, W = [int(x) for x in sys.argv[1:4]] if len(sys.argv) > 3 else (48, 400, 4)
G = json.load(open(os.path.join(H, 'm2/games-2026.json')))['games']
GPJ = json.load(open(os.path.join(H, 'm2/game-probs.json'))); META = GPJ['meta']
GP = {(g['week'], norm(g['away']), norm(g['home'])): g for g in GPJ['games']}
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
imp = lambda o: 100 / (o + 100) if o > 0 else -o / (-o + 100)
base = [np.zeros((32, 32)), np.zeros((32, 32)), np.zeros((32, 32)), np.zeros(32), np.zeros(32)]
for g in G:
    if g['completed']: add_game(*base, IDX[norm(g['away'])], IDX[norm(g['home'])], g['away_score'], g['home_score'])
REM = []
for g in G:
    if g['completed']: continue
    a, h = norm(g['away']), norm(g['home']); gp = GP[(g['week'], a, h)]
    REM.append(dict(week=g['week'], away=a, home=h, mu=gp['fair_home_margin'], tot=gp['market_total'] or 44, p_model=gp['p_home'], mkt=gp['market_home_margin']))
# market-implied ratings for W17-18 (ridge to model power)
pw = META['power']; rows = [(r['home'], r['away'], r['mkt'] - META['hfa']) for r in REM if r['mkt'] is not None]
A = np.zeros((len(rows) + 32, 32)); b = np.zeros(len(rows) + 32)
for k, (h, a, y) in enumerate(rows): A[k, IDX[h]], A[k, IDX[a]], b[k] = 1, -1, y
for t in range(32): A[len(rows) + t, t], b[len(rows) + t] = 1.0, pw[TEAMS[t]]
RMK = np.linalg.lstsq(A, b, rcond=None)[0]
DK = {'@'.join(norm(x) for x in k.split('@')): v for k, v in json.load(open(os.path.join(R0, 'reports/intel/w15-model/dk-lines-2026-12-15-1750.json')))['games'].items()}
for r in REM:
    k = f"{r['away']}@{r['home']}"; d = DK.get(k) if r['week'] == 15 else None
    if d and d.get('ml_home') and d.get('ml_away'):
        ph, pa = imp(d['ml_home']), imp(d['ml_away']); r['p_mkt'] = ph / (ph + pa); r['mu_mkt'] = r['mkt']; r['mkt_src'] = 'DK ML de-vig 12/15 17:50 PT'
    elif r['mkt'] is not None:
        r['p_mkt'] = Phi(r['mkt'] / SIGMA); r['mu_mkt'] = r['mkt']; r['mkt_src'] = 'DK look-ahead spread via ESPN 12/15'
    else:
        m = RMK[IDX[r['home']]] - RMK[IDX[r['away']]] + META['hfa']; r['p_mkt'] = Phi(m / SIGMA); r['mu_mkt'] = round(float(m), 2); r['mkt_src'] = 'ESTIMATED: market-implied rating'
FOCUS = {'CHI', 'DET', 'MIN', 'SEA', 'LAR'}; GB = IDX['GB']
gi = [k for k, r in enumerate(REM) if 'GB' in (r['away'], r['home'])]
ei = [k for k, r in enumerate(REM) if k not in gi and (r['away'] in FOCUS or r['home'] in FOCUS)]
assert len(gi) == 4 and len(ei) == 13, (len(gi), len(ei))
GBS = np.array([1 if REM[k]['home'] == 'GB' else -1 for k in gi])
IA = np.array([IDX[r['away']] for r in REM]); IH = np.array([IDX[r['home']] for r in REM]); TOT = np.array([r['tot'] for r in REM])
def draw(K, seed, key):
    rng = np.random.default_rng(seed); mu = np.array([r[key] for r in REM])
    m = rng.normal(mu, SIGMA, size=(K, len(REM))); tie = rng.random((K, len(REM))) < TIE
    return np.where(tie, 0, np.sign(m) * np.maximum(1, np.rint(np.abs(m)))).astype(int)
BG = {'s1': draw(K1, 151, 'mu'), 's2m': draw(K2, 152, 'mu'), 's2k': draw(K2, 153, 'mu_mkt')}
def eval_one(mg, bits, rng):
    mg = mg.copy(); mg[gi] = GBS * np.maximum(1, np.abs(mg[gi]))
    for j, k in enumerate(ei): mg[k] = (1 if (bits >> j) & 1 else -1) * max(1, abs(int(mg[k])))
    hp = np.maximum(np.rint((TOT + mg) / 2), np.maximum(mg, 0)).astype(int); ap = hp - mg
    mats = [x.copy() for x in base]
    for k in range(len(REM)): add_game(*mats, IA[k], IH[k], ap[k], hp[k])
    st = Standings(mats=mats, rng=rng); log = []; o = st.seed('NFC', log); s = o['seeds']
    wc = '/'.join(TEAMS[t] for t in s[4:])
    if GB in s: return s.index(GB) + 1, None, wc
    if st.pct[s[6]] > st.pct[GB] + EPS: return 0, 'record', wc
    for tied, name, kept in reversed(log):
        if 'GB' in tied and 'GB' not in kept and all(abs(st.pct[IDX[t]] - st.pct[GB]) < EPS for t in tied):
            return 0, f"{name} [{'/'.join(tied)} -> {'/'.join(kept)}]", wc
    return 0, 'unlogged', wc
def work(args):
    combos, key = args; rng = np.random.default_rng(combos[0] + 7); bg = BG[key]; out = []
    for c in combos:
        res = [eval_one(bg[i], c, rng) for i in range(len(bg))]
        n_out = sum(1 for r in res if r[0] == 0); seeds = collections.Counter(r[0] for r in res)
        steps = collections.Counter(r[1] for r in res if r[0] == 0); wcs = collections.Counter(r[2] for r in res if r[0] == 0)
        out.append((c, n_out / len(res), dict(seeds), steps.most_common(3), wcs.most_common(2)))
    return out
def run(combos, key):
    parts = [(combos[i::W * 8], key) for i in range(W * 8)]
    with Pool(W) as pool: res = pool.map(work, [p for p in parts if p[0]])
    return {c: rest for part in res for (c, *rest) in part}
if __name__ == '__main__':
    # staged so each call fits the 180 s bridge limit:  s1 -> s2m -> s2k -> final   (pickles in scratch/)
    import pickle; stage = os.environ.get('STAGE', 'all'); SC = os.path.join(R0, 'scratch'); N = 2 ** len(ei); t0 = time.time()
    pk = lambda n: os.path.join(SC, f'm6-nofault-{n}.pkl')
    if stage in ('s1', 'all'):
        s1 = run(list(range(N)), 's1'); pickle.dump(s1, open(pk('s1'), 'wb')); print(f'stage1 {N} x {K1} in {time.time() - t0:.0f}s; mixed', sum(1 for v in s1.values() if 0 < v[0] < 1), flush=True)
    s1 = pickle.load(open(pk('s1'), 'rb')); mixed = [c for c, v in s1.items() if 0 < v[0] < 1]
    for key in ('s2m', 's2k'):
        if stage in (key, 'all'):
            r = run(mixed, key); pickle.dump(r, open(pk(key), 'wb')); print(f'{key} {len(mixed)} x {K2} in {time.time() - t0:.0f}s', flush=True)
    if stage in ('final', 'all'):
        s2m = pickle.load(open(pk('s2m'), 'rb')); s2k = pickle.load(open(pk('s2k'), 'rb'))
        pm = np.array([s2m[c][0] if c in s2m else s1[c][0] for c in range(N)]); pkk = np.array([s2k[c][0] if c in s2k else s1[c][0] for c in range(N)])
        np.savez_compressed(os.path.join(M6, 'nofault-enum.npz'), p_out_model=pm, p_out_mktbg=pkk, p_out_s1=np.array([s1[c][0] for c in range(N)]))
        detail = {str(c): dict(p_out_s1=s1[c][0], seeds=s1[c][1], steps=(s2m.get(c) or s1[c])[2], wc=(s2m.get(c) or s1[c])[3]) for c in range(N)}
        games = [dict(k=k, week=REM[k]['week'], away=REM[k]['away'], home=REM[k]['home'], p_home_model=REM[k]['p_model'], p_home_mkt=round(REM[k]['p_mkt'], 4),
                      mkt_src=REM[k]['mkt_src'], mu_model=REM[k]['mu'], mu_mkt=REM[k]['mu_mkt']) for k in range(len(REM))]
        json.dump(dict(K1=K1, K2=K2, enum_idx=ei, gb_idx=gi, games=games, mixed=mixed, market_ratings={TEAMS[t]: round(float(RMK[t]), 2) for t in range(32)}, detail=detail),
                  open(os.path.join(M6, 'nofault-meta.json'), 'w'))
        print('final saved', len(mixed), 'mixed')
