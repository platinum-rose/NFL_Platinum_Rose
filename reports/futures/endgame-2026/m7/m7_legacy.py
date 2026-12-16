"""M7b: legacy BKR open-spot liquidation (fill or kill by W18) + fresh postseason open parlays.
Plan L*: all five legacy TOTALS in W15 (kill-or-double this week; 731063264 cashes); survivors' SIDES by rule:
smallest survivor -> DEN ML v BUF 12/25; others after 12/25: DEN beat BUF & S1 open -> DEN v LAC W18 (largest), then edge sides;
S1 locked or BUF won -> SEA @LAR W18 if GB alive (M6-consistent) else LAR v SEA W18 (largest), then edge sides.
Baseline L0: same totals, every side an unrelated edge-neutral -110 side. Totals/edge sides = independent coin flips at -110 (seeded).
Usage (repo root, after m7_design.py): python3 reports/futures/endgame-2026/m7/m7_legacy.py  -> m7/legacy-plan.json"""
import os, sys, json, glob, numpy as np
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026'); M7 = os.path.join(H, 'm7')
sys.path.insert(0, os.path.join(H, 'scripts')); from tiebreakers import IDX
V = np.load(os.path.join(R, 'scratch/m7-worlds.npz'))['V'].astype(float)
ch = [np.load(f) for f in sorted(glob.glob(os.path.join(H, 'm2/sim/chunk-[1-4].npz')))]
S = np.concatenate([c['seeds'] for c in ch]); HS = np.concatenate([c['home_sign'] for c in ch]); N = len(S)
GP = json.load(open(os.path.join(H, 'm2/game-probs.json')))['games']; J = json.load(open(os.path.join(M7, 'hedge-network.json'))); LG = J['legs']
def won(t, wk):
    k = [i for i, g in enumerate(GP) if g['week'] == wk and t in (g['home'], g['away'])][0]; return HS[:, k] == (1 if GP[k]['home'] == t else -1)
def dec(t, wk):
    key = f'{t} W{wk}'
    if key in LG: return LG[key]['dec']
    k = [i for i, g in enumerate(GP) if g['week'] == wk and t in (g['home'], g['away'])][0]; p = GP[k]['p_home'] if GP[k]['home'] == t else 1 - GP[k]['p_home']; return 1 / (p + 0.0225)
EQ = {'731536472': 77.01, '731062665': 104.32, '730888303': 312.64, '730737412': 238.90}; E1 = ('731063264', 401.68); D110 = 1 + 100 / 110
rng = np.random.default_rng(5); T = rng.random((N, 5)) < 0.5; Ec = rng.random((N, 4)) < 0.5   # totals; edge-side coins
S1 = S[:, IDX['BUF']] != 1; S1b = (S[:, IDX['BUF']] == 0) | (S[:, IDX['BUF']] >= 3); gbin = S[:, IDX['GB']] > 0
S3 = (S[:, IDX['SEA']] == 0) & ~gbin; S2 = won('GB', 15) & won('GB', 16) & won('GB', 17) & won('GB', 18) & ~gbin; fine = ~(S1 | S2 | S3)
key = np.zeros(N, int)
for i, m in enumerate([won('BUF', 15), won('DEN', 15), won('DEN', 16), won('KC', 15), won('KC', 16)]): key |= m.astype(int) << i
pS1 = np.zeros(N)
for u in np.unique(key): pS1[key == u] = S1[key == u].mean()
Dw = won('DEN', 16); Lk = pS1 >= 0.85; gba = won('GB', 15) & won('GB', 16)
den16 = (dec('DEN', 16), Dw); den18 = (dec('DEN', 18), won('DEN', 18)); sea18 = (dec('SEA', 18), won('SEA', 18)); lar18 = (dec('LAR', 18), won('LAR', 18))
def run(aligned):
    tk = sorted(EQ); eqT = np.stack([EQ[t] * D110 * T[:, i] for i, t in enumerate(tk)], 1); surv = eqT > 0
    pay = np.zeros((N, 4)); used = np.zeros((N, 4), bool); side = np.empty((N, 4), object)
    order_small = np.argsort(np.where(surv, eqT, np.inf), 1)   # smallest survivor first
    for s in range(N):
        sv = [j for j in order_small[s] if surv[s, j]]
        if not sv: continue
        legs = []
        if aligned:
            small = [j for j in sv if tk[j] in ('731536472', '731062665')] if aligned == 'small' else sv[:1]
            first = small[0] if small else None
            if first is not None: legs.append((first, 'DEN v BUF W16', den16))
            rest = sorted([j for j in sv if j != first], key=lambda j: -eqT[s, j])
            if aligned == 'full' and Dw[s] and not Lk[s]: pri = [('DEN v LAC W18', den18)]
            else: pri = [('SEA @LAR W18', sea18)] if gba[s] else [('LAR v SEA W18', lar18)]
            for n_, j in enumerate(rest): legs.append((j, pri[n_][0], pri[n_][1]) if n_ < len(pri) else (j, 'edge side W17-18', (D110, Ec[:, j])))
        else:
            legs = [(j, 'edge side', (D110, Ec[:, j])) for j in sv]
        for j, nm, (d, w) in legs: pay[s, j] = eqT[s, j] * d * w[s]; side[s, j] = nm
    return pay, eqT
