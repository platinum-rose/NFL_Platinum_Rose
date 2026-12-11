#!/usr/bin/env python3
"""leg_screen.py - DKP leg screens on local nflverse data (thru week N-1). Read-only: no network, no Supabase.

Usage:
  python3 scripts/props/leg_screen.py --week 14 \
     --proposals data/official-picks/ai-proposals/2026-w14.json --id-prefix w14-sun-dkp \
     --beo-glob 'data/generated/props/betonline-live-2026-12-11-*-at-*.json' \
     --out-json data/generated/props/leg-screen-2026-w14.json --out-md reports/intel/w14-leg-screen-20261210.md

Screens: usage last 4, receptions/yards allowed by position (season + last 6), team defense EPA / ypc splits,
FG attempts for/against, QB INT/sack rates vs defense, fair totals/spreads from points-for/against splits.
est_p is a transparent heuristic: 0.45*L4 hit + 0.35*season hit + 0.20*matchup, +/- weather; not a model.
"""
import argparse, glob, json, math, re
import numpy as np, pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument('--week', type=int, required=True)
ap.add_argument('--proposals'); ap.add_argument('--id-prefix', default='')
ap.add_argument('--beo-glob'); ap.add_argument('--mine-markets', default='rec'); ap.add_argument('--out-json'); ap.add_argument('--out-md')
ap.add_argument('--games', default='KC@CIN,ATL@CLE,TEN@DET,CHI@MIA,DEN@NYJ,IND@PHI,HOU@WAS,NO@CAR,TB@BAL,LAC@LV,LA@SF,NYG@SEA,BUF@GB,PIT@JAX')
ap.add_argument('--weather', default='CLE:rain+wind,CIN:heavy rain,MIA:wind+storms,SEA:wind,CAR:light rain')
a = ap.parse_args()
LAST = a.week - 1; L6 = LAST - 5
FIX = {'LAR': 'LA', 'JAC': 'JAX', 'WSH': 'WAS', 'LVR': 'LV', 'NOS': 'NO', 'KCC': 'KC', 'TBB': 'TB', 'GBP': 'GB', 'SFO': 'SF', 'NEP': 'NE', 'NWE': 'NE', 'NOR': 'NO', 'SFF': 'SF'}
fx = lambda t: FIX.get(t, t)
OPP = {}; HOME = {}
for g in a.games.split(','):
    aw, hm = [fx(x.strip()) for x in g.split('@')]; OPP[aw] = hm; OPP[hm] = aw; HOME[hm] = 1; HOME[aw] = 0
WX = dict(x.split(':') for x in a.weather.split(',')) if a.weather else {}

P = pd.read_csv('data/nflverse/2026/play_by_play_2026.csv.gz', low_memory=False, usecols=[
    'game_id', 'week', 'season_type', 'posteam', 'defteam', 'play_type', 'epa', 'pass', 'rush', 'rush_attempt', 'pass_attempt',
    'qb_dropback', 'sack', 'interception', 'yards_gained', 'field_goal_attempt', 'home_team', 'away_team', 'home_score',
    'away_score', 'qb_kneel', 'two_point_attempt'])
P = P[(P.season_type == 'REG') & (P.week <= LAST)]
assert P.week.max() == LAST, f'pbp max week {P.week.max()} != {LAST}'

def team_tab(df, side):
    pl = df[df.play_type.isin(['pass', 'run']) & (df.two_point_attempt != 1)]
    g = lambda m, col, f='mean': getattr(pl[m].groupby(side)[col], f)()
    return pd.DataFrame({
        'pass_epa': g(pl['pass'] == 1, 'epa'), 'rush_epa': g(pl['rush'] == 1, 'epa'),
        'ypc': g((pl.rush_attempt == 1) & (pl.qb_kneel != 1), 'yards_gained'),
        'sack_rate': g(pl.qb_dropback == 1, 'sack'), 'int_rate': g(pl.pass_attempt == 1, 'interception')})
