"""Price movement for the Master Intel report (2026-12-10, Claude; Andy OK'd 12/10 12:03 AM PT).

Reads data/odds/price-movement/<season>-w<NN>.json, written by scripts/odds/price_movement.py from our own captures
(Bookmaker, BetOnline, DK Predictions, Kalshi; Kalshi + Polymarket futures from the team-market maps). Rebuilds it first
when any capture input is newer than the file. Rules carried from the builder: movement only at the same venue, market,
side and line; the opener is the first price we captured; line moves are shown separately.

Used by build.py (line-movement section: venue timeline + futures movers) and site_extras.py (one movement line per
Props Lab row). Adds content inside existing sections only; no new headings or nav (layout lock)."""
import glob, html, json, os, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
PT = ZoneInfo('America/Los_Angeles')
FIX = {'WSH': 'WAS', 'LA': 'LAR', 'JAC': 'JAX', 'LVR': 'LV', 'NOS': 'NO'}
VENUES = ('BKR', 'BEO', 'DKP', 'KAL')
VNAME = {'BKR': 'Bookmaker', 'BEO': 'BetOnline', 'DKP': 'DK Predictions', 'KAL': 'Kalshi'}
# capture market -> Props Lab mkey (site_extras MNAME keys)
MKEY = {'atd_1_plus': 'atd', 'td_2_plus': 'td2', 'two_plus_td': 'td2', 'first_td': 'first_td', 'rush_rec_yds': 'rr_yds',
        'longest_rec': 'long_rec', 'longest_rush': 'long_rush', 'pass_yds': 'pass_yds', 'pass_td': 'pass_td', 'pass_cmp': 'pass_cmp',
        'pass_att': 'pass_att', 'pass_int': 'pass_int', 'rush_yds': 'rush_yds', 'carries': 'carries', 'rec_yds': 'rec_yds', 'rec': 'rec'}
YES = ('atd', 'first_td', 'td2')
INPUTS = ('bookmaker-live-*.json', 'betonline-live-*.json', 'betonline-movement-*.json', 'draftkings-predictions-live-*.json',
          'draftkings-predictions-feed-*.json', 'kalshi-props-*.json', 'betonline-live-*.raw.txt')

def gfix(gid):
    a, _, h = str(gid).partition('@')
    return f'{FIX.get(a, a)}@{FIX.get(h, h)}'

def _at(s):
    t = datetime.fromisoformat(str(s).replace('Z', '+00:00'))
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)

def when(s):
    return _at(s).astimezone(PT).strftime('%a %-I:%M %p') if os.name != 'nt' else _at(s).astimezone(PT).strftime('%a %#I:%M %p')

def am(o):
    if o is None: return '—'
    o = float(o)
    return f'{o:+.0f}' if abs(o) >= 100 else f'{o:g}'

def ensure(week, season=2026, rebuild=True):
    """Return the movement JSON for the week, rebuilding it when a capture input is newer. None if unavailable."""
    out = ROOT / f'data/odds/price-movement/{season}-w{int(week):02d}.json'
    newest = max((os.path.getmtime(f) for p in INPUTS for f in glob.glob(str(ROOT / 'data/generated/props' / p))), default=0)
    if rebuild and (not out.exists() or os.path.getmtime(out) < newest):
        try:
            subprocess.run([sys.executable, str(ROOT / 'scripts/odds/price_movement.py'), '--week', str(week), '--season', str(season)],
                           cwd=str(ROOT), check=True, timeout=600, capture_output=True)
        except Exception as e:  # never break the report build over movement
            print(f'price_moves: rebuild failed ({e}); using the existing file if any', file=sys.stderr)
    try: return json.loads(out.read_text(encoding='utf-8'))
    except Exception: return None

# ---------- game lines (build.py line-movement section) ----------
def _game_cells(data, gid, venue, home):
    mv = [m for m in data['moves'] if m['venue'] == venue and m['game'] == gid and m['market'] == 'game_lines']
    lm = [m for m in data['line_moves'] if m['venue'] == venue and m['game'] == gid and m['market'] == 'game_lines']
    def line_cell(bet, side):
        x = next((m for m in lm if m['bet'] == bet and m['side'] == side), None)
        if x: return f"**{x['first_line']:+g} → {x['latest_line']:+g}**" if bet == 'spread' else f"**{x['first_line']:g} → {x['latest_line']:g}**"
        y = next((m for m in mv if m['bet'] == bet and m['side'] == side), None)
        if y: return (f"{y['line']:+g}" if bet == 'spread' else f"{y['line']:g}") + f" ({am(y['first_odds'])} → {am(y['latest_odds'])})"
        return ''
    ml = next((m for m in mv if m['bet'] == 'moneyline' and m['side'] == home), None)
    ml_c = f"{home} {am(ml['first_odds'])} → {am(ml['latest_odds'])} ({ml['pp']:+.1f} pp)" if ml else ''
    return line_cell('spread', home), line_cell('total', 'Over'), ml_c

