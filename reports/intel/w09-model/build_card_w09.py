#!/usr/bin/env python3
"""Week 9 Sunday/Monday card sections in the Week 8 card format (Andy 2026-11-07: match the W8 layout).

No per-game Opus prop syntheses exist for W9, so prop rows use an analytic hit-rate screen:
  2026 game logs (nflverse player_stats_weekly, W1-W8) vs the posted line, smoothed (hits+1)/(n+2),
  minus the price's implied probability, nudged +/-2 pts by the opponent's allowed-per-game rank.
Prices: Bookmaker Sat 11/07 12:19 PM PT capture; BetOnline Sat 2:10 PM PT capture where posted.
Roster gate: ESPN full rosters (active) + player-availability (OUT/IR/DOUBTFUL/PUP/SUSPENSION excluded, Q flagged).
Writes reports/intel/w09-model/card-w09-screen.json (consumed by write_card_w09.py).
"""
import csv, json, re, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
J = lambda p: json.load(open(ROOT / p, encoding='utf-8'))
TEAMS = {'Arizona Cardinals':'ARI','Atlanta Falcons':'ATL','Baltimore Ravens':'BAL','Buffalo Bills':'BUF','Carolina Panthers':'CAR','Chicago Bears':'CHI','Cincinnati Bengals':'CIN','Cleveland Browns':'CLE','Dallas Cowboys':'DAL','Denver Broncos':'DEN','Detroit Lions':'DET','Green Bay Packers':'GB','Houston Texans':'HOU','Indianapolis Colts':'IND','Jacksonville Jaguars':'JAX','Kansas City Chiefs':'KC','Las Vegas Raiders':'LV','Los Angeles Chargers':'LAC','Los Angeles Rams':'LAR','Miami Dolphins':'MIA','Minnesota Vikings':'MIN','New England Patriots':'NE','New Orleans Saints':'NO','New York Giants':'NYG','New York Jets':'NYJ','Philadelphia Eagles':'PHI','Pittsburgh Steelers':'PIT','San Francisco 49ers':'SF','Seattle Seahawks':'SEA','Tampa Bay Buccaneers':'TB','Tennessee Titans':'TEN','Washington Commanders':'WAS'}
GAMES = ['CIN@ATL','NYG@PHI','DEN@CAR','DET@MIA','NYJ@KC','CLE@NO','LAR@WAS','DAL@IND','HOU@LAC','LV@SF','ARI@SEA','GB@NE','TB@CHI','BUF@MIN']
fx = lambda t: {'WSH':'WAS','LA':'LAR','JAC':'JAX'}.get(t, t)
def norm(n):
    n = re.sub(r"[.'’]", '', (n or '').lower()); n = re.sub(r'\b(jr|sr|ii|iii|iv|v|ll)\b', '', n)
    return re.sub(r'\s+', ' ', n).strip()
ALIAS = {norm('Mar’Keise Irving'): norm('Bucky Irving'), norm('Kenneth Gainwell'): norm('Kenny Gainwell'), norm('Cameron Ward'): norm('Cam Ward')}
nn = lambda n: ALIAS.get(norm(n), norm(n))
imp = lambda o: (100 / (o + 100)) if o > 0 else (-o / (-o + 100))

# ---------- roster + availability ----------
R = J('data/nfl-rosters/espn-full-rosters-latest.json')['players']
ROS = {}
for n, lst in R.items():
    for e in lst:
        if e.get('status', 'active') == 'active': ROS.setdefault(nn(n), []).append((fx(e['team']), e['position']))
AV = {}
for e in J('data/player-availability/latest.json')['events']:
    s = e.get('normalized_status')
    if s in ('OUT', 'IR', 'DOUBTFUL', 'PUP', 'SUSPENSION', 'QUESTIONABLE', 'NOT_STARTING'):
        k = nn(e['player_name']); old = AV.get(k)
        if not old or (e.get('published_at') or '') >= old[1]: AV[k] = (s, e.get('published_at') or '')
