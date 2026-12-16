"""M7 steps 2c-4: named scenarios, defining W16-W18 result sets, the hedge network (M6 GB ladder + M7 open-slot tickets + legacy fills)
with fill/re-aim rules evaluated in every sim world, payoff matrix, before/after bad-world loss, cash by week.
Usage (repo root, after m7_scenarios.py and m7_strata.py): python3 reports/futures/endgame-2026/m7/m7_design.py
Prices: W16 legs = Kalshi game mids (newest m7/raw/kalshi-quotes-*.json), book price ESTIMATED as 1/(p+0.0225) (4.5% hold);
W17-W18 = model p (m2/game-probs.json; no market posted) + same hold, ESTIMATED. Kalshi singles at ask + fee 0.07P(1-P).
Out: m7/hedge-network.json. Prints <= 40 lines. Stakes are the STAKE dict below (proposal; Andy places)."""
import os, sys, json, glob, numpy as np
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026'); M7 = os.path.join(H, 'm7')
sys.path.insert(0, os.path.join(H, 'scripts')); from tiebreakers import TEAMS as T32, IDX
W = np.load(os.path.join(R, 'scratch/m7-worlds.npz')); V = W['V'].astype(float)
ch = [np.load(f) for f in sorted(glob.glob(os.path.join(H, 'm2/sim/chunk-[1-4].npz')))]
S = np.concatenate([c['seeds'] for c in ch]); HS = np.concatenate([c['home_sign'] for c in ch]); N = len(S)
GP = json.load(open(os.path.join(H, 'm2/game-probs.json')))['games']
QF = sorted(glob.glob(os.path.join(M7, 'raw/kalshi-quotes-*.json')))[-1]; KQ = json.load(open(QF))['quotes']
HOLD = 0.045; KCODE = {'JAX': 'JAC'}; code = lambda t: KCODE.get(t, t)
STAKE = dict(N1=20.0, N3=4.0, N4=12.0, N5=8.0, RESERVE=15.0, M6_A=2.50, M6_LAR=2.60, M6_SEALITE=6.50)  # N5 is paid from RESERVE (W17, only if opened)
def am(d): return f"+{round((d - 1) * 100)}" if d >= 2 else f"{round(-100 / (d - 1))}"
def gk(t, wk):
    for k, g in enumerate(GP):
        if g['week'] == wk and t in (g['home'], g['away']): return k, (1 if g['home'] == t else -1), g
    raise KeyError((t, wk))
DONE = [g for g in json.load(open(os.path.join(H, 'm2/games-2026.json')))['games'] if g['completed']]
def won(t, wk):  # remaining game -> per-world result; completed game (after a rerun) -> its actual result
    try: k, sd, _ = gk(t, wk); return HS[:, k] == sd
    except KeyError:
        g = [x for x in DONE if x.get('week') == wk and t in (x['home'], x['away'])][0]; w = (g['home_score'] > g['away_score']) == (g['home'] == t) and g['home_score'] != g['away_score']
        return np.full(N, bool(w))
def kq(t, wk):
    k, sd, g = gk(t, wk); ev = code(g['away']) + code(g['home']); opp = g['home'] if sd == -1 else g['away']
    m = {kk.split('-')[-1]: v for kk, v in KQ.items() if kk.startswith('KXNFLGAME-') and str(v['event']).endswith(ev)}
    a, b = m.get(code(t)), m.get(code(opp))
    if not a or not b or None in (a['yes_bid'], a['yes_ask'], b['yes_bid'], b['yes_ask']): return None
    ma, mb = (a['yes_bid'] + a['yes_ask']) / 2, (b['yes_bid'] + b['yes_ask']) / 2; return dict(p=ma / (ma + mb), ask=a['yes_ask'])
