"""M6 step 3b: P(GB out | GB 4-0) (model + market), path decomposition, minimal kill sets, per-game leverage, W15 conditional table,
and the unconditional sim cross-check (m2/sim chunks 1-4). Run from repo root after m6_nofault.py.  Out: m6/nofault-results.json"""
import os, sys, json, itertools, collections, numpy as np
R0 = os.getcwd(); H = os.path.join(R0, 'reports/futures/endgame-2026'); M6 = os.path.join(H, 'm6'); sys.path.insert(0, os.path.join(H, 'scripts'))
from tiebreakers import IDX, TEAMS
Z = np.load(os.path.join(M6, 'nofault-enum.npz')); M = json.load(open(os.path.join(M6, 'nofault-meta.json')))
pm, pk = Z['p_out_model'], Z['p_out_mktbg']; ei, gi, GM = M['enum_idx'], M['gb_idx'], M['games']; E = [GM[k] for k in ei]; n = len(E); N = 2 ** n; C = np.arange(N)
bit = lambda j: (C >> j) & 1
def pc(key):
    p = np.ones(N)
    for j, g in enumerate(E): p *= np.where(bit(j) == 1, g[key], 1 - g[key])
    return p
PCm, PCk = pc('p_home_model'), pc('p_home_mkt')
lab = lambda j, b: f"W{E[j]['week']} {E[j]['away']}@{E[j]['home']} -> {E[j]['home'] if b else E[j]['away']}"
res = dict(p_out_given_4_0=dict(model=round(float((PCm * pm).sum()), 4), market=round(float((PCk * pk).sum()), 4)))
gbp = {k: [GM[i] for i in gi] for k in ('g',)}['g']
pgb = lambda key: float(np.prod([g[key] if g['home'] == 'GB' else 1 - g[key] for g in gbp]))
res['p_gb_4_0'] = dict(model=round(pgb('p_home_model'), 4), market=round(pgb('p_home_mkt'), 4), games=[f"W{g['week']} {g['away']}@{g['home']} GB p={g['p_home_model'] if g['home']=='GB' else 1-g['p_home_model']:.3f}/{g['p_home_mkt'] if g['home']=='GB' else 1-g['p_home_mkt']:.3f}" for g in gbp])
# per-game leverage: P(out | 4-0, home wins) vs away wins (model)
lev = []
for j, g in enumerate(E):
    h = bit(j) == 1; ph = (PCm[h] * pm[h]).sum() / PCm[h].sum(); pa = (PCm[~h] * pm[~h]).sum() / PCm[~h].sum()
    lev.append(dict(game=f"W{g['week']} {g['away']}@{g['home']}", p_home_model=g['p_home_model'], p_home_mkt=g['p_home_mkt'], mkt_src=g['mkt_src'],
                    p_out_if_home=round(float(ph), 3), p_out_if_away=round(float(pa), 3), kill_side=g['home'] if ph > pa else g['away']))
res['leverage'] = sorted(lev, key=lambda x: -abs(x['p_out_if_home'] - x['p_out_if_away']))
# path decomposition (model): last-spot taker + deciding step
paths = collections.defaultdict(float); stepw = collections.defaultdict(float)
for c in range(N):
    if pm[c] <= 0: continue
    d = M['detail'][str(c)]; tot = sum(v for _, v in d['steps']) or 1
    for (st, v) in d['steps']:
        w = PCm[c] * pm[c] * v / tot; stepw[st.split(' [')[0]] += w
        paths[st] += w
res['steps_model'] = {k: round(v, 4) for k, v in sorted(stepw.items(), key=lambda x: -x[1])}
res['top_paths_model'] = [(k, round(v, 4)) for k, v in sorted(paths.items(), key=lambda x: -x[1])[:12]]
# minimal certain kill sets (all completions out with p>=0.999 under both backgrounds)
out = (pm >= 0.999) & (pk >= 0.999); found = []
for size in range(1, 9):
    for S in itertools.combinations(range(n), size):
        Sm = sum(1 << j for j in S); keys = C & Sm
        bad = np.bincount(keys, weights=(~out).astype(float), minlength=N)
        for a in range(1 << size):
            am = sum(((a >> i) & 1) << j for i, j in enumerate(S))
            if bad[am] > 0: continue
            if any((Sm & fs) == fs and (am & fs) == fa for fs, fa in found): continue
            found.append((Sm, am))
