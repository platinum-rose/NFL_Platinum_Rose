"""M7c: legacy BKR open spots filled with SIDES only (the 'one side + one total' rule was not Andy's; retracted 12/16).
Every legacy spot = a hedge-side result for a futures position; each two-spot ticket = a 2-leg hedge ladder on the locked equity.
Evaluated exactly in the 40k worlds (all legs are W15-W18 games). Prices: Kalshi game mids (W15/W16) or model (W17/18) + 4.5% hold, ESTIMATED.
Usage (repo root, after m7_design.py): python3 reports/futures/endgame-2026/m7/m7_legacy_sides.py -> m7/legacy-sides-plan.json"""
import os, sys, json, glob, numpy as np
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026'); M7 = os.path.join(H, 'm7')
sys.path.insert(0, os.path.join(H, 'scripts')); from tiebreakers import IDX
V = np.load(os.path.join(R, 'scratch/m7-worlds.npz'))['V'].astype(float)
ch = [np.load(f) for f in sorted(glob.glob(os.path.join(H, 'm2/sim/chunk-[1-4].npz')))]
S = np.concatenate([c['seeds'] for c in ch]); HS = np.concatenate([c['home_sign'] for c in ch]); N = len(S)
GP = json.load(open(os.path.join(H, 'm2/game-probs.json')))['games']
KQ = json.load(open(sorted(glob.glob(os.path.join(M7, 'raw/kalshi-quotes-*.json')))[-1]))['quotes']; KC = {'JAX': 'JAC'}; c_ = lambda t: KC.get(t, t)
def gk(t, wk): return [(k, 1 if g['home'] == t else -1, g) for k, g in enumerate(GP) if g['week'] == wk and t in (g['home'], g['away'])][0]
def won(t, wk): k, sd, _ = gk(t, wk); return HS[:, k] == sd
def price(t, wk):
    k, sd, g = gk(t, wk); opp = g['home'] if sd == -1 else g['away']; ev = c_(g['away']) + c_(g['home'])
    m = {kk.split('-')[-1]: v for kk, v in KQ.items() if kk.startswith('KXNFLGAME-') and str(v['event']).endswith(ev)}
    a, b = m.get(c_(t)), m.get(c_(opp))
    if a and b and None not in (a['yes_bid'], a['yes_ask'], b['yes_bid'], b['yes_ask']):
        pa, pb = (a['yes_bid'] + a['yes_ask']) / 2, (b['yes_bid'] + b['yes_ask']) / 2; p = pa / (pa + pb); src = 'Kalshi'
    else: p = g['p_home'] if sd == 1 else 1 - g['p_home']; src = 'model'
    d = 1 / (p + 0.0225); am = f"+{round((d - 1) * 100)}" if d >= 2 else f"{round(-100 / (d - 1))}"
    return dict(leg=f"{t} ML {'v' if sd == 1 else '@'} {opp} W{wk}", p=round(p, 3), dec=round(d, 3), am=am, src=src)
gbin = S[:, IDX['GB']] > 0; S1 = S[:, IDX['BUF']] != 1; S1b = (S[:, IDX['BUF']] == 0) | (S[:, IDX['BUF']] >= 3)
S3 = (S[:, IDX['SEA']] == 0) & ~gbin; GBout = ~gbin; fine = ~(S1 | S3 | GBout)
PLAN = [('731536472', 77.01, 'HEDGE: GB miss (CHI beats GB) + BUF-seed continuation', [('CHI', 16), ('DEN', 18)]),
        ('731062665', 104.32, 'HEDGE: BUF loses the #1 seed (DEN beats BUF, DEN wins W18)', [('DEN', 16), ('DEN', 18)]),
        ('731063264', 401.68, 'CARRY: JAX @DAL (hedge side; model .66 vs market .62)', [('JAX', 16)]),
        ('730888303', 312.64, 'CARRY: DEN @LV W15 + DET v NYG (both hedge sides)', [('DEN', 15), ('DET', 16)]),
        ('730737412', 238.90, 'CARRY: CIN @IND + SF @KC (both hedge sides)', [('CIN', 16), ('SF', 16)])]
VAR = os.environ.get('LEGACY_VARIANT', '')  # 'chi': 730737412 -> CHI ML v GB W16 + CIN ML @IND W16 (decision 1 test)
if VAR == 'chi': PLAN[4] = ('730737412', 238.90, 'GB-GAP: CHI v GB + CIN @IND', [('CHI', 16), ('CIN', 16)])
SUF = f'-{VAR}' if VAR else ''
rows = []; P = np.zeros(N)
for tk, eq, aim, legs in PLAN:
    pr = [price(t, w) for t, w in legs]; hit = np.ones(N, bool)
    for t, w in legs: hit &= won(t, w)
    mult = float(np.prod([x['dec'] for x in pr])); pay = eq * mult * hit; P += pay
    rows.append(dict(ticket=tk, equity=eq, aim=aim, legs=pr, payout_if_hit=round(eq * mult, 2), p_hit=round(float(hit.mean()), 3),
                     e_pay=round(float(pay.mean()), 1), e_pay_given={k: round(float(pay[m].mean()), 0) for k, m in (('S1', S1), ('S1b', S1b), ('GB_out', GBout), ('S3', S3), ('fine', fine))}))
tot = sum(r['equity'] for r in rows); X = V + P - tot
mk = float(np.sum([r['equity'] * np.prod([x['dec'] * x['p'] for x in r['legs']]) for r in rows]))
summ = dict(equity=round(tot, 2), e_proceeds_market_prices=round(mk, 1), e_proceeds=round(float(P.mean()), 1), p_zero=round(float((P == 0).mean()), 3),
            book_alone={k: round(float(V[m].mean()), 0) for k, m in (('all', np.ones(N, bool)), ('S1', S1), ('S1b', S1b), ('GB_out', GBout), ('GB_in', gbin), ('fine', fine))},
            book_plus_legacy={k: round(float(X[m].mean()), 0) for k, m in (('all', np.ones(N, bool)), ('S1', S1), ('S1b', S1b), ('GB_out', GBout), ('GB_in', gbin), ('fine', fine))},
            sd_alone=round(float(V.std()), 0), sd_with=round(float(X.std()), 0), p_neg_alone=round(float((V < 0).mean()), 3), p_neg_with=round(float((X < 0).mean()), 3))
json.dump(dict(plan=rows, summary=summ), open(os.path.join(M7, f'legacy-sides-plan{SUF}.json'), 'w'), indent=1)
for r in rows: print(r['ticket'], r['equity'], ' + '.join(f"{x['leg']} {x['am']}({x['src']})" for x in r['legs']), '| pays', r['payout_if_hit'], 'p', r['p_hit'], 'E', r['e_pay'], r['e_pay_given'])
print(summ)