LEG = {}
def leg(t, wk):
    if (t, wk) in LEG: return LEG[(t, wk)]
    k, sd, g = gk(t, wk); pm = g['p_home'] if sd == 1 else 1 - g['p_home']; q = kq(t, wk); p = q['p'] if q else pm; d = 1 / (p + HOLD / 2)
    LEG[(t, wk)] = dict(team=t, week=wk, game=f"{g['away']}@{g['home']}", kickoff_utc=g['kickoff_utc'], p_model=round(pm, 3), p_mkt=round(q['p'], 3) if q else None,
                        kalshi_ask=q['ask'] if q else None, dec=round(d, 3), am=am(d), floor=am(1 / (p + 0.035)), est='Kalshi mid+hold' if q else 'model+hold (no line yet)')
    return LEG[(t, wk)]
dec = lambda t, wk: leg(t, wk)['dec']
gbin = S[:, IDX['GB']] > 0; mu = V.mean()
musk = np.where(gbin, V[gbin].mean(), V[~gbin].mean()); short_w = np.maximum(0, musk - V); short_b = np.maximum(0, mu - V)
GBW = [won('GB', w) for w in (15, 16, 17, 18)]; GB4 = GBW[0] & GBW[1] & GBW[2] & GBW[3]
SC = dict(S1=S[:, IDX['BUF']] != 1, S1a=S[:, IDX['DEN']] == 1, S1b=(S[:, IDX['BUF']] == 0) | (S[:, IDX['BUF']] >= 3), S2=GB4 & ~gbin,
          S3=(S[:, IDX['SEA']] == 0) & ~gbin, CHI_no_div=None)
SC.pop('CHI_no_div')
NAMES = dict(S1='BUF loses the AFC #1 seed', S1a='DEN takes the AFC #1 seed', S1b='BUF falls to the #3 seed or lower', S2='GB wins out and still misses (no-fault, M6)',
             S3='SEA misses the playoffs while GB is out')
COLS = {}; rest = np.ones(N, bool)
for c, m in [('S2', SC['S2']), ('S1b', SC['S1b']), ('S1a', SC['S1a']), ('S1c', SC['S1']), ('S3', SC['S3'])]:
    COLS[c] = m & rest; rest &= ~m
COLS['fine'] = rest
def pr(m): return round(float(m.mean()), 4)
scen = {}
for k, m in SC.items():
    scen[k] = dict(name=NAMES[k], p=pr(m), ev_given=round(float(V[m].mean()), 1), hurt_vs_mu=round(float(mu - V[m].mean()), 1),
                   share_bad_within_gb_stratum=round(float((short_w * m).mean() / short_w.mean()), 3), share_bad_whole_book=round(float((short_b * m).mean() / short_b.mean()), 3))
U = SC['S1'] | SC['S2'] | SC['S3']
cover = dict(within=round(float((short_w * U).mean() / short_w.mean()), 3), whole=round(float((short_b * U).mean() / short_b.mean()), 3))
# ---- defining W16-W18 result sets (sim-based near-sufficient sets: P(E|set) >= thr, minimal)
CAND = [(k, sd) for k, g in enumerate(GP) if g['week'] >= 16 for sd in (1, -1)]
def lab(k, sd): g = GP[k]; return f"W{g['week']} {(g['home'] if sd == 1 else g['away'])} beats {(g['away'] if sd == 1 else g['home'])}"
def defsets(E, thr=0.85, top=16, maxs=4):
    pe = E.mean(); cs = sorted(CAND, key=lambda c: -E[HS[:, c[0]] == c[1]].mean())[:top]; out = []; fr = [((), np.ones(N, bool))]
    for _ in range(maxs):
        nw = []
        for st, m in fr:
            for c in cs:
                if any(c[0] == x[0] for x in st) or (st and cs.index(c) <= cs.index(st[-1])): continue
                m2 = m & (HS[:, c[0]] == c[1]); n2 = m2.sum()
                if n2 < 0.002 * N: continue
                p2 = E[m2].mean(); s2 = st + (c,)
                if p2 >= thr:
                    if not any(set(o[0]) <= set(s2) for o in out): out.append((s2, n2 / N, p2))
                else: nw.append((s2, m2))
        fr = sorted(nw, key=lambda x: -E[x[1]].mean() * np.sqrt(x[1].sum()))[:50]
    out.sort(key=lambda o: -o[1])
    return [dict(results=[lab(*c) for c in o[0]], p_set=round(float(o[1]), 4), p_E_given_set=round(float(o[2]), 3), share_of_E=round(float(o[1] * o[2] / pe), 3)) for o in out[:5]]
