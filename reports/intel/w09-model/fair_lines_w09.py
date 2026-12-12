"""Week 9 ANALYTICS-FIRST fair lines + simulations (Andy, Fri 11/06: less expert dependence, more analytic data).
Run from repo root: python3 reports/intel/w09-model/fair_lines_w09.py

Model margin (home-positive, neutral field) = 0.40 * SRS diff + 0.40 * FTN DVOA diff (in points) + 0.20 * net-ypp diff (in points)
  + HFA + QB/injury adjustments.  DVOA and ypp are put in points by an OLS fit of each team's net points per game on that stat (Weeks 1-8).
Fair line = market + 50% of the way to the model line.  Fair total = market + 50% toward a scoring baseline (PF/PA blend, adjusted).
Simulator: scripts/intel/margin-simulator.mjs (calibrated; zero adjustment = exactly 50/50 at the line it is given).
Experts carry ZERO weight in any number; they only appear as a dissent count (>=3 independent picks against the model side = flag).
Market signals (opener move, ticket-vs-money gap, Kalshi) are flags only."""
import csv, json, glob, os, statistics as st, subprocess, collections

W_SRS, W_DVOA, W_YPP = 0.40, 0.40, 0.20
SHRINK = 0.50          # share of the gap between market and model that the fair line moves
HFA = 1.5
NEUTRAL = {'CIN@ATL'}  # Madrid
# Point adjustments to a team's strength (negative = weaker than its season numbers), Claude judgment 11/06, from the Friday news.
ADJ = {'SEA': (-2.5, 'Drew Lock for Sam Darnold (Darnold started W3-W8)'),
       'MIN': (-1.5, 'Carson Wentz for Kyler Murray (Murray started W3-W8)'),
       'CLE': (-1.0, 'Shedeur Sanders for Deshaun Watson'),
       'ARI': (-1.0, 'Gardner Minshew for Jacoby Brissett (traded); Bam Knight OUT'),
       'PHI': (-1.5, 'Joe Milton III starts (McKee benched Wed 11/04 per ESPN/NFL Network; season numbers include 5 Hurts starts); D. Smith OUT, Barkley no designation'),
       'TB':  (+1.0, 'Baker Mayfield back; W4-W6 Jalon Daniels and 0 completions in W8 depress season numbers'),
       'NE':  (-1.0, 'A.J. Brown, Hunter Henry, TreVeyon Henderson OUT'),
       'SF':  (-0.5, 'Mike Evans OUT (Deebo already out W6-W7)'),
       'NYJ': (-0.5, 'Garrett Wilson OUT'),
       'HOU': (-0.3, 'David Montgomery OUT')}
TOTAL_ADJ_SHARE = 0.6  # share of a team's downgrade taken off its own expected points

R = os.path.dirname(os.path.abspath(__file__))
pr = {r['team_abbr']: r['power_rating']['srs'] for r in json.load(open('data/generated/team-profiles/team-power-ratings-2026.json'))['rows']}
pr = {('LAR' if k == 'LA' else k): v for k, v in pr.items()}
TW = list(csv.DictReader(open('data/archive/2026/season/team-weeks.csv', encoding='utf-8')))
fix = {'LA': 'LAR', 'WSH': 'WAS', 'JAC': 'JAX'}
agg = collections.defaultdict(lambda: collections.defaultdict(list))
for r in TW:
    t = fix.get(r['team'], r['team'])
    for k in ('pts', 'opp_pts', 'ypp', 'opp_ypp'): agg[t][k].append(float(r[k]))
net_ppg = {t: st.mean(a['pts']) - st.mean(a['opp_pts']) for t, a in agg.items()}
pf = {t: st.mean(a['pts']) for t, a in agg.items()}; pa = {t: st.mean(a['opp_pts']) for t, a in agg.items()}
net_ypp = {t: st.mean(a['ypp']) - st.mean(a['opp_ypp']) for t, a in agg.items()}
NAME = {'Arizona Cardinals': 'ARI', 'Atlanta Falcons': 'ATL', 'Baltimore Ravens': 'BAL', 'Buffalo Bills': 'BUF', 'Carolina Panthers': 'CAR', 'Chicago Bears': 'CHI',
        'Cincinnati Bengals': 'CIN', 'Cleveland Browns': 'CLE', 'Dallas Cowboys': 'DAL', 'Denver Broncos': 'DEN', 'Detroit Lions': 'DET', 'Green Bay Packers': 'GB',
        'Houston Texans': 'HOU', 'Indianapolis Colts': 'IND', 'Jacksonville Jaguars': 'JAX', 'Kansas City Chiefs': 'KC', 'Las Vegas Raiders': 'LV',
        'Los Angeles Chargers': 'LAC', 'Los Angeles Rams': 'LAR', 'Miami Dolphins': 'MIA', 'Minnesota Vikings': 'MIN', 'New England Patriots': 'NE',
        'New Orleans Saints': 'NO', 'New York Giants': 'NYG', 'New York Jets': 'NYJ', 'Philadelphia Eagles': 'PHI', 'Pittsburgh Steelers': 'PIT',
        'San Francisco 49ers': 'SF', 'Seattle Seahawks': 'SEA', 'Tampa Bay Buccaneers': 'TB', 'Tennessee Titans': 'TEN', 'Washington Commanders': 'WAS'}