out = {}
for nm, al in (('L_full_S1', 'full'), ('L_any_survivor_DEN', 'half'), ('L_recommended', 'small'), ('L0_unrelated', False)):
    pay, eqT = run(al); P = pay.sum(1) + E1[1] * D110 * T[:, 4]; tot = sum(EQ.values()) + E1[1]; X = V + P - tot
    sw = np.maximum(0, np.where(gbin, X[gbin].mean(), X[~gbin].mean()) - X)
    out[nm] = dict(e_proceeds=round(float(P.mean()), 1), p_zero=round(float((P == 0).mean()), 3), p_ge_500=round(float((P >= 500).mean()), 3),
                   e_given={k: round(float(P[m].mean()), 0) for k, m in (('S1', S1), ('S1b', S1b), ('S2', S2), ('S3', S3), ('fine', fine))},
                   book_plus_legacy=dict(ev=round(float(X.mean()), 1), sd=round(float(X.std()), 0), bad_within=round(float(sw.mean()), 1), e_S1=round(float(X[S1].mean()), 0), e_fine=round(float(X[fine].mean()), 0)),
                   by_date=dict(dec21=round(float((E1[1] * D110 * T[:, 4]).mean()), 0), dec28=None))
Vb = V; swb = np.maximum(0, np.where(gbin, Vb[gbin].mean(), Vb[~gbin].mean()) - Vb)
out['book_alone'] = dict(ev=round(float(V.mean()), 1), sd=round(float(V.std()), 0), bad_within=round(float(swb.mean()), 1), e_S1=round(float(V[S1].mean()), 0), e_fine=round(float(V[fine].mean()), 0))
out['legacy_equity'] = round(sum(EQ.values()) + E1[1], 2); out['p_survive_w15_each'] = 0.5
f1 = 30 * dec('DEN', 16); out['F1_DEN_carrier'] = dict(stake=30, equity_into_playoffs=round(f1, 2), p_alive=round(float(Dw.mean()), 3), p_alive_given_S1=round(float(Dw[S1].mean()), 3), p_alive_given_S1b=round(float(Dw[S1b].mean()), 3), p_alive_fine=round(float(Dw[fine].mean()), 3))
f2 = dec('DEN', 16) * dec('DEN', 18); out['F1b_DEN_DEN_carrier'] = dict(mult=round(f2, 3), p_alive=round(float((Dw & won('DEN', 18)).mean()), 3), p_alive_given_S1=round(float((Dw & won('DEN', 18))[S1].mean()), 3))
json.dump(out, open(os.path.join(M7, 'legacy-plan.json'), 'w'), indent=1)
for k, v in out.items(): print(k, v)