for k in ('S1', 'S1a', 'S1b', 'S3'): scen[k]['defining_sets'] = defsets(SC[k])
# ---- W15 branches -> P(S1), P(S1 | DEN wins 12/25)
br = []
for b15 in (True, False):
    for d15 in (True, False):
        m = (won('BUF', 15) == b15) & (won('DEN', 15) == d15)
        br.append(dict(branch=f"BUF {'beats' if b15 else 'loses to'} CHI, DEN {'wins at' if d15 else 'loses at'} LV", p=pr(m), p_S1=pr(SC['S1'][m]) if m.any() else None,
                       p_S1_if_DEN_beats_BUF=round(float(SC['S1'][m & won('DEN', 16)].mean()), 3), p_S1_if_BUF_beats_DEN=round(float(SC['S1'][m & won('BUF', 16)].mean()), 3),
                       p_S1b_if_DEN_beats_BUF=round(float(SC['S1b'][m & won('DEN', 16)].mean()), 3)))
def grp(E, keys):
    c = np.zeros(N, int)
    for i, km in enumerate(keys): c |= km.astype(int) << i
    o = np.zeros(N)
    for u in np.unique(c): mm = c == u; o[mm] = E[mm].mean()
    return o
pS1 = grp(SC['S1'], [won('BUF', 15), won('DEN', 15), won('DEN', 16), won('KC', 15), won('KC', 16)])
# ---- W16 leverage + carrier choice
lev16 = []
for k, g in enumerate(GP):
    if g['week'] != 16: continue
    mh, ma = HS[:, k] == 1, HS[:, k] == -1; d = V[mh].mean() - V[ma].mean(); hs = g['away'] if d > 0 else g['home']
    lev16.append(dict(game=f"{g['away']}@{g['home']}", kickoff_utc=g['kickoff_utc'], delta=round(float(d), 1), hedge_side=hs, hedge_leg=leg(hs, 16)))
M6G = {'GB@CHI', 'LAR@SEA'}
carrier = max([x for x in lev16 if x['game'] not in M6G | {'BUF@DEN'}], key=lambda x: x['hedge_leg']['p_mkt'] or 0)
CT = carrier['hedge_side']
# ---- pieces
P = []
def add(pid, title, cost, pay, hit, legs, funding, bankroll, week, note=''):
    P.append(dict(id=pid, title=title, cost=cost, pay=pay, hit=hit, legs=legs, funding=funding, bankroll=bankroll, week=week, note=note))
z = np.zeros(N)
dA15 = (1 - 1 / -9.30 * 0 + 0) if False else (1 + 100 / 930) * (1 + 100 / 660) * 2.79   # M6 DK 12/15: GB -930, SEA -660, DET +179
hitA = GBW[0] & won('SEA', 15) & won('DET', 15) & GBW[1] & won('SEA', 16) & GBW[2] & won('SEA', 17) & GBW[3] & won('SEA', 18)
dA = dA15 * dec('GB', 16) * dec('SEA', 16) * dec('GB', 17) * dec('SEA', 17) * dec('GB', 18) * dec('SEA', 18)
add('M6-A', 'GB no-fault ladder (M6 Ticket A, rolled weekly): W15 GB+SEA+DET, then GB+SEA ML each week', np.full(N, STAKE['M6_A']), STAKE['M6_A'] * dA * hitA, hitA,
    'W15 GB,SEA,DET | W16 GB@CHI,SEA v LAR | W17 GB v HOU,SEA@CAR | W18 GB v DET,SEA@LAR', 'DKP winnings (fallback BEO cash)', 'off (DKP) / cash (BEO)', 15)
