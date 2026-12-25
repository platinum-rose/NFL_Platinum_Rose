"""W16 futures paths engine (2026-12-20). Read-only research; proposals only.
Worlds: 40,000 simulated finishes of the 2026 regular season (M2 engine rerun after the W15 Sunday games; DET@MIN and NE@KC still simulated),
JAX rating restored to Lawrence starting (expected back W16). Playoff strengths are shifted so P(win AFC/NFC) matches the Kalshi conference mids of 12/20.
Book value of a world = expected net of all 36 ledger positions given that world's seeds (exact seeded bracket), incl. GB playoffs YES and BUF O10.5 (won).
Leg prices: Bookmaker public board 12/20 5:47 PM PT for W16; model + 4.5% hold for W17-18 (no lines yet, ESTIMATED).
Fair leg probability: BKR/Kalshi no-vig average for W16, model for W17-18.
Usage (repo root): W16_ROOT=scratch/w16fut/root python3 reports/bets/futures_paths_w16.py -> reports/bets/futures-paths-w16-2026-12-20.json"""
import os, sys, json, math, glob, itertools, numpy as np
R = os.path.abspath(os.environ.get('W16_ROOT', 'scratch/w16fut/root')); H = os.path.join(R, 'reports/futures/endgame-2026')
sys.path.insert(0, os.path.join(H, 'scripts')); from tiebreakers import TEAMS as T32, IDX, DIV_OF
sys.path.insert(0, 'scripts/futures'); import playoff_hedge_planner as php
CONF = {t: php.TEAMS[t][1] for t in T32}
gp = json.load(open(H + '/m2/game-probs.json')); POW, HFA, SIG = gp['meta']['power'], gp['meta']['hfa'], gp['meta']['sigma']; GP = gp['games']
ch = [np.load(f) for f in sorted(glob.glob(H + '/m2/sim/chunk-[1-4].npz'))]
S = np.concatenate([c['seeds'] for c in ch]); HS = np.concatenate([c['home_sign'] for c in ch]); N = len(S)
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
LIVE = json.load(open(H + '/m7/live-book.json')); STAKE = LIVE['stake_total']
SB, PR, GBP, BUFW = {}, {}, 0.0, 0.0
for b in LIVE['book']:
    k = b['key']
    if k[0] == 'SB': SB[k[1]] = SB.get(k[1], 0) + b['ret']
    elif k[0] == 'PAIR': PR[(k[1], k[2])] = PR.get((k[1], k[2]), 0) + b['ret']
    elif k[0] == 'PLAYOFFS': GBP += b['ret']
    else: BUFW += b['ret']
sys.path.insert(0, 'reports/bets'); from futures_matrix_w16 import KF, DAY; E = json.load(open(KF))['events']
def mids(ev):
    m = {('JAX' if t == 'JAC' else t): (q['bid'] + q['ask']) / 2 for t, q in E[ev].items() if q['status'] == 'active' and q['ask'] < 99}
    m = {t: (v if v > .5 else .1) for t, v in m.items()}; z = sum(m.values()); return {t: v / z for t, v in m.items()}
TGT = {'AFC': mids('KXNFLAFCCHAMP-27'), 'NFC': mids('KXNFLNFCCHAMP-27')}; SBM = mids('KXSB-27')
seedt = {}
for c in ('AFC', 'NFC'):
    idx = np.array([IDX[t] for t in T32 if CONF[t] == c]); sub = S[:, idx]; o = np.argsort(np.where(sub > 0, sub, 99), axis=1)[:, :7]; tm = idx[o]
    u, inv = np.unique(tm, axis=0, return_inverse=True); seedt[c] = (u, inv.ravel(), np.bincount(inv.ravel()))