D = team_tab(P, 'defteam'); D6 = team_tab(P[P.week >= L6], 'defteam'); O = team_tab(P, 'posteam')
for t in (D, D6):
    for c in ('pass_epa', 'rush_epa', 'ypc'): t[c + '_rk'] = t[c].rank(method='min').astype(int)        # 1 = best defense
    for c in ('sack_rate', 'int_rate'): t[c + '_rk'] = t[c].rank(ascending=False, method='min').astype(int)  # 1 = most
for c in ('sack_rate', 'int_rate'): O[c + '_rk'] = O[c].rank(method='min').astype(int)                    # 1 = protects ball best

G = P.groupby('game_id').agg(week=('week', 'first'), home=('home_team', 'first'), away=('away_team', 'first'),
                             hs=('home_score', 'max'), as_=('away_score', 'max')).reset_index()
rows = []
for r in G.itertuples():
    rows += [(r.home, r.week, r.hs, r.as_), (r.away, r.week, r.as_, r.hs)]
TP = pd.DataFrame(rows, columns=['team', 'week', 'pf', 'pa'])
def ppg(df): return df.groupby('team')[['pf', 'pa']].mean()
PS, P6 = ppg(TP), ppg(TP[TP.week >= L6])
gp = TP.groupby('team').size()
fg = P[P.field_goal_attempt == 1]
FG = pd.DataFrame({'fga_for': fg.groupby('posteam').size() / gp, 'fga_against': fg.groupby('defteam').size() / gp}).fillna(0)

S = pd.read_csv('data/vault-seed/nflverse/player_stats_weekly.csv', low_memory=False)
S = S[(S.season == 2026) & (S.season_type == 'REG') & (S.week <= LAST)].copy()
S['team'] = S.team.map(fx); S['opponent_team'] = S.opponent_team.map(fx)
num = ['receptions', 'targets', 'receiving_yards', 'receiving_tds', 'carries', 'rushing_yards', 'rushing_tds', 'attempts',
       'passing_yards', 'passing_tds', 'passing_interceptions', 'sacks_suffered']
S[num] = S[num].fillna(0)
S['tds'] = S.receiving_tds + S.rushing_tds
S['pos'] = S.position.where(S.position.isin(['QB', 'RB', 'WR', 'TE']), 'OTH')
def allowed(df):
    w = df.groupby(['opponent_team', 'week', 'pos'])[['receptions', 'receiving_yards', 'targets', 'tds', 'rushing_yards', 'carries', 'passing_tds', 'passing_yards']].sum()
    m = w.groupby(['opponent_team', 'pos']).mean().reset_index()
    for c in ('receptions', 'receiving_yards', 'tds', 'rushing_yards', 'passing_tds', 'passing_yards'):
        m[c + '_rk'] = m.groupby('pos')[c].rank(ascending=False, method='min').astype(int)  # 1 = allows most
    return m.set_index(['opponent_team', 'pos'])
AL, AL6 = allowed(S), allowed(S[S.week >= L6])

def norm(n): return re.sub(r'\b(jr|sr|ii|iii|iv|v)\b', '', re.sub(r"[^a-z ]", '', str(n).lower().replace('-', ' '))).split() and ' '.join(re.sub(r'\b(jr|sr|ii|iii|iv|v)\b', '', re.sub(r"[^a-z ]", '', str(n).lower().replace('-', ' '))).split())
S['nk'] = S.player_display_name.map(norm)
avail = {}
try:
    for e in json.load(open('data/player-availability/latest.json'))['events']:
        if e.get('source', '').startswith('ESPN') and e.get('player_name'):
            k = norm(e['player_name']); t = e.get('published_at') or ''
            if k not in avail or t > avail[k][1]: avail[k] = (e.get('status_raw') or '', t)
except Exception: pass

COL = {'rec': 'receptions', 'rec_yds': 'receiving_yards', 'rush_yds': 'rushing_yards', 'carries': 'carries',
       'pass_yds': 'passing_yards', 'pass_td': 'passing_tds', 'pass_att': 'attempts', 'pass_int': 'passing_interceptions', 'atd': 'tds'}
def american(s):
    m = re.search(r'([+-]\d{3,5})', str(s)); return int(m.group(1)) if m else None
def implied(o): return None if o is None else (100 / (o + 100) if o > 0 else -o / (-o + 100))
def dec(o): return None if o is None else (1 + o / 100 if o > 0 else 1 + 100 / -o)
ncdf = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))

