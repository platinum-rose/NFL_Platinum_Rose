#!/usr/bin/env python3
"""Price movement from OUR OWN captures: Bookmaker (BKR), BetOnline (BEO), DraftKings Predictions (DKP), Kalshi (KAL)
game + prop rows for week N, plus Kalshi/Polymarket futures from the dated team-market maps.

Rules (from the 2026-12-09 betbig teardown, Andy OK'd 12/9 11:24 PM PT):
- Movement is measured only at the SAME venue, SAME market, SAME side and SAME line. Never across lines or venues.
- The opener is the first price WE captured for that exact selection ("first seen <time PT>"). No default/placeholder
  openers are ever used; a selection seen once has no movement.
- A missing or zero price is missing, not 50% (see the falsy-zero bug note on predictionMarkets.js).
- Main-line moves (e.g. 22.5 -> 19.5) are reported separately and never converted into a probability move.
Inputs (whatever exists; nothing is fetched):
  data/generated/props/bookmaker-live-*.json, betonline-live-*.json, draftkings-predictions-live-*.json,
  draftkings-predictions-feed-*.json, kalshi-props-*.json (weekly and per-game files; per-game files are assigned to the
  week by matching the game to public/schedule.json and the capture time to that week's window)
  data/generated/props/betonline-live-*-weekN*.pregate.raw.txt (BEO game lines only, when the props gate held the JSON back)
  data/prediction-markets/team-market-map-YYYY-MM-DD.json (Kalshi + Polymarket futures, mapped + liquid contracts only)
Writes data/odds/price-movement/2026-wNN.json (every series) and 2026-wNN.md (summary).
usage: python3 scripts/odds/price_movement.py --week 14 [--min-pp 3] [--futures-days 7]"""
import argparse, glob, json, os, re, datetime as dt
from collections import defaultdict
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PT = ZoneInfo('America/Los_Angeles')
NICK = dict(zip('Cardinals Falcons Ravens Bills Panthers Bears Bengals Browns Cowboys Broncos Lions Packers Texans Colts Jaguars Chiefs Raiders Chargers Rams Dolphins Vikings Patriots Saints Giants Jets Eagles Steelers 49ers Seahawks Buccaneers Titans Commanders'.lower().split(),
                'ARI ATL BAL BUF CAR CHI CIN CLE DAL DEN DET GB HOU IND JAX KC LV LAC LAR MIA MIN NE NO NYG NYJ PHI PIT SF SEA TB TEN WAS'.split()))
FIX = {'WSH': 'WAS', 'LA': 'LAR', 'JAC': 'JAX'}
CODES = set(NICK.values())

def code(name):
    s = str(name or '').strip()
    if not s: return None
    if FIX.get(s.upper(), s.upper()) in CODES: return FIX.get(s.upper(), s.upper())
    return NICK.get(s.split()[-1].lower())

def gid_of(event):
    s = str(event or '')
    parts = re.split(r'\s*@\s*', s)
    if len(parts) != 2: return None
    a, h = code(parts[0]), code(parts[1])
    return f'{a}@{h}' if a and h else None

def parse_at(s):
    if not s: return None
    t = dt.datetime.fromisoformat(str(s).replace('Z', '+00:00'))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)

def pt(t): return t.astimezone(PT).strftime('%a %m/%d %I:%M %p').replace(' 0', ' ')

def amer_prob(o):
    if o is None: return None
    try: o = float(o)
    except (TypeError, ValueError): return None
    if o == 0 or -100 < o < 100: return None
    return 100 / (o + 100) if o > 0 else -o / (-o + 100)

def fnum(x):
    try: return None if x is None or x == '' else float(x)
    except (TypeError, ValueError): return None

ap = argparse.ArgumentParser(); ap.add_argument('--week', type=int, required=True); ap.add_argument('--season', type=int, default=2026)
ap.add_argument('--min-pp', type=float, default=3.0); ap.add_argument('--futures-days', type=int, default=7); a = ap.parse_args(); W = a.week

