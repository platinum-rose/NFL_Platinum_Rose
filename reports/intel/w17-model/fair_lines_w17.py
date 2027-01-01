"""Week 17 MONDAY-NIGHT v0 fair lines + margin sim (16 games). Copied from reports/intel/w16-model/fair_lines_w16.py by Claude Team 2 (12/28).
Run from repo root: MKT_FILE=<dk-lines json> python3 reports/intel/w17-model/fair_lines_w17.py
Model, shrink, sim and blend unchanged; only inputs and ADJ changed. Experts carry ZERO weight. Research context, not picks.
FTN_METRIC=pbp swaps the FTN term for nflverse net EPA/play thru W16 (side-by-side check while FTN is behind).
"""
import csv, json, glob, os, statistics as st, subprocess, collections, datetime

W_SRS, W_DVOA, W_YPP = 0.40, 0.40, 0.20
SHRINK = 0.50
HFA = 1.5
CAP = 24
TOTAL_ADJ_SHARE = 0.6
ADJ = {  # W17 v0 (Claude Team 2, Mon 12/28 23:35 PT). espn-status-w17-20261228-2335.json + PBP + snap counts thru W16. Re-verify Wed/Thu/Fri/Sat.
    # QB rule (as W15-16): starter qb_epa/dropback regressed to -0.08 with weight n/(n+200), minus team qb_epa/dropback, x ~20 pts;
    # partial credit when he already started recent games. Only NEW losses count in full; players out for weeks are in the team numbers.
    'NE':  (-3.5, 'DeVito (193 db -0.06) for Maye OUT: rule -3.2; Henderson, Lomu IR carried'),
    'NO':  (-1.0, 'Rattler (144 db +0.10), Shough OUT: rule -0.9'),
    'MIA': (-1.5, 'NEW: McCord (195 db -0.22), Willis out for the season: rule -1.2; Savaiinaea, Z. Anderson, Brents OUT, one game already in the numbers -0.3'),
    'LAR': (-1.5, 'CARRIED: Nacua, Adams IR; RT McClendon IR'),
    'PIT': (-2.0, 'NEW: Allar first start (8 db): rule about 0, first-start judgment -1.25; TE Freiermuth, DT Benton -0.75'),
    'CLE': (-1.5, 'Sanders (191 db +0.03): rule -1.1, started W13-16; NEW DT Collins Achilles; CB T. Campbell OUT'),
    'WAS': (-0.5, 'CARRIED: McLaurin, Payne IR; Daniels ok'),
    'ATL': (-1.5, 'WED: RB Bijan Robinson back at practice, trending to play; WR London (concussion) still open. Jones rule -0.9'),
    'IND': (+0.5, 'Richardson (139 db -0.02): rule +1.7, but four of his starts are in the numbers; Stewart, Allen IR'),
    'DET': (-2.0, 'TUE: OT Hubbard (Sewell fill-in) out for the season -0.5; S Branch concussion/back, uphill battle -0.5; Sewell IR carried. RB Gibbs expected to play'),
    'BAL': (-2.0, 'TUE: Hamilton, Humphrey, LT Stanley DNP again, S Hawkins IR: midpoint until Wed designations; CB Wiggins full. Brissett rule -1.4 (carried)'),
    'CIN': (-0.75, 'NEW (added 12/29 12:25 AM): CB Dax Hill in concussion protocol, DNP Mon, unlikely Thu -0.5; DEs Stewart and C. Johnson week-to-week -0.25. RB Chase Brown trending back'),
    'NYG': (-3.0, 'TUE: McCarthy OUT (thumb), Winston starts (189 db -0.10): rule -2.7, minus CBs Adebo/Banks, G Runyan part -0.3'),
    'PHI': (-1.5, 'McKee (173 db -0.17): rule -0.8; Barkley IR -0.5; NEW LB Trotter ACL'),
    'ARI': (-2.0, 'Beck (85 db -0.38): rule -1.6; C Froholdt, OL J. Williams, Gaines out'),
    'LV':  (-3.0, 'Mendoza (227 db -0.01): rule -2.6, partial -1.5; NEW C Linderbaum done for the year -0.5; DE Crosby OUT, S Chinn, TE Mayer OUT -1.0'),
    'TB':  (-1.0, 'LT Wirfs, NT Vea IR, RB Irving out: one game in the numbers; NEW LB J. Trotter ACL'),
    'NYJ': (-1.25, 'WED: G. Smith (MCL) limited, starts if healthy; Klubnik (57 db +0.30, rule -2.0) if not: weighted -0.75; G Parham, C Meredith out -0.5'),
    'TEN': (-0.75, 'WR Tate OUT, one game in the numbers; TUE CB Alontae Taylor IR'),
    'SF':  (-1.0, 'WR Evans, WR Samuel, G Puni, CB Lenoir listed OUT but Shanahan has not ruled the WRs out; one game in the numbers; DE Height MCL'),
    'JAX': (-1.5, 'WR/CB Hunter OUT -0.75 (back by the playoffs); OT Van Lanen IR, G Faalele OUT -0.75. Thomas, Bates unresolved -> scenario'),
    'DAL': (-0.5, 'WR Lamb in concussion protocol: midpoint; CB Revel OUT'),
}
SCEN = {'CIN': [(-0.25, 'Hill clears protocol')], 'BAL': [(-1.5, 'Hamilton, Humphrey and Stanley all play'), (-3.0, 'Hamilton, Humphrey and LT Stanley OUT')], 'DAL': [(-1.25, 'Lamb OUT'), (0.0, 'Lamb plays')], 'NYJ': [(-0.5, 'G. Smith plays'), (-2.5, 'Klubnik starts')],
        'JAX': [(-2.5, 'WR Thomas and S Bates OUT')], 'ATL': [(-1.0, 'Bijan and London both play')],
        'SF': [(0.0, 'Evans and Samuel play')], 'MIN': [(0.5, 'Cousins rule: his MIN starts since W10 are only part of the team number')]}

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
FTN_METRIC = os.environ.get('FTN_METRIC', 'epa').lower(); FCOL = 'EPA/PLY' if FTN_METRIC in ('epa', 'pbp') else 'DVOA'
_ftn_all = [d for d in _ftn_all if os.path.exists(f'{d}/stats-iq-team-offense-efficiency.csv')]  # WED 12/9: skip empty 12-08 dir
ftn_dir = _ftn_all[-1] if FTN_METRIC in ('epa', 'pbp') else [d for d in _ftn_all if _has_dvoa(d)][-1]
FTN_NOTE = f'{FCOL} from {ftn_dir}' + ('' if FTN_METRIC == 'epa' else ' (DVOA locked in later exports)')
def ftn(tbl):
    return {NAME[r['Team']]: float(r[FCOL].replace('%', '')) for r in csv.DictReader(open(f'{ftn_dir}/stats-iq-{tbl}.csv', encoding='utf-8-sig')) if r['Team'] in NAME}