ftn_dir = sorted(glob.glob('data/research-intel/source-evidence/*-ftn-stats-iq'))[-1]
def ftn(tbl):
    return {NAME[r['Team']]: float(r['DVOA'].replace('%', '')) for r in csv.DictReader(open(f'{ftn_dir}/stats-iq-{tbl}.csv', encoding='utf-8-sig')) if r['Team'] in NAME}
dvoa = {t: o - ftn('team-defense-efficiency')[t] for t, o in ftn('team-offense-efficiency').items()}
def ols(x):  # points per unit of stat (through the origin after centering)
    ts = [t for t in net_ppg if t in x]; mx = st.mean(x[t] for t in ts); my = st.mean(net_ppg[t] for t in ts)
    b = sum((x[t] - mx) * (net_ppg[t] - my) for t in ts) / sum((x[t] - mx) ** 2 for t in ts)
    r = st.correlation([x[t] for t in ts], [net_ppg[t] for t in ts]); return b, r
K_DVOA, R_DVOA = ols(dvoa); K_YPP, R_YPP = ols(net_ypp)

AN_PATH = os.environ.get('W9_MARKET', 'reports/engineering/week9-an-browser-pull-2026-11-07-sat/raw.json')
AN = json.load(open(AN_PATH))
# Optional market override (home line, total) per game, e.g. Bookmaker lines: {"CIN@ATL": [3, 52.5], ...}
OVR = json.load(open(os.environ['W9_LINES'])) if os.environ.get('W9_LINES') else {}
OPEN = json.load(open('data/odds/actionnetwork-openers-2026-w09.json'))['games']
SC = {}
for g in json.load(open('data/supercontest/week-09-lines.json'))['games']:
    hm, aw = g['home_team'], g['away_team']
    fav, line = g['favorite_abbr'], float(g['contest_line'])
    SC[frozenset((g['favorite_abbr'], g['underdog_abbr']))] = (fav, line)
KAL = {}
pm = json.load(open('data/prediction-markets/latest.json')); cs = next(v for v in pm.values() if isinstance(v, list) and len(v) > 100)
for c in cs:
    if c.get('series_ticker') == 'KXNFLGAME' and '-26NOV0' in c['ticker']:
        KAL[c['ticker'].split('-')[-1]] = c['implied_probability_pct']
KAL = {('JAX' if k == 'JAC' else k): v for k, v in KAL.items()}

# expert dissent: podcast digest spread/ML picks by side (one vote per speaker per side; teasers excluded). Article selections are reported separately, not counted.
DIG = json.load(open('data/podcasts/youtube-extracted-picks-2026-w09.json'))
def side_votes(aw, hm):
    v = collections.Counter(); seen = set()
    for p in DIG['picks']:
        if p.get('game') != f'{aw}@{hm}': continue
        s = str(p.get('pick')).split()[0]
        if s in (aw, hm) and 'teaser' not in str(p.get('pick')) and (p.get('speaker'), s) not in seen: seen.add((p.get('speaker'), s)); v[s] += 1
    return v

def sim(home_line, total, madj, tadj):
    js = f"import('./scripts/intel/margin-simulator.mjs').then(m=>{{const c=m.loadCalibration();console.log(JSON.stringify(m.analyzeGame({{homeLine:{home_line},total:{total},marginAdj:{madj:.3f},totalAdj:{tadj:.3f}}},c)))}})"
    return json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)