NM = {i: t for t, i in IDX.items()}
def bracket(sd, pw):
    rk = {t: i for i, t in enumerate(sd)}; res = {}
    for o in itertools.product((0, 1), repeat=3):
        p = 1.; w = [sd[0]]
        for (h, a), x in zip(((sd[1], sd[6]), (sd[2], sd[5]), (sd[3], sd[4])), o): q = pw[h, a]; p *= q if x == 0 else 1 - q; w.append(h if x == 0 else a)
        w.sort(key=rk.get); q1, q2 = pw[w[0], w[3]], pw[w[1], w[2]]
        for h1, x1 in ((w[0], q1), (w[3], 1 - q1)):
            for h2, x2 in ((w[1], q2), (w[2], 1 - q2)):
                h, a = (h1, h2) if rk[h1] < rk[h2] else (h2, h1); q = pw[h, a]; y = p * x1 * x2; res[h] = res.get(h, 0) + y * q; res[a] = res.get(a, 0) + y * (1 - q)
    return res
def champs(c, power):
    u, inv, cnt = seedt[c]; ids = [IDX[t] for t in T32 if CONF[t] == c]; pw = {(h, a): Phi((power[h] - power[a] + HFA) / SIG) for h in ids for a in ids if h != a}
    M = np.zeros((len(u), 32))
    for i, sd in enumerate(u):
        for t, p in bracket(list(sd), pw).items(): M[i, t] = p
    return M
lg = lambda p: math.log(max(p, 1e-4) / (1 - max(p, 1e-4)))
def calibrate():
    pw = {IDX[t]: POW[t] for t in T32}
    for c in ('AFC', 'NFC'):
        for it in range(9):
            M = champs(c, pw); m = (M * seedt[c][2][:, None]).sum(0) / N
            for t in T32:
                if CONF[t] == c and TGT[c].get(t, 0) > .005 and m[IDX[t]] > .0005: pw[IDX[t]] += 4.0 * max(-1.5, min(1.5, lg(TGT[c][t]) - lg(m[IDX[t]])))
    return pw
def values(power, sbmkt):
    MA, MN = champs('AFC', power)[seedt['AFC'][1]], champs('NFC', power)[seedt['NFC'][1]]
    pa, pn = MA.mean(0), MN.mean(0)
    if sbmkt: s = {t: (.35 if E['KXSB-27']['JAC' if t == 'JAX' else t]['bid'] == 0 else min(.9, SBM.get(t, .001) / TGT[CONF[t]].get(t, .01))) for t in T32}; beat = lambda a, n: s[a] * (1 - s[n]) / (s[a] * (1 - s[n]) + s[n] * (1 - s[a]))
    else: beat = lambda a, n: Phi((power[IDX[a]] - power[IDX[n]]) / SIG)
    V = np.full(N, -STAKE + BUFW)
    for t, r in SB.items():
        o = [x for x in T32 if CONF[x] != CONF[t]]; A, B = (MA, MN) if CONF[t] == 'AFC' else (MN, MA); q = np.array([beat(t, x) if CONF[t] == 'AFC' else 1 - beat(x, t) for x in o])
        V += r * A[:, IDX[t]] * (B[:, [IDX[x] for x in o]] @ q)
    for (n, a), r in PR.items(): V += r * MN[:, IDX[n]] * MA[:, IDX[a]]
    V += GBP * (S[:, IDX['GB']] > 0); return V, pa, pn
PWc = calibrate(); Vk, pa, pn = values(PWc, True); Vm, _, _ = values({IDX[t]: POW[t] for t in T32}, False)
print('N', N, 'stake', STAKE, '| E[book] market-calibrated %.1f model %.1f' % (Vk.mean(), Vm.mean()), '| fit', {t: (round(100 * (pa + pn)[IDX[t]], 1), round(100 * TGT[CONF[t]].get(t, 0), 1)) for t in ('BUF', 'JAX', 'KC', 'DEN', 'CIN', 'SF', 'CHI', 'MIN', 'SEA', 'DET', 'GB')})
# ---------- legs, prices, market reweighting
sys.path.insert(0, 'reports/bets'); from futures_matrix_w16 import K; FULL = {v: ('JAX' if k == 'JAC' else k) for k, v in K.items()}
BKF = sorted(glob.glob('data/odds/bkr-public/nfl/bkr-public-nfl-2026-12-2?-*.json'))[-1]; BK = {}
for r in json.load(open(BKF))['rows']:
    # W16 moneylines were listed but marked suspended at 5:47 PM PT (spreads open): used as indicative prices. DET@MIN skipped (in progress: Kalshi live only).
    if r['startsAt'] >= '2026-12-21T12' and r['bet'] in ('moneyline', 'spread') and not r['live']: BK.setdefault(r['event'], {}).setdefault(FULL[r['side']], {})[r['bet']] = (r['line'], r['odds'])
