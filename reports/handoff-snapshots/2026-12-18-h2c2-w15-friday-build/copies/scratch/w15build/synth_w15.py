#!/usr/bin/env python3
"""W15 COPY (Claude, Fri 12/18 evening build; scratch/w15build) of scripts/master-intel/synth_to_report_inputs.py with W15 overrides. Port of the W11-hardwired GTMH/card/digest/narrative builders to read the per-game synthesis passes.
Claude Team 2, Sat 2026-12-05 (W13). Inputs: data/research-intel/proposed/games-w<NN>/*-{sides,props}.json,
reports/intel/games/<season>-w<NN>-game-*-sides.md, BKR/BEO captures, roster map, schedule, SC lines.
Writes: reports/intel/w<N>-model/sim-w<N>-sat.json, data/research-intel/review/<s>-w<NN>-gun-to-my-head.json,
<s>-w<NN>-gtmh-props.json, scratch/w<NN>-synthesis-digest-sat.md, reports/bets/<s>-w<NN>-card.md,
reports/intel/master-intel-narratives-<s>-w<NN>.md (game blocks + TICKETS + SUPERCONTEST + GAPS).
Usage: python3 scripts/master-intel/synth_to_report_inputs.py --week 13 --date 2026-12-05 --sc DET,JAX,SF,PIT,MIA --sc-alt NO,CAR"""
import argparse, datetime, glob, json, math, re, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser(); ap.add_argument('--week', type=int, required=True); ap.add_argument('--season', type=int, default=2026)
ap.add_argument('--date', required=True); ap.add_argument('--sc', default=''); ap.add_argument('--sc-alt', default='')
a = ap.parse_args(); W, WW, S, D = a.week, f'{a.week:02d}', a.season, a.date
J = lambda p, d=None: json.load(open(ROOT / p, encoding='utf-8')) if (ROOT / p).exists() else d
NOW = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).isoformat(timespec='seconds')
ALIAS = {'WSH': 'WAS', 'LA': 'LAR', 'JAC': 'JAX'}
BOOK = lambda b: {'BetOnline': 'BEO', 'BOL': 'BEO', 'BEO': 'BEO', 'Bookmaker': 'BKR', 'BKR': 'BKR'}.get(str(b), str(b))
BOOKFULL = {'BEO': 'BetOnline', 'BKR': 'Bookmaker'}
def dec(o):
    o = float(num(o)) if isinstance(o, str) else o
    return 1 + (o / 100 if o > 0 else 100 / -o)
def imp(o): return 1 / dec(o)
def amer(dc): return round((dc - 1) * 100) if dc >= 2 else round(-100 / (dc - 1))
def num(s):
    m = re.search(r'[+-]?\d+(?:\.\d+)?', str(s or '')); return float(m.group()) if m else None
def strip_src(t): return re.sub(r'\s*\[Source:[^\]]*\]', '', t).strip()

# ---------- schedule / games ----------
sched = {}
for g in J('public/schedule.json', []):
    if g.get('season') == S and g.get('week') == W:
        sched[(ALIAS.get(g['visitor'], g['visitor']), ALIAS.get(g['home'], g['home']))] = g
GAMES = {}
for f in sorted(glob.glob(str(ROOT / f'data/research-intel/proposed/games-w{WW}/*-sides.json'))):
    sd = json.load(open(f, encoding='utf-8')); gid = sd['game']; aw, hm = gid.split('@')
    pf = f.replace('-sides.json', '-props.json'); pr = json.load(open(pf, encoding='utf-8')) if Path(pf).exists() else {'recommendations': []}
    mdp = ROOT / f'reports/intel/games/{S}-w{WW}-game-{aw}_at_{hm}-sides.md'
    sc_ = sched.get((aw, hm), {})
    for r_ in sd['recommendations'] + pr.get('recommendations', []):
        if r_.get('price') is not None and num(r_['price']) is not None: r_['price'] = int(num(r_['price']))
        else: r_['price'] = None
    GAMES[gid] = dict(gid=gid, away=aw, home=hm, sd=sd, pr=pr, md=mdp.read_text(encoding='utf-8') if mdp.exists() else '',
                      kick=sc_.get('kickoff_utc'), aname=sc_.get('visitorName', aw), hname=sc_.get('homeName', hm))
GAMES = dict(sorted(GAMES.items(), key=lambda kv: (kv[1]['kick'] or 'Z', kv[0])))
exec(open(ROOT / 'scratch/w15build/w15_overrides.py', encoding='utf-8').read())
def rec(g, *mk):
    return next((r for r in g['sd']['recommendations'] if r.get('market') in mk), None)
def slot(g):
    k = g['kick'] or ''
    if not k: return 'unknown'
    t = datetime.datetime.fromisoformat(k.replace('Z', '+00:00')).astimezone(datetime.timezone(datetime.timedelta(hours=-8)))
    if t.weekday() == 0: return 'MNF'
    if t.weekday() == 5: return 'SAT'
    if t.hour >= 17: return 'SNF'
    return 'morning' if t.hour < 12 else 'afternoon'
def kpt(g):
    k = g['kick']; t = datetime.datetime.fromisoformat(k.replace('Z', '+00:00')).astimezone(datetime.timezone(datetime.timedelta(hours=-8)))
    return t.strftime('%a %-I:%M %p PT')

# ---------- BKR game lines (both sides) ----------
bk = J(f'data/generated/props/bookmaker-live-{D}-week{W}.json', {}) or {}
GL = collections.defaultdict(dict)
for r in bk.get('rows', []):
    if r.get('market') != 'game_lines': continue
    for gid, g in GAMES.items():
        if r['event'].split(' @ ')[0].strip() == g['aname'] and r['event'].split(' @ ')[-1].strip() == g['hname']:
            side = r.get('side') or ''
            key = (r['bet'], g['away'] if side == g['aname'] else g['home'] if side == g['hname'] else side)
            GL[gid][key] = (r.get('line'), r.get('odds'))
