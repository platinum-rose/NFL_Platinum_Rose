"""Week 15 TUESDAY v0 fair lines + margin sim (16 games). Copied from reports/intel/w14-model/fair_lines_w14.py by Claude Team 2 (12/15, intel pass 2).
Run from repo root: MKT_FILE=<dk-lines json> python3 reports/intel/w15-model/fair_lines_w15.py
Model, shrink, sim and blend unchanged from W14 (see w14 docstring). Inputs:
  - SRS + net YPP from data/archive/2026/season/team-weeks.csv (W1-14 incl. MNF).
  - FTN team EPA/play from the latest data/research-intel/source-evidence/*-ftn-stats-iq dir (as W14).
  - Market: DK via ESPN scoreboard API, device curl Tue 12/15 4:57 PM PT -> dk-lines-2026-12-15-1657.json.
  - BKR W15 game lines + SC week-15 lines: not captured yet (picked up automatically when the files exist).
ADJ = Claude judgment: nflverse PBP thru W14 qb_epa/dropback + espn-status-w15.json (12/15 20:46Z). Same rule of thumb as W14.
Experts carry ZERO weight. Research context, not picks.
"""
import csv, json, glob, os, statistics as st, subprocess, collections, datetime

W_SRS, W_DVOA, W_YPP = 0.40, 0.40, 0.20
SHRINK = 0.50
HFA = 1.5
CAP = 24
TOTAL_ADJ_SHARE = 0.6
ADJ = {  # W15 TUESDAY v0 (Claude Team 2, 12/15). Re-verify Wed/Thu practice reports.
    'NE':  (-4.5, 'CARRIED W14: Maye OUT (ESPN 12/15); DeVito listed Q'),
    'NO':  (-2.5, 'CARRIED W14: Shough OUT -> Rattler'),
    'MIA': (-1.5, 'CARRIED W14: McCord starts, Willis IR'),
    'MIN': (+0.5, 'CARRIED: Cousins starts'),
    'LAR': (-1.5, 'CARRIED: Nacua, Adams IR'),
    'PIT': (-1.0, 'CARRIED: Rudolph QB1'),
    # 'SEA': (-1.0, 'CARRIED: Darnold'),  # REMOVED 12/18 FRI 7 PM (Claude): stale; Darnold rib 'completely healed' (Athlon/Heavy 12/16-17), not on W15 injury report, ESPN qb_flag ok
    'CLE': (-0.5, 'CARRIED: Shedeur Sanders (Watson IR)'),
    'WAS': (-0.5, 'CARRIED: McLaurin, Payne IR; Daniels ok'),
    'ATL': (-1.0, 'CARRIED: Dalton starts, Penix IR'),
    'DET': (-1.0, 'NEW 12/15: Sewell IR + OTs Cochran, Miller OUT (-1.0); Gibbs not on report -> Gibbs part dropped'),
    'BAL': (-1.0, 'NEW 12/15: Lamar IR -> Brissett (145 db +0.13, regressed +0.01 vs team +0.08 = -1.3; partial credit, started W12/W14)'),
    'NYG': (-0.5, 'NEW 12/15: Dart IR -> McCarthy (regressed 0.00 vs team +0.05 = -1.1; started W12-14, partial)'),
    'PHI': (-0.5, 'NEW 12/15: Hurts out -> Milton (regressed -0.13 vs team -0.09 = -0.8; started W12-14, partial)'),
    'ARI': (-1.5, 'NEW 12/15: Beck listed starter but Q (23 db -0.59); Slovis W13; partial'),
    'JAX': (-5.0, 'NEW 12/18 FRI: Lawrence OUT (ESPN 12/18 15:28 PT) -> Quinn Ewers starts; same -5.0 as the Tue scenario'),
}
SCEN = {'KC': [(-6.0, 'Mahomes OUT (listed Q 12/15)')], 'ARI': [(-0.5, 'Slovis/Minshew start instead of Beck')]}