imp = lambda o: 100 / (o + 100) if o > 0 else -o / (-o + 100); dec = lambda o: 1 + (o / 100 if o > 0 else 100 / -o); am = lambda d: round((d - 1) * 100) if d >= 2 else -round(100 / (d - 1))
KG = {}
for k, q in E['KXNFLGAME'].items(): KG.setdefault(k.split('-')[1], {})[('JAX' if k.split('-')[2] == 'JAC' else k.split('-')[2])] = (q['bid'] + q['ask']) / 2
mk = {}
for ev, sides in BK.items():
    t = list(sides)
    if len(t) == 2 and all('moneyline' in sides[x] for x in t):
        a, b = [imp(sides[x]['moneyline'][1]) for x in t]; mk[frozenset(t)] = {t[0]: [a / (a + b)], t[1]: [b / (a + b)]}
for g in KG.values():
    t = list(g); z = sum(g.values()); m = mk.setdefault(frozenset(t), {x: [] for x in t}); [m[x].append(g[x] / z) for x in t]
W = np.ones(N); PH = []
for k, g in enumerate(GP):
    f = mk.get(frozenset((g['home'], g['away']))) if g['week'] <= 16 else None
    p = float(np.mean(f[g['home']])) if f else g['p_home']; PH.append(p); hw = HS[:, k] == 1; ps = hw.mean()
    if f: W *= np.where(hw, p / ps, (1 - p) / (1 - ps))
W /= W.mean(); ess = N / (W ** 2).mean()
def leg(t, wk):
    for k, g in enumerate(GP):
        if g['week'] == wk and t in (g['home'], g['away']):
            hm = g['home'] == t; opp = g['away'] if hm else g['home']; p = PH[k] if hm else 1 - PH[k]; px = None
            for ev, sd in BK.items():
                if set(sd) == {t, opp} and wk <= 16: px = sd[t]['moneyline'][1]
            d = dec(px) if px else 1 / (p + .0225)
            return dict(leg=f"{t} ML {'v' if hm else '@'} {opp} W{wk}", p=round(p, 3), am=px or am(d), dec=d, src='BKR' if px else 'EST', hit=HS[:, k] == (1 if hm else -1))
ex = lambda x, m=None: float((x * W)[m].sum() / W[m].sum()) if m is not None else float((x * W).mean())
pr = lambda m: float((m * W).mean())
sd = {t: S[:, IDX[t]] for t in T32}
EV = {'BUF #1 seed': sd['BUF'] == 1, 'BUF loses #1': sd['BUF'] != 1, 'DEN #1 seed': sd['DEN'] == 1, 'BUF #3 or lower': sd['BUF'] >= 3, 'GB in': sd['GB'] > 0, 'GB out': sd['GB'] == 0, 'SEA in': sd['SEA'] > 0, 'SEA out': sd['SEA'] == 0,
      'CHI wins North (#2)': (sd['CHI'] >= 1) & (sd['CHI'] <= 4), 'CHI wild card': sd['CHI'] >= 5, 'KC wins West': (sd['KC'] >= 1) & (sd['KC'] <= 4), 'LAR in': sd['LAR'] > 0, 'JAX #2 or better': (sd['JAX'] >= 1) & (sd['JAX'] <= 2), 'CIN in': sd['CIN'] > 0}
out = dict(ess=round(ess), stake=STAKE, bkr_file=os.path.basename(BKF), e_book=dict(market=round(ex(Vk), 1), model=round(ex(Vm), 1)), scenarios={k: dict(p=round(pr(m), 3), e_book=round(ex(Vk, m), 0), e_book_model=round(ex(Vm, m), 0)) for k, m in EV.items()})
lev = []
for k, g in enumerate(GP):
    h, a = HS[:, k] == 1, HS[:, k] == -1; dk, dm = ex(Vk, h) - ex(Vk, a), ex(Vm, h) - ex(Vm, a)
    lev.append(dict(week=g['week'], game=f"{g['away']}@{g['home']}", p_home=round(PH[k], 3), swing=round(dk, 1), swing_model=round(dm, 1), book_wants=g['home'] if dk > 0 else g['away'], hedge_side=g['away'] if dk > 0 else g['home']))
