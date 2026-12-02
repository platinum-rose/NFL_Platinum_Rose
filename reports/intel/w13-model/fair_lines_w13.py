"""Week 13 analytics-first fair lines + margin sim (TNF + Sun/MNF, 14 games). Copied from reports/intel/w12-model/fair_lines_w12.py.
Run from repo root: python3 reports/intel/w13-model/fair_lines_w13.py

Model margin (home-positive) = 0.40*SRS + 0.40*FTN DVOA diff (pts) + 0.20*net YPP diff (pts) + HFA 1.5 + QB/injury ADJ.
Fair line = market + 0.50*(model - market). Sim = scripts/intel/margin-simulator.mjs analyzeGame on the market line with the
fair-line shift; 'blend' = sim probability averaged 50/50 with the BetOnline no-vig probability (W11 v2 main view).
Inputs (Claude, Wed 12/2 ~11:30 AM PT; W12 notes below kept where unchanged):
  - SRS + net YPP from data/archive/2026/season/team-weeks.csv (W1-12, margins capped 24).
  - FTN Stats IQ: latest export with DVOA populated (11-24 export has a blank DVOA column -> 11-20, thru W10).
  - Market: BetOnline live capture 2026-11-29T04:10Z (Sat 8:10 PM PT), reports/intel/w12-model/bol-lines-2026-11-28-2010.json.
    Bookmaker only had NE@LAC + CAR@TB Saturday, so BOL is the market for all 11. DK schedule snapshot (11:00 AM PT) shown as a cross-check.
  - SuperContest sheet data/supercontest/week-12-lines.json.
  - Podcasts: none staged for W12 (no Antigravity staging since 11/21) -> expert votes empty.
ADJ = Claude judgment from nflverse PBP thru W11 (qb_epa per dropback by passer) + availability latest.json (Sat 3:30 PM PT).
Rule of thumb: starter EPA/db regressed toward a -0.10 backup prior (150-db weight), minus the team's season EPA/db, x ~21 pts
(35 db x 0.6 pass-through), capped; partial credit where the new starter already played W10-11 (already in season numbers).
Experts carry ZERO weight. Research context, not picks.
"""
import csv, json, glob, os, statistics as st, subprocess, collections, datetime

W_SRS, W_DVOA, W_YPP = 0.40, 0.40, 0.20
SHRINK = 0.50
HFA = 1.5
CAP = 24
TOTAL_ADJ_SHARE = 0.6
ADJ = {
    'SF':  (-3.0, '12/2 3 PM: Purdy (ankle) LIMITED Wed, Mac Jones (ankle) also limited -> ~50/50 Purdy; blend of -1 (Purdy) and -5 (Jones) = -3. Old basis: assume Mac Jones 3rd start. Purdy +0.359 EPA/db on 325 db carries SF season +0.323; Jones +0.015 on 38 db (W11-12). Formula ~-6.5 less two Jones starts already in season numbers -> -5 (same cap as W12)'),
    'NE':  (-4.5, 'Drake Maye OUT; Tommy DeVito (-0.110 on 66 db, regressed -0.08) vs NE season +0.129 -> -4.4; A.J. Brown + TreVeyon Henderson IR. Same as W12 (DeVito W12 start now partly priced, offset by Maye-era season numbers)'),
    'NO':  (-2.5, 'Tyler Shough OUT indefinitely (AC joint, IR); Spencer Rattler starts (1 db 2026; vet-backup prior -0.12) vs NO season +0.021 (all Shough) -> -2.9, -2.5 for a known NFL starter'),
    'LAR': (-1.5, 'Puka Nacua (out for season) and Davante Adams (IR) both out: WR room is Mumpfield / CJ Daniels / X. Smith. Nacua absence partly in W12 numbers -> -1.5. Kyren Williams: NO injury designation for TNF (Schefter 12/2)'),
    'MIA': (-1.5, 'Kyle McCord 4th start (-0.318 on 121 db; regressed -0.20) vs MIA season -0.087 (Willis W1-9) -> -2.4, three starts already priced -> -1.5. Achane, Malik Washington IR'),
    'ARI': (-1.5, '12/2 3 PM: Beck DNP Wed, LaFleur preparing Kedon Slovis to start (unchanged -1.5). Carson Beck DOUBTFUL (ESPN QB1); Kedon Slovis (+0.049 on 13 db) / Josh Johnson (-0.302 on 51 db) vs ARI season -0.073 (Brissett W1-8) -> -1.7; Love, Benson, Wilson, Bourne IR -> -1.5 net (mostly priced)'),
    'LAC': (-0.8, '12/2 3 PM: Herbert (concussion) practiced Wed (protocol) -> ~50/50; blend of -0.3 (Herbert) and -1.3 (DJU) = -0.8. Old basis: DJ Uiagalelei (-0.243 on 45 db) 2nd start. Herbert was -0.140 so the QB drop is small on paper (-1.0 first-starts discount); S Derwin James IR (-0.3)'),
    'PIT': (-1.0, 'Mason Rudolph is ESPN QB1 (Rodgers off the depth chart; Rudolph took W12 snaps). Rudolph -0.065 on 22 db vs PIT season -0.053 -> ~0 on paper, -1.0 backup discount. DT Derrick Harmon IR'),
    'SEA': (-1.0, 'Sam Darnold (-0.029 on 274 db) vs SEA season +0.066 boosted by Drew Lock (+0.320 on 102 db, now IR) -> -2.0, Darnold W11-12 starts partly priced -> -1.0'),
    'CLE': (-0.5, 'Deshaun Watson IR; Shedeur Sanders starts (+0.036 on 47 db) vs CLE season +0.026 -> ~0 on paper; -0.5 for a rookie first start of the year. Market already moved CLE +5.5 -> +7'),
    'WAS': (-0.5, 'Terry McLaurin, Daron Payne IR; WR2 Antonio Williams OUT'),
    'JAX': (-0.5, 'CB Travis Hunter + CB Jarrian Jones OUT; RB Bhayshul Tuten TBD, Parker Washington DNP Wed'),
    'PHI': (-0.3, 'Joe Milton 4th start (-0.058 on 110 db) vs PHI season -0.071 -> ~0 (Hurts IR, priced); LB Zack Baun IR'),
    'MIN': (+0.5, 'Kirk Cousins 4th start (+0.014 on 105 db) vs MIN season -0.037 (Murray/Wentz) -> +1.1, three starts priced -> +0.5. Jauan Jennings no longer on MIN roster (ESPN 12/2)'),
    'ATL': (+0.5, 'Michael Penix (-0.056) vs ATL season -0.144 dragged by Rush/Strand W1-2 -> +1.0 credit; defensive IR list (Walker, Ebukam, Hand) -0.5'),
}
SCEN = {
    'SF':  [(-1.0, 'Purdy plays: small rust discount only'), (-5.0, 'Mac Jones starts (old base -5)')],
    'CIN': [(-5.0, 'Joe Burrow OUT (Q; practicing Wed 12/2, Taylor says "good") -> Joe Flacco')],
    'LAC': [(-0.3, 'Herbert plays'), (-1.3, 'Uiagalelei starts (old base -1.3)')],
    'PIT': [(0.0, 'Aaron Rodgers returns')],
    'NO':  [(-3.5, 'Bigger Rattler discount: -3.5')],
    'NE':  [(-3.0, 'Smaller DeVito discount: -3')],
}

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

