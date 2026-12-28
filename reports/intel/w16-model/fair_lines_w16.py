"""Week 16 WEDNESDAY v0 fair lines + margin sim (16 games). Copied from reports/intel/w15-model/fair_lines_w15.py by Claude Team 2 (12/23).
Run from repo root: MKT_FILE=<dk-lines json> python3 reports/intel/w16-model/fair_lines_w16.py
Model, shrink, sim and blend unchanged from W15; only inputs and ADJ changed. Experts carry ZERO weight. Research context, not picks.
"""
import csv, json, glob, os, statistics as st, subprocess, collections, datetime

W_SRS, W_DVOA, W_YPP = 0.40, 0.40, 0.20
SHRINK = 0.50
HFA = 1.5
CAP = 24
TOTAL_ADJ_SHARE = 0.6
ADJ = {  # W16 WEDNESDAY v0 (Claude Team 2, 12/23). espn-status-w16-20261223-1635.json + PBP thru W15. Re-verify Thu/Fri/Sat.
    # QB rule (as W15): starter qb_epa/dropback regressed to -0.08 with weight n/(n+200), minus team qb_epa/dropback, x ~20 pts;
    # partial credit when he already started recent games (they are in the team numbers).
    'NE':  (-3.5, 'DeVito (177 db -0.02) for Maye OUT: rule -3.2; Henderson, Lomu IR'),
    'NO':  (-1.5, 'Rattler (113 db +0.03), Shough OUT: rule -1.3'),
    'MIA': (-1.5, 'Willis +0.5 (QB rule, unchanged); SAT 12/26 -1.0: SUN CB Brents INACTIVE -1.0; G Savaiinaea (every-week starter) and S Z. Anderson (81% of W15 snaps) newly OUT; Reagor OUT, small role'),
    'LAR': (-1.5, 'CARRIED: Nacua, Adams IR (Adams ruled out for Fri 12/23). RT McClendon hurt 12/13 and already missed W15, so his IR move is not new'),
    'PIT': (-2.5, 'SAT 12/26 -0.5: TE Freiermuth OUT, DT Benton IR, both regulars thru W15. NEW: Will Howard first start of 2026 (0 db), Rudolph + Rodgers out; judgment'),
    'CLE': (-1.0, 'SAT 12/26 -0.5: CB T. Campbell OUT, OT Howard Q (both left W15 early, full-time before). CARRIED: Shedeur Sanders: rule -1.0, started W13-15'),
    'WAS': (-0.5, 'CARRIED: McLaurin, Payne IR; Daniels ok'),
    'ATL': (-2.5, 'SAT 12/26 -1.5: RB Bijan Robinson -0.75 and WR London -0.75 OUT (both regulars thru W14, hurt W15). NEW: Daniel Jones first ATL start (392 db -0.18 with IND): rule -0.9'),
    'IND': (+1.0, 'NEW: Richardson (103 db +0.05) vs team number built on Jones: rule +2.0, started W13-15; Pierce, Stewart, Allen IR'),
    'DET': (-1.0, 'CARRIED: Sewell IR + OTs Miller, Cochran, Manu OUT'),
    'BAL': (-1.5, 'SAT 12/26 -0.5: CB Wiggins, S Hawkins OUT, LB Green IR. CARRIED: Brissett for Lamar IR: rule -1.6, started W12-15'),
    'NYG': (-0.5, 'CARRIED: McCarthy: rule -0.8, started W12-15'),
    'PHI': (-1.5, 'McKee (143 db -0.12) for Milton: rule -0.6; Barkley to IR 12/23 (125 car -0.03 EPA vs about -0.13 for Shipley/Pierce/Bigsby; extra -0.5, judgment); Carter DNP Mon-Tue'),
    'ARI': (-1.5, 'Beck (47 db -0.30): rule -1.1; C Froholdt IR; SAT 12/26 no net change: RB Love back on a snap count, OL J. Williams to IR'),
    'LV':  (-2.0, 'SAT 12/26 -0.5: S Chinn, TE Mayer OUT. NEW: Mendoza (187 db -0.03); Cousins (now MIN) built part of the team number: rule -2.9, partial. W14-15 runs did not carry this'),
    # SAT 12/26 additions (Claude, ESPN injuries API 21:40 PT + W1-15 snap counts). Only NEW losses count; players out for weeks are already in the team numbers.
    'TB':  (-1.0, 'SAT 12/26: LT Wirfs -0.5, NT Vea and RB Irving -0.5 (Wirfs, Vea played every week thru W15). S Winfield out since W9 = 0'),
    'NYJ': (-0.5, 'SAT 12/26: G Parham Doubtful (starter, left W15 early)'),
    'TEN': (-1.0, 'SAT 12/26: WR Tate OUT -0.75, DL Franklin-Myers and Jones OUT -0.25'),
    'SF':  (-1.5, 'SAT 12/26: WR Evans + WR Samuel OUT -1.0, G Puni + CB Lenoir OUT -0.5'),
    'JAX': (-0.5, 'SAT 12/26: OT Van Lanen IR, G Faalele Q'),
}
SCEN = {'MIA': [(-1.5, 'extra -1.0 (CB Brents out too)'), (0.5, 'Friday input, no injury change')], 'JAX': [(-1.5, 'WR/CB Hunter OUT')], 'BAL': [(-2.5, 'S Hamilton and CB Humphrey both OUT')],
        'LV': [(-3.0, 'DE Crosby OUT')], 'KC': [(-1.0, 'C Humphrey OUT')], 'NE': [(-4.5, 'CB Gonzalez and RB Stevenson both OUT')]}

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