def screen_prop(player, key, line, d, team=None):
    nk = norm(player); col = COL.get(key)
    df = S[S.nk == nk].sort_values('week')
    if df.empty or col is None: return {'player': player, 'key': key, 'note': 'no nflverse rows'}
    tm = fx(team) if team else df.team.iloc[-1]; pos = df.pos.iloc[-1]; opp = OPP.get(tm)
    v = df[col].values; l4 = v[-4:]; over = (d or 'over') == 'over'
    hit = (lambda x: float(np.mean(x > line)) if over else float(np.mean(x < line)))
    l4h, sh = hit(l4), hit(v)
    out = {'player': player, 'team': tm, 'opp': opp, 'pos': pos, 'key': key, 'line': line, 'dir': d or 'over',
           'l4': [round(float(x), 1) for x in l4], 'l4_avg': round(float(l4.mean()), 1), 'szn_avg': round(float(v.mean()), 1),
           'l4_hit': round(l4h, 2), 'szn_hit': round(sh, 2), 'gp': int(len(v)),
           'l4_targets': round(float(df.targets.values[-4:].mean()), 1), 'l4_carries': round(float(df.carries.values[-4:].mean()), 1)}
    if nk in avail: out['status'] = avail[nk][0]
    rk = None
    if opp:
        mk = {'rec': 'receptions', 'rec_yds': 'receiving_yards', 'atd': 'tds', 'rush_yds': 'rushing_yards', 'carries': 'rushing_yards',
              'pass_yds': 'passing_yards', 'pass_td': 'passing_tds', 'pass_att': 'passing_yards', 'pass_int': None}[key]
        if mk and (opp, pos) in AL.index:
            out['opp_allowed_szn'] = round(float(AL.loc[(opp, pos), mk]), 1); out['opp_allowed_rk'] = int(AL.loc[(opp, pos), mk + '_rk'])
            if (opp, pos) in AL6.index:
                out['opp_allowed_l6'] = round(float(AL6.loc[(opp, pos), mk]), 1); out['opp_allowed_l6_rk'] = int(AL6.loc[(opp, pos), mk + '_rk'])
            rk = (out['opp_allowed_rk'] + out.get('opp_allowed_l6_rk', out['opp_allowed_rk'])) / 2
        if key in ('rush_yds', 'carries'): out['opp_ypc_rk'] = int(D.loc[opp, 'ypc_rk']); out['opp_rush_epa_rk'] = int(D.loc[opp, 'rush_epa_rk'])
        if key in ('pass_yds', 'pass_td', 'pass_att', 'pass_int', 'rec', 'rec_yds'): out['opp_pass_epa_rk'] = int(D.loc[opp, 'pass_epa_rk'])
        if key == 'pass_int':
            out['qb_int_rate'] = round(float(df.passing_interceptions.sum() / max(df.attempts.sum(), 1)), 3)
            out['opp_int_rate_rk'] = int(D.loc[opp, 'int_rate_rk']); rk = 33 - out['opp_int_rate_rk']
        if pos == 'QB':
            out['qb_sack_rate'] = round(float(df.sacks_suffered.sum() / max(df.attempts.sum() + df.sacks_suffered.sum(), 1)), 3)
            out['opp_sack_rate_rk'] = int(D.loc[opp, 'sack_rate_rk'])
    mp = 0.5 if rk is None else 0.5 + (16.5 - rk) / 32 * 0.3
    if not over: mp = 1 - mp
    est = 0.45 * l4h + 0.35 * sh + 0.20 * mp
    venue = opp if opp and HOME.get(opp) else tm
    w = WX.get(venue)
    if w:
        out['weather'] = f'{venue}: {w}'
        passy = key in ('rec', 'rec_yds', 'pass_yds', 'pass_td', 'pass_att')
        if passy: est += -0.04 if over else 0.03
        if key in ('rush_yds', 'carries') and over: est += 0.02
    out['est_p'] = round(min(max(est, 0.03), 0.97), 3)
    return out