def game_md(data, gids, link=lambda g: g):
    """Markdown lines: per game and venue, spread (home), total and home moneyline from first capture to latest."""
    if not data: return ['', '_Price movement from our own captures: not available for this week (run scripts/odds/price_movement.py)._']
    runs = data.get('snapshots', {})
    head = ' · '.join(f"{VNAME[v]} {len(runs.get(v, []))}" for v in VENUES if runs.get(v))
    out = ['', '<details class="rollup-box section-synth" open><summary>📈 Our own captures: line and price moves by book, first capture → latest '
           f'({esc_(head) or "no captures"})</summary><div class="rollup-content">', '',
           'Every number compares the **same book, same bet, same line**, from the first time we captured it to the latest capture. '
           '**Bold** = the line itself moved; otherwise the line held and only the price moved (shown in brackets). '
           'DK Predictions prices are contract prices before fees. Built ' + when(data['built_at']) + ' PT.', '',
           '| Game | Book | Spread (home) | Total | Home moneyline |', '|---|---|---|---|---|']
    n = 0
    for g in gids:
        gg = gfix(g); home = gg.split('@')[1]; first = True
        for v in VENUES:
            sp, to, ml = _game_cells(data, gg, v, home)
            if not (sp or to or ml): continue
            out.append(f"| {link(g) if first else ''} | {VNAME[v]} | {sp or '—'} | {to or '—'} | {ml or '—'} |"); first = False; n += 1
    if not n: out.append('| — | — | No game line was captured twice at the same book yet. | | |')
    out += ['', '</div>', '</details>']
    return out

def futures_md(data, top=20):
    fut = (data or {}).get('futures') or []
    if not fut: return []
    out = ['', f'<details class="rollup-box section-synth"><summary>🔮 Futures movers: Kalshi + Polymarket ({esc_(fut[0]["base_map"][16:26])} → {esc_(fut[0]["latest_map"][16:26])}, liquid contracts only)</summary><div class="rollup-content">', '',
           'Exchange prices in cents (= implied chance). Only contracts mapped to a team, in season and without a liquidity warning. Context only, not an execution source.', '',
           '| Exchange | Team | Market | Contract | Then → now | Move |', '|---|---|---|---|---|---|']
    out += [f"| {x['exchange'].title()} | {x['team']} | {esc_(x['taxonomy'].replace('_', ' '))} | {esc_(x['title'][:80])} | {x['from_cents']}¢ → {x['to_cents']}¢ | {x['pp']:+d} pp |" for x in fut[:top]]
    out += ['', '</div>', '</details>']
    return out

def esc_(s): return str(s).replace('|', '/').replace('\n', ' ')

# ---------- props (site_extras Props Lab rows) ----------
def _nkey(name):
    t = re.sub(r"[.'’]", '', str(name).lower()).replace('-', ' ').split()
    t = [x for x in t if x not in ('jr', 'sr', 'ii', 'iii', 'iv')]
    return (t[-1], t[0][0] if len(t) > 1 else '') if t else ('', '')

def prop_index(data):
    idx = {}
    if not data: return idx
    for m in data['moves']:
        mk = MKEY.get(m['market'])
        if not mk or not m.get('player'): continue
        side = 'yes' if mk in YES else str(m['side']).lower()
        if mk in YES and side not in ('yes', 'over'): continue
        idx.setdefault((gfix(m['game']), _nkey(m['player']), mk, side), {}).setdefault('moves', []).append(m)
    for m in data['line_moves']:
        mk = MKEY.get(m['market'])
        if not mk or not m.get('player') or mk in YES: continue
        idx.setdefault((gfix(m['game']), _nkey(m['player']), mk, str(m['side']).lower()), {}).setdefault('lines', []).append(m)
    return idx

def prop_html(idx, gid, player, mkey, side, line):
    """One line for a Props Lab row, or '' when we have no repeat capture of this selection."""
    e = idx.get((gfix(gid), _nkey(player), mkey, 'yes' if mkey in YES else str(side or '').lower()))
    if not e: return ''
    bits = []
    for v in VENUES:
        lm = next((x for x in e.get('lines', []) if x['venue'] == v), None)
        if lm: bits.append(f"<b>{VNAME[v]}</b> line {lm['first_line']:g} → {lm['latest_line']:g}")
        ms = [x for x in e.get('moves', []) if x['venue'] == v and (mkey in YES or line is None or x['line'] is None or abs(float(x['line']) - float(line)) < 0.01)]
        if not ms: continue
        x = max(ms, key=lambda m: (m['snapshots'], abs(m['pp'])))
        if abs(x['pp']) < 0.5: continue  # a steady price is not shown (less clutter); only real moves
        at_ = '' if mkey in YES or x['line'] is None else f" at {x['line']:g}"
        px = (f"{x['first_prob'] * 100:.0f}% → {x['latest_prob'] * 100:.0f}%" if v == 'DKP' else f"{am(x['first_odds'])} → {am(x['latest_odds'])}")
        bits.append(f"<b>{VNAME[v]}</b>{at_} {px} ({x['pp']:+.1f} pp since {when(x['first_seen'])})")
    if not bits: return ''
    return '<div class="lp-move" style="font-size:12px;margin:4px 0 2px;opacity:.9">📈 Movement, our captures: ' + ' · '.join(bits) + '</div>'