R = os.path.dirname(os.path.abspath(__file__))
fix = {'LA': 'LAR', 'WSH': 'WAS', 'JAC': 'JAX'}
TW = list(csv.DictReader(open('data/archive/2026/season/team-weeks.csv', encoding='utf-8')))
agg = collections.defaultdict(lambda: collections.defaultdict(list)); games_of = collections.defaultdict(list)
for r in TW:
    t = fix.get(r['team'], r['team']); o = fix.get(r['opp'], r['opp'])
    for k in ('pts', 'opp_pts', 'ypp', 'opp_ypp'): agg[t][k].append(float(r[k]))
    m = max(-CAP, min(CAP, float(r['pts']) - float(r['opp_pts']))); games_of[t].append((o, m))
WEEKS = max(int(r['week']) for r in TW)
srs = {t: 0.0 for t in games_of}
for _ in range(500):
    new = {t: st.mean(m for _, m in g) + st.mean(srs[o] for o, _ in g) for t, g in games_of.items()}
    mu = st.mean(new.values()); srs = {t: v - mu for t, v in new.items()}
net_ppg = {t: st.mean(a['pts']) - st.mean(a['opp_pts']) for t, a in agg.items()}
pf = {t: st.mean(a['pts']) for t, a in agg.items()}; pa = {t: st.mean(a['opp_pts']) for t, a in agg.items()}
net_ypp = {t: st.mean(a['ypp']) - st.mean(a['opp_ypp']) for t, a in agg.items()}
NAME = {'Arizona Cardinals': 'ARI', 'Atlanta Falcons': 'ATL', 'Baltimore Ravens': 'BAL', 'Buffalo Bills': 'BUF', 'Carolina Panthers': 'CAR', 'Chicago Bears': 'CHI',
        'Cincinnati Bengals': 'CIN', 'Cleveland Browns': 'CLE', 'Dallas Cowboys': 'DAL', 'Denver Broncos': 'DEN', 'Detroit Lions': 'DET', 'Green Bay Packers': 'GB',
        'Houston Texans': 'HOU', 'Indianapolis Colts': 'IND', 'Jacksonville Jaguars': 'JAX', 'Kansas City Chiefs': 'KC', 'Las Vegas Raiders': 'LV',
        'Los Angeles Chargers': 'LAC', 'Los Angeles Rams': 'LAR', 'Miami Dolphins': 'MIA', 'Minnesota Vikings': 'MIN', 'New England Patriots': 'NE',
        'New Orleans Saints': 'NO', 'New York Giants': 'NYG', 'New York Jets': 'NYJ', 'Philadelphia Eagles': 'PHI', 'Pittsburgh Steelers': 'PIT',
        'San Francisco 49ers': 'SF', 'Seattle Seahawks': 'SEA', 'Tampa Bay Buccaneers': 'TB', 'Tennessee Titans': 'TEN', 'Washington Commanders': 'WAS'}
def _has_dvoa(d):
    try: return any(r['DVOA'].strip() for r in csv.DictReader(open(f'{d}/stats-iq-team-offense-efficiency.csv', encoding='utf-8-sig')))
    except Exception: return False
_ftn_all = sorted(d for d in glob.glob('data/research-intel/source-evidence/*-ftn-stats-iq') if os.path.isdir(d))
# W13 (Andy 12/2): DVOA is locked to FTN's premium tier since 11/24 -> default term is FTN team EPA/play (off - def allowed),
# current thru W12, weight refit by OLS like DVOA. FTN_METRIC=dvoa reruns the old 11-20 DVOA version for the side-by-side.
FTN_METRIC = os.environ.get('FTN_METRIC', 'epa').lower(); FCOL = 'EPA/PLY' if FTN_METRIC == 'epa' else 'DVOA'
_ftn_all = [d for d in _ftn_all if os.path.exists(f'{d}/stats-iq-team-offense-efficiency.csv')]  # WED 12/9: skip empty 12-08 dir
ftn_dir = _ftn_all[-1] if FTN_METRIC == 'epa' else [d for d in _ftn_all if _has_dvoa(d)][-1]
FTN_NOTE = f'{FCOL} from {ftn_dir}' + ('' if FTN_METRIC == 'epa' else ' (DVOA locked in later exports)')
def ftn(tbl):
    return {NAME[r['Team']]: float(r[FCOL].replace('%', '')) for r in csv.DictReader(open(f'{ftn_dir}/stats-iq-{tbl}.csv', encoding='utf-8-sig')) if r['Team'] in NAME}