BAD = {'OUT', 'IR', 'DOUBTFUL', 'PUP', 'SUSPENSION', 'NOT_STARTING'}
status = lambda p: AV.get(nn(p), ('', ''))[0]
def team_pos(player, gid):
    a, h = gid.split('@')
    for t, p in ROS.get(nn(player), []):
        if t in (a, h): return t, p
    return None, None

# ---------- 2026 game logs ----------
LOG = collections.defaultdict(list); OPP = collections.defaultdict(lambda: collections.defaultdict(float)); OPPG = collections.defaultdict(set)
DEFPOS = ('LB', 'ILB', 'MLB', 'OLB', 'S', 'SS', 'FS', 'CB', 'DB', 'DE', 'DT', 'DL', 'EDGE')
for x in csv.DictReader(open(ROOT / 'data/vault-seed/nflverse/player_stats_weekly.csv', encoding='utf-8')):
    if x['season'] != '2026' or x['season_type'] != 'REG': continue
    f = lambda k: float(x.get(k) or 0)
    row = dict(week=int(x['week']), team=fx(x['team']), opp=fx(x['opponent_team']), pos=x['position'],
               pass_yds=f('passing_yards'), pass_cmp=f('completions'), pass_td=f('passing_tds'), pass_att=f('attempts'),
               rush_yds=f('rushing_yards'), carries=f('carries'), rec=f('receptions'), rec_yds=f('receiving_yards'), tgt=f('targets'),
               td=f('rushing_tds') + f('receiving_tds'), tkl=f('def_tackles_solo') + f('def_tackle_assists'), fgm=f('fg_made'))
    LOG[nn(x['player_display_name'])].append(row)
    pg = {'QB': 'QB', 'RB': 'RB', 'FB': 'RB', 'WR': 'WR', 'TE': 'TE'}.get(x['position'])
    if pg:
        for k in ('pass_yds', 'pass_cmp', 'pass_td', 'rush_yds', 'carries', 'rec', 'rec_yds'):
            OPP[(row['opp'], pg)][k] += row[k]
    OPPG[row['opp']].add(row['week'])
def opp_allow(opp, pos, mk):
    if (opp, pos) not in OPP or not OPPG[opp]: return None, None
    per = {t: OPP[(t, pos)][mk] / len(OPPG[t]) for t in OPPG if (t, pos) in OPP}
    order = sorted(per, key=lambda t: -per[t])
    return per[opp], order.index(opp) + 1
STAT_TXT = {'pass_yds': 'pass yds', 'pass_cmp': 'completions', 'pass_td': 'pass TD', 'rush_yds': 'rush yds', 'carries': 'carries', 'rec': 'receptions', 'rec_yds': 'rec yds'}
def played(g, mk):
    return g['pass_att'] > 0 if mk.startswith('pass') else (g['carries'] + g['tgt'] + g['rec']) > 0
def screen(player, mk, line, side):
    gs = [g for g in sorted(LOG.get(nn(player), []), key=lambda z: z['week']) if played(g, mk)]
    if not gs: return None
    vals = [g[mk] for g in gs]
    hits = sum((v > line) if side == 'Over' else (v < line) for v in vals)
    return dict(n=len(vals), hits=hits, p=(hits + 1) / (len(vals) + 2), vals=vals, avg=sum(vals) / len(vals))

# ---------- boards ----------
BK = J('data/generated/props/bookmaker-live-2026-11-07-week9.json')['rows']
BE = J('data/generated/props/betonline-live-2026-11-08-week9.json')['rows']
gid_of = lambda ev: '@'.join(TEAMS.get(z.strip(), '?') for z in ev.split(' @ '))
BEO_PX = collections.defaultdict(dict)   # (player, market) -> {(side,line): odds}
for r in BE:
    if r.get('player') and r.get('odds') is not None:
        BEO_PX[(nn(r['player']), r['market'])][(r.get('side'), r.get('line'))] = r['odds']