sched = [x for x in json.load(open(os.path.join(ROOT, 'public/schedule.json'), encoding='utf-8')) if x.get('week') == W and x.get('season', a.season) == a.season]
GAMES = {f"{FIX.get(x['visitor'], x['visitor'])}@{FIX.get(x['home'], x['home'])}": parse_at(x['kickoff_utc']) for x in sched}
if not GAMES: raise SystemExit(f'no week {W} games in public/schedule.json')
WIN_START = min(GAMES.values()) - dt.timedelta(days=8); WIN_END = max(GAMES.values())

obs = []  # dict(venue, gid, market, bet, player, side, line, odds, prob, at, file)
SNAP = {}
def add(venue, gid, market, bet, player, side, line, odds, prob, at, f):
    if gid not in GAMES or at is None or not (WIN_START <= at <= GAMES[gid]): return  # pregame captures only
    if prob is None or prob <= 0 or prob >= 1: return
    if not market or market == 'unknown': return  # rows the scraper could not label
    obs.append(dict(snap=SNAP.get(f) or at, venue=venue, gid=gid, market=market, bet=bet or '', player=player or '', side=str(side or ''), line=line, odds=odds, prob=prob, at=at, file=os.path.basename(f)))

def file_week_ok(f, data):
    m = re.search(r'-week(\d+)', os.path.basename(f))
    if m: return int(m.group(1)) == W
    if data.get('week') is not None: return int(data['week']) == W
    return True  # per-game file: the game + time window filter in add() decides

def rows_of(d): return d.get('rows') or [r for e in d.get('events', []) for r in e.get('rows', [])]
P = os.path.join(ROOT, 'data/generated/props')
files_used = defaultdict(list)

for f in sorted(glob.glob(os.path.join(P, 'bookmaker-live-*.json')) + glob.glob(os.path.join(P, 'betonline-live-*.json')) + glob.glob(os.path.join(P, 'betonline-movement-*.json'))):
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    if not file_week_ok(f, d): continue
    venue = 'BKR' if 'bookmaker' in f else 'BEO'; at0 = parse_at(d.get('capturedAt')); n0 = len(obs); SNAP[f] = at0
    for r in rows_of(d):
        if r.get('available') is False: continue
        g = gid_of(r.get('event') or r.get('game'))
        side = r.get('side')
        if r.get('market') == 'game_lines' and r.get('bet') in ('spread', 'moneyline'): side = code(side) or side
        odds = fnum(r.get('odds'))
        add(venue, g, r.get('market'), r.get('bet'), r.get('player'), side, fnum(r.get('line')), odds, amer_prob(odds), parse_at(r.get('capturedAt')) or at0, f)
    if len(obs) > n0: files_used[venue].append(os.path.basename(f))

for f in sorted(glob.glob(os.path.join(P, 'draftkings-predictions-live-*.json')) + glob.glob(os.path.join(P, 'draftkings-predictions-feed-*.json'))):
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    if not file_week_ok(f, d): continue
    at0 = parse_at(d.get('capturedAt')); n0 = len(obs); feed = 'feed' in os.path.basename(f); SNAP[f] = at0
    for r in rows_of(d):
        if r.get('available') is False: continue
        if feed:
            g = r.get('game'); g = gid_of(g) if g and not re.match(r'^[A-Z]{2,3}@[A-Z]{2,3}$', g) else (FIX.get(g.split('@')[0], g.split('@')[0]) + '@' + FIX.get(g.split('@')[1], g.split('@')[1]) if g else None)
            try: pct = int(str(r.get('pct') or '').rstrip('%'))
            except ValueError: pct = None
            m = r.get('market'); bet = {'spread': 'spread', 'game_total': 'total', 'moneyline': 'moneyline'}.get(m)
            side = code(r.get('label')) if bet in ('spread', 'moneyline') else r.get('side')
            add('DKP', g, 'game_lines' if bet else m, bet or r.get('kind'), r.get('player'), side, fnum(r.get('line') if r.get('line') is not None else r.get('lineEquiv')),
                fnum(r.get('american')), pct / 100 if pct else None, parse_at(r.get('capturedAt')) or at0, f)
        else:
            side = r.get('side'); side = code(side) or side if r.get('bet') in ('spread', 'moneyline') else side
            price = fnum(r.get('price'))
            add('DKP', gid_of(r.get('event') or r.get('game')), r.get('market'), r.get('bet'), r.get('player'), side, fnum(r.get('line')),
                fnum(r.get('odds')), price / 100 if price else None, parse_at(r.get('capturedAt')) or at0, f)
    if len(obs) > n0: files_used['DKP'].append(os.path.basename(f))

