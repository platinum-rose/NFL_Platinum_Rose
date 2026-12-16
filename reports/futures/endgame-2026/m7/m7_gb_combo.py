"""M7d: how the legacy side fills (LEGACY-PLAN.md) and the forward GB pieces (M6 ladder + W16 opens, optional F-GB postseason carrier) work together,
by GB world. Usage (repo root, after m7_legacy_sides.py): python3 reports/futures/endgame-2026/m7/m7_gb_combo.py -> m7/gb-combo.json"""
import os, sys, json, glob, numpy as np
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026'); M7 = os.path.join(H, 'm7')
sys.path.insert(0, os.path.join(H, 'scripts')); from tiebreakers import IDX
W = np.load(os.path.join(R, 'scratch/m7-worlds.npz')); V = W['V'].astype(float); Psb, Ppr = W['Psb'], W['Ppr']; PRS = [tuple(p.split('-')) for p in W['pairs']]
ch = [np.load(f) for f in sorted(glob.glob(os.path.join(H, 'm2/sim/chunk-[1-4].npz')))]
S = np.concatenate([c['seeds'] for c in ch]); HS = np.concatenate([c['home_sign'] for c in ch]); N = len(S)
GP = json.load(open(os.path.join(H, 'm2/game-probs.json')))['games']; HN = json.load(open(os.path.join(M7, 'hedge-network.json'))); LG = HN['legs']
VAR = os.environ.get('LEGACY_VARIANT', ''); SUF = f'-{VAR}' if VAR else ''
LP = json.load(open(os.path.join(M7, f'legacy-sides-plan{SUF}.json')))['plan']; book = json.load(open(os.path.join(M7, 'live-book.json')))['book']
def won(t, wk):
    k = [i for i, g in enumerate(GP) if g['week'] == wk and t in (g['home'], g['away'])][0]; return HS[:, k] == (1 if GP[k]['home'] == t else -1)
def dec(t, wk):
    if f'{t} W{wk}' in LG: return LG[f'{t} W{wk}']['dec']
    k = [i for i, g in enumerate(GP) if g['week'] == wk and t in (g['home'], g['away'])][0]; p = GP[k]['p_home'] if GP[k]['home'] == t else 1 - GP[k]['p_home']; return 1 / (p + 0.0225)
# GB-linked positions
vgb = np.zeros(N); sgb = 0.0
for b in book:
    k = b['key']
    if 'GB' not in k[1:]: continue
    sgb += b['stake']; vgb += b['ret'] * (Psb[:, IDX['GB']] if k[0] == 'SB' else Ppr[:, PRS.index((k[1], k[2]))] if k[0] == 'PAIR' else (S[:, IDX['GB']] > 0))
vgb -= sgb; vrest = V - vgb
GBW = [won('GB', w) for w in (15, 16, 17, 18)]; nw = sum(g.astype(int) for g in GBW); gbin = S[:, IDX['GB']] > 0
ST = {'GB makes it': gbin, 'GB 4-0, misses (no-fault)': (nw == 4) & ~gbin, 'GB 3-1, misses': (nw == 3) & ~gbin, 'GB 2-2 or worse, misses': (nw <= 2) & ~gbin}
lossCHI = ~GBW[1]
# M6 pieces
dA15 = (1 + 100 / 930) * (1 + 100 / 660) * 2.79
hitA = GBW[0] & won('SEA', 15) & won('DET', 15) & GBW[1] & won('SEA', 16) & GBW[2] & won('SEA', 17) & GBW[3] & won('SEA', 18)
m6 = 2.5 * dA15 * np.prod([dec(t, w) for t, w in (('GB', 16), ('SEA', 16), ('GB', 17), ('SEA', 17), ('GB', 18), ('SEA', 18))]) * hitA - 2.5
oL = GBW[0] & won('LAR', 15); hL = oL & GBW[1] & won('LAR', 16) & GBW[2] & won('LAR', 17) & GBW[3] & won('LAR', 18)
m6 += 2.6 * np.prod([dec(t, w) for t, w in (('GB', 16), ('LAR', 16), ('GB', 17), ('LAR', 17), ('GB', 18), ('LAR', 18))]) * hL - 2.6 * oL
oS = GBW[0] & won('SEA', 15) & ~won('DET', 15); hS = oS & GBW[1] & won('SEA', 16) & GBW[2] & won('SEA', 17) & GBW[3] & won('SEA', 18)
m6 += 6.5 * np.prod([dec(t, w) for t, w in (('GB', 16), ('SEA', 16), ('GB', 17), ('SEA', 17), ('GB', 18), ('SEA', 18))]) * hS - 6.5 * oS
# legacy fills (sides only)
leg = np.zeros(N); legA = np.zeros(N); per = {}
for r in LP:
    hit = np.ones(N, bool); m = 1.0
    for x in r['legs']:
        t = x['leg'].split()[0]; wk = int(x['leg'].rsplit('W', 1)[1]); hit &= won(t, wk); m *= x['dec']
    pay = r['equity'] * m * hit; leg += pay - r['equity']; per[r['ticket']] = pay
    if r['ticket'] == '731536472': legA = pay - r['equity']
# optional F-GB: GB ML v DET W18 + 1 OPEN side kept for the playoffs, $40 from legacy proceeds; placed W18 only if GB is still alive (won W16+W17)
openF = GBW[1] & GBW[2]; fgb_alive = openF & GBW[3]; fgb_eq = 40 * dec('GB', 18)
rows = []
for nm, m in ST.items():
    rows.append(dict(world=nm, p=round(float(m.mean()), 4), gb_positions=round(float(vgb[m].mean()), 0), rest_of_book=round(float(vrest[m].mean()), 0),
                     m6_net=round(float(m6[m].mean()), 1), legacy_731536472_net=round(float(legA[m].mean()), 0), legacy_all_net=round(float(leg[m].mean()), 0),
                     combined=round(float((V + m6 + leg)[m].mean()), 0), lost_to_CHI=round(float(lossCHI[m].mean()), 2), legacy_cash_back=round(float(sum(per.values())[m].mean()), 0),
                     FGB_alive=round(float(fgb_alive[m].mean()), 2)))
out = dict(gb_stake=round(sgb, 2), rows=rows, fgb=dict(stake=40, equity_into_playoffs=round(fgb_eq, 2), p_alive=round(float(fgb_alive.mean()), 3), p_alive_given_gb_in=round(float(fgb_alive[gbin].mean()), 3),
           p_gb_in_given_alive=round(float(gbin[fgb_alive].mean()), 3), p_placed=round(float(openF.mean()), 3)),
           a_ticket=dict(p_hit_if_gb_loses_to_chi=round(float((per['731536472'] > 0)[lossCHI].mean()), 3), pays=round(float(per['731536472'].max()), 2)))
json.dump(out, open(os.path.join(M7, f'gb-combo{SUF}.json'), 'w'), indent=1)
print('GB stake', out['gb_stake']); [print(r) for r in rows]; print(out['fgb']); print(out['a_ticket'])