MKT_P = os.path.join(R, os.environ.get('MKT_FILE', 'dk-lines-2026-12-23-1648.json')); MKT = json.load(open(MKT_P))
S = {f"{fix.get(g['visitor'], g['visitor'])}@{fix.get(g['home'], g['home'])}": g for g in json.load(open('public/schedule.json', encoding='utf-8')) if g['week'] == 16}
import re
BKR_P = (sorted(glob.glob('data/generated/props/bookmaker-gamelines-*-week16.raw.txt')) or [None])[-1]; BKR = {}
for _l in (open(BKR_P, encoding='utf-8') if BKR_P else []):
    _m = re.match(r'^([A-Z]{2,3})@([A-Z]{2,3}) \S+ \S+ \S+ \| \S+ ([+-]?[\d.]+) \S+ \| o([\d.]+)', _l.strip())
    if _m: BKR[f'{_m.group(1)}@{_m.group(2)}'] = (float(_m.group(3)), float(_m.group(4)))
SC = {}; sc_p = 'data/supercontest/week-16-lines.json'
for g in (json.load(open(sc_p))['games'] if os.path.exists(sc_p) else []):
    SC[frozenset((g['favorite_abbr'], g['underdog_abbr']))] = (g['favorite_abbr'], float(g['contest_line']))
DIGP = 'data/podcasts/youtube-extracted-picks-2026-w16.json'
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

# Consensus + best price columns (12/23, Andy OK): INFORMATION ONLY, attached after every fair line, edge and sim is final.
try:
    import sys; sys.path.insert(0, 'scripts/intel'); import consensus_market
    CONS, CONS_META = consensus_market.build(16, MKT['games'], MKT['captured_at'], NAME)
except Exception as e:
    CONS, CONS_META = {}, dict(status=f'unavailable: {type(e).__name__}: {e}')
for row in rows: row['consensus_info'] = CONS.get(row['game'])

meta = dict(generated_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), week=16, slate='TNF + Christmas + Sat/Sun/MNF (16 games), Saturday-night injury refresh',
            weights=dict(srs=W_SRS, dvoa=W_DVOA, ypp=W_YPP), shrink=SHRINK, hfa=HFA, srs_weeks=f'1-{WEEKS}', srs_margin_cap=CAP,
            calibration=dict(dvoa_pts_per_pct=round(K_DVOA, 3), dvoa_r=round(R_DVOA, 3), ypp_pts_per_yard=round(K_YPP, 3), ypp_r=round(R_YPP, 3)),
            adjustments={k: dict(pts=v[0], why=v[1]) for k, v in ADJ.items()},
            scenarios={k: [dict(pts=p, label=l) for p, l in v] for k, v in SCEN.items()},
            srs={t: round(v, 2) for t, v in sorted(srs.items(), key=lambda kv: -kv[1])},
            inputs=dict(team_weeks='data/archive/2026/season/team-weeks.csv', ftn=ftn_dir, ftn_note=FTN_NOTE, market=f"{MKT['source']} {MKT['captured_at']} ({os.path.basename(MKT_P)})",
                        dk_crosscheck='market is DK itself (ESPN scoreboard; see market.captured_at)', bkr_crosscheck=BKR_P, sc=sc_p,
                        podcasts=(DIGP if DIG['picks'] else 'none staged for W16 (Antigravity sweep = Andy)'), qb_epa='data/nflverse/2026/play_by_play_2026.csv.gz (thru W15)',
                        availability='ESPN injuries API Sat 2026-12-26 21:40 PT; snap_counts_2026.csv thru W15'),
            sim='scripts/intel/margin-simulator.mjs analyzeGame; blend = 50/50 with DK no-vig')
meta['consensus_info'] = CONS_META
json.dump(dict(meta=meta, games=rows), open(os.path.join(R, os.environ.get('OUT_NAME', 'fair-lines-w16-wed.json') if FTN_METRIC == 'epa' else 'fair-lines-w16-dvoa.json'), 'w'), indent=1)
print(json.dumps(meta['calibration']), 'SRS weeks', meta['srs_weeks'], 'FTN', ftn_dir)
for o in rows:
    s = o['sim_market']
    print(f"{o['game']:8} mkt {o['market_home_line']:+5} (BKR {o['bkr_home_line']}/{o['bkr_total']} eBKR {o['edge_vs_bkr_pts']}) model {o['model_line']:+6} fair {o['fair_line']:+6} edge {o['edge_pts']:+5} side {o['model_side']} | "
          f"tot {o['market_total']} base {o['base_total']} fair {o['fair_total']} | simH {s['home_cover']} blendH {o['blend']['home_cover']} O {s['over']} | SC {o.get('sc')}")
print('\nCONSENSUS / BEST PRICE (information only, not a gate)', CONS_META.get('captured', CONS_META['status']))
_q = lambda x: f"{x['number']:g} {x['odds']:+d} {x['book']} ({x['pts_vs_consensus']:+g})" if x else '-'
for o in rows:
    c = o['consensus_info']
    if not c: continue
    aw, hm = o['game'].split('@'); sp, to, ml = c['spread'], c['total'], c['ml']; b = lambda m, s: (m.get(s) or {}).get('best')
    mb = lambda s: f"{b(ml, s)['odds']:+d} {b(ml, s)['book']} EV {b(ml, s)['ev_pct']:+}%" if b(ml, s) else '-'
    print(f"{o['game']:8} cons {hm} {sp.get('number')} (n{sp['n_ref']}) best {aw} {_q(b(sp, 'away'))} | {hm} {_q(b(sp, 'home'))} | tot {to.get('number')} O {_q(b(to, 'over'))} U {_q(b(to, 'under'))} | ML {aw} {mb('away')} {hm} {mb('home')}")