for f in sorted(glob.glob(os.path.join(P, 'kalshi-props-*.json'))):
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    if not file_week_ok(f, d): continue
    at0 = parse_at(d.get('capturedAt')); n0 = len(obs); SNAP[f] = at0
    for r in rows_of(d):
        g = r.get('game') or ''
        g = '@'.join(FIX.get(t, t) for t in g.split('@')) if '@' in g else None
        ask = fnum(r.get('yes_ask'))
        add('KAL', g, r.get('market'), 'prop', r.get('player'), r.get('side'), fnum(r.get('line')), fnum(r.get('american_ask_with_fee')), ask if ask else None, parse_at(r.get('capturedAt')) or at0, f)
    if len(obs) > n0: files_used['KAL'].append(os.path.basename(f))

# BEO game lines from raw captures the props gate held back (same parse as scripts/odds/line_movement.py)
NAME = {v: k for k, v in {}.items()}
def num(s):
    s = s.strip().replace('½', '.5')
    if s.upper() == 'PK': return 0.0
    if s.upper() in ('EV', 'EVEN'): return 100.0
    return float(s)
json_beo_times = {o['at'] for o in obs if o['venue'] == 'BEO'}
for f in sorted(glob.glob(os.path.join(P, f'betonline-live-*-week{W}*.raw.txt'))):
    L = open(f, encoding='utf-8').read().split('\n'); i = 0; n0 = len(obs)
    while i < len(L):
        if L[i].startswith('EVENT|'):
            fl = L[i].split('|'); at = parse_at(fl[3]) if len(fl) > 3 else None; g = gid_of(fl[1])
            j = i + 1
            while j < len(L) and not L[j].startswith('EVENT|') and L[j].strip() != 'Game Period': j += 1
            t = [x.strip() for x in L[j:j + 60] if x.strip()]
            try:
                k = t.index('Total') + 1; a_, h_ = t[k:k + 6], t[k + 6:k + 12]
                if g and at and a_[4].startswith('O ') and h_[4].startswith('U ') and not any(abs((at - x).total_seconds()) < 300 for x in json_beo_times):
                    aw, hm = g.split('@'); tot = num(a_[4][2:])
                    for side, line, odds in ((hm, num(h_[1]), num(h_[2])), (aw, num(a_[1]), num(a_[2]))): add('BEO', g, 'game_lines', 'spread', '', side, line, odds, amer_prob(odds), at, f)
                    for side, odds in ((hm, num(h_[3])), (aw, num(a_[3]))): add('BEO', g, 'game_lines', 'moneyline', '', side, None, odds, amer_prob(odds), at, f)
                    add('BEO', g, 'game_lines', 'total', '', 'Over', tot, num(a_[5]), amer_prob(num(a_[5])), at, f)
                    add('BEO', g, 'game_lines', 'total', '', 'Under', tot, num(h_[5]), amer_prob(num(h_[5])), at, f)
            except (ValueError, IndexError): pass
            i = j
        else: i += 1
    if len(obs) > n0: files_used['BEO (raw game lines)'].append(os.path.basename(f))

# ---- series per exact selection ----
series = defaultdict(dict)  # key -> {at_iso: obs}  (one point per capture time)
for o in obs:
    k = (o['venue'], o['gid'], o['market'], o['bet'], o['player'], o['side'], o['line'])
    series[k][o['at'].isoformat()] = o
moves = []
for k, pts in series.items():
    p = [pts[t] for t in sorted(pts)]
    if len(p) < 2: continue
    first, last = p[0], p[-1]
    moves.append(dict(venue=k[0], game=k[1], market=k[2], bet=k[3], player=k[4], side=k[5], line=k[6], snapshots=len(p),
                      first_seen=first['at'].isoformat(), first_odds=first['odds'], first_prob=round(first['prob'], 4),
                      latest_at=last['at'].isoformat(), latest_odds=last['odds'], latest_prob=round(last['prob'], 4),
                      pp=round((last['prob'] - first['prob']) * 100, 2), history=[(x['at'].isoformat(), x['odds'], round(x['prob'], 4)) for x in p]))