openL = GBW[0] & won('LAR', 15); hitL = openL & GBW[1] & won('LAR', 16) & GBW[2] & won('LAR', 17) & GBW[3] & won('LAR', 18)
dL = dec('GB', 16) * dec('LAR', 16) * dec('GB', 17) * dec('LAR', 17) * dec('GB', 18) * dec('LAR', 18)
add('M6-LAR', 'GB no-fault LAR-path ladder (M6 W16 open, only if GB+LAR won W15)', STAKE['M6_LAR'] * openL, STAKE['M6_LAR'] * dL * hitL, hitL,
    'W16 GB@CHI,LAR@SEA | W17 GB,LAR@TB | W18 GB v DET,LAR v SEA', 'DKP winnings', 'off', 16, 'opposite side of LAR@SEA vs M6-A/SEA-lite: M6 conflict')
openS = GBW[0] & won('SEA', 15) & ~won('DET', 15); hitS = openS & GBW[1] & won('SEA', 16) & GBW[2] & won('SEA', 17) & GBW[3] & won('SEA', 18)
dS = dec('GB', 16) * dec('SEA', 16) * dec('GB', 17) * dec('SEA', 17) * dec('GB', 18) * dec('SEA', 18)
add('M6-SEAlite', 'GB no-fault SEA-lite ladder (M6 W16 open, only if Ticket A lost only on DET)', STAKE['M6_SEALITE'] * openS, STAKE['M6_SEALITE'] * dS * hitS, hitS,
    'W16 GB@CHI,SEA v LAR | W17 GB,SEA@CAR | W18 GB v DET,SEA@LAR', 'DKP winnings', 'off', 16)
place1 = ~(won('BUF', 15) & ~won('DEN', 15))   # skip the S1 pieces if BUF beat CHI and DEN lost at LV (P(S1|DEN beats BUF) ~21%)
d16 = dec('DEN', 16); a16 = won('DEN', 16); F2 = a16 & (pS1 >= 0.85); gba = GBW[0] & GBW[1]
h1 = place1 & a16 & ~F2 & won('DEN', 17) & won('DEN', 18); h2 = place1 & F2 & gba & won('SEA', 17) & won('SEA', 18); h3 = place1 & F2 & ~gba & won('CAR', 17) & won('LAR', 18)
pay1 = STAKE['N1'] * d16 * (h1 * dec('DEN', 17) * dec('DEN', 18) + h2 * dec('SEA', 17) * dec('SEA', 18) + h3 * dec('CAR', 17) * dec('LAR', 18))
add('N1', 'BKR open-slot ladder "DEN path": DEN ML v BUF 12/25 + 2 OPEN (W17, W18)', STAKE['N1'] * place1, pay1, h1 | h2 | h3,
    'fixed W16 DEN; F1 (S1 not yet locked): W17 DEN@NE, W18 DEN v LAC | F2 (P(S1)>=85%): GB alive -> SEA@CAR, SEA@LAR; GB dead -> CAR v SEA, LAR v SEA',
    'BKR BetPoints (fallback BKR cash)', 'off (BetPoints)', 16)
h3b = place1 & a16 & won('MIA', 17) & won('DEN', 18)
add('N3', 'BKR open-slot "BUF slips twice": DEN v BUF 12/25 + OPEN W17 MIA v BUF + OPEN W18 DEN v LAC', STAKE['N3'] * place1,
    STAKE['N3'] * d16 * dec('MIA', 17) * dec('DEN', 18) * h3b, h3b, 'fixed W16 DEN; W17 MIA ML (BUF@MIA); W18 DEN v LAC (re-aim W18 to NYJ v BUF if DEN lost W17)', 'BKR BetPoints', 'off', 16)