_off, _def = ftn('team-offense-efficiency'), ftn('team-defense-efficiency')
dvoa = {t: o - _def[t] for t, o in _off.items()}
def ols(x):
    ts = [t for t in net_ppg if t in x]; mx = st.mean(x[t] for t in ts); my = st.mean(net_ppg[t] for t in ts)
    b = sum((x[t] - mx) * (net_ppg[t] - my) for t in ts) / sum((x[t] - mx) ** 2 for t in ts)
    return b, st.correlation([x[t] for t in ts], [net_ppg[t] for t in ts])
K_DVOA, R_DVOA = ols(dvoa); K_YPP, R_YPP = ols(net_ypp)

MKT_P = os.path.join(R, os.environ.get('MKT_FILE', 'dk-lines-2026-12-15-1657.json')); MKT = json.load(open(MKT_P))
S = {f"{fix.get(g['visitor'], g['visitor'])}@{fix.get(g['home'], g['home'])}": g for g in json.load(open('public/schedule.json', encoding='utf-8')) if g['week'] == 15}
import re
BKR_P = (sorted(glob.glob('data/generated/props/bookmaker-gamelines-*-week15.raw.txt')) or [None])[-1]; BKR = {}
for _l in (open(BKR_P, encoding='utf-8') if BKR_P else []):
    _m = re.match(r'^([A-Z]{2,3})@([A-Z]{2,3}) \S+ \S+ \S+ \| \S+ ([+-]?[\d.]+) \S+ \| o([\d.]+)', _l.strip())
    if _m: BKR[f'{_m.group(1)}@{_m.group(2)}'] = (float(_m.group(3)), float(_m.group(4)))
SC = {}; sc_p = 'data/supercontest/week-15-lines.json'
for g in (json.load(open(sc_p))['games'] if os.path.exists(sc_p) else []):
    SC[frozenset((g['favorite_abbr'], g['underdog_abbr']))] = (g['favorite_abbr'], float(g['contest_line']))
DIGP = 'data/podcasts/youtube-extracted-picks-2026-w15.json'
DIG = json.load(open(DIGP)) if os.path.exists(DIGP) else {'picks': []}
def side_votes(aw, hm):
    v = collections.Counter(); seen = set()
    for p in DIG['picks']:
        if p.get('game') != f'{aw}@{hm}' or (p.get('raw') or {}).get('market') not in ('spread', 'moneyline'): continue
        s = str(p.get('pick')).split()[0]
        if s in (aw, hm) and 'teaser' not in str(p.get('pick')) and (p.get('speaker'), s) not in seen: seen.add((p.get('speaker'), s)); v[s] += 1
    return v
def novig(a, b):
    imp = lambda o: 100 / (o + 100) if o > 0 else -o / (-o + 100)
    x, y = imp(a), imp(b); return x / (x + y)

def model(aw, hm, adj_h, adj_a, hfa):
    c_srs = srs[hm] - srs[aw]; c_dvoa = K_DVOA * (dvoa[hm] - dvoa[aw]); c_ypp = K_YPP * (net_ypp[hm] - net_ypp[aw])
    return c_srs, c_dvoa, c_ypp, W_SRS * c_srs + W_DVOA * c_dvoa + W_YPP * c_ypp + hfa + adj_h - adj_a