_off, _def = ftn('team-offense-efficiency'), ftn('team-defense-efficiency')
dvoa = {t: o - _def[t] for t, o in _off.items()}
if FTN_METRIC == 'pbp':
    dvoa = json.load(open(os.path.join(R, 'pbp-net-epa-thru-w16.json'))); ftn_dir = 'pbp-net-epa-thru-w16.json'; FTN_NOTE = 'nflverse net EPA/play thru W16 (check run)'
def ols(x):
    ts = [t for t in net_ppg if t in x]; mx = st.mean(x[t] for t in ts); my = st.mean(net_ppg[t] for t in ts)
    b = sum((x[t] - mx) * (net_ppg[t] - my) for t in ts) / sum((x[t] - mx) ** 2 for t in ts)
    return b, st.correlation([x[t] for t in ts], [net_ppg[t] for t in ts])
K_DVOA, R_DVOA = ols(dvoa); K_YPP, R_YPP = ols(net_ypp)

MKT_P = os.path.join(R, os.environ.get('MKT_FILE', 'dk-lines-2026-12-28-2327.json')); MKT = json.load(open(MKT_P))
S = {f"{fix.get(g['visitor'], g['visitor'])}@{fix.get(g['home'], g['home'])}": g for g in json.load(open('public/schedule.json', encoding='utf-8')) if g['week'] == 17}
import re
BKR_P = (sorted(glob.glob('data/generated/props/bookmaker-gamelines-*-week17.raw.txt')) or [None])[-1]; BKR = {}
for _l in (open(BKR_P, encoding='utf-8') if BKR_P else []):
    _m = re.match(r'^([A-Z]{2,3})@([A-Z]{2,3}) \S+ \S+ \S+ \| \S+ ([+-]?[\d.]+) \S+ \| o([\d.]+)', _l.strip())
    if _m: BKR[f'{_m.group(1)}@{_m.group(2)}'] = (float(_m.group(3)), float(_m.group(4)))