c16 = won(CT, 16); b1 = c16 & a16 & ~F2; b2 = c16 & ~b1 & gba & ~a16; b3 = c16 & ~b1 & ~b2
hc1 = b1 & won('DEN', 17) & won('DEN', 18)
hc2 = b2 & won('SEA', 17) & won('SEA', 18); hc3 = b3 & ~gba & won('CAR', 17) & won('LAR', 18); hc4 = b3 & gba & won('SEA', 17) & won('SEA', 18)
dc = dec(CT, 16)
pay4 = STAKE['N4'] * dc * (hc1 * dec('DEN', 17) * dec('DEN', 18) + (hc2 | hc4) * dec('SEA', 17) * dec('SEA', 18) + hc3 * dec('CAR', 17) * dec('LAR', 18))
add('N4', f'BKR open-slot CARRIER: {CT} ML W16 ({carrier["game"]}) + 2 OPEN, re-aimed after 12/25', np.full(N, STAKE['N4']), pay4, hc1 | hc2 | hc3 | hc4,
    f'fixed W16 {CT}; DEN beat BUF & S1 open -> DEN@NE + DEN v LAC; else GB alive -> SEA@CAR + SEA@LAR; else -> CAR v SEA + LAR v SEA', 'BKR BetPoints', 'off', 16)
eqL1 = 77.01; payL1 = eqL1 * d16 * (a16 & place1)
add('L-731536472', 'Legacy BKR 731536472 SIDE = DEN ML v BUF 12/25 (total spot later, WC/Div)', eqL1 * place1, payL1, a16 & place1, 'side W16 DEN; total before conf weekend (~50%)',
    'legacy equity $77.01', 'off (legacy)', 16, 'payout shown before the total; x1.909 at ~50% later')
aliveA18 = GBW[0] & GBW[1] & GBW[2] & won('SEA', 15) & won('SEA', 16) & won('SEA', 17)
payL2 = 104.32 * dec('SEA', 18) * (aliveA18 & won('SEA', 18))
add('L-731062665', 'Legacy BKR 731062665 SIDE = SEA ML @LAR W18, only if the GB ladder is alive (else hold for playoffs)', 104.32 * aliveA18, payL2, aliveA18 & won('SEA', 18),
    'side W18 SEA (conditional); total later', 'legacy equity $104.32', 'off (legacy)', 18, 'replaces M6 two-side pair (rule: one side + one total)')
open5 = ~gba & (S[:, IDX['GB']] >= 0)   # GB dead after 12/25 -> SEA-out ladder from the reserve (W17-18), consistent with M6 (its ladders are dead too)
h5 = open5 & won('CAR', 17) & won('LAR', 18)
add('N5', 'Re-aim ladder from the reserve (W17, only if GB is dead after 12/25): CAR ML v SEA + LAR ML v SEA (SEA-out hedge)', STAKE['N5'] * open5,
    STAKE['N5'] * dec('CAR', 17) * dec('LAR', 18) * h5, h5, 'W17 CAR v SEA + W18 LAR v SEA (2-leg DKP/BKR open; place before W17 kickoff)', 'DKP winnings / reserve', 'off (DKP)', 17)
# ---- direct alternatives (comparison only; not in the recommended totals)
W2 = np.load(os.path.join(R, 'scratch/m7-worlds.npz')); Pcf = W2['Pcf']
def kalshi(suffix, side='yes'):
    q = [v for kk, v in KQ.items() if kk.endswith(suffix)][0]; ask = q['yes_ask'] if side == 'yes' else 100 - q['yes_bid']; a = ask / 100; return ask, a + 0.07 * a * (1 - a)