out = []
for s in AN['splits']:
    aw, hm, status, line, sp_t, sp_m, tot, o_t, o_m = s[:9]
    if status == 'complete': continue
    gid = f'{aw}@{hm}'; hfa = 0 if gid in NEUTRAL else HFA
    if gid in OVR: line, tot = OVR[gid]
    adj_h, adj_a = ADJ.get(hm, (0, ''))[0], ADJ.get(aw, (0, ''))[0]
    c_srs = pr[hm] - pr[aw]; c_dvoa = K_DVOA * (dvoa[hm] - dvoa[aw]); c_ypp = K_YPP * (net_ypp[hm] - net_ypp[aw])
    model_margin = W_SRS * c_srs + W_DVOA * c_dvoa + W_YPP * c_ypp + hfa + adj_h - adj_a
    model_line = -model_margin
    fair_line = line + SHRINK * (model_line - line)
    e_h = (pf[hm] + pa[aw]) / 2 + TOTAL_ADJ_SHARE * min(adj_h, 0)
    e_a = (pf[aw] + pa[hm]) / 2 + TOTAL_ADJ_SHARE * min(adj_a, 0)
    base_tot = e_h + e_a; fair_tot = tot + SHRINK * (base_tot - tot)
    madj = -(fair_line - line); tadj = fair_tot - tot
    m = sim(line, tot, madj, tadj)
    row = dict(game=gid, market_home_line=line, market_total=tot,
               components=dict(srs=round(c_srs, 2), dvoa_pts=round(c_dvoa, 2), ypp_pts=round(c_ypp, 2), hfa=hfa, adj_home=adj_h, adj_away=adj_a),
               model_line=round(model_line, 1), fair_line=round(fair_line, 1), edge_pts=round(line - fair_line, 1),
               base_total=round(base_tot, 1), fair_total=round(fair_tot, 1),
               sim_market=dict(home_cover=round(m['home_cover_excl_push'], 3), away_cover=round(m['away_cover_excl_push'], 3), over=round(m['over_excl_push'], 3),
                               under=round(m['under_excl_push'], 3), home_win=round(m['home_win_excl_tie'], 3)),
               splits=dict(home_spread_tix=sp_t, home_spread_money=sp_m, over_tix=o_t, over_money=o_m),
               opener_home_line=OPEN.get(gid, {}).get('sp', {}).get(hm), opener_total=OPEN.get(gid, {}).get('tot'),
               kalshi_home_win=KAL.get(hm))
    sc = SC.get(frozenset((aw, hm)))
    if sc:
        fav, l = sc; sc_home = l if fav == hm else -l
        ms = sim(sc_home, tot, -(fair_line - sc_home), tadj)
        row['sc'] = dict(home_line=sc_home, home_cover=round(ms['home_cover_excl_push'], 3), away_cover=round(ms['away_cover_excl_push'], 3),
                         push=round(ms['side_push'], 3))
    v = side_votes(aw, hm); model_side = hm if fair_line < line else aw
    row['expert_votes'] = dict(v); row['dissent_flag'] = v.get(aw if model_side == hm else hm, 0) >= 3 and abs(fair_line - line) >= 0.5
    row['model_side'] = model_side if abs(fair_line - line) >= 0.5 else None
    out.append(row)

meta = dict(generated_at=__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(timespec='seconds'),
            weights=dict(srs=W_SRS, dvoa=W_DVOA, ypp=W_YPP), shrink=SHRINK, hfa=HFA, neutral=sorted(NEUTRAL),
            calibration=dict(dvoa_pts_per_pct=round(K_DVOA, 3), dvoa_r=round(R_DVOA, 3), ypp_pts_per_yard=round(K_YPP, 3), ypp_r=round(R_YPP, 3)),
            adjustments={k: dict(pts=v[0], why=v[1]) for k, v in ADJ.items()},
            inputs=dict(power='data/generated/team-profiles/team-power-ratings-2026.json (through W8 + W9 TNF)', ftn=ftn_dir, team_weeks='data/archive/2026/season/team-weeks.csv',
                        market=(os.environ.get('W9_LINES_LABEL') or AN_PATH), openers='data/odds/actionnetwork-openers-2026-w09.json', sc='data/supercontest/week-09-lines.json'))
json.dump(dict(meta=meta, games=out), open(os.path.join(R, 'fair-lines-w09.json'), 'w'), indent=1)
print(json.dumps(meta['calibration']))
for o in out:
    sc = o.get('sc') or {}
    print(f"{o['game']:8} mkt {o['market_home_line']:+5} model {o['model_line']:+6} fair {o['fair_line']:+6} edge {o['edge_pts']:+5} | tot {o['market_total']} base {o['base_total']} fair {o['fair_total']} "
          f"| simH {o['sim_market']['home_cover']} O {o['sim_market']['over']} | SC {sc.get('home_line')} H {sc.get('home_cover')} A {sc.get('away_cover')} | kal {o['kalshi_home_win']} simW {o['sim_market']['home_win']} | votes {o['expert_votes']} {'DISSENT' if o['dissent_flag'] else ''}")
