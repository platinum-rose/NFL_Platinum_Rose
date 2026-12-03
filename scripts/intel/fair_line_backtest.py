"""Fair-line model backtest: hand weights vs OLS vs ridge (+rest, +QB change). Spec: docs/specs/fair-line-backtest-spec.md.
Inputs: data/nflverse/games/games-2026-12-02.csv, data/nflverse/derived/team-games-2022-2026.csv (scripts/intel/fair_line_team_games.py),
        data/official-picks/closing-lines-2026.json (cross-check of spread_line).
Pregame features only (season-to-date thru week N-1). Early-week partial pooling: value = (n*cur + K0*RHO*prior)/(n+K0),
prior = previous season's full-year value, K0=4 games, RHO=0.6 (prior regressed 40% to the mean). Week 1 = 0.6*prior.
Fit 2023-25 REG; ridge lambda picked by fitting 2023-24 and scoring 2025 (never 2026). Score 2026 REG W1-12.
Out: reports/intel/backtest/fair-line-backtest-2026.md + fair-line-backtest-coefs-2026.json"""
import os, json, numpy as np, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = lambda *a: os.path.join(R, *a)
K0, RHO, CAP, HFA, W = 4, 0.6, 24, 1.5, (0.40, 0.40, 0.20)
SHRINK, REST_CLIP, NBOOT = 0.50, 7, 2000
HFA_ALT = 2.2  # HFA-only test (Andy 12/2): hand weights with the fitted 2023-25 HFA
rng = np.random.default_rng(13)

G = pd.read_csv(P('data/nflverse/games/games-2026-12-02.csv'))
G = G[(G.game_type == 'REG') & G.season.between(2022, 2026) & G.result.notna()].copy()
TG = pd.read_csv(P('data/nflverse/derived/team-games-2022-2026.csv'))
pts = pd.concat([G[['game_id', 'home_team', 'result']].rename(columns={'home_team': 'team'}).assign(m=lambda x: x.result),
                 G[['game_id', 'away_team', 'result']].rename(columns={'away_team': 'team'}).assign(m=lambda x: -x.result)])[['game_id', 'team', 'm']]
TG = TG.merge(pts, on=['game_id', 'team'])
TG['mc'] = TG.m.clip(-CAP, CAP); TG['ypp_g'] = TG.yds / TG.plays - TG.opp_yds / TG.opp_plays

def ratings(df):
    """Season-to-date ratings from team-game rows: SRS (capped margins), net EPA/play (play-weighted), net YPP (mean of games), n."""
    if df.empty: return pd.DataFrame(columns=['srs', 'epa', 'ypp', 'n'])
    a = df.groupby('team').agg(n=('mc', 'size'), mov=('mc', 'mean'), e=('epa', 'sum'), p=('plays', 'sum'), oe=('opp_epa', 'sum'), op=('opp_plays', 'sum'), ypp=('ypp_g', 'mean'))
    a['epa'] = a.e / a.p - a.oe / a.op
    opps = df.groupby('team').opp.apply(list); srs = pd.Series(0.0, index=a.index)
    for _ in range(100):
        new = a.mov + opps.apply(lambda o: np.mean([srs.get(t, 0.0) for t in o])); srs = new - new.mean()
    a['srs'] = srs
    return a[['srs', 'epa', 'ypp', 'n']]

final = {s: ratings(TG[TG.season == s]) for s in range(2022, 2026)}
feat = {}
for s in range(2023, 2027):
    pr = final[s - 1]; sd = TG[TG.season == s]
    for wk in sorted(G[G.season == s].week.unique()):
        cur = ratings(sd[sd.week < wk]); out = {}
        for t in pr.index:
            n = cur.n.get(t, 0) if not cur.empty else 0
            out[t] = {k: (n * (cur.at[t, k] if n else 0) + K0 * RHO * pr.at[t, k]) / (n + K0) for k in ('srs', 'epa', 'ypp')}
        feat[(s, wk)] = pd.DataFrame(out).T

# QB change: starter differs from the team's previous game (week 1 vs last game of prior season)
qb = pd.concat([G[['season', 'week', 'gameday', 'game_id', 'home_team', 'home_qb_id']].set_axis(['season', 'week', 'd', 'game_id', 'team', 'qb'], axis=1),
                G[['season', 'week', 'gameday', 'game_id', 'away_team', 'away_qb_id']].set_axis(['season', 'week', 'd', 'game_id', 'team', 'qb'], axis=1)]).sort_values(['team', 'd'])
qb['chg'] = (qb.qb != qb.groupby('team').qb.shift()).astype(int)
qbc = qb.set_index(['game_id', 'team']).chg

rows = []
for g in G[G.season >= 2023].itertuples():
    f = feat[(g.season, g.week)]; h, a = f.loc[g.home_team], f.loc[g.away_team]
    rows.append(dict(season=g.season, week=g.week, game_id=g.game_id, home=g.home_team, away=g.away_team, y=g.result, line=g.spread_line,
                     srs=h.srs - a.srs, epa=h.epa - a.epa, ypp=h.ypp - a.ypp, hfa=0 if g.location == 'Neutral' else 1,
                     rest=float(np.clip(g.home_rest - g.away_rest, -REST_CLIP, REST_CLIP)),
                     qb=qbc.get((g.game_id, g.away_team), 0) - qbc.get((g.game_id, g.home_team), 0)))