# ---------- per-game numbers ----------
def parse_fair(fl, sel_team, home, fav_home=True):
    if fl is None: return None
    m = re.match(r'\s*([A-Z]{2,3})?\s*([+-]?\d+(?:\.\d+)?)', str(fl))
    if not m: return None
    v = float(m.group(2))
    if m.group(1): return v if m.group(1) == home else -v
    # no team prefix (e.g. CIN@CLE fair "-6.75" on a CLE +7 rec): the sign follows the market, - = favorite (fix 2026-12-05 10:30 PM)
    return -abs(v) if (fav_home if v < 0 else not fav_home) else abs(v)
SIM = {}
for gid, g in GAMES.items():
    sp, tt, ml = rec(g, 'spread', 'side'), rec(g, 'total', 'game_total'), rec(g, 'moneyline', 'ml')
    t_sel = sp['selection'].split()[0]; t_ln = sp['line'] if sp.get('line') is not None else num(sp['selection'].split()[-1])
    home_line = t_ln if t_sel == g['home'] else -t_ln
    fair_home = parse_fair(sp.get('fair_line'), t_sel, g['home'], home_line < 0); fair_home = home_line if fair_home is None else fair_home
    mt = tt['line'] if tt and tt.get('line') is not None else num(tt['selection'])
    ft = num(tt.get('fair_line')) if tt else None; ft = mt if ft is None else ft
    ps = sp.get('model_prob') or sp.get('model_prob_raw') or 0.5
    hc = ps if t_sel == g['home'] else 1 - ps
    po = (tt.get('model_prob') or tt.get('model_prob_raw') or 0.5) if tt else 0.5
    ov = po if tt and tt['selection'].lower().startswith('over') else 1 - po
    pm = (ml.get('model_prob') or ml.get('model_prob_raw') or 0.5) if ml else 0.5
    mls = (ml['selection'].split()[0] if ml else g['home'])
    if mls in (g['home'], g['away']): hw = pm if mls == g['home'] else 1 - pm
    else:  # ML rec is a PASS like "PASS (SU CIN)": orient by the straight-up winner
        su = (ml or {}).get('straight_up_winner') or sp.get('straight_up_winner') or (g['home'] if home_line < 0 else g['away'])
        hw = max(pm, 1 - pm) if su == g['home'] else min(pm, 1 - pm)
    g.update(sp=sp, tt=tt, ml=ml, home_line=home_line, fair_home=fair_home, mt=mt, ft=ft)
    gl = GL.get(gid, {})
    SIM[gid] = dict(market_line=home_line, market_total=mt, model_line=fair_home, model_total=ft, center_line=fair_home, center_total=ft,
                    home_cover_xp=round(hc, 4), away_cover_xp=round(1 - hc, 4), over_xp=round(ov, 4), under_xp=round(1 - ov, 4), home_win=round(hw, 4),
                    prices=dict(spread={k[1]: list(v) for k, v in gl.items() if k[0] == 'spread'}, total={k[1]: list(v) for k, v in gl.items() if k[0] == 'total'},
                                moneyline={k[1]: v[1] for k, v in gl.items() if k[0] == 'moneyline'}),
                    adjustments=g['sd'].get('adjustments'))
(ROOT / f'reports/intel/w{W}-model').mkdir(parents=True, exist_ok=True)
json.dump(dict(generated_at=NOW, version=3, method=(f'Per-game synthesis passes (data/research-intel/proposed/games-w{WW}/, scripts/intel/margin-simulator.mjs). '
               'market = Bookmaker Fri 12/18 6:00-6:09 PM PT capture; center = the synthesis fair line/total (market plus cited margin/total adjustments, shrunk); '
               'probabilities = the synthesis model_prob (shrunk toward 50%).'), games=SIM, recs=[], supercontest=[], contest_rank=[]),
          open(ROOT / f'reports/intel/w{W}-model/sim-w{W}-sat.json', 'w', encoding='utf-8'), indent=1)

# ---------- Platinum Rose recs = total PLAYs (and any spread PLAY) ----------
PLAT = [(gid, r) for gid, g in GAMES.items() for r in (g['sp'], g['tt']) if r and r.get('tier') == 'PLAY']
LEANS = [(gid, r) for gid, g in GAMES.items() for r in (g['sp'], g['tt']) if r and r.get('tier') == 'LEAN']
SC = [t for t in a.sc.split(',') if t]; SCALT = [t for t in a.sc_alt.split(',') if t]
scl = J(f'data/supercontest/week-{W}-lines.json', {}) or {}
CONTEST = {}
for g in scl.get('games', []):
    f_, u_ = ALIAS.get(g['favorite_abbr'], g['favorite_abbr']), ALIAS.get(g['underdog_abbr'], g['underdog_abbr'])
    CONTEST[f_] = -abs(g['contest_line']); CONTEST[u_] = abs(g['contest_line'])
def gid_of(team): return next(k for k, g in GAMES.items() if team in (g['away'], g['home']))

