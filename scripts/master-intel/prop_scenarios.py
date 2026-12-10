"""Props Lab row arithmetic (2026-12-10, Claude Team 2; betbig teardown rows A9 + A10).

A9 "What would it take": recorded volume and efficiency over the player's last 5 logged games (nflverse weekly stats,
games before the report week only), the efficiency needed to clear the line at that volume, the volume needed at that
efficiency, and what recorded volume x recorded efficiency comes to. FTN Stats iQ season usage (target / carry share) is
added when the newest local FTN capture has the player on the same team. Plain arithmetic on what happened, not a forecast.

A10 Break-even + same-line shop: every price we captured for exactly this selection and line at BKR / BEO / DKP / Kalshi
(the same latest-capture index the row's price cells use), the best one marked, the break-even win rate at the best price,
and the win per $100 best vs worst. Alt lines are never mixed in. DK Predictions contract prices are before fees, so they
are listed but not ranked; Kalshi is the ask including the taker fee.

Team comes only from the game logs (the player's latest logged team must be one of the two teams in the game); a name
that matches no one, or more than one player, shows nothing. Rows with no data show nothing extra. Called from
site_extras.props_lab; adds lines inside the existing intel panel only (layout lock: no new pages, headings or nav)."""
import csv, glob, html, math, os, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIX = {'WSH': 'WAS', 'LA': 'LAR', 'JAC': 'JAX', 'LVR': 'LV', 'NOS': 'NO', 'OAK': 'LV', 'SD': 'LAC', 'STL': 'LAR'}
NICK = {'cardinals': 'ARI', 'falcons': 'ATL', 'ravens': 'BAL', 'bills': 'BUF', 'panthers': 'CAR', 'bears': 'CHI', 'bengals': 'CIN',
        'browns': 'CLE', 'cowboys': 'DAL', 'broncos': 'DEN', 'lions': 'DET', 'packers': 'GB', 'texans': 'HOU', 'colts': 'IND',
        'jaguars': 'JAX', 'chiefs': 'KC', 'raiders': 'LV', 'chargers': 'LAC', 'rams': 'LAR', 'dolphins': 'MIA', 'vikings': 'MIN',
        'patriots': 'NE', 'saints': 'NO', 'giants': 'NYG', 'jets': 'NYJ', 'eagles': 'PHI', 'steelers': 'PIT', '49ers': 'SF',
        'seahawks': 'SEA', 'buccaneers': 'TB', 'titans': 'TEN', 'commanders': 'WAS'}
YES = ('atd', 'first_td', 'td2')
E = lambda s: html.escape(str(s if s is not None else ''), quote=True)
LOGS = 'data/vault-seed/nflverse/player_stats_weekly.csv'
N_GAMES = 5
# mkey -> (volume columns, outcome columns, volume label, efficiency label, efficiency is a rate, outcome unit)
SPEC = {
    'rec_yds':  (('targets',), ('receiving_yards',), 'targets', 'yds/target', False, 'rec yds'),
    'rec':      (('targets',), ('receptions',), 'targets', 'catch rate', True, 'catches'),
    'rush_yds': (('carries',), ('rushing_yards',), 'carries', 'yds/carry', False, 'rush yds'),
    'rr_yds':   (('carries', 'targets'), ('rushing_yards', 'receiving_yards'), 'carries + targets', 'yds/opportunity', False, 'rush + rec yds'),
    'pass_yds': (('attempts',), ('passing_yards',), 'pass att', 'yds/att', False, 'pass yds'),
    'pass_cmp': (('attempts',), ('completions',), 'pass att', 'completion rate', True, 'completions'),
}
BOOKS = (('BKR', 'BKR'), ('BEO', 'BEO'), ('KAL', 'Kalshi'), ('DK', 'DKP'))
YLAB = {'atd': 'Anytime TD', 'first_td': 'First TD', 'td2': '2+ TDs'}
# Fallback: a Gun to my head row that still reaches the board as mkey 'other' with a plain-English label (pre-12/10 W13 file format)
LABEL = {'receptions': 'rec', 'receiving yards': 'rec_yds', 'rushing yards': 'rush_yds', 'passing yards': 'pass_yds',
         'pass completions': 'pass_cmp', 'completions': 'pass_cmp', 'carries': 'carries', 'anytime td': 'atd',
         'rush + rec yds': 'rr_yds', 'rushing + receiving yards': 'rr_yds', 'passing tds': 'pass_td', 'pass attempts': 'pass_att',
         'interceptions': 'pass_int'}