OU = ('pass_yds', 'pass_cmp', 'pass_td', 'rush_yds', 'carries', 'rec', 'rec_yds')
CANDS = []
for r in BK:
    if r['market'] not in OU or not r.get('player') or not r.get('available') or r.get('odds') is None: continue
    gid = gid_of(r['event'])
    if gid not in GAMES: continue
    t, pos = team_pos(r['player'], gid)
    if not t or pos not in ('QB', 'RB', 'WR', 'TE', 'FB'): continue
    pos = {'FB': 'RB'}.get(pos, pos)
    st = status(r['player'])
    if st in BAD: continue
    side = r.get('side') or 'Over'; line = r['line']; o = r['odds']
    if o < -250 or o > 150: continue
    s = screen(r['player'], r['market'], line, side)
    if not s or s['n'] < 4: continue
    opp = gid.split('@')[1] if t == gid.split('@')[0] else gid.split('@')[0]
    oa, rk = opp_allow(opp, pos, r['market'])
    raw = s['p'] - imp(o)
    edge = raw
    if rk:   # opponent context nudges, never decides
        good = (side == 'Over' and rk <= 10) or (side == 'Under' and rk >= 23)
        bad = (side == 'Over' and rk >= 23) or (side == 'Under' and rk <= 10)
        edge += 0.02 if good else -0.02 if bad else 0
    ladder = r.get('threshold') is not None
    txt = f"{STAT_TXT[r['market']].capitalize()} {r['threshold']}+" if ladder else f"{STAT_TXT[r['market']].capitalize()} {side.upper()} {line:g}"
    bpx = BEO_PX.get((nn(r['player']), r['market']), {}).get((side, line))
    CANDS.append(dict(gid=gid, team=t, opp=opp, pos=pos, player=r['player'], mk=r['market'], side=side, line=line, ladder=ladder,
                      thr=r.get('threshold'), odds=o, beo=bpx, s=s, edge=edge, raw=raw, far=raw > 0.30, oa=oa, rk=rk, q=(st == 'QUESTIONABLE'), txt=txt))
def grade(c):
    return 'B' if 0.10 <= c['edge'] and not c['far'] and c['s']['n'] >= 5 and c['s']['hits'] / c['s']['n'] >= 0.7 and not c['q'] else 'C'
def why(c):
    s = c['s']; last = '/'.join(f"{v:g}" for v in s['vals'][-6:])
    w = f"{s['hits']} of {s['n']} {'over' if c['side'] == 'Over' else 'under'} {c['line']:g} (last: {last}); avg {s['avg']:.1f}"
    if c['rk']: w += f"; {c['opp']} allows {c['oa']:.1f} {c['pos']} {STAT_TXT[c['mk']]}/g (#{c['rk']} most)"
    w += f"; hit-rate edge {c['edge'] * 100:+.0f} pts vs price"
    if c['far']: w += '; market is far off the game logs (likely role/injury/game-script news), verify before using'
    if c['q']: w += '; Questionable, check inactives'
    return w
best = {}
for c in CANDS:
    k = (c['gid'], nn(c['player']), c['mk'])
    if k not in best or c['edge'] > best[k]['edge']: best[k] = c
POOLC = sorted(best.values(), key=lambda c: (c['far'], -c['edge']))