ks = []
for Sm, am in found:
    J = [j for j in range(n) if (Sm >> j) & 1]
    p_m = float(np.prod([E[j]['p_home_model'] if (am >> j) & 1 else 1 - E[j]['p_home_model'] for j in J]))
    p_k = float(np.prod([E[j]['p_home_mkt'] if (am >> j) & 1 else 1 - E[j]['p_home_mkt'] for j in J]))
    ks.append(dict(results=[lab(j, (am >> j) & 1) for j in J], n=len(J), p_model=round(p_m, 4), p_market=round(p_k, 4), weeks=sorted({E[j]['week'] for j in J}),
                   confirmed_after_week=max(E[j]['week'] for j in J)))
ks.sort(key=lambda x: -x['p_model']); res['kill_sets_certain'] = ks; res['n_kill_sets'] = len(ks)
covered = np.zeros(N, bool)
for Sm, am in found: covered |= (C & Sm) == am
res['p_covered_by_certain_kill_sets'] = dict(model=round(float(PCm[covered].sum()), 4), market=round(float(PCk[covered].sum()), 4))
res['p_out_sov_sos_dependent'] = dict(model=round(float((PCm * pm)[(pm > 0) & (pm < 0.999)].sum()), 4), market=round(float((PCk * pk)[(pk > 0) & (pk < 0.999)].sum()), 4))
# W15 conditional table: P(out | 4-0, W15 results)
w15 = [j for j in range(n) if E[j]['week'] == 15]; tab = []
for a in range(1 << len(w15)):
    mask = np.ones(N, bool)
    for i, j in enumerate(w15): mask &= bit(j) == ((a >> i) & 1)
    tab.append(dict(results=[lab(j, (a >> i) & 1) for i, j in enumerate(w15)], p_model=round(float(PCm[mask].sum()), 4),
                    p_out_model=round(float((PCm * pm)[mask].sum() / PCm[mask].sum()), 3), p_out_market=round(float((PCk * pk)[mask].sum() / PCk[mask].sum()), 3)))
res['w15_conditional'] = sorted(tab, key=lambda x: -x['p_out_model'])
# unconditional sim cross-check (model)
S = np.concatenate([np.load(os.path.join(H, f'm2/sim/chunk-{s}.npz'))['seeds'] for s in (1, 2, 3, 4)])
HS = np.concatenate([np.load(os.path.join(H, f'm2/sim/chunk-{s}.npz'))['home_sign'] for s in (1, 2, 3, 4)])
gbw = sum(((HS[:, k] == (1 if GM[k]['home'] == 'GB' else -1))).astype(int) for k in gi); inn = S[:, IDX['GB']] > 0
res['sim_crosscheck'] = dict(n=int(len(S)), p_gb_in=round(float(inn.mean()), 4), p_4_0=round(float((gbw == 4).mean()), 4),
                             p_in_given={str(w): round(float(inn[gbw == w].mean()), 4) if (gbw == w).any() else None for w in range(5)},
                             p_wins={str(w): round(float((gbw == w).mean()), 4) for w in range(5)},
                             seed_dist_given_4_0={str(s): round(float((S[gbw == 4, IDX['GB']] == s).mean()), 4) for s in range(8)},
                             nfc_po={t: round(float((S[:, IDX[t]] > 0).mean()), 3) for t in ('SF', 'CHI', 'DET', 'MIN', 'SEA', 'LAR', 'GB', 'NYG', 'CAR', 'WAS')})
json.dump(res, open(os.path.join(M6, 'nofault-results.json'), 'w'), indent=1)
print(json.dumps({k: res[k] for k in ('p_out_given_4_0', 'p_gb_4_0', 'n_kill_sets', 'p_covered_by_certain_kill_sets', 'p_out_sov_sos_dependent', 'steps_model')}))
print(json.dumps(res['sim_crosscheck']))
for x in res['leverage']: print('LEV', x['game'], x['p_home_model'], x['p_home_mkt'], 'out|H', x['p_out_if_home'], 'out|A', x['p_out_if_away'], 'kill', x['kill_side'])
for x in ks[:12]: print('KS', x['p_model'], x['p_market'], 'W', x['confirmed_after_week'], ' + '.join(r.split(' -> ')[1] + '(' + r.split(' ')[1] + ')' for r in x['results']))
for p in res['top_paths_model'][:8]: print('PATH', p)