def canon(mkey, raw=None):
    return LABEL.get(re.sub(r'\s+', ' ', str(raw or '').strip().lower()), mkey) if mkey == 'other' else mkey


def team(t): t = str(t or '').strip().upper(); return FIX.get(t, t)
def norm(name): return ' '.join(x for x in re.sub(r"[.'’]", '', str(name).lower()).replace('-', ' ').split() if x not in ('jr', 'sr', 'ii', 'iii', 'iv', 'v'))
def nkey(name):
    t = norm(name).split()
    return (t[-1], t[0][0] if len(t) > 1 else '') if t else ('', '')
def f(x):
    try: return float(str(x).replace(',', '').replace('%', '')) if str(x).strip() not in ('', 'NA', 'nan') else 0.0
    except ValueError: return 0.0
def am(o): o = float(o); return f'{o:+.0f}'
def dec(o): o = float(o); return 1 + (o / 100 if o > 0 else 100 / -o)


# ---------- A9: what would it take ----------
def _ftn(date):
    """Newest local FTN Stats iQ capture on or before the build date: {(norm name, team): text bits}."""
    dirs = sorted(d for d in glob.glob(str(ROOT / 'data/research-intel/source-evidence/????-??-??-ftn-stats-iq'))
                  if os.path.basename(d)[:10] <= str(date)[:10] and os.path.exists(os.path.join(d, 'stats-iq-receiving-usage.csv')))
    if not dirs: return {}, None
    d, out = dirs[-1], {}
    def rows(name):
        p = os.path.join(d, name)
        try: return list(csv.DictReader(open(p, encoding='utf-8-sig')))
        except Exception: return []
    for r in rows('stats-iq-receiving-usage.csv'):
        k = (norm(r.get('Player')), NICK.get(str(r.get('Team', '')).split()[-1].lower() if r.get('Team') else ''))
        if r.get('TGT%'): out.setdefault(k, {})['rec'] = f"{r['TGT%']} of team targets, {r.get('TGT/RTE') or '—'} targets per route ({r.get('GP')} GP)"
    for r in rows('stats-iq-rushing-usage.csv'):
        k = (norm(r.get('Player')), NICK.get(str(r.get('Team', '')).split()[-1].lower() if r.get('Team') else ''))
        if r.get('ATT%'): out.setdefault(k, {})['rush'] = f"{r['ATT%']} of team carries ({r.get('GP')} GP)"
    return out, os.path.basename(d)[:10]


def usage_index(week, date, season=2026):
    """Game logs before the report week + FTN usage. Returns {} when the logs are missing (rows then show nothing)."""
    by_id, names = {}, {}
    try:
        with open(ROOT / LOGS, encoding='utf-8') as fh:
            for r in csv.DictReader(fh):
                if r.get('season') != str(season) or r.get('season_type') != 'REG' or int(r.get('week') or 99) >= int(week): continue
                by_id.setdefault(r['player_id'], []).append(r)
                names.setdefault(nkey(r.get('player_display_name') or r.get('player_name')), set()).add(r['player_id'])
    except Exception:
        return {}
    for v in by_id.values(): v.sort(key=lambda r: int(r['week']))
    ftn, ftn_date = _ftn(date)
    return dict(by_id=by_id, names=names, ftn=ftn, ftn_date=ftn_date, week=int(week))


def _who(u, player, teams):
    ids = [i for i in u['names'].get(nkey(player), ()) if team(u['by_id'][i][-1]['team']) in teams]
    if len(ids) > 1:  # same last name + initial on one of these teams: full name must decide, else show nothing
        ids = [i for i in ids if norm(u['by_id'][i][-1].get('player_display_name')) == norm(player)]
    return ids[0] if len(ids) == 1 else None


def _n(x, d=1): return f'{x:.{d}f}'