# ---------- Gun to my head (side + total, every game, forced) ----------
TIER = {'PLAY': 'Strong lean', 'LEAN': 'Lean', 'PASS': 'Thin lean'}
def be(o): return imp(o) if o is not None else None
calls = []
for gid, g in GAMES.items():
    for mk, r in (('side', g['sp']), ('total', g['tt'])):
        if not r: continue
        plat = r.get('tier') == 'PLAY'
        team = r['selection'].split()[0]
        scn = (f"{team} {CONTEST[team]:+g} is in the Dashboard AI SuperContest five." if mk == 'side' and team in SC and team in CONTEST else None)
        p = r.get('model_prob') or r.get('model_prob_raw')
        calls.append(dict(id=f'gtmh-w{W}-{gid}-{mk}', game=gid, away=g['away'], home=g['home'], kickoff_utc=g['kick'], market=mk,
            endorsed=plat, execution_eligible=False, conditions=[strip_src(x) for x in (g['sd'].get('delta_checklist') or [])[:3]],
            families={}, evidence_direction=None, evidence_tier=TIER.get(r['tier'], 'Lean'), n_for=len(r.get('reasons') or []), n_against=1 if r.get('counter_case') else 0,
            official=('Platinum Rose pick (synthesis PLAY)' if plat else f"Synthesis {r['tier']}: not elevated"), official_conflict=None, supercontest=scn,
            call_direction=team, tier=('Official pick' if plat else TIER.get(r['tier'], 'Lean')), call=f"{r['selection']}",
            books=[f"{BOOK(r['book'])} {r['selection']} ({r['price']:+d})"], best=dict(book=BOOK(r['book']), line=(r['line'] if r.get('line') is not None else num(r['selection'])), price=r['price']),
            sim_p=p, break_even=be(r['price']), sim_at=SIM[gid].get('generated_at'), holds_to=strip_src(r.get('playable_to') or ''), tips=[],
            best_case={}, note=(f"Fair {r.get('fair_line')}; edge {r.get('edge_pts')} pt." if r.get('fair_line') else None),
            **{'for': [strip_src(x) for x in r.get('reasons') or []], 'against': [strip_src(r['counter_case'])] if r.get('counter_case') else []},
            why=(f"Synthesis {r['tier']} ({r.get('basis')}); fair {r.get('fair_line')}, edge {r.get('edge_pts')}." )))
tc = collections.Counter(c['tier'] for c in calls)
json.dump(dict(schema='gun_to_my_head_v1', season=S, week=W, as_of=NOW, generated_at=NOW, spec='docs/specs/GUN_TO_MY_HEAD_PICKS_SPEC.md',
               label='Lean · No Platinum Rose endorsement', official_gate={'stage': 'friday', 'verdict': 'GREEN', 'failing': []},
               lines_note='Bookmaker Fri 12/18 6:00-6:09 PM PT; BetOnline Fri 5:48 PM PT (Sunday props posted only for SEA@PHI, CHI@BUF, CIN@CAR)', inputs={'syntheses': f'data/research-intel/proposed/games-w{WW}/'},
               source_ids={'bkr': f'data/generated/props/bookmaker-live-{D}-week{W}.json', 'beo': f'data/generated/props/betonline-live-{D}-week{W}.json'},
               tier_counts=dict(tc), calls=calls),
          open(ROOT / f'data/research-intel/review/{S}-w{WW}-gun-to-my-head.json', 'w', encoding='utf-8'), indent=1)

# ---------- props: parse ----------
RM0 = (J('data/nfl-rosters/roster-map-latest.json', {}) or {}).get('players', {})
def nkey(n): return re.sub(r'[^a-z]', '', re.sub(r'\b(jr|sr|ii|iii|iv|v)\.?$', '', str(n).lower().strip()))
RMN = {nkey(k): v for k, v in RM0.items()}
class _RM(dict):
    def get(self, k, d=None): return RM0.get(k) or RMN.get(nkey(k), d)
RM = _RM()
def ptxt_player(sel):
    toks = re.split(r'\s+', re.sub(r'\([A-Z]{2,3}\)', '', sel).strip()); out = []
    for t in toks:
        if re.match(r'^(Over|Under|OVER|UNDER|Yes|No|anytime|[a-z].*|\d.*)$', t): break
        out.append(t)
    return ' '.join(out)
def pcat(s):
    s = s.lower()
    if 'td' in s and 'pass' not in s or 'touchdown' in s and 'pass' not in s: return 'Touchdowns'
    if re.search(r'tackle|sack', s): return 'Defense'
    if re.search(r'field goal|kicking', s): return 'Kicking'
    if re.search(r'rush|carries', s): return 'Rushing'   # 2026-12-10: before Passing ('rush attempts' matched 'attempt' -> Passing)
    if re.search(r'pass|completion|attempt|interception', s): return 'Passing'
    if re.search(r'rec|receiv', s): return 'Receiving'
    return 'Fantasy'
def plabel(s):
    s = s.lower()
    # 2026-12-10: rush attempts and 'rec yds' first ('Josh Jacobs Under 15.5 rush attempts' was labelled pass attempts)
    for k, v in (('rushing attempt', 'carries'), ('rush attempt', 'carries'), ('rec yd', 'receiving yards'), ('rec yard', 'receiving yards'),
                 ('receiving yd', 'receiving yards'), ('interception', 'interceptions'), ('completion', 'pass completions'), ('attempt', 'pass attempts'), ('pass td', 'passing TDs'), ('passing td', 'passing TDs'),
                 ('passing yard', 'passing yards'), ('pass yd', 'passing yards'), ('carries', 'carries'), ('rushing attempt', 'carries'), ('rush yd', 'rushing yards'),
                 ('rushing yard', 'rushing yards'), ('rush yard', 'rushing yards'), ('reception', 'receptions'), ('receiving yard', 'receiving yards'), ('anytime', 'anytime TD')):
        if k in s: return v
    return re.sub(r'(?i)\b(over|under|yes)\b|[\d.]+|\([A-Z]+\)', '', s).strip()