# ---------- 7f: props by position ----------
rows7f = []
for gid in GAMES:
    a, h = gid.split('@')
    for pos in ('QB', 'RB', 'WR', 'TE'):
        cs = [c for c in POOLC if c['gid'] == gid and c['pos'] == pos]
        pick, seen = [], set()
        for c in cs:                      # one market per player first, then fill
            if nn(c['player']) in seen: continue
            pick.append(c); seen.add(nn(c['player']))
            if len(pick) >= (3 if pos in ('RB', 'WR') else 2): break
        for c in cs:
            if len(pick) >= 2: break
            if c not in pick: pick.append(c)
        for c in pick:
            tier = f"2 ({grade(c)})" if c['edge'] > 0 else '3 (C)'
            rows7f.append([gid, pos, f"{c['player']} ({c['team']})", c['txt'], f"{c['odds']:+d}", 'BKR', tier,
                           'hit-rate screen' if c['edge'] > 0 else 'BKR board', why(c)])
    for t in (a, h):
        k = [r for r in BE if r.get('player') and r['market'] == 'fantasy_points' and r.get('side') == 'Over' and team_pos(r['player'], gid)[0] == t
             and team_pos(r['player'], gid)[1] in ('K', 'PK')]
        if k:
            r = k[0]; fp = [g['fgm'] for g in LOG.get(nn(r['player']), [])]
            rows7f.append([gid, 'K', f"{r['player']} ({t})", f"Kicker fantasy pts OVER {r['line']:g}", f"{r['odds']:+d}", 'BEO', '3 (C)', 'BEO board',
                           f"{sum(fp):g} FG made in {len(fp)} games ({sum(fp) / max(len(fp), 1):.1f}/g); priced reference only"])
        else:
            kk = [n for n, lst in R.items() for e in lst if fx(e['team']) == t and e['position'] in ('K', 'PK') and e.get('status', 'active') == 'active']
            if kk: rows7f.append([gid, 'K', f"{kk[0]} ({t})", 'Field goals made / kicking pts (watch)', 'unpriced', 'BEO watch', '3 (C)', 'category watchlist',
                                  'No kicker props for this team at BKR or BEO Saturday'])
    for t in (a, h):
        dl = []
        for n, gs in LOG.items():
            gs = sorted(gs, key=lambda z: z['week'])
            if len(gs) < 4 or gs[-1]['team'] != t or gs[-1]['pos'] not in DEFPOS: continue
            if not any(tt == t for tt, _ in ROS.get(n, [])) or status(n) in BAD: continue
            dl.append((sum(g['tkl'] for g in gs) / len(gs), n, len(gs)))
        dl.sort(reverse=True)
        for v, n, ng in dl[:1]:
            disp = next((k for k in R if nn(k) == n), n.title())
            rows7f.append([gid, 'IDP', f"{disp} ({t})", 'Tackles + assists (watch)', 'unpriced', 'BEO watch', '3 (C)', 'category watchlist',
                           f"{v:.1f} tackles+assists per game over {ng} games (team high); no IDP props posted at BKR or BEO Saturday"])

# ---------- 7g ----------
def td_screen(player):
    gs = [g for g in LOG.get(nn(player), []) if (g['carries'] + g['tgt'] + g['rec']) > 0]
    if not gs: return None
    h = sum(g['td'] > 0 for g in gs); return dict(n=len(gs), hits=h, p=(h + 1) / (len(gs) + 2), tds=sum(g['td'] for g in gs))
ATD, FTD = {}, {}
for r in BK:
    if r['market'] not in ('atd_1_plus', 'first_td') or not r.get('player') or not r.get('available') or r.get('odds') is None: continue
    gid = gid_of(r['event'])
    if gid not in GAMES: continue
    t, pos = team_pos(r['player'], gid)
    if not t or status(r['player']) in BAD: continue
    s = td_screen(r['player'])
    if not s or s['n'] < 3: continue
    if r['market'] == 'atd_1_plus':
        if r['odds'] < -350 or r['odds'] > 300 or s['n'] < 5: continue
        e = s['p'] - imp(r['odds']); k = (gid, t)
        if k not in ATD or e > ATD[k]['edge']:
            ATD[k] = dict(gid=gid, team=t, player=r['player'], pos=pos, odds=r['odds'], s=s, edge=e, q=status(r['player']) == 'QUESTIONABLE',
                          beo=BEO_PX.get((nn(r['player']), 'atd_1_plus'), {}).get(('Yes', None)))
    elif gid not in FTD or r['odds'] < FTD[gid]['odds']:
        FTD[gid] = dict(gid=gid, team=t, player=r['player'], pos=pos, odds=r['odds'], s=s)
