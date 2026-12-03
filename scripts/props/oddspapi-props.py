"""Weekly NFL player-prop pull from OddsPapi (free tier) for DraftKings, Bovada and BetOnline -> our prop-row schema.

  python scripts/props/oddspapi-props.py --week 13 [--game "Kansas City"] [--books draftkings,bovada.lv,betonline.ag] [--dry-run]

Requests: 1 /fixtures + 1 /odds per game (all books in one call); /markets is cached in data/external/oddspapi/markets.json
(refreshed when older than 7 days, 1 request). Free tier = 250/month: usage is counted in data/external/oddspapi/usage.json and the
run stops before passing --cap (default 200/month, leaves room for /historical-odds grading). Key: ODDSPAPI_API_KEY in .env.

Output (gitignored data/generated/props is NOT assumed; files land beside the other captures):
  data/generated/props/oddspapi-props-<date>-week<N>.json   schema bookmaker_live_markets_v1, rows like bookmaker-live:
      {book: DK|BOV|BOL|BKR, event: 'Away @ Home', market: pass_yds|pass_cmp|pass_att|pass_td|pass_int|rec|rec_yds|rec_long|rush_yds|
       carries|atd|ftd, player: 'First Last', side: Over|Under|Yes, line, threshold (ladder rungs 'N+'), odds (American),
       available, changedAt, source: 'oddspapi'}
  data/generated/props/oddspapi-props-<date>-week<N>.md     line shopping: each player/market/line with every book's price
Rules: full-game markets only (OddsPapi's '(incl. overtime)' names; DK also posts unlabeled markets with prices that do not fit a
full-game line, so those are dropped). Inactive prices are kept with available=false. participant1 = home team (checked 12/2 on
KC @ LAR). Bookmaker via OddsPapi lacks completions/attempts and many receiving lines (12/2 probe), so BKR stays on the logged-in
scrape; add bookmaker.eu with --books if wanted."""
import argparse, datetime as dt, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from collections import defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE, NFL = 'https://api.oddspapi.io/v4', 31
EXT = os.path.join(R, 'data', 'external', 'oddspapi'); OUTD = os.path.join(R, 'data', 'generated', 'props')
CODE = {'draftkings': 'DK', 'bovada.lv': 'BOV', 'betonline.ag': 'BOL', 'bookmaker.eu': 'BKR'}
MKT = [  # (regex on OddsPapi marketName without '(incl. overtime)', our key); first match wins
    (r'pass(ing)? completions', 'pass_cmp'), (r'pass(ing)? attempts', 'pass_att'), (r'td passes|passing touchdowns', 'pass_td'),
    (r'interceptions thrown', 'pass_int'), (r'pass(ing)? yards', 'pass_yds'), (r'longest reception', 'rec_long'),
    (r'receiving yards', 'rec_yds'), (r'receptions', 'rec'), (r'rush(ing)? attempts|carries', 'carries'), (r'rush(ing)? yards', 'rush_yds'),
    (r'first td', 'ftd'), (r'to score td|anytime', 'atd')]

ap = argparse.ArgumentParser()
ap.add_argument('--week', type=int, default=None, help='NFL week; default = next week with games, from data/nflverse/games/games-*.csv')
ap.add_argument('--game', default=None, help='only fixtures whose teams contain this')
ap.add_argument('--window-hours', type=float, default=None, help='only games kicking off within this many hours (scheduled daily run)')
ap.add_argument('--fixture-id', default=None, help='pull one fixture from the fixtures cache, no /fixtures request (island-game run)')
ap.add_argument('--books', default='draftkings,bovada.lv,betonline.ag'); ap.add_argument('--days', type=int, default=7)
ap.add_argument('--cap', type=int, default=200, help='monthly request ceiling for this script'); ap.add_argument('--dry-run', action='store_true')
a = ap.parse_args()
books = [b.strip() for b in a.books.split(',') if b.strip()]

def key():
    for line in open(os.path.join(R, '.env'), encoding='utf-8'):
        m = re.match(r'\s*ODDSPAPI_API_KEY\s*=\s*["\']?([^"\'\s#]+)', line)
        if m: return m.group(1)
    sys.exit('ODDSPAPI_API_KEY not found in .env')
KEY = key(); os.makedirs(EXT, exist_ok=True); os.makedirs(OUTD, exist_ok=True)
now = dt.datetime.now(dt.timezone.utc); month = now.strftime('%Y-%m')
UP = os.path.join(EXT, 'usage.json')
usage = json.load(open(UP)) if os.path.exists(UP) else {}
usage.setdefault(month, 0)