rows, jobs = [], []
for gid, mk in MKT['games'].items():
    aw, hm = gid.split('@'); line, tot = float(mk['line']), float(mk['total'])
    adj_h, adj_a = ADJ.get(hm, (0, ''))[0], ADJ.get(aw, (0, ''))[0]
    c_srs, c_dvoa, c_ypp, mm = model(aw, hm, adj_h, adj_a, HFA)
    model_line = -mm; fair_line = line + SHRINK * (model_line - line)
    e_h = (pf[hm] + pa[aw]) / 2 + TOTAL_ADJ_SHARE * min(adj_h, 0); e_a = (pf[aw] + pa[hm]) / 2 + TOTAL_ADJ_SHARE * min(adj_a, 0)
    base_tot = e_h + e_a; fair_tot = tot + SHRINK * (base_tot - tot)
    madj, tadj = -(fair_line - line), fair_tot - tot
    jobs.append(dict(homeLine=line, total=tot, marginAdj=madj, totalAdj=tadj))
    sc = SC.get(frozenset((aw, hm))); sc_home = None
    if sc:
        fav, l = sc; sc_home = l if fav == hm else -l
        jobs.append(dict(homeLine=sc_home, total=tot, marginAdj=-(fair_line - sc_home), totalAdj=tadj))
    alts = []
    for team in (hm, aw):
        for pts, lab in SCEN.get(team, []):
            ah, aa = (pts, adj_a) if team == hm else (adj_h, pts)
            fl2 = line + SHRINK * (-model(aw, hm, ah, aa, HFA)[3] - line)
            alts.append(dict(team=team, scenario=lab, adj=pts, fair_line=round(fl2, 1), edge_pts=round(line - fl2, 1)))
    v = side_votes(aw, hm); model_side = hm if fair_line < line else aw
    sg = S.get(gid, {})
    rows.append(dict(game=gid, kickoff_utc=sg.get('kickoff_utc'), market_home_line=line, market_total=tot,
        market_prices=dict(home_spread=mk.get('home_spread_odds'), away_spread=mk.get('away_spread_odds'), over=mk.get('over_odds'), under=mk.get('under_odds'), ml_home=mk.get('ml_home'), ml_away=mk.get('ml_away')),
        dk_schedule_home_line=sg.get('spread'), dk_schedule_total=sg.get('total'),
        bkr_home_line=BKR.get(gid, (None, None))[0], bkr_total=BKR.get(gid, (None, None))[1],
        edge_vs_bkr_pts=(round(BKR[gid][0] - fair_line, 1) if gid in BKR else None),
        components=dict(srs=round(c_srs, 2), dvoa_pts=round(c_dvoa, 2), ypp_pts=round(c_ypp, 2), hfa=HFA, adj_home=adj_h, adj_away=adj_a),
        model_line=round(model_line, 1), fair_line=round(fair_line, 1), edge_pts=round(line - fair_line, 1),
        base_total=round(base_tot, 1), fair_total=round(fair_tot, 1), total_edge=round(fair_tot - tot, 1),
        sc_home_line=sc_home, scenarios=alts, expert_votes=dict(v),
        dissent_flag=v.get(aw if model_side == hm else hm, 0) >= 3 and abs(fair_line - line) >= 0.5,
        model_side=model_side if abs(fair_line - line) >= 0.5 else None))

js = ("import('./scripts/intel/margin-simulator.mjs').then(m=>{const c=m.loadCalibration();const mo=m.solveModel(c);"
      f"const J={json.dumps(jobs)};console.log(JSON.stringify(J.map(g=>m.analyzeGame(g,c,mo))))}})")