moves.sort(key=lambda m: -abs(m['pp']))

# ---- main-line moves: one line per (venue, game, market, bet, player, side) in a snapshot ----
by_sel = defaultdict(lambda: defaultdict(set))
for o in obs:
    if o['venue'] in ('DKP', 'KAL') and o['market'] != 'game_lines': continue  # ladders, no single main line
    if o['bet'] == 'moneyline' or o['line'] is None: continue
    by_sel[(o['venue'], o['gid'], o['market'], o['bet'], o['player'], o['side'])][o['at'].isoformat()].add(o['line'])
line_moves = []
for k, snaps in by_sel.items():
    ts = sorted(t for t in snaps if len(snaps[t]) == 1)
    if len(ts) < 2: continue
    l0, l1 = next(iter(snaps[ts[0]])), next(iter(snaps[ts[-1]]))
    if l0 != l1: line_moves.append(dict(venue=k[0], game=k[1], market=k[2], bet=k[3], player=k[4], side=k[5], first_line=l0, first_seen=ts[0], latest_line=l1, latest_at=ts[-1], snapshots=len(ts)))
line_moves.sort(key=lambda m: -abs(m['latest_line'] - m['first_line']))

# ---- futures: Kalshi + Polymarket team maps ----
fut = []
maps = sorted(glob.glob(os.path.join(ROOT, 'data/prediction-markets/team-market-map-20*.json')))
if maps:
    latest_f = maps[-1]; ld = dt.date.fromisoformat(re.search(r'(\d{4}-\d{2}-\d{2})', latest_f).group(1))
    base_f = next((f for f in maps if dt.date.fromisoformat(re.search(r'(\d{4}-\d{2}-\d{2})', f).group(1)) >= ld - dt.timedelta(days=a.futures_days)), maps[0])
    def load(f):
        d = json.load(open(f, encoding='utf-8')); out = {}
        for c in d.get('contracts', []):
            if not c.get('mapped') or c.get('liquidity_warning') or c.get('season_scope_status') not in (None, 'eligible'): continue
            pc = c.get('price_cents')
            if pc is None or pc <= 0 or pc >= 100: continue
            out[c['id']] = c
        return out
    if base_f != latest_f:
        B, Lm = load(base_f), load(latest_f)
        for cid, c in Lm.items():
            if cid not in B: continue
            d_ = c['price_cents'] - B[cid]['price_cents']
            if d_: fut.append(dict(exchange=c['exchange'], team=c.get('team'), taxonomy=c.get('contract_taxonomy'), title=c.get('title'), side=c.get('side'),
                                   from_cents=B[cid]['price_cents'], to_cents=c['price_cents'], pp=d_, base_map=os.path.basename(base_f), latest_map=os.path.basename(latest_f)))
        fut.sort(key=lambda x: -abs(x['pp']))

# ---- write ----
out_dir = os.path.join(ROOT, 'data/odds/price-movement'); os.makedirs(out_dir, exist_ok=True)
stem = os.path.join(out_dir, f'{a.season}-w{W:02d}')
built = dt.datetime.now(dt.timezone.utc)
snap_times = defaultdict(set)
for o in obs: snap_times[o['venue']].add(o['snap'].astimezone(dt.timezone.utc).replace(second=0, microsecond=0).isoformat())
snap_files = {v: sorted(set(fs)) for v, fs in files_used.items()}
def runs(ts):  # one capture run = snapshots less than 20 minutes apart
    out = []
    for t in sorted(parse_at(x) for x in ts):
        if not out or (t - out[-1][-1]).total_seconds() > 1200: out.append([t])
        else: out[-1].append(t)
    return [r[0].isoformat() for r in out]