RV = J(f'data/generated/master-intel/w{WW}-roster-vet.json', {}) or {}
_xp = ROOT / f'data/generated/master-intel/w{WW}-props-not-active.json'
OUTP = set(J(str(_xp.relative_to(ROOT)), []) or []) | {b[2] for b in RV.get('blocking', []) if len(b) > 2 and b[1] == 'NOT_ACTIVE'}
json.dump(sorted(OUTP), open(_xp, 'w'))  # persistent: the roster vet only reports players still on the card
PROPS = []
for gid, g in GAMES.items():
    for r in g['pr'].get('recommendations', []):
        if r.get('market') not in ('player_prop', 'prop', 'td', 'anytime_td') and 'TD' not in r['selection'] and r.get('market') in ('spread', 'total', 'moneyline'): continue
        sel = r['selection']; pl = ptxt_player(sel); lab = plabel(sel)
        side = 'Yes' if 'anytime' in sel.lower() else ('Over' if re.search(r'(?i)\bover\b', sel) else 'Under' if re.search(r'(?i)\bunder\b', sel) else 'Yes')
        ln = r.get('line') if r.get('line') is not None else None
        call = f"{pl} anytime TD" if lab == 'anytime TD' else f"{pl} {side} {ln:g} {lab}" if ln is not None else sel
        ep = r.get('edge_prob'); ep = (ep / 100 if ep and ep > 1 else ep) or 0
        tm = (RM.get(pl) or {}).get('team') or ''
        if pl in OUTP: continue
        PROPS.append(dict(game=gid, player=pl, team=tm, pos=(RM.get(pl) or {}).get('position'), market=lab, category=pcat(sel), label=lab, side=side, line=ln, call=call,
                          book=BOOK(r.get('book')), price=r.get('price'), tier=r.get('tier'), edge=ep, p=r.get('model_prob_raw') or r.get('model_prob'),
                          reasons=[strip_src(x) for x in r.get('reasons') or []], counter=strip_src(r.get('counter_case') or ''), playable=strip_src(r.get('playable_to') or ''),
                          parlay_ok=r.get('parlay_leg_ok'), core=r.get('core_four')))
# GTMH props: top 5 per game (PLAY first, then LEAN by edge), max 2 per category
# 2026-12-10: 'market' is the capture code (as W11/W12 files had it; the board maps codes), 'label' stays the display text
GTMH_CODE = {'interceptions': 'pass_int', 'pass completions': 'pass_cmp', 'pass attempts': 'pass_att', 'passing TDs': 'pass_td',
             'passing yards': 'pass_yds', 'carries': 'carries', 'rushing yards': 'rush_yds', 'receptions': 'rec',
             'receiving yards': 'rec_yds', 'anytime TD': 'atd_1_plus'}
gp = {}
for gid, g in GAMES.items():
    cand = sorted([p for p in PROPS if p['game'] == gid and p['tier'] in ('PLAY', 'LEAN') and p['price'] is not None],
                  key=lambda p: (p['tier'] != 'PLAY', -(p['edge'] or 0)))
    out, cc = [], collections.Counter()
    for p in cand:
        if cc[p['category']] >= 2 or len(out) >= 5: continue
        cc[p['category']] += 1
        ev = [dict(family='Synthesis', direction='for', detail=x) for x in p['reasons']] + ([dict(family='Counter-case', direction='against', detail=p['counter'])] if p['counter'] else [])
        out.append(dict(game=gid, player=p['player'], team=p['team'], market=GTMH_CODE.get(p['market'], p['market']), category=p['category'], label=p['label'], side=p['side'], line=p['line'], call=p['call'],
                        best=dict(book=BOOKFULL.get(p['book'], p['book']), price=int(p['price']), at='Fri 6 PM PT', fresh=True), books=[f"{BOOKFULL.get(p['book'], p['book'])} {p['call']} ({int(p['price']):+d})"],
                        implied=imp(p['price']), no_vig=None, tier=('Strong lean' if p['tier'] == 'PLAY' else 'Lean'), n_for=len(p['reasons']), n_against=1 if p['counter'] else 0,
                        strength=p['edge'], conditions=([p['playable']] if p['playable'] else []), evidence=ev, synthesis_tier=p['tier']))
    gp[gid] = dict(game=gid, kickoff_utc=g['kick'], picks=out)
exec(open(ROOT / 'scratch/w15build/w15_kick.py', encoding='utf-8').read())
json.dump(dict(schema='gtmh_props_v1', season=S, week=W, generated_at=NOW, label='Lean · No Platinum Rose endorsement',
               intro_note=(f"<b>Platinum Rose prop picks this week: none elevated.</b> The per-game prop passes graded {sum(p['tier'] == 'PLAY' for p in PROPS)} props PLAY "
                           "(shown here as Strong lean); without a calibrated player projection they stay Gun to my head leans and feed the prop stacks on the card."),
               lines_note='Prices: Bookmaker Fri 12/18 6:00-6:09 PM PT and BetOnline Fri 5:48 PM PT; scorer (ATD/FTD) prices are DK Predictions reference numbers except NE@KC (BKR).',
               qb_changes={'JAX': ['Trevor Lawrence', 'Quinn Ewers'], 'PIT': ['Aaron Rodgers', 'Mason Rudolph']}, excluded={}, games=gp),
          open(ROOT / f'data/research-intel/review/{S}-w{WW}-gtmh-props.json', 'w', encoding='utf-8'), indent=1)

# ---------- ATD / FTD boards ----------
beo = (J(f'data/generated/props/betonline-live-{D}-week{W}.json', {}) or {}).get('rows', [])
ATD = {}
for r in beo:
    if r.get('market') == 'atd_1_plus' and r.get('side') == 'Yes' and r.get('odds') is not None: ATD[r['player']] = (r['odds'], r.get('team'))
FTD = {r['player']: r['odds'] for r in bk.get('rows', []) if r.get('market') == 'first_td' and r.get('odds') is not None}
BKATD = {r['player']: r['odds'] for r in bk.get('rows', []) if r.get('market') == 'atd_1_plus' and r.get('odds') is not None}
ATDBOOK = {pl: 'BEO' for pl in ATD}
for pl, o in BKATD.items():
    if pl not in ATD: ATD[pl] = (o, None); ATDBOOK[pl] = 'BKR'
RB1 = {}
for pl, (o, tm) in ATD.items():
    info = RM.get(pl) or {}
    if info.get('position') != 'RB': continue
    tm = ALIAS.get(info.get('team') or tm, info.get('team') or tm)
    if tm not in RB1 or o < RB1[tm][1]: RB1[tm] = (pl, o)
def team_line(t):
    gid = gid_of(t); g = GAMES[gid]; return g['home_line'] if t == g['home'] else -g['home_line']

# ---------- tickets ----------
def leg_side(gid, r, tier, why):
    return dict(game=gid, mkt=r['selection'], book=BOOK(r['book']), price=r['price'], tier=tier, why=why, p=r.get('model_prob') or r.get('model_prob_raw'))