def scenario_html(u, gid, player, mkey, side, line, raw=None):
    """One 'What would it take' line for a Props Lab row, or ''."""
    mkey = canon(mkey, raw)
    if not u or mkey not in SPEC or line is None or str(side) not in ('over', 'under'): return ''
    a, _, h = str(gid).partition('@')
    pid = _who(u, player, {team(a), team(h)})
    if not pid: return ''
    vc, oc, vlab, elab, rate, unit = SPEC[mkey]
    g = u['by_id'][pid][-N_GAMES:]
    n = len(g)
    if n < 3: return ''
    V = sum(f(r[c]) for r in g for c in vc); O = sum(f(r[c]) for r in g for c in oc)
    if V <= 0: return ''
    vpg, eff, avg = V / n, O / V, O / n
    L = float(line); need = math.floor(L) + 1          # smallest result that goes over (whole-number lines push at L)
    efmt = (lambda x: f'{x * 100:.0f}%') if rate else (lambda x: _n(x))
    wk = f"W{g[0]['week']}–W{g[-1]['week']}" if n > 1 else f"W{g[0]['week']}"
    tms = sorted({team(r['team']) for r in g})
    vs = 'above' if avg > L else 'below' if avg < L else 'on'
    need_eff = need / vpg
    need_txt = (f'{efmt(need_eff)} {elab}' + (' (more than every one)' if rate and need_eff > 1 else '')) + f' at {_n(vpg)} {vlab}'
    vol_txt = f'{_n(need / eff)} {vlab} at {efmt(eff)} {elab}' if eff > 0 else f'no {vlab} figure (0 {unit} recorded)'
    bits = [f'{_n(vpg)} {vlab}/g × {efmt(eff)} {elab} = <b>{_n(avg)} {unit}/g</b> ({_n(abs(avg - L))} {vs} the {L:g} line)',
            f'over {L:g} needs {need}+: {need_txt}, or {vol_txt}']
    fk = 'rush' if mkey in ('rush_yds',) else 'rec' if mkey in ('rec_yds', 'rec') else None
    fx = u['ftn'].get((norm(u['by_id'][pid][-1].get('player_display_name')), team(u['by_id'][pid][-1]['team']))) or {}
    ftn_bits = [fx[k] for k in ((fk,) if fk else ()) + (('rush', 'rec') if mkey == 'rr_yds' else ()) if fx.get(k)]
    if ftn_bits: bits.append(f"FTN season usage ({u['ftn_date']}): " + '; '.join(ftn_bits))
    return ('<div class="lp-wit" style="font-size:12px;margin:4px 0 2px;opacity:.9">🧮 <b>What would it take</b> '
            f'(last {n} games logged, {wk}, {"/".join(tms)}; arithmetic on recorded games, not a forecast): ' + ' · '.join(bits) + '</div>')


# ---------- A10: break-even + same-line shop ----------
def shop_html(idx, gid, player, mkey, side, line, raw=None):
    """Same-line prices at every book we captured, best marked, break-even at the best price; '' when none."""
    mkey = canon(mkey, raw)
    yes = mkey in YES
    if not yes and (line is None or str(side) not in ('over', 'under')): return ''
    l_, f_ = nkey(player)
    got = (idx or {}).get((gid, l_, mkey, 'yes' if yes else str(side))) or {}
    px = {}
    for b, _lab in BOOKS:
        opts = [o for o in got.get(b, []) if (not f_ or not o[2] or o[2] == f_) and (yes or (o[0] is not None and abs(float(o[0]) - float(line)) < 0.01))]
        if opts: px[b] = max((o[1] for o in opts), key=dec)
    if not px: return ''
    ranked = {b: o for b, o in px.items() if b != 'DK'}
    best = max(ranked.values(), key=dec) if ranked else None
    lab = dict(BOOKS)
    cells = []
    for b, _ in BOOKS:
        if b not in px: continue
        o = px[b]
        if b == 'DK': cells.append(f'DKP {am(o)} before fees (not ranked)'); continue
        t = f'{lab[b]} {am(o)}' + (' incl. fee' if b == 'KAL' else '')
        cells.append(f'<b>{t} ★ best</b>' if best is not None and dec(o) == dec(best) else t)
    sel = f'{YLAB[mkey]}: Yes' if yes else f"{'Over' if side == 'over' else 'Under'} {float(line):g}"
    if best is not None:
        bb = [lab[b] for b in ranked if dec(ranked[b]) == dec(best)]
        tail = f'Break-even at the best price ({"/".join(bb)} {am(best)}): <b>{100 / dec(best):.1f}%</b>'
        if len(ranked) > 1:
            worst = min(ranked.values(), key=dec)
            if dec(worst) < dec(best):
                tail += (f' · win per $100: ${(dec(best) - 1) * 100:.2f} best vs ${(dec(worst) - 1) * 100:.2f} worst '
                         f'({((dec(best) - 1) / (dec(worst) - 1) - 1) * 100:.1f}% more)')
    else:
        tail = f'Break-even at DKP {am(px["DK"])}: {100 / dec(px["DK"]):.1f}% before fees (only price captured)'
    return ('<div class="lp-shop" style="font-size:12px;margin:4px 0 2px;opacity:.9">💵 <b>Break-even + shop</b> '
            f'({E(sel)}, same line only; latest captures): ' + ' · '.join(cells) + '. ' + tail + '</div>')