D = pd.DataFrame(rows)

# Baseline (a): fair_lines_w13 recipe. K = slope of net pts/game on the metric across 32 teams, from the same pregame (blended) ratings.
def base_pred(df, hfa=HFA):
    out = []
    for r in df.itertuples():
        f = feat[(r.season, r.week)]
        ke = np.polyfit(f.epa, f.srs, 1)[0]; ky = np.polyfit(f.ypp, f.srs, 1)[0]
        out.append(W[0] * r.srs + W[1] * ke * r.epa + W[2] * ky * r.ypp + hfa * r.hfa)
    return np.array(out)

def fit(df, cols, lam):
    X = df[cols].to_numpy(float); y = df.y.to_numpy(float)
    sd = X.std(0); sd[cols.index('hfa')] = 1.0; Z = X / sd
    pen = np.eye(len(cols)) * lam; pen[cols.index('hfa'), cols.index('hfa')] = 0  # HFA not shrunk
    b = np.linalg.solve(Z.T @ Z + pen, Z.T @ y) / sd
    return dict(zip(cols, b))

pred = lambda df, b: sum(df[c].to_numpy(float) * v for c, v in b.items())
rmse = lambda e: float(np.sqrt(np.mean(np.square(e))))
TR, VA_FIT, VA = D[D.season.between(2023, 2025)], D[D.season.between(2023, 2024)], D[D.season == 2025]
TE = D[(D.season == 2026) & D.line.notna()].reset_index(drop=True)
C3, CR, CQ = ['srs', 'epa', 'ypp', 'hfa'], ['srs', 'epa', 'ypp', 'hfa', 'rest'], ['srs', 'epa', 'ypp', 'hfa', 'rest', 'qb']
lams = [0, 1, 3, 10, 30, 100, 300, 1000, 3000]
def pick(cols):
    sc = {l: rmse(VA.y - pred(VA, fit(VA_FIT, cols, l))) for l in lams}; return min(sc, key=sc.get), sc
L3, sc3 = pick(C3); LR, scR = pick(CR); LQ, scQ = pick(CQ)
M = {'a_hand': None, 'b_ols': fit(TR, C3, 0), 'c_ridge': fit(TR, C3, L3), 'd1_ols_rest': fit(TR, CR, 0), 'd2_ridge_rest': fit(TR, CR, LR),
     'f_ridge_rest_qb': fit(TR, CQ, LQ)}
P26 = {k: (base_pred(TE) if v is None else pred(TE, v)) for k, v in M.items()}; P26['a_hand_hfa22'] = base_pred(TE, HFA_ALT); P26['e_market'] = TE.line.to_numpy(float)
# 2025 walk-forward (fit 2023-24) as a second out-of-sample look (lambda was tuned on 2025, so ridge is mildly favoured there)
V25 = VA[VA.line.notna()].reset_index(drop=True)
P25 = {'a_hand': base_pred(V25), 'a_hand_hfa22': base_pred(V25, HFA_ALT), 'b_ols': pred(V25, fit(VA_FIT, C3, 0)), 'c_ridge': pred(V25, fit(VA_FIT, C3, L3)),
       'd1_ols_rest': pred(V25, fit(VA_FIT, CR, 0)), 'd2_ridge_rest': pred(V25, fit(VA_FIT, CR, LR)), 'f_ridge_rest_qb': pred(V25, fit(VA_FIT, CQ, LQ)),
       'e_market': V25.line.to_numpy(float)}

def ats(p, df, thr, shrink=1.0):
    edge = shrink * (p - df.line.to_numpy(float)); m = np.abs(edge) >= thr
    cov = np.sign(df.y.to_numpy(float) - df.line.to_numpy(float)) * np.sign(edge)
    w, l, pu = int(((cov > 0) & m).sum()), int(((cov < 0) & m).sum()), int(((cov == 0) & m).sum())
    u = w * 100 / 110 - l
    return w, l, pu, (u / (w + l + pu) if w + l + pu else float('nan')), m, cov

def table(PP, df):
    y, line = df.y.to_numpy(float), df.line.to_numpy(float); out = []
    for k, p in PP.items():
        r = dict(model=k, rmse=rmse(y - p), rmse_vs_close=rmse(p - line), mae=float(np.mean(np.abs(y - p))))
        for thr in (1, 2, 3):
            for sh, tag in ((1.0, ''), (SHRINK, 's')):
                w, l, pu, roi, *_ = ats(p, df, thr, sh); r[f'ats{thr}{tag}'] = f'{w}-{l}-{pu}'; r[f'roi{thr}{tag}'] = roi
        out.append(r)
    return pd.DataFrame(out)

T26, T25 = table(P26, TE), table(P25, V25)