def save_usage(): json.dump(usage, open(UP, 'w'), indent=1)
def get(path, **params):
    if usage[month] >= a.cap: save_usage(); sys.exit(f'stop: {usage[month]} requests used in {month} (cap {a.cap}); rerun with --cap if intended')
    q = urllib.parse.urlencode({**params, 'apiKey': KEY})
    for _ in range(4):
        usage[month] += 1
        try:
            with urllib.request.urlopen(urllib.request.Request(f'{BASE}/{path}?{q}', headers={'User-Agent': 'platinum-rose-props'}), timeout=180) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            txt = e.read().decode('utf-8', 'replace')
            if e.code == 429:
                try: time.sleep(json.loads(txt).get('error', {}).get('retryMs', 1500) / 1000 + 0.3)
                except Exception: time.sleep(2)
                continue
            if e.code == 404: return None
            save_usage(); sys.exit(f'/{path} -> HTTP {e.code}: {txt[:300]}')
    save_usage(); sys.exit(f'/{path}: still rate-limited')

# market catalog (cached)
MP = os.path.join(EXT, 'markets.json')
if not os.path.exists(MP) or time.time() - os.path.getmtime(MP) > 7 * 86400:
    if a.dry_run: print('would refresh /markets (1 request)')
    else: json.dump(get('markets'), open(MP, 'w'))
cat = json.load(open(MP)) if os.path.exists(MP) else []
cat = cat if isinstance(cat, list) else cat.get('data', [])
M = {int(m.get('marketId', m.get('id'))): m for m in cat}
ONAME = {(int(m.get('marketId', m.get('id'))), str(o.get('outcomeId'))): o.get('outcomeName') for m in cat for o in m.get('outcomes', [])}

if a.week is None:  # next NFL week with a game today or later (ET dates in the nflverse schedule)
    import csv, glob
    gp = sorted(glob.glob(os.path.join(R, 'data', 'nflverse', 'games', 'games-*.csv')))
    today_et = (now - dt.timedelta(hours=5)).strftime('%Y-%m-%d')
    wk = [int(g['week']) for g in csv.DictReader(open(gp[-1], encoding='utf-8')) if gp and g['season'] == str(now.year if now.month > 2 else now.year - 1)
          and g['gameday'] >= today_et] if gp else []
    if not wk: sys.exit('--week not given and no upcoming game in data/nflverse/games/games-*.csv')
    a.week = min(wk)

FC = os.path.join(EXT, 'fixtures-nfl.json')  # cache of upcoming NFL fixtures; the island-game ticker reads it
if a.fixture_id:
    cache = json.load(open(FC)) if os.path.exists(FC) else {'fixtures': []}
    fx = [f for f in cache['fixtures'] if str(f.get('fixtureId')) == str(a.fixture_id)]
    if not fx: sys.exit(f'fixture {a.fixture_id} not in {os.path.relpath(FC, R)}; run without --fixture-id first')
else:
    fx = get('fixtures', tournamentId=NFL, **{'from': now.strftime('%Y-%m-%d'), 'to': (now + dt.timedelta(days=a.days)).strftime('%Y-%m-%d')}) or []
    fx = fx if isinstance(fx, list) else fx.get('data', [])
    keep = ('fixtureId', 'participant1Name', 'participant2Name', 'startTime', 'statusName')
    json.dump(dict(fetchedAt=now.isoformat(timespec='seconds'), fixtures=[{k: f.get(k) for k in keep} for f in fx]), open(FC, 'w'), indent=1)
fx = [f for f in fx if str(f.get('startTime', '')) > now.isoformat()[:19] and (not a.game or a.game.lower() in f"{f.get('participant1Name')} {f.get('participant2Name')}".lower())]
if a.window_hours is not None:
    lim = (now + dt.timedelta(hours=a.window_hours)).isoformat()[:19]
    fx = [f for f in fx if str(f['startTime'])[:19] <= lim]
fx.sort(key=lambda f: f['startTime'])
print(f'week {a.week}: {len(fx)} NFL fixture(s) to price; {usage[month]} requests used in {month} so far (cap {a.cap})')
if a.dry_run or not fx:
    print(f'dry run: would make {len(fx)} /odds requests' if a.dry_run else 'nothing to price in this window'); save_usage(); sys.exit(0)

def american(d):
    d = float(d)
    if d <= 1: return None
    return round((d - 1) * 100) if d >= 2 else -round(100 / (d - 1))
def person(n):  # 'Walker III, Kenneth' -> 'Kenneth Walker III'
    if ',' not in n: return n.strip()
    last, first = [x.strip() for x in n.split(',', 1)]
    return f'{first} {last}'.strip()