def screen_game(leg):
    aw, hm = [fx(x.strip()) for x in leg['game'].split('@')]
    def exp(t, o, df): return (df.loc[t, 'pf'] + df.loc[o, 'pa']) / 2
    eh = 0.5 * exp(hm, aw, PS) + 0.5 * exp(hm, aw, P6); ea = 0.5 * exp(aw, hm, PS) + 0.5 * exp(aw, hm, P6)
    total = eh + ea; margin = eh - ea + 1.5
    out = {'game': leg['game'], 'kind': leg['kind'], 'fair_total': round(total, 1), 'fair_home_margin': round(margin, 1),
           'home_def_pass_rk': int(D.loc[hm, 'pass_epa_rk']), 'home_def_rush_rk': int(D.loc[hm, 'rush_epa_rk']),
           'away_def_pass_rk': int(D.loc[aw, 'pass_epa_rk']), 'away_def_rush_rk': int(D.loc[aw, 'rush_epa_rk']),
           'fga_pg': round(float(FG.loc[hm, 'fga_for'] + FG.loc[aw, 'fga_for']), 1)}
    if hm in WX: out['weather'] = f'{hm}: {WX[hm]}'
    if leg['kind'] == 'total':
        adj = -1.5 if hm in WX else 0
        p_over = 1 - ncdf((leg['line'] - (total + adj)) / 10.0)
        out['est_p'] = round(p_over if leg.get('dir') == 'over' else 1 - p_over, 3); out['line'] = leg['line']; out['dir'] = leg.get('dir')
    else:
        tm = fx(leg['team']); m = margin if tm == hm else -margin
        ln = leg.get('line', 0) if leg['kind'] == 'spread' else 0
        out['est_p'] = round(1 - ncdf((-ln - m) / 13.5), 3); out['team'] = tm; out['line'] = ln
    return out

res = {'week': a.week, 'data_thru_week': LAST, 'legs': [], 'stacks': [], 'mined': []}
if a.proposals:
    pr = json.load(open(a.proposals))
    for p in pr['proposals']:
        if not p['id'].startswith(a.id_prefix) or p.get('status') == 'superseded': continue
        legs = []
        for l in p['legs']:
            s = screen_prop(l['player'], l['key'], l.get('line', 0.5), l.get('dir', 'over'), l.get('team')) if l.get('kind') == 'prop' else screen_game(l)
            s['price'] = l.get('price'); o = american(l.get('price')); s['implied'] = None if o is None else round(implied(o), 3)
            s['edge'] = None if (s['implied'] is None or 'est_p' not in s) else round(s['est_p'] - s['implied'], 3)
            legs.append(s); res['legs'].append(dict(s, proposal=p['id']))
        ps = [x.get('est_p') for x in legs]; ds = [dec(american(x.get('price'))) for x in legs]
        st = {'id': p['id'], 'title': p.get('title'), 'n': len(legs), 'stated_price': p.get('price')}
        if all(ps): st['est_hit'] = round(float(np.prod(ps)), 4)
        if all(ds) and len(ds) <= 20: st['indep_dec'] = round(float(np.prod(ds)), 1); st['indep_amer'] = f"+{round((st['indep_dec'] - 1) * 100)}"
        if all(ps) and all(ds) and len(ds) <= 20: st['ev_per_$1_at_indep'] = round(st['est_hit'] * st['indep_dec'] - 1, 3)
        st['weak_legs'] = [f"{x.get('player') or x.get('game')} {x.get('key') or x.get('kind')} {x.get('dir', '')} {x.get('line', '')} est {x.get('est_p')} edge {x.get('edge')}" + (f" [{x['status']}]" if x.get('status') and x['status'] != 'Active' else '')
                           for x in legs if (x.get('edge') is not None and x['edge'] < 0) or (x.get('status') not in (None, '', 'Active'))]
        res['stacks'].append(st)