ALT = []
for aid, desc, stake, unit, payfn in [
    ('ALT-K-DEN16', 'Kalshi DEN beats BUF 12/25 YES', 20, kalshi('26DEC25BUFDEN-DEN'), lambda: a16.astype(float)),
    ('ALT-K-BUF2-NO', 'Kalshi BUF #2 seed or better NO (pays if BUF #3 or lower)', 10, kalshi('SEEDOU-27-BUF2', 'no'), lambda: SC['S1b'].astype(float)),
    ('ALT-K-DENWEST', 'Kalshi DEN wins AFC West YES', 20, kalshi('AFCWEST-27-DEN'), lambda: (S[:, IDX['DEN']].astype(int) > 0).astype(float) * 0 + 0),
    ('ALT-K-SEA-NO', 'Kalshi SEA makes playoffs NO', 10, kalshi('PLAYOFF-27-SEA', 'no'), lambda: (S[:, IDX['SEA']] == 0).astype(float)),
    ('ALT-K-GB-NO', 'Kalshi GB makes playoffs NO (M6: not recommended)', 20, kalshi('PLAYOFF-27-GB', 'no'), lambda: (S[:, IDX['GB']] == 0).astype(float)),
    ('ALT-BEO-DEN-AFC', 'BEO DEN AFC champion +600 (12/15 capture)', 10, (None, 1 / 7), lambda: Pcf[:, IDX['DEN']].astype(float))]:
    ask, cost1 = unit; pay = stake / cost1 * payfn()
    if aid == 'ALT-K-DENWEST':
        dw = np.concatenate([c['divw'] for c in ch])[:, IDX['DEN']]; pay = stake / cost1 * dw
    net = pay - stake
    ALT.append(dict(id=aid, title=desc, stake=stake, price=f'{ask}c' if ask else '+600', payout_if_hit=round(stake / cost1, 2), e_net=round(float(net.mean()), 2),
                    cols={c: dict(p_hit=round(float((pay[m] > 0).mean() if aid != 'ALT-BEO-DEN-AFC' else Pcf[m, IDX['DEN']].mean()), 3), e_net=round(float(net[m].mean()), 1)) for c, m in COLS.items()}))
# ---- positions hurt per scenario
bk = json.load(open(os.path.join(M7, 'live-book.json')))['book']; PRS = [tuple(x.split('-')) for x in W2['pairs']]; Psb = W2['Psb']; Ppr = W2['Ppr']; G = {}
for b in bk:
    kk = b['key']; lb = 'SB ' + kk[1] if kk[0] == 'SB' else (f'{kk[1]}-{kk[2]}' if kk[0] == 'PAIR' else f'{kk[0]} {kk[1]}')
    r = b['ret'] * (Psb[:, IDX[kk[1]]] if kk[0] == 'SB' else Ppr[:, PRS.index((kk[1], kk[2]))] if kk[0] == 'PAIR' else (S[:, IDX['GB']] > 0) if kk[0] == 'PLAYOFFS' else np.ones(N))
    g = G.setdefault(lb, [0.0, np.zeros(N)]); g[0] += b['stake']; g[1] = g[1] + r
for kx, m in SC.items():
    scen[kx]['positions_hurt'] = [f'{l} (stake ${G[l][0]:.2f}) {float(G[l][1][m].mean() - G[l][1].mean()):+.1f}' for l in sorted(G, key=lambda l: float(G[l][1][m].mean() - G[l][1].mean()))[:5]
                                  if float(G[l][1][m].mean() - G[l][1].mean()) < -1]
# ---- matrix + totals
rows = []; Hn = np.zeros(N); Hcash = np.zeros(N)
for p in P:
    net = p['pay'] - p['cost']; r = dict(id=p['id'], title=p['title'], legs=p['legs'], funding=p['funding'], bankroll=p['bankroll'], week=p['week'], note=p['note'],
                                         max_cost=round(float(p['cost'].max()), 2), exp_cost=round(float(p['cost'].mean()), 2), max_pay=round(float(p['pay'].max()), 2),
                                         p_hit=pr(p['hit']), e_net=round(float(net.mean()), 2), cols={})
    for c, m in COLS.items(): r['cols'][c] = dict(p_hit=round(float(p['hit'][m].mean()), 3), e_net=round(float(net[m].mean()), 1))
    rows.append(r)
    if not p['id'].startswith('L-'): Hn += net
    Hn_leg = None