def ml_leg(team, why, tier='cap'):
    gid = gid_of(team); o = SIM[gid]['prices']['moneyline'].get(team)
    hw = SIM[gid]['home_win']; p = hw if team == GAMES[gid]['home'] else 1 - hw
    return dict(game=gid, mkt=f'{team} ML', book='BKR', price=o, tier=tier, why=why, p=p) if o is not None else None
def prop_leg(p, tier=None, why=None):
    return dict(game=p['game'], mkt=re.sub(r' (Over|Under) ', lambda m: ' ' + m.group(1).lower() + ' ', p['call']), book=p['book'], price=int(p['price']), tier=tier or f"synthesis {p['tier']}", why=why or ('; '.join(p['reasons'][:2]) + '.'), p=p['p'])
TK = []
def ticket(name, book, stake, legs, note, promo=False):
    legs = [l for l in legs if l and l.get('price') is not None]
    if len(legs) < 2: return
    dc = math.prod(dec(l['price']) for l in legs); od = amer(dc); ret = stake * dc
    pp = [l['p'] for l in legs if l.get('p')]; hit = math.prod(pp) if len(pp) == len(legs) else None; bev = 1 / dc
    flag = (f"Model hit chance {100 * hit:.1f}% (legs treated as independent) vs {100 * bev:.1f}% break-even at {od:+d}: " +
            ('**Clears break-even**' if hit >= bev else '**Below break-even — bet only as a preference play**') if hit else f'Break-even {100 * bev:.1f}% at {od:+d}; not every leg has a model probability.')
    TK.append(dict(name=name, book=book, stake=stake, legs=legs, od=od, ret=ret, flags=flag + ('. **Promo only**' if promo else '') + '. ' + note))
by_slot = collections.defaultdict(list)
for gid, g in GAMES.items(): by_slot[slot(g)].append(gid)
plat_tot = {gid: r for gid, r in PLAT if r['market'] in ('total', 'game_total')}
snf = by_slot['SNF'][0] if by_slot['SNF'] else None; mnf = by_slot['MNF'][0] if by_slot['MNF'] else None
snf_su = GAMES[snf]['sp']['straight_up_winner'] if snf else None
lean_sp = sorted([(gid, GAMES[gid]['sp']) for gid in GAMES], key=lambda x: -(x[1].get('edge_pts') or 0))
mor_tot = [leg_side(g_, plat_tot[g_], 'Platinum Rose (total PLAY)', '; '.join(strip_src(x) for x in plat_tot[g_]['reasons'][:2]) + '.') for g_ in sorted(by_slot['morning'], key=lambda x: MORN_PRI.index(x) if x in MORN_PRI else 99) if g_ in plat_tot]
mor_sp = [leg_side(g_, r, 'lean', strip_src(r['reasons'][0]) + '.') for g_, r in lean_sp if g_ in by_slot['morning']][:1]
aft_sp = [leg_side(g_, r, 'lean', strip_src(r['reasons'][0]) + '.') for g_, r in lean_sp if g_ in by_slot['afternoon']][:2]
aft_tot = [leg_side(g_, plat_tot[g_], 'Platinum Rose (total PLAY)', strip_src(plat_tot[g_]['reasons'][0]) + '.') for g_ in by_slot['afternoon'] if g_ in plat_tot]
fav_aft = sorted([(SIM[g_]['prices']['moneyline'].get(GAMES[g_]['sp']['straight_up_winner']) or 0, GAMES[g_]['sp']['straight_up_winner']) for g_ in by_slot['afternoon']], key=lambda x: x[0])
easy_ml = next((ml_leg(t, 'Afternoon easy ML (synthesis straight-up winner).', 'easy ML') for o, t in fav_aft if o and -600 <= o <= -200), None)
cap = ml_leg(snf_su, f'SNF ML cap on the synthesis straight-up winner (pool confidence {GAMES[snf]["sp"].get("pool_confidence")}).') if snf else None
ticket('Morning Parlay (slot 3)', 'BKR', 10, mor_tot[:2] + (mor_sp if len(mor_tot) < 2 else []) + [easy_ml, cap], 'Andy morning template: 1-2 morning sides/totals, an easy afternoon ML, the SNF ML cap.')
snf_tot = [leg_side(snf, plat_tot[snf], 'Platinum Rose (total PLAY)', strip_src(plat_tot[snf]['reasons'][0]) + '.')] if snf in plat_tot else []
aft_tl = sorted([(g_, GAMES[g_]['tt']) for g_ in by_slot['afternoon'] if GAMES[g_]['tt'] and GAMES[g_]['tt']['tier'] == 'LEAN'], key=lambda x: -(x[1].get('edge_pts') or 0))[:1]
ticket('Afternoon Parlay (slot 4)', 'BKR', 10, (aft_tot + aft_sp + [leg_side(g_, r, 'lean', strip_src(r['reasons'][0]) + '.') for g_, r in aft_tl])[:4], 'Afternoon sides plus the best afternoon total lean (S1: 4 legs max; S5 keeps each total on at most 2 tickets, so the SNF Under rides the Hybrid and Island tickets instead).')
ticket('Hybrid Parlay (slot 5) — Platinum Rose totals', 'BKR', 10, [leg_side(g_, plat_tot[g_], 'Platinum Rose (total PLAY)', strip_src(plat_tot[g_]['reasons'][0]) + '.') for g_ in HYBRID if g_ in plat_tot],
       'The four strongest wind-gated Under PLAYs (S1 caps cash parlays at 4 legs; CIN@CAR Under, the thinnest, rides straight only). Unders share weather logic, not games.')