if a.beo_glob:
    for f in sorted(glob.glob(a.beo_glob)):
        for r in json.load(open(f)).get('rows', []):
            mk = r.get('market')
            if mk not in a.mine_markets.split(',') or r.get('side') != 'Over' or not r.get('available', True) or r.get('line') is None or (mk == 'rec' and r['line'] > 4.5): continue
            s = screen_prop(r['player'], mk, r['line'], 'over', r.get('team'))
            if 'est_p' not in s or s.get('pos') not in ('TE', 'RB', 'WR') or not s.get('opp'): continue
            s['price'] = f"BEO {r['odds']:+d}" if isinstance(r.get('odds'), int) else None
            s['implied'] = round(implied(r['odds']), 3) if isinstance(r.get('odds'), int) else None
            s['edge'] = None if s['implied'] is None else round(s['est_p'] - s['implied'], 3)
            res['mined'].append(s)
    res['mined'].sort(key=lambda x: -(x['edge'] or -9))

res['team_def'] = D.round(3).reset_index().rename(columns={'defteam': 'team'}).to_dict('records')
res['fg'] = FG.round(2).reset_index().rename(columns={'index': 'team'}).to_dict('records')
if a.out_json: json.dump(res, open(a.out_json, 'w'), indent=2, default=float)

L = [f"# W{a.week} leg screen (nflverse thru W{LAST}; est_p = 0.45 L4 hit + 0.35 season hit + 0.20 matchup, weather adj; heuristic)", '']
L += ['## Stacks', '| id | legs | est hit | indep price | EV/$1 | weak legs |', '|---|---|---|---|---|---|']
for s in res['stacks']:
    L.append(f"| {s['id']} | {s['n']} | {s.get('est_hit')} | {s.get('indep_amer')} | {s.get('ev_per_$1_at_indep')} | {'; '.join(s['weak_legs'])} |")
L += ['', '## Legs', '| proposal | leg | L4 | L4/szn hit | opp allowed (rk szn/L6) | def rk | est | impl | edge | notes |', '|---|---|---|---|---|---|---|---|---|---|']
for x in res['legs']:
    if x.get('kind') in ('ml', 'spread', 'total'):
        L.append(f"| {x['proposal'][-2:]} | {x['game']} {x['kind']} {x.get('team', '')} {x.get('dir', '')} {x.get('line', '')} | fair tot {x['fair_total']} / home mgn {x['fair_home_margin']} | | | H pass/rush {x['home_def_pass_rk']}/{x['home_def_rush_rk']}, A {x['away_def_pass_rk']}/{x['away_def_rush_rk']}; FGA/g {x['fga_pg']} | {x['est_p']} | {x['implied']} | {x['edge']} | {x.get('weather', '')} |")
    else:
        dr = x.get('opp_pass_epa_rk') or x.get('opp_ypc_rk') or ''
        L.append(f"| {x['proposal'][-2:]} | {x['player']} ({x.get('team')} {x.get('pos')}) {x.get('key')} {x.get('dir', '')} {x.get('line', '')} | {x.get('l4')} | {x.get('l4_hit')}/{x.get('szn_hit')} | {x.get('opp_allowed_szn', '')} ({x.get('opp_allowed_rk', '')}/{x.get('opp_allowed_l6_rk', '')}) | {dr} | {x.get('est_p')} | {x.get('implied')} | {x.get('edge')} | {x.get('status', '') if x.get('status') != 'Active' else ''} {x.get('weather', '')} {x.get('note', '')} |")
L += ['', '## Mined short receptions overs (BEO lines <= 4.5, sorted by edge; top 25)', '| player | line | price | L4 | L4 tgt | L4/szn hit | opp rec allowed (rk szn/L6) | est | edge | notes |', '|---|---|---|---|---|---|---|---|---|---|']
for x in res['mined'][:25]:
    L.append(f"| {x['player']} ({x['team']} {x['pos']} vs {x['opp']}) | o{x['line']} | {x['price']} | {x['l4']} | {x['l4_targets']} | {x['l4_hit']}/{x['szn_hit']} | {x.get('opp_allowed_szn', '')} ({x.get('opp_allowed_rk', '')}/{x.get('opp_allowed_l6_rk', '')}) | {x['est_p']} | {x['edge']} | {x.get('status', '') if x.get('status') != 'Active' else ''} {x.get('weather', '')} |")
if a.out_md: open(a.out_md, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L[:3 + len(res['stacks']) + 1]))
print(f"legs {len(res['legs'])} | mined {len(res['mined'])} | no-data legs: {[x['player'] for x in res['legs'] if x.get('note')]}")