SC = {}; sc_p = 'data/supercontest/week-17-lines.json'
for g in (json.load(open(sc_p))['games'] if os.path.exists(sc_p) else []):
    SC[frozenset((g['favorite_abbr'], g['underdog_abbr']))] = (g['favorite_abbr'], float(g['contest_line']))
DIGP = 'data/podcasts/youtube-extracted-picks-2026-w17.json'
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
    CONS, CONS_META = consensus_market.build(17, MKT['games'], MKT['captured_at'], NAME)
except Exception as e:
    CONS, CONS_META = {}, dict(status=f'unavailable: {type(e).__name__}: {e}')
for row in rows: row['consensus_info'] = CONS.get(row['game'])

meta = dict(generated_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), week=17, slate='TNF 12/31 + Sat/Sun/MNF (16 games), Wednesday v2 (FTN thru W16)',
            weights=dict(srs=W_SRS, dvoa=W_DVOA, ypp=W_YPP), shrink=SHRINK, hfa=HFA, srs_weeks=f'1-{WEEKS}', srs_margin_cap=CAP,
            calibration=dict(dvoa_pts_per_pct=round(K_DVOA, 3), dvoa_r=round(R_DVOA, 3), ypp_pts_per_yard=round(K_YPP, 3), ypp_r=round(R_YPP, 3)),
            adjustments={k: dict(pts=v[0], why=v[1]) for k, v in ADJ.items()},
            scenarios={k: [dict(pts=p, label=l) for p, l in v] for k, v in SCEN.items()},
            srs={t: round(v, 2) for t, v in sorted(srs.items(), key=lambda kv: -kv[1])},
            inputs=dict(team_weeks='data/archive/2026/season/team-weeks.csv', ftn=ftn_dir, ftn_note=FTN_NOTE, market=f"{MKT['source']} {MKT['captured_at']} ({os.path.basename(MKT_P)})",
                        dk_crosscheck='see market source', bkr_crosscheck=BKR_P, sc=sc_p,
                        podcasts=(DIGP if DIG['picks'] else 'none staged for W17 (Antigravity sweep = Andy)'), qb_epa='data/nflverse/2026/play_by_play_2026.csv.gz (thru W16)',
                        availability='ESPN injuries API Mon 2026-12-28 23:27 PT + NFL.com/team reports Wed 12/30 AM; snap_counts_2026.csv thru W16'),
            sim='scripts/intel/margin-simulator.mjs analyzeGame; blend = 50/50 with DK no-vig')
meta['consensus_info'] = CONS_META
json.dump(dict(meta=meta, games=rows), open(os.path.join(R, os.environ.get('OUT_NAME', 'fair-lines-w17-wed.json') if FTN_METRIC == 'epa' else f'fair-lines-w17-{FTN_METRIC}.json'), 'w'), indent=1)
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