sc_legs = []
for t in SC:
    gid = gid_of(t); g = GAMES[gid]; spr = SIM[gid]['prices']['spread'].get(t)
    if spr: sc_legs.append(dict(game=gid, mkt=f'{t} {spr[0]:+g}', book='BKR', price=spr[1], tier='SC pick (BKR number)', why=f'Contest {t} {CONTEST.get(t, 0):+g}; BKR number is the one you can bet.',
                                p=(SIM[gid]['home_cover_xp'] if t == g['home'] else SIM[gid]['away_cover_xp'])))
ticket(f'SuperContest {len(sc_legs)}-Team Parlay (slot 6, ticket A)', 'BKR', 15, sc_legs, 'Stake template (Andy, W4): ~$15 parlay + $10 2-team RR on the same picks at one book. Bookmaker numbers differ from contest lines; verify at placement.')
nrr = len(sc_legs) * (len(sc_legs) - 1) // 2
if nrr:
    TK.append(dict(name='SuperContest 2-Team Round Robin (slot 6, ticket B)', book='BKR', stake=10, legs=sc_legs, od=None,
                   ret=None, rr=f'{nrr} two-team combos x ${10 / nrr:.2f}', flags=f'Flags: {nrr} combos on the same {len(sc_legs)} SuperContest sides at Bookmaker numbers.'))
# prop stacks (single book, one leg per game)
def stack(name, book, stake, pool, n, note, promo=False):
    seen, legs = set(), []
    for p in sorted(pool, key=lambda p: (p['tier'] != 'PLAY', -(p['edge'] or 0))):
        if p['book'] != book or p['game'] in seen or p['price'] is None or p['label'] == 'anytime TD': continue
        seen.add(p['game']); legs.append(prop_leg(p))
        if len(legs) >= n: break
    ticket(name, book, stake, legs, note, promo)
plays = [p for p in PROPS if p['tier'] == 'PLAY']
stack('7a Morning 6-Leg (BKR props)', 'BKR', 10, [p for p in PROPS if p['tier'] in ('PLAY', 'LEAN') and p['game'] in by_slot['morning']], 6, 'One prop per morning game at Bookmaker: PLAYs first, then the best LEAN (6 legs = promo under S1).', promo=True)
stack('7b Afternoon/Night 4-Leg (BKR props)', 'BKR', 10, [p for p in PROPS if p['tier'] in ('PLAY', 'LEAN') and p['game'] in by_slot['afternoon'] + by_slot['SNF'] + by_slot['MNF']], 4, 'One prop LEAN per Sunday afternoon/night/MNF game (no prop PLAYs this week); the night leg keeps it live.')
stack('7c BetOnline Prop Stack 4-Leg', 'BEO', 10, [p for p in PROPS if p['tier'] in ('PLAY', 'LEAN')], 4, 'BetOnline-priced prop LEANs, one per game (single-book rule). BEO Sunday boards were posted Friday only for SEA@PHI, CHI@BUF and CIN@CAR, so this stack is short.')
stack('7d Hybrid 8-Leg (BKR props, promo)', 'BKR', 10, [p for p in PROPS if p['tier'] in ('PLAY', 'LEAN')], 8, 'Eight games, one leg each (PLAY first, then best LEAN).', promo=True)
exec(open(ROOT / 'scratch/w15build/w15_td.py', encoding='utf-8').read())
exec(open(ROOT / 'scratch/w15build/w15_sat.py', encoding='utf-8').read())
# Island SGP tiers (est.)
def island(gid, lab):
    g = GAMES[gid]; pp = sorted([p for p in PROPS if p['game'] == gid and p['book'] == 'BKR' and p['tier'] in ('PLAY', 'LEAN') and p['label'] != 'anytime TD'], key=lambda p: (p['tier'] != 'PLAY', -(p['edge'] or 0)))
    base = [leg_side(gid, g['tt'], f"total {g['tt']['tier']}", strip_src(g['tt']['reasons'][0]) + '.')] if g['tt'] else []
    t1 = base + [prop_leg(p) for p in pp[:1]]; t2 = base + [prop_leg(p) for p in pp[:2]]
    sp = leg_side(gid, g['sp'], f"side {g['sp']['tier']}", strip_src(g['sp']['reasons'][0]) + '.')
    t3 = [sp] + base + [prop_leg(p) for p in pp[:3]]
    ticket(f'{lab} Tier 1 ({gid})', 'BKR SGP', 10, t1, 'Same-game parlay: the builder prices correlated legs lower than this product (est.). Island tiers are the S5 exception for the game total.')
    ticket(f'{lab} Tier 2 ({gid})', 'BKR SGP', 10, t2, 'Same-game parlay (est.).', promo=True)
    ticket(f'{lab} Tier 3 Moonshot ({gid})', 'BKR SGP', 10, t3, 'Same-game parlay (est.).', promo=True)
island('CHI@BUF', 'SAT NIGHT')
if snf: island(snf, 'SNF')
if mnf: island(mnf, 'MNF')
# RB1 ATD coverage gate
covered = {re.sub(r' (anytime|first) TD$', '', l['mkt']) for t in TK for l in t['legs'] if 'TD' in l['mkt'] and 'pass' not in l['mkt'].lower()}
NOTCOV = []
for gid, g in GAMES.items():
    for t in (g['away'], g['home']):
        pl, o = RB1.get(t, (None, None))
        if not pl: NOTCOV.append(f"{t}: no RB ATD price on the DK Predictions board (lead back unknown)"); continue
        if pl not in covered: NOTCOV.append(f"{t} {pl} (DKP ref ATD {o:+d}): not on 7e/8a — one leg per game rule, {gid} already carries another back" if any(x['game'] == gid for t_ in TK if t_['name'].startswith('7e') for x in t_['legs']) else f"{t} {pl} (DKP ref ATD {o:+d}): not selected — price/role vs the 7-game cap")