rows, dropped, cap_at = [], defaultdict(int), now.isoformat(timespec='seconds')
for f in fx:
    home, away = f.get('participant1Name'), f.get('participant2Name')
    event = f'{away} @ {home}'
    od = get('odds', fixtureId=f['fixtureId'], bookmakers=','.join(books))
    time.sleep(0.5)
    board = (od or {}).get('bookmakerOdds', {})
    for slug in books:
        bk = board.get(slug)
        if not bk: continue
        for mid, m in bk.get('markets', {}).items():
            meta = M.get(int(mid), {}); name = meta.get('marketName', '')
            if 'player' not in name.lower(): continue
            if '(incl. overtime)' not in name: dropped[f'{CODE.get(slug, slug)} no-OT label'] += 1; continue
            base = name.replace('(incl. overtime)', '').strip()
            key_ = next((k for rx, k in MKT if re.search(rx, base, re.I)), None)
            if not key_: dropped[f'unmapped: {base}'] += 1; continue
            hc = meta.get('handicap')
            for oid, o in m.get('outcomes', {}).items():
                oname = str(ONAME.get((int(mid), oid)) or oid)
                for pid, p in o.get('players', {}).items():
                    if not isinstance(p, dict) or not p.get('playerName') or p.get('price') is None: continue
                    r = dict(book=CODE.get(slug, slug), event=event, market=key_, player=person(p['playerName']), source='oddspapi',
                             capturedAt=cap_at, changedAt=p.get('changedAt') or p.get('createdAt'), startsAt=f.get('startTime'),
                             fixtureId=f['fixtureId'], oddspapiMarketId=int(mid), available=p.get('active', True) is not False,
                             odds=american(p['price']), decimal=p['price'])
                    lad = re.match(r'^(\d+(?:\.\d+)?)\+$', oname)
                    if base.lower().startswith('over under'):
                        r.update(side=oname.title(), line=float(hc))
                    elif lad:
                        n = float(lad.group(1)); r.update(side='Over', line=n - 0.5, threshold=n)
                    elif oname.lower() == 'yes':
                        r.update(side='Yes', line=None)
                    else:
                        dropped[f'outcome {oname} in {base}'] += 1; continue
                    if r['odds'] is None: continue
                    r['selection'] = f"{r['player']} {r['side']} {'' if r['line'] is None else r['line']} {r['odds']:+d}".replace('  ', ' ')
                    rows.append(r)
    print(f"  {event}: {sum(1 for r in rows if r['fixtureId'] == f['fixtureId'])} prop prices")
save_usage()

pt = dt.datetime.now(dt.timezone(dt.timedelta(hours=-8)))
slug = lambda s: re.sub(r'[^a-z]+', '-', s.lower()).strip('-')
tag = (f"-{slug(fx[0]['participant2Name'])}-at-{slug(fx[0]['participant1Name'])}" if a.fixture_id else f'-{slug(a.game)}' if a.game else '')
stem = os.path.join(OUTD, f"oddspapi-props-{pt.strftime('%Y-%m-%d-%H%M')}-week{a.week}{tag}")
doc = dict(schema='bookmaker_live_markets_v1', source='oddspapi', capturedAt=cap_at, week=a.week, books=[CODE.get(b, b) for b in books],
           games=len(fx), requests_used_this_month=usage[month], rows=rows)
json.dump(doc, open(stem + '.json', 'w', encoding='utf-8'), indent=1)

# line shopping: active two-way lines and ladders, every book's price side by side
shop = defaultdict(dict)
for r in rows:
    if r['available'] and r['side'] in ('Over', 'Under'):
        mk = r['market'] + (f" ({r['threshold']:g}+ ladder)" if r.get('threshold') else '')
        shop[(r['event'], r['player'], mk, r['line'], r['side'])][r['book']] = r['odds']
bks = [CODE.get(b, b) for b in books]
md = [f"# OddsPapi props, week {a.week} ({cap_at} UTC; prices change, check the book before placing)", '',
      f"Books: {', '.join(bks)}. Rows with 2+ books only. Best price in bold.", '',
      '| game | player | market | line | side | ' + ' | '.join(bks) + ' |', '|' + '---|' * (5 + len(bks))]
for (ev, pl, mk, ln, sd), pr in sorted(shop.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2], kv[0][3] or 0, kv[0][4])):
    if len(pr) < 2: continue
    best = max(pr.values())
    md.append(f"| {ev} | {pl} | {mk} | {ln:g} | {sd} | " + ' | '.join((f"**{pr[b]:+d}**" if pr.get(b) == best else f"{pr[b]:+d}") if b in pr else '' for b in bks) + ' |')
open(stem + '.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')

per = defaultdict(int)
for r in rows: per[(r['book'], r['market'])] += 1
print(f"{len(rows)} rows -> {os.path.relpath(stem, R)}.json/.md; {usage[month]} requests used in {month}")
for b in bks: print(f"  {b}: " + ', '.join(f'{m} {n}' for (bb, m), n in sorted(per.items()) if bb == b))
if dropped: print('  dropped: ' + '; '.join(f'{k} {v}' for k, v in sorted(dropped.items(), key=lambda kv: -kv[1])[:8]))
