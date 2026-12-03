"""OddsPapi free-tier probe: which of our books return NFL player props on one W13 game?  (4 API requests of the 250/month)

  python scripts/intel/oddspapi_probe.py [--match "Kansas City Chiefs"] [--books bookmaker,betonline,bovada,draftkings]

Reads ODDSPAPI_API_KEY from .env (never printed). Calls: /bookmakers, /markets, /fixtures (NFL, next 10 days), /odds (one fixture,
our books only). Raw JSON -> data/external/oddspapi/probe-<UTC stamp>/ (gitignored). Summary -> stdout + summary.md there.
API shape per OddsPapi docs/blog (v4, apiKey as query param, 429 body has retryMs); unknown shapes are reported, not guessed."""
import argparse, datetime as dt, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from collections import defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = 'https://api.oddspapi.io/v4'
NFL_TOURNAMENT = 31  # OddsPapi NFL tournamentId (their NFL props guide)

ap = argparse.ArgumentParser()
ap.add_argument('--match', default='Kansas City Chiefs', help='team name in the fixture to probe (first match in the next 10 days)')
ap.add_argument('--books', default='bookmaker,betonline,bovada,draftkings', help='name fragments; resolved to slugs via /bookmakers')
a = ap.parse_args()

def load_key():
    for line in open(os.path.join(R, '.env'), encoding='utf-8'):
        m = re.match(r'\s*ODDSPAPI_API_KEY\s*=\s*["\']?([^"\'\s#]+)', line)
        if m: return m.group(1)
    sys.exit('ODDSPAPI_API_KEY not found in .env')
KEY = load_key()
out = os.path.join(R, 'data', 'external', 'oddspapi', 'probe-' + dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
os.makedirs(out, exist_ok=True)
used = 0

def get(path, **params):
    global used
    q = urllib.parse.urlencode({**params, 'apiKey': KEY})
    for _ in range(4):
        used += 1
        try:
            with urllib.request.urlopen(urllib.request.Request(f'{BASE}/{path}?{q}', headers={'User-Agent': 'platinum-rose-probe'}), timeout=120) as r:
                body = r.read()
                json.loads(body)
                open(os.path.join(out, f'{path}.json'), 'wb').write(body)
                return json.loads(body)
        except urllib.error.HTTPError as e:
            txt = e.read().decode('utf-8', 'replace')
            if e.code == 429:
                try: wait = json.loads(txt).get('error', {}).get('retryMs', 1500) / 1000 + 0.3
                except Exception: wait = 2
                time.sleep(wait); continue
            sys.exit(f'/{path} -> HTTP {e.code}: {txt[:400]}')   # key is in the URL, never echoed
    sys.exit(f'/{path}: still rate-limited')

# 1. resolve our books to slugs
bks = get('bookmakers')
items = bks if isinstance(bks, list) else bks.get('data', bks.get('bookmakers', []))
want = [w.strip().lower() for w in a.books.split(',')]
slugs, seen = [], {}
for b in items if isinstance(items, list) else []:
    slug = str(b.get('slug') or b.get('bookmaker') or b.get('id') or '')
    name = str(b.get('bookmakerName') or b.get('name') or slug)
    for w in want:
        if w in slug.lower() or w in name.lower().replace(' ', ''):
            seen.setdefault(w, []).append((slug, name, b.get('active', b.get('isActive'))))
for w in want:
    print(f'book "{w}": ' + ('; '.join(f'{s} ({n})' for s, n, _ in seen.get(w, [])) or 'NOT IN /bookmakers'))
    slugs += [s for s, _, act in seen.get(w, []) if act is not False]
if not slugs: sys.exit('none of our books resolved; see bookmakers.json')

# 2. market catalog (names, handicaps)
mk = get('markets')
mlist = mk if isinstance(mk, list) else mk.get('data', mk.get('markets', []))
mname = {}
for m in mlist if isinstance(mlist, list) else []:
    mid = m.get('marketId', m.get('id'))
    if mid is not None:
        nm = m.get('marketName') or m.get('name') or str(mid)
        if m.get('handicap') not in (None, 0, '0'): nm = f"{nm} {m.get('handicap')}"
        mname[int(mid)] = nm

# 3. fixture
now = dt.datetime.now(dt.timezone.utc)
fx = get('fixtures', tournamentId=NFL_TOURNAMENT, **{'from': now.strftime('%Y-%m-%d'), 'to': (now + dt.timedelta(days=10)).strftime('%Y-%m-%d')})
fl = fx if isinstance(fx, list) else fx.get('data', [])
pick = next((f for f in fl if a.match.lower() in (str(f.get('participant1Name')) + ' ' + str(f.get('participant2Name'))).lower()), None)
if not pick: sys.exit(f'no NFL fixture with "{a.match}" in the next 10 days ({len(fl)} fixtures); see fixtures.json')
title = f"{pick.get('participant1Name')} v {pick.get('participant2Name')} {str(pick.get('startTime'))[:16]}Z"
print('fixture:', title, pick.get('fixtureId'))

# 4. odds for our books
od = get('odds', fixtureId=pick['fixtureId'], bookmakers=','.join(slugs))
board = od.get('bookmakerOdds', od.get('bookmakers', {})) if isinstance(od, dict) else {}

rows = []
for slug in slugs:
    book = board.get(slug)
    if not book:
        rows.append((slug, 0, 0, 0, 0, '-', 'no prices returned for this fixture')); continue
    markets = book.get('markets', {})
    prop_mkts, prop_prices, players, fams = set(), 0, set(), defaultdict(int)
    for mid, m in markets.items():
        for oid, o in (m.get('outcomes') or {}).items():
            for pid, p in (o.get('players') or {}).items():
                pp = p if isinstance(p, dict) else (p[-1] if isinstance(p, list) and p else {})
                if pp.get('playerName') and str(pid) != '0':
                    prop_mkts.add(mid); prop_prices += 1; players.add(pp['playerName'])
                    fams[re.sub(r'\s+[-\d.]+$', '', mname.get(int(mid), f'market {mid}'))] += 1
    top = ', '.join(f'{k} {v}' for k, v in sorted(fams.items(), key=lambda kv: -kv[1])[:6]) or '-'
    note = 'suspended' if book.get('suspended') else ''
    rows.append((slug, len(markets), len(prop_mkts), prop_prices, len(players), top, note))

lines = [f'# OddsPapi probe {now.strftime("%Y-%m-%d %H:%M")}Z: {title}', f'API requests used this run: {used} (free tier 250/month)', '',
         '| book slug | markets | player-prop markets | prop prices | players | top prop families | note |', '|---|---|---|---|---|---|---|']
lines += [f'| {s} | {m} | {pm} | {pp} | {pl} | {t} | {n} |' for s, m, pm, pp, pl, t, n in rows]
txt = '\n'.join(lines) + '\n'
open(os.path.join(out, 'summary.md'), 'w', encoding='utf-8').write(txt)
print(txt)
print('raw JSON + summary ->', os.path.relpath(out, R))