# ---------- write card ----------
def fmt_ticket(t):
    if t.get('rr'): head = f"### {t['name']} — {t['book']} — **${t['stake']}** — {t['rr']} — returns: varies by winning combos"
    else: head = f"### {t['name']} — {t['book']} — **${t['stake']}** — {t['od']:+d} (est.) — returns about ${t['ret']:,.0f} (to win ${t['ret'] - t['stake']:,.2f})"
    L = [head, '', '| Game | Market & line | Book | Price | Tier | Why |', '|---|---|---|---|---|---|']
    for l in t['legs']: L.append(f"| {l['game']} | {l['mkt']} | {l['book']} | {l['price']:+d} | {l['tier']} | {l['why'].replace('|', '/')} |")
    return L + ['', t['flags'] if t['flags'].startswith('Flags') else 'Flags: ' + t['flags'], '']
C = [f'# Week {W} card input (Friday, from the per-game syntheses)', '',
     f'Status: proposals only (Friday stage), built {NOW[:16]} PT by Claude from the 30 per-game synthesis passes (15 sides + 15 props, RUNLOG 30 COMPLETE) plus the fri3 quant refresh. Nothing here is placed or logged. Friday gate GREEN 6:18 PM PT.', '',
     '## SuperContest', ''] + [f'- {t} {CONTEST.get(t, 0):+g}' for t in SC] + ['', 'Alternates: ' + ', '.join(f'{t} {CONTEST.get(t, 0):+g}' for t in SCALT), '',
     '## Left off and why', '',
     '- Spreads: JAX +4 and SEA -11 clear the 2-pt S14 bar (both thin, model-only); DET +4.5 shows 2.1 in fri3 but the synthesis judgment view is 1.25, so it stays a LEAN. All other sides are LEANs.',
     '- Moneylines: JAX +180 is a small LEAN; every other ML is PASS. No Dog ML round robin.',
     '- Prop PLAYs are not elevated (no calibrated player projection); they ride as Gun to my head leans and in the prop stacks.', '',
     '## GAPS', '', '- See the narratives GAPS block; scorer (ATD/FTD) prices are DK Predictions reference numbers (no BKR/BEO scorer boards Friday except NE@KC).', '',
     f'## Week {W} Saturday/Sunday/Monday card — supersedes the sections above (Fri 12/18 build, proposals only)', '',
     '**Dashboard AI proposals for every weekend template slot.** Single book per ticket. Prices: Bookmaker Fri 6:00-6:09 PM PT (game lines and props), BetOnline Fri 5:48 PM PT, DK Predictions Fri 5:48 PM PT (reference). "(est.)" = product of leg prices. Multi-game prop stacks belong at BEO (standing rule); Friday BEO Sunday boards cover only 3 games, so 7a/7b/7d are priced at BKR for reference and must be rebuilt at BEO Saturday.', '',
     '## 3. Saturday (SEA@PHI Sat 2:00 PM PT, CHI@BUF Sat 5:20 PM PT)', '', SAT_NOTE, '', '### Finish Saturday night', '']
for t in TK:
    if t['name'].startswith('SAT '): C += fmt_ticket(t)
C += ['### Saturday into Sunday night (SNF MIN ML cap is the last leg)', '']
for t in TK:
    if t['name'].startswith('BRIDGE '): C += fmt_ticket(t)
C += ['## 4. Game-market parlay templates (Sunday)', '']
for t in TK:
    if t['name'].startswith(SAT_NAMES): continue
    if t['name'].startswith('7a'): C += ['## 5. Prop pool and cross-game templates', '']
    if t['name'].startswith('SNF Tier 1'): C += ['## 6. Island games (slot 9)', '']
    C += fmt_ticket(t)
C += ['## RB1 ATD coverage (runbook §3a gate)', ''] + [f'- Not covered: RB ATD — {x}' for x in NOTCOV] + ['']
C += ['## SuperContest', ''] + [f'- {t} {CONTEST.get(t, 0):+g}' for t in SC] + ['', 'Alternates: ' + ', '.join(f'{t} {CONTEST.get(t, 0):+g}' for t in SCALT), '']
(ROOT / f'reports/bets/{S}-w{WW}-card.md').write_text('\n'.join(C), encoding='utf-8')

# ---------- digest ----------
def drow(gid, r, status):
    ev = '; '.join(strip_src(x) for x in (r.get('reasons') or [])[:3]) + f"; fair {r.get('fair_line')}; model {100 * (r.get('model_prob') or r.get('model_prob_raw') or .5):.1f}% conf"
    return f"| {gid} | {'spread' if r['market'] in ('spread', 'side') else 'total'} | {r['selection']} | {ev.replace('|', '/')} | {status} | {r['selection']} ({r['price']:+d}) at {BOOKFULL.get(BOOK(r['book']), r['book'])}. Risk: {strip_src(r.get('counter_case') or '').replace('|', '/')} |"
DG = [f'# Week {W} Friday synthesis digest (file name keeps -sat for build.py)', '',
      f'{len(GAMES)} active matchups (SF@LAC TNF final). Built {NOW[:16]} from the per-game synthesis passes (data/research-intel/proposed/games-w{WW}/) plus coordinator overrides (scratch/w15build/w15_overrides.py: SEA -11 PLAY via fri3, CIN@CAR Under PLAY via wind, IND@TEN total flipped to Under lean). Lines: Bookmaker Fri 6:00-6:09 PM PT.', '',
      '## C. Platinum Rose recommendations', '', '| Game | Market | Direction | Evidence | Tier | Dated proposal |', '|---|---|---|---|---|---|']
DG += [drow(gid, r, '1') for gid, r in PLAT]
DG += ['', '## L. Friday leans', '', '| Game | Market | Direction | Basis | Status | Dated lean |', '|---|---|---|---|---|---|']
DG += [drow(gid, r, 'LEAN') for gid, r in LEANS]
(ROOT / f'scratch/w{WW}-synthesis-digest-sat.md').write_text('\n'.join(DG) + '\n', encoding='utf-8')

# ---------- narratives ----------
def sec(md, *names):
    for n in names:
        m = re.search(r'^## ' + re.escape(n) + r'[^\n]*\n(.*?)(?=^## |\Z)', md, re.M | re.S | re.I)
        if m: return m.group(1).strip()
    return ''