# Bootstrap: RMSE and RMSE-vs-close differences vs baseline (model - a_hand; negative = better), ATS units diff at |edge|>=2
n = len(TE); idx = rng.integers(0, n, (NBOOT, n)); y = TE.y.to_numpy(float); line = TE.line.to_numpy(float); B = []
ea, eca = (y - P26['a_hand']) ** 2, (P26['a_hand'] - line) ** 2
def units(p, thr=2):
    _, _, _, _, m, cov = ats(p, TE, thr); return np.where(m, np.where(cov > 0, 100 / 110, np.where(cov < 0, -1.0, 0.0)), 0.0)
ua = units(P26['a_hand'])
for k, p in P26.items():
    if k == 'a_hand': continue
    e, ec, u = (y - p) ** 2, (p - line) ** 2, units(p)
    d1 = np.sqrt(e[idx].mean(1)) - np.sqrt(ea[idx].mean(1)); d2 = np.sqrt(ec[idx].mean(1)) - np.sqrt(eca[idx].mean(1)); d3 = u[idx].sum(1) - ua[idx].sum(1)
    B.append(dict(model=k, d_rmse=rmse(y - p) - rmse(y - P26['a_hand']), d_rmse_ci=np.percentile(d1, [2.5, 97.5]).round(2).tolist(),
                  d_close=rmse(p - line) - rmse(P26['a_hand'] - line), d_close_ci=np.percentile(d2, [2.5, 97.5]).round(2).tolist(),
                  d_units2=float(u.sum() - ua.sum()), d_units2_ci=np.percentile(d3, [2.5, 97.5]).round(1).tolist()))
B = pd.DataFrame(B)

# Rest checks: (1) margin ~ rest + HFA per season; (2) ATS residual (y - line) ~ rest, i.e. does the market already price it
def ols_se(x, yv, X0=None):
    X = np.column_stack([x] + ([] if X0 is None else [X0])); b, *_ = np.linalg.lstsq(X, yv, rcond=None)
    res = yv - X @ b; s2 = res @ res / (len(yv) - X.shape[1]); se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    return round(float(b[0]), 3), round(float(se[0]), 3)
RC = []
for lab, df in (('2023-25', TR), ('2026 W1-12', D[D.season == 2026]), ('all', D)):
    dl = df[df.line.notna()]
    RC.append(dict(sample=lab, n=len(df), margin_per_rest_day=ols_se(df.rest.to_numpy(float), df.y.to_numpy(float), df.hfa.to_numpy(float)),
                   ats_resid_per_rest_day=ols_se(dl.rest.to_numpy(float), (dl.y - dl.line).to_numpy(float), np.ones(len(dl))),
                   games_rest_ne_0=int((df.rest != 0).sum())))
# Cross-check nflverse spread_line vs our DK closing lines
cl = json.load(open(P('data/official-picks/closing-lines-2026.json'))); cl = next(v for v in cl.values() if isinstance(v, list))
cm = pd.DataFrame(cl)[['week', 'home', 'away', 'spread_home_close']].dropna()
xc = TE.merge(cm, on=['week', 'home', 'away'], how='inner'); xc['diff'] = xc.line + xc.spread_home_close
XCHK = dict(matched=len(xc), of=len(TE), mean_abs_diff=round(float(xc['diff'].abs().mean()), 2), n_diff_gt_1=int((xc['diff'].abs() > 1).sum()))

os.makedirs(P('reports/intel/backtest'), exist_ok=True)
coefs = dict(generated='2026-12-02', params=dict(K0=K0, RHO=RHO, CAP=CAP, HFA_hand=HFA, HFA_alt=HFA_ALT, W_hand=W, shrink=SHRINK, rest_clip=REST_CLIP, nboot=NBOOT),
             lambda_choice={'c_ridge': [L3, sc3], 'd2_ridge_rest': [LR, scR], 'f_ridge_rest_qb': [LQ, scQ]},
             fitted_2023_25={k: ({c: round(float(b), 4) for c, b in v.items()} if v else 'hand') for k, v in M.items()},
             rest_checks=RC, spread_line_xcheck=XCHK, n_train=len(TR), n_test_2026=len(TE))
json.dump(coefs, open(P('reports/intel/backtest/fair-line-backtest-coefs-2026.json'), 'w'), indent=1, default=str)
T26.to_csv(P('reports/intel/backtest/fair-line-backtest-2026-table.csv'), index=False); T25.to_csv(P('reports/intel/backtest/fair-line-backtest-2025-table.csv'), index=False)
B.to_json(P('reports/intel/backtest/fair-line-backtest-bootstrap-2026.json'), orient='records', indent=1)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print('TEST 2026', len(TE), 'TRAIN', len(TR)); print(T26.round(3).to_string(index=False)); print(B.to_string(index=False))
print('2025 walk-fwd'); print(T25[['model', 'rmse', 'rmse_vs_close', 'ats1', 'roi1', 'ats2', 'roi2', 'ats3', 'roi3']].round(3).to_string(index=False))
print(json.dumps(dict(lam=coefs['lambda_choice'], coefs=coefs['fitted_2023_25'], rest=RC, xchk=XCHK), default=str))