out['leverage'] = sorted(lev, key=lambda x: (x['week'], -abs(x['swing'])))
A, B, C = leg('BUF', 16)['hit'], leg('GB', 16)['hit'], leg('SEA', 16)['hit']
out['christmas_day'] = [dict(branch=f"{'BUF' if x else 'DEN'} / {'GB' if y else 'CHI'} / {'SEA' if z else 'LAR'} win", p=round(pr(m), 3), e_book=round(ex(Vk, m), 0), p_buf1=round(ex((sd['BUF'] == 1) * 1., m), 2), p_gb_in=round(ex((sd['GB'] > 0) * 1., m), 2)) for x in (1, 0) for y in (1, 0) for z in (1, 0) for m in [(A == x) & (B == y) & (C == z)]]
PLANS = json.load(open(os.environ.get('PLANS', 'reports/bets/futures-paths-w16-plans.json')))
def run(plan):
    P = np.zeros(N); rows = []; eq = 0
    for tk, e, legs in plan:
        L = [leg(t, w) for t, w in legs]; hit = np.ones(N, bool); mult = 1.; pf = 1.
        for l in L: hit &= l['hit']; mult *= l['dec']; pf *= l['p']
        pay = e * mult * hit; P += pay; eq += e
        rows.append(dict(ticket=tk, equity=e, legs=[f"{l['leg']} {l['am']:+d} ({l['src']}, fair {l['p']:.2f})" for l in L], pays=round(e * mult, 2), p_hit=round(pr(hit), 3), e_pay=round(ex(pay), 1), ev_pct=round(100 * (mult * pf - 1), 1),
                         given={k: round(ex(pay, EV[k]), 0) for k in ('BUF loses #1', 'BUF #1 seed', 'GB in', 'GB out', 'SEA out')}))
    X = Vk + P - eq; o = np.argsort(X); cw = np.cumsum(W[o]) / W.sum(); c10 = float((X[o] * W[o])[cw <= .1].sum() / W[o][cw <= .1].sum())
    return dict(rows=rows, equity=round(eq, 2), e_back=round(ex(P), 1), p_zero=round(pr(P == 0), 3), e_total={k: round(ex(X, m), 0) for k, m in list(EV.items())}, sd=round(math.sqrt(ex((X - ex(X)) ** 2)), 0), worst10=round(c10, 0), mean=round(ex(X), 1))
out['plans'] = {k: run(v) for k, v in PLANS.items()}; out['no_fills'] = run([])
json.dump(out, open(f'reports/bets/futures-paths-w16-{DAY}.json', 'w'), indent=1)
if __name__ == '__main__':
    print('ESS', round(ess), out['e_book']); [print('  ', k, v) for k, v in out['scenarios'].items()]
    for wk in (15, 16, 17, 18): print('W', wk); [print('  ', x) for x in out['leverage'] if x['week'] == wk and abs(x['swing']) > 5]
    print('12/25'); [print('  ', x) for x in out['christmas_day']]
    b = out['no_fills']; print('no fills: mean', b['mean'], 'sd', b['sd'], 'worst10', b['worst10'])
    for k, v in out['plans'].items():
        print('PLAN', k, {x: v[x] for x in ('equity', 'e_back', 'p_zero', 'mean', 'sd', 'worst10')}); print('     ', {x: v['e_total'][x] for x in ('BUF loses #1', 'BUF #1 seed', 'GB in', 'GB out', 'SEA out')})
        for r in v['rows']: print('    ', r['ticket'], r['equity'], ' + '.join(r['legs']), '-> pays', r['pays'], 'p', r['p_hit'], 'E', r['e_pay'], 'ev%', r['ev_pct'], r['given'])