def clean(t):
    t = strip_src(t); t = re.sub(r'\*\*', '', t); t = re.sub(r'`', '', t)
    t = '\n'.join(re.sub(r'^\s*-\s+', '', l) for l in t.splitlines() if not l.strip().startswith('|'))
    return re.sub(r'\n{2,}', '\n\n', t).strip()
_sum = ROOT / f'reports/intel/w{W}-week-summary.md'
NARR = (['## SUMMARY', '', _sum.read_text(encoding='utf-8').strip(), ''] if _sum.exists() else []) + [f'<!-- Week {W} narratives: generated by scripts/master-intel/synth_to_report_inputs.py from reports/intel/games/{S}-w{WW}-game-*-sides.md (Claude Team 2, {NOW[:16]}) -->', '']
for gid, g in GAMES.items():
    s = SIM[gid]; L_, T_ = s['center_line'], s['center_total']; ap_, hp_ = (T_ + L_) / 2, (T_ - L_) / 2
    tks = [t['name'] for t in TK if any(l['game'] == gid for l in t['legs'])]
    md = g['md']
    why = '\n\n'.join(x for x in (clean(sec(md, 'Recommendation box')), clean(sec(md, 'Market')), clean(sec(md, 'Expert / podcast / article agreement', 'Expert'))) if x)
    why += '\n\nCard tickets with a leg in this game: ' + (', '.join(tks) if tks else 'none (pass)') + '.'
    brk = clean(sec(md, 'Counter-case', 'Counter case')) + '\n\nRe-check before kickoff: ' + ' · '.join(strip_src(x) for x in g['sd'].get('delta_checklist') or [])
    NARR += [f'## {gid}', f"projection: {g['away']} {ap_:.1f}, {g['home']} {hp_:.1f}", '', '### Game script', clean(sec(md, 'Game script')), '',
             '### Why the card leans this way', why, '', '### What breaks it', brk, '']
NARR += ['## TICKETS', '', f"Platinum Rose recommendations: {', '.join(gid + ' ' + r['selection'] for gid, r in PLAT)}. Every other side and total is a LEAN; JAX ML +180 is the only ML lean."]
for t in TK: NARR.append(f"- {t['name']}: " + ('; '.join(l['mkt'] for l in t['legs'])) + '.')
NARR += ['', '## SUPERCONTEST', '']
for t in SC + SCALT:
    gid = gid_of(t); g = GAMES[gid]; spr = SIM[gid]['prices']['spread'].get(t)
    NARR.append(f"- {t}: {'Friday pitch' if t in SC else 'Friday alternate'}. Contest {t} {CONTEST.get(t, 0):+g} vs Bookmaker {t} {spr[0]:+g}" + (f" ({spr[1]:+d})" if spr else '') +
                f"; synthesis {g['sp']['selection']} {g['sp']['tier']}, fair {g['sp'].get('fair_line')}.")
NARR += ['', '## GAPS', ''] + [l for l in open(ROOT / 'scratch/w15build/w15_gaps.md', encoding='utf-8').read().splitlines() if l.startswith('- ')]
NARR += [f'- Not covered: RB ATD — {x}' for x in NOTCOV]
_nt = '\n'.join(NARR) + '\n'
for _a, _b in (('down to Rodriguez Jr.', 'down to Chris Rodriguez Jr.'), ('B. Thomas Jr.', 'Brian Thomas Jr.'), ('Harrison Jr./Dell', 'Marvin Harrison Jr./Tank Dell'),
               ('to Rhamondre Stevenson in W12', "to New England's lead back in W12")):
    _nt = _nt.replace(_a, _b)
for _a, _b in [('Mac McWilliams Questionable', 'Mac McWilliams (questionable)'), ('See Ambiguity.', 'See the ambiguity notes.'), ('Perrault Milton o0.5 INT', "Perrault's Milton o0.5 INT"), ('Woolcock Stowers ATD', "Woolcock's Stowers ATD"), ('Sirianni Under trends', 'Under trends with Sirianni'), ('Bet Labs', 'Bet-Labs'), ('"Business Trip"', '"business trip"'), ('"Road Dog"', '"road dog"'), ('"Med-to-High Wind"', '"med-to-high wind"'), ('"Low Totals, High Wind"', '"low totals, high wind"'), ('Zac Taylor 8-0', 'the CIN head coach 8-0'), ('Inactives Sun about', 'inactives Sun about'), ('ESPN McCarthy Under 213.5', "ESPN's McCarthy under 213.5"), ("Seth Walder's bold call", "an ESPN analyst's bold call"), ('[Pewter Plank final report', '[TB team-site final injury report'), ('"Med to High Wind"', '"med to high wind"'), ('Against Under 43:', 'Against the Under 43:'), ('League Overs are 111-97', 'League-wide overs are 111-97'), ('OC Frank Reich said', 'the ARI offensive coordinator said'), ('Indoor Overs are 61%', 'Indoor overs are 61%'), ('One Denver defensive TD', 'A single Denver defensive TD'), ('VSiN Reynolds Under 45.5', "VSiN's Reynolds: under 45.5"), ('No Over voices', 'No over voices'), ("Steve Spagnuolo's blitz-heavy", "KC's blitz-heavy"), ('DeVito Out/Doubtful', 'DeVito out/doubtful'), ('Any Mahomes limitation', 'A Mahomes limitation')]:
    _nt = _nt.replace(_a, _b)
(ROOT / f'reports/intel/master-intel-narratives-{S}-w{WW}.md').write_text(_nt, encoding='utf-8')
print(f'games {len(GAMES)} | plat {len(PLAT)} | leans {len(LEANS)} | gtmh calls {len(calls)} {dict(tc)} | gtmh props {sum(len(v["picks"]) for v in gp.values())} | tickets {len(TK)} | RB1 {len(RB1)} | notcov {len(NOTCOV)}')
for t in TK: print(' ', t['name'], t['book'], len(t['legs']), t.get('od'))
print('slots', {k: v for k, v in by_slot.items()})