SIM = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
i = 0
for row in rows:
    m = SIM[i]; i += 1; pr = row['market_prices']
    nv_h = novig(pr['home_spread'], pr['away_spread']) if pr['home_spread'] and pr['away_spread'] else 0.5
    nv_o = novig(pr['over'], pr['under']) if pr['over'] and pr['under'] else 0.5
    row['sim_market'] = dict(home_cover=round(m['home_cover_excl_push'], 3), away_cover=round(m['away_cover_excl_push'], 3), push=round(m['side_push'], 3),
                             over=round(m['over_excl_push'], 3), under=round(m['under_excl_push'], 3), home_win=round(m['home_win_excl_tie'], 3),
                             mean_margin=round(m['distribution']['mean_margin'], 2), mean_total=round(m['distribution']['mean_total'], 2))
    row['novig'] = dict(home_cover=round(nv_h, 3), over=round(nv_o, 3))
    row['blend'] = dict(home_cover=round((m['home_cover_excl_push'] + nv_h) / 2, 3), over=round((m['over_excl_push'] + nv_o) / 2, 3))
    if row['sc_home_line'] is not None:
        ms = SIM[i]; i += 1
        row['sc'] = dict(home_line=row['sc_home_line'], home_cover=round(ms['home_cover_excl_push'], 3), away_cover=round(ms['away_cover_excl_push'], 3), push=round(ms['side_push'], 3))
rows.sort(key=lambda r: (r['kickoff_utc'] or '', r['game']))

meta = dict(generated_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), week=15, slate='TNF + Sat/Sun/MNF (16 games), Tuesday v0',
            weights=dict(srs=W_SRS, dvoa=W_DVOA, ypp=W_YPP), shrink=SHRINK, hfa=HFA, srs_weeks=f'1-{WEEKS}', srs_margin_cap=CAP,
            calibration=dict(dvoa_pts_per_pct=round(K_DVOA, 3), dvoa_r=round(R_DVOA, 3), ypp_pts_per_yard=round(K_YPP, 3), ypp_r=round(R_YPP, 3)),
            adjustments={k: dict(pts=v[0], why=v[1]) for k, v in ADJ.items()},
            scenarios={k: [dict(pts=p, label=l) for p, l in v] for k, v in SCEN.items()},
            srs={t: round(v, 2) for t, v in sorted(srs.items(), key=lambda kv: -kv[1])},
            inputs=dict(team_weeks='data/archive/2026/season/team-weeks.csv', ftn=ftn_dir, ftn_note=FTN_NOTE, market=f"{MKT['source']} {MKT['captured_at']} ({os.path.basename(MKT_P)})",
                        dk_crosscheck='market is DK itself (ESPN scoreboard 12/15 4:57 PM PT)', bkr_crosscheck=BKR_P, sc=sc_p,
                        podcasts=(DIGP if DIG['picks'] else 'none staged for W15 (Antigravity sweep = Andy)'), qb_epa='data/nflverse/2026/play_by_play_2026.csv.gz (thru W14)',
                        availability='data/player-availability/latest.json (2026-12-02T23:00Z, Wed 3 PM) + ESPN depth/roster 2026-12-02T19:11Z'),
            sim='scripts/intel/margin-simulator.mjs analyzeGame; blend = 50/50 with BetOnline no-vig')
json.dump(dict(meta=meta, games=rows), open(os.path.join(R, os.environ.get('OUT_NAME', 'fair-lines-w15-tue1215.json') if FTN_METRIC == 'epa' else 'fair-lines-w15-dvoa.json'), 'w'), indent=1)
print(json.dumps(meta['calibration']), 'SRS weeks', meta['srs_weeks'], 'FTN', ftn_dir)
for o in rows:
    s = o['sim_market']
    print(f"{o['game']:8} mkt {o['market_home_line']:+5} (BKR {o['bkr_home_line']}/{o['bkr_total']} eBKR {o['edge_vs_bkr_pts']}) model {o['model_line']:+6} fair {o['fair_line']:+6} edge {o['edge_pts']:+5} side {o['model_side']} | "
          f"tot {o['market_total']} base {o['base_total']} fair {o['fair_total']} | simH {s['home_cover']} blendH {o['blend']['home_cover']} O {s['over']} | SC {o.get('sc')}")