snap_times = {v: runs(t) for v, t in snap_times.items()}
json.dump(dict(schema='price_movement_v1', season=a.season, week=W, built_at=built.isoformat(timespec='seconds'),
               rules='same venue + market + side + line only; opener = first price we captured; no default openers; line moves separate',
               files=snap_files, snapshots={v: sorted(t) for v, t in snap_times.items()}, moves=moves, line_moves=line_moves, futures=fut),
          open(stem + '.json', 'w', encoding='utf-8'), indent=1, default=str)

def sel(m):
    who = m['player'] or m['side']
    ln = '' if m.get('line') is None else f" {m['line']:g}"
    side = f" {m['side']}" if m['player'] else ''
    return f"{who}{side}{ln}" if m['player'] else f"{m['bet']} {who}{ln}"
def fo(x): return '—' if x is None else (f'{x:+.0f}' if abs(x) >= 100 else f'{x:g}')
md = [f"# W{W} price movement from our own captures (built {pt(built)} PT)", '',
      'Same venue, same market, same side, same line only. **Opener = the first price we captured** for that exact selection. '
      'Selections captured once have no movement. Main-line moves are listed separately and never counted as a probability move. '
      'DKP and Kalshi are contract prices (Kalshi incl. fee where shown), not sportsbook odds.', '',
      '## Captures used', '', '| Venue | Snapshots (PT) |', '|---|---|']
for v in ('BKR', 'BEO', 'DKP', 'KAL'):
    ts = sorted(snap_times.get(v, []))
    md.append(f"| {v} | {len(ts)} capture runs: " + ', '.join(pt(parse_at(t)) for t in ts[:8]) + (' …' if len(ts) > 8 else '') + ' |' if ts else f'| {v} | none for week {W} |')
for v in ('BKR', 'BEO', 'DKP', 'KAL'):
    mv = [m for m in moves if m['venue'] == v and abs(m['pp']) >= a.min_pp]
    md += ['', f"## {v}: price moves of {a.min_pp:g}+ pp at the same line ({len(mv)})", '']
    if not mv: md.append('None (or fewer than two captures of the same selection).'); continue
    md += ['| Game | Market | Selection | First seen | Then → now | Move (pp) | Snaps |', '|---|---|---|---|---|---|---|']
    md += [f"| {m['game']} | {m['market']} | {sel(m)} | {pt(parse_at(m['first_seen']))} | {fo(m['first_odds'])} → {fo(m['latest_odds'])} | {m['pp']:+.1f} | {m['snapshots']} |" for m in mv[:40]]
seen_lm, lm_md = set(), []
for m in line_moves:
    k2 = (m['venue'], m['game'], m['market'], m['bet'], m['player'], abs(m['first_line']), abs(m['latest_line']))
    if k2 in seen_lm: continue
    seen_lm.add(k2); lm_md.append(m)
md += ['', f'## Main-line moves ({len(lm_md)}; both sides of a line shown once)', '']
if line_moves:
    md += ['| Venue | Game | Market | Selection | First line | Latest line | First seen |', '|---|---|---|---|---|---|---|']
    md += [f"| {m['venue']} | {m['game']} | {m['market']} | {m['player'] or (m['bet'] + ' ' + m['side'])} | {m['first_line']:g} | {m['latest_line']:g} | {pt(parse_at(m['first_seen']))} |" for m in lm_md[:50]]
else: md.append('None.')
md += ['', f'## Futures (Kalshi + Polymarket, mapped and liquid only): biggest moves {fut[0]["base_map"] if fut else ""} → {fut[0]["latest_map"] if fut else ""}', '']
if fut:
    md += ['| Exchange | Team | Market | Contract | Then → now (¢) | Move (pp) |', '|---|---|---|---|---|---|']
    md += [f"| {x['exchange']} | {x['team']} | {x['taxonomy']} | {x['title'][:70]} | {x['from_cents']} → {x['to_cents']} | {x['pp']:+d} |" for x in fut[:25]]
else: md.append('No comparable maps in the window.')
open(stem + '.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print(f"obs={len(obs)} series={len(series)} moves={len(moves)} (>= {a.min_pp:g}pp: {sum(abs(m['pp']) >= a.min_pp for m in moves)}) line_moves={len(line_moves)} futures={len(fut)}")
print({v: len(t) for v, t in snap_times.items()}); print(stem + '.md')