Ht = Hn + sum((p['pay'] - p['cost']) for p in P if p['id'].startswith('L-'))
def sumry(X):
    sw = np.maximum(0, np.where(gbin, X[gbin].mean(), X[~gbin].mean()) - X)
    return dict(ev=round(float(X.mean()), 1), p_neg=pr(X < 0), bad_within=round(float(sw.mean()), 1), e_in_S1=round(float(X[SC['S1']].mean()), 1), e_fine=round(float(X[COLS['fine']].mean()), 1))
newcost = sum(p['cost'] for p in P if not p['id'].startswith('L-'))
cash = {f'W{w}': round(float(sum(p['cost'].max() for p in P if p['week'] == w and not p['id'].startswith('L-'))), 2) for w in (15, 16, 17, 18)}
out = dict(generated='m7_design.py', quotes=os.path.basename(QF), mu=round(float(mu), 1), stakes=STAKE, scenarios=scen, columns={c: dict(p=pr(m), ev_given=round(float(V[m].mean()), 1)) for c, m in COLS.items()},
           coverage_of_bad_world_loss=cover, w15_branches=br, w16_leverage=lev16, carrier=carrier, legs={f'{t} W{w}': v for (t, w), v in LEG.items()}, pieces=rows, alternatives=ALT,
           book_before=sumry(V), book_after_new_pieces=sumry(V + Hn), book_after_incl_legacy=sumry(V + Ht),
           new_stake_max=round(float(sum(p['cost'].max() for p in P if not p['id'].startswith('L-') and p['id'] != 'N5')) + STAKE['RESERVE'], 2), new_stake_expected=round(float(newcost.mean()), 2), cash_max_by_week=cash)
json.dump(out, open(os.path.join(M7, 'hedge-network.json'), 'w'), indent=1)
print('scen:', ' | '.join(f"{k} p{v['p']:.3f} hurt{v['hurt_vs_mu']:+.0f} shW{v['share_bad_within_gb_stratum']:.2f} shB{v['share_bad_whole_book']:.2f}" for k, v in scen.items()))
print('cover within/whole', cover, '| cols', {c: pr(m) for c, m in COLS.items()})
for k in ('S1', 'S1a', 'S1b', 'S3'):
    for d in scen[k]['defining_sets'][:2]: print(f"  {k}: {' + '.join(d['results'])} | p {d['p_set']} P(E|set) {d['p_E_given_set']} share {d['share_of_E']}")
for b in br: print('  ', b)
print('carrier', CT, carrier['game'], carrier['hedge_leg']['p_mkt'], carrier['delta'], '| W16 lev', [(x['game'], x['delta']) for x in sorted(lev16, key=lambda x: -abs(x['delta']))[:6]])
for r in rows: print(f"  {r['id']:12} cost {r['max_cost']:6.2f} maxpay {r['max_pay']:7.1f} p {r['p_hit']:.3f} Enet {r['e_net']:+6.2f} | " + ' '.join(f"{c}:{v['p_hit']:.2f}/{v['e_net']:+.0f}" for c, v in r['cols'].items()))
print('before', out['book_before']); print('after new', out['book_after_new_pieces']); print('after +legacy', out['book_after_incl_legacy'])
for a in ALT: print(f"  {a['id']:15} ${a['stake']} @{a['price']} pays {a['payout_if_hit']:.0f} Enet {a['e_net']:+.2f} | " + ' '.join(f"{c}:{v['p_hit']:.2f}/{v['e_net']:+.0f}" for c, v in a['cols'].items()))
print('new stake max', out['new_stake_max'], 'expected', out['new_stake_expected'], 'cash by week', cash)