MKT_P = os.path.join(R, os.environ.get('MKT_FILE', 'bol-lines-2026-12-02-1437.json')); MKT = json.load(open(MKT_P))
S = {f"{fix.get(g['visitor'], g['visitor'])}@{fix.get(g['home'], g['home'])}": g for g in json.load(open('public/schedule.json', encoding='utf-8')) if g['week'] == 13}
import re
BKR_P = (sorted(glob.glob('data/generated/props/bookmaker-gamelines-*-week13.raw.txt')) or [None])[-1]; BKR = {}
for _l in (open(BKR_P, encoding='utf-8') if BKR_P else []):
    _m = re.match(r'^([A-Z]{2,3})@([A-Z]{2,3}) \S+ \S+ \S+ \| \S+ ([+-]?[\d.]+) \S+ \| o([\d.]+)', _l.strip())
    if _m: BKR[f'{_m.group(1)}@{_m.group(2)}'] = (float(_m.group(3)), float(_m.group(4)))
SC = {}; sc_p = 'data/supercontest/week-13-lines.json'
for g in (json.load(open(sc_p))['games'] if os.path.exists(sc_p) else []):
    SC[frozenset((g['favorite_abbr'], g['underdog_abbr']))] = (g['favorite_abbr'], float(g['contest_line']))
DIGP = 'data/podcasts/youtube-extracted-picks-2026-w13.json'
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

meta = dict(generated_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), week=13, slate='TNF + Sun/MNF (14 games)',
            weights=dict(srs=W_SRS, dvoa=W_DVOA, ypp=W_YPP), shrink=SHRINK, hfa=HFA, srs_weeks=f'1-{WEEKS}', srs_margin_cap=CAP,
            calibration=dict(dvoa_pts_per_pct=round(K_DVOA, 3), dvoa_r=round(R_DVOA, 3), ypp_pts_per_yard=round(K_YPP, 3), ypp_r=round(R_YPP, 3)),
            adjustments={k: dict(pts=v[0], why=v[1]) for k, v in ADJ.items()},
            scenarios={k: [dict(pts=p, label=l) for p, l in v] for k, v in SCEN.items()},
            srs={t: round(v, 2) for t, v in sorted(srs.items(), key=lambda kv: -kv[1])},
            inputs=dict(team_weeks='data/archive/2026/season/team-weeks.csv', ftn=ftn_dir, ftn_note=FTN_NOTE, market=f"{MKT['source']} {MKT['captured_at']} ({os.path.basename(MKT_P)})",
                        dk_crosscheck='public/schedule.json week 13 (odds_fetched_at 2026-12-01T18:00Z)', bkr_crosscheck=BKR_P, sc=sc_p,
                        podcasts=(DIGP if DIG['picks'] else 'none staged for W13 (AssemblyAI balance negative 12/2)'), qb_epa='data/nflverse/2026/play_by_play_2026.csv.gz (thru W12)',
                        availability='data/player-availability/latest.json (2026-12-02T23:00Z, Wed 3 PM) + ESPN depth/roster 2026-12-02T19:11Z'),
            sim='scripts/intel/margin-simulator.mjs analyzeGame; blend = 50/50 with BetOnline no-vig')
json.dump(dict(meta=meta, games=rows), open(os.path.join(R, 'fair-lines-w13.json' if FTN_METRIC == 'epa' else 'fair-lines-w13-dvoa1120.json'), 'w'), indent=1)
print(json.dumps(meta['calibration']), 'SRS weeks', meta['srs_weeks'], 'FTN', ftn_dir)
for o in rows:
    s = o['sim_market']
    print(f"{o['game']:8} mkt {o['market_home_line']:+5} (BKR {o['bkr_home_line']}/{o['bkr_total']} eBKR {o['edge_vs_bkr_pts']}) model {o['model_line']:+6} fair {o['fair_line']:+6} edge {o['edge_pts']:+5} side {o['model_side']} | "
          f"tot {o['market_total']} base {o['base_total']} fair {o['fair_total']} | simH {s['home_cover']} blendH {o['blend']['home_cover']} O {s['over']} | SC {o.get('sc')}")