ATDB = {}
for r in BE:
    if r['market'] != 'atd_1_plus' or r.get('side') != 'Yes' or not r.get('player') or r.get('odds') is None: continue
    gid = gid_of(r['event'])
    if gid not in GAMES: continue
    t, pos = team_pos(r['player'], gid)
    if not t or (gid, t) in ATD or status(r['player']) in BAD: continue
    s = td_screen(r['player'])
    if not s or s['n'] < 5 or r['odds'] < -350 or r['odds'] > 300: continue
    e = s['p'] - imp(r['odds']); k = (gid, t)
    if k not in ATDB or e > ATDB[k]['edge']:
        ATDB[k] = dict(gid=gid, team=t, player=r['player'], pos=pos, odds=r['odds'], s=s, edge=e, q=status(r['player']) == 'QUESTIONABLE', book='BEO')
for k, v in ATDB.items(): ATD.setdefault(k, v)
rows7g, rows7gf = [], []
for gid in GAMES:
    for t in gid.split('@'):
        x = ATD.get((gid, t))
        if not x:
            rows7g.append([gid, t, '—', 'not posted', 'BKR', '3 (C)', 'BKR ATD board', 'No priced anytime-TD option for this team in the Saturday capture']); continue
        s = x['s']; g = 'B' if x['edge'] >= 0.08 and s['n'] >= 5 else 'C'
        rows7g.append([gid, t, f"{x['player']} ({x['pos']})", f"{x['odds']:+d}", x.get('book', 'BKR'), f"2 ({g})", 'hit-rate screen',
                       f"TD in {s['hits']} of {s['n']} games ({s['tds']:g} TD); edge {x['edge'] * 100:+.0f} pts vs price" + (f"; BEO {x['beo']:+d}" if x.get('beo') else '') + ('; Questionable' if x['q'] else '')])
    x = FTD.get(gid)
    if x: rows7gf.append([gid, f"{x['player']} ({x['team']} {x['pos']})", f"{x['odds']:+d}", 'BKR', '2 (C)', 'BKR First-TD board',
                          f"Shortest priced active first-TD scorer on the Saturday BKR board; TD in {x['s']['hits']} of {x['s']['n']} games"])
    else: rows7gf.append([gid, '—', 'not posted', 'BKR', '3 (C)', 'BKR First-TD board', 'First-TD board not in the Saturday BKR capture'])

GL = {}
for r in BK:
    if r['market'] == 'game_lines' and r.get('odds') is not None:
        GL[f"{gid_of(r['event'])}|{r.get('bet')}|{r.get('side')}|{r.get('line')}"] = r['odds']
out = dict(rows7f=rows7f, rows7g=rows7g, rows7gf=rows7gf,
           pool=[{k: v for k, v in c.items() if k != 's'} | dict(hits=c['s']['hits'], n=c['s']['n'], why=why(c), grade=grade(c)) for c in POOLC],
           atd=[{k: v for k, v in x.items() if k != 's'} | x['s'] for x in ATD.values()], gl=GL)
json.dump(out, open(ROOT / 'reports/intel/w09-model/card-w09-screen.json', 'w', encoding='utf-8'), indent=1, default=str)
print('7f rows', len(rows7f), '| ATD', len(rows7g), '| FTD', len(rows7gf), '| cands', len(CANDS), '| best', len(POOLC))
for c in POOLC[:30]: print(f"{c['gid']:8} {c['pos']:2} {c['player']:22} {c['txt']:26} {c['odds']:+5d} {c['beo'] or '':>5} {grade(c)} {why(c)[:110]}")
