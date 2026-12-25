"""Consensus no-vig line + best available price per game. INFORMATION ONLY: never feeds fair_line, edge_pts or any PLAY/LEAN gate.
Idea from docs/1710.02824v2.pdf (Kaunitz et al.), adapted to two-way NFL markets; the paper's fixed 5% cutoff is not used.

Reference books: DraftKings (ESPN pull passed in) + Action Network feeds 49, 69, 71, 75 (ids as in AN's history files).
AN 68 is DraftKings (matched the ESPN DK moneylines, 2026-12-23) so it is left out to avoid counting DK twice; 15 and 30 are AN's own rows.
Shop books: BKR, BEO, DK. A shop book is never part of its own consensus; fewer than 3 reference books -> no consensus.
Moneyline: mean of power-method no-vig probabilities. Spread/total: median number; EV only when 3+ reference books quote the
exact same number, otherwise just points better/worse than the consensus. Reads local captures only (no network, no paid calls).
"""
import glob, json, re, statistics as st

AN_BOOKS = ('49', '69', '71', '75')
MIN_REF = 3
KEY = (3, 7)
fix = {'LA': 'LAR', 'WSH': 'WAS', 'JAC': 'JAX'}

def imp(o): return 100 / (o + 100) if o > 0 else -o / (100 - o)

def power_novig(a, b):
    """No-vig probability of side a: solve pa**k + pb**k = 1 (handles longshot bias better than proportional scaling)."""
    x, y = imp(a), imp(b); lo, hi = 0.5, 3.0
    for _ in range(60):
        k = (lo + hi) / 2
        if x ** k + y ** k > 1: lo = k
        else: hi = k
    return x ** k

def ev(p, o): return p / imp(o) - 1

# quote = {'ml': {'home': odds, 'away': odds}, 'spread': {'home': (line, odds), 'away': ...}, 'total': {'over': (num, odds), 'under': ...}}
def load_an(week, season=2026):
    out = {}; pulled = None
    p = f'data/odds/actionnetwork-openers-{season}-w{week:02d}.json'
    try: pulled = json.load(open(p))['pulled_at_utc']
    except (OSError, KeyError): pass
    for f in glob.glob(f'data/generated/odds/actionnetwork-history-{season}-w{week:02d}/*_*_*.json'):
        a, h = [fix.get(t, t) for t in re.split(r'[\\/]', f)[-1].split('_')[:2]]
        j = json.load(open(f)); g = out.setdefault(f'{a}@{h}', {})
        for b in AN_BOOKS:
            e = j.get(b, {}).get('event', {}); q = {}
            for typ, k in (('moneyline', 'ml'), ('spread', 'spread'), ('total', 'total')):
                for o in e.get(typ, []):
                    if o.get('is_live') or o.get('is_alt_market') or o.get('line_status') not in (None, 'normal', 'opener') or not o.get('odds'): continue
                    q.setdefault(k, {})[o['side']] = o['odds'] if k == 'ml' else (float(o['value']), o['odds'])
            if q: g['AN' + b] = q
    return out, pulled

def load_bkr(week):
    fs = sorted(glob.glob(f'data/generated/props/bookmaker-gamelines-*-week{week}.raw.txt')); out = {}
    if not fs: return out, None
    txt = open(fs[-1], encoding='utf-8').read(); at = re.search(r'\d{4}-\d\d-\d\dT[\d:.]+Z', txt)
    for l in txt.splitlines():
        m = re.match(r'^([A-Z]{2,3})@([A-Z]{2,3}) \S+ (\S+) (\S+) \| \S+ (\S+) (\S+) \| o(\S+) (\S+) \| u(\S+) (\S+)(?: \| ML \S+ ([+-]\d+) \S+ ([+-]\d+))?', l)
        if not m: continue
        num = lambda s: 0.0 if s.upper() in ('PK', 'EVEN') else float(s)
        odd = lambda s: 100 if s.upper() == 'EVEN' else int(s)
        q = {'spread': {'away': (num(m[3]), odd(m[4])), 'home': (num(m[5]), odd(m[6]))}, 'total': {'over': (num(m[7]), odd(m[8])), 'under': (num(m[9]), odd(m[10]))}}
        if m[11]: q['ml'] = {'away': int(m[11]), 'home': int(m[12])}
        out[f'{m[1]}@{m[2]}'] = q
    return out, at and at.group(0)

def load_beo(week, names):
    fs = sorted(glob.glob(f'data/generated/props/betonline-live-*-week{week}.json') + glob.glob(f'data/generated/props/betonline-movement-*-week{week}.json'),
                key=lambda f: json.load(open(f, encoding='utf-8')).get('capturedAt') or '')
    if not fs: return {}, None
    d = json.load(open(fs[-1], encoding='utf-8')); out = {}
    for r in d['rows']:
        if r.get('market') != 'game_lines' or r.get('player') or r.get('live') or not str(r.get('sectionTitle', '')).startswith('Game ') or not r.get('odds'): continue
        a, h = [names.get(x.strip()) for x in r['event'].split(' @ ')]
        side = {'Over': 'over', 'Under': 'under'}.get(r['side']) or ('home' if names.get(r['side']) == h else 'away' if names.get(r['side']) == a else None)
        k = {'moneyline': 'ml', 'spread': 'spread', 'total': 'total'}.get(r['bet'])
        if not (a and h and side and k): continue
        out.setdefault(f'{a}@{h}', {}).setdefault(k, {}).setdefault(side, r['odds'] if k == 'ml' else (float(r['line']), r['odds']))
    return out, d.get('capturedAt')

def dk_quote(mk):
    l, t = float(mk['line']), float(mk['total'])
    return {'ml': {'home': mk.get('ml_home'), 'away': mk.get('ml_away')},
            'spread': {'home': (l, mk.get('home_spread_odds')), 'away': (-l, mk.get('away_spread_odds'))},
            'total': {'over': (t, mk.get('over_odds')), 'under': (t, mk.get('under_odds'))}}

def both(q, k):
    v = list((q.get(k) or {}).values()); return len(v) == 2 and all(x and (k == 'ml' or x[1]) for x in v)

def game_block(refs, shops):
    out = {'use': 'INFORMATION ONLY: never a reason for a pick and never changes PLAY/LEAN; re-check prices live'}
    for k, s1, s2 in (('ml', 'home', 'away'), ('spread', 'home', 'away'), ('total', 'over', 'under')):
        ref = {b: q[k] for b, q in refs.items() if both(q, k)}
        res = {'n_ref': len(ref), 'refs': sorted(ref)}
        if len(ref) >= MIN_REF:
            if k == 'ml':
                p = st.mean(power_novig(q[s1], q[s2]) for q in ref.values()); res['novig'] = {s1: round(p, 3), s2: round(1 - p, 3)}
            else:
                nums = [q[s1][0] for q in ref.values()]; res['number'] = st.median(nums); res['range'] = [min(nums), max(nums)]
        for side, opp in ((s1, s2), (s2, s1)):
            quotes = []
            for b, q in shops.items():
                if not both(q, k): continue
                loo = {x: v for x, v in ref.items() if x != b}
                if len(loo) < MIN_REF: continue
                if k == 'ml':
                    o = q[k][side]; p = st.mean(power_novig(v[side], v[opp]) for v in loo.values())
                    quotes.append(dict(book=b, odds=o, ev_pct=round(100 * ev(p, o), 1)))
                else:
                    n, o = q[k][side]; med = st.median(v[side][0] for v in loo.values())
                    same = [v for v in loo.values() if v[side][0] == n]
                    e = round(100 * ev(st.mean(power_novig(v[side][1], v[opp][1]) for v in same), o), 1) if len(same) >= MIN_REF else None
                    better = med - n if side == 'over' else n - med   # home/away handicap and Under: higher is better
                    lo, hi = sorted((abs(n), abs(med)))
                    quotes.append(dict(book=b, number=n, odds=o, pts_vs_consensus=round(better, 2), ev_pct=e,
                                       touches_key=k == 'spread' and n != med and any(lo <= x <= hi for x in KEY)))
            if quotes:
                best = max(quotes, key=lambda x: x['ev_pct']) if k == 'ml' else max(quotes, key=lambda x: (x['pts_vs_consensus'], -imp(x['odds'])))
                res[side] = dict(best=best, quotes=quotes)
        out[k] = res
    return out

def build(week, dk_games, dk_at, names):
    """-> ({game: block}, meta). dk_games = the 'games' dict of a dk-lines-*.json file."""
    an, an_at = load_an(week); bkr, bkr_at = load_bkr(week); beo, beo_at = load_beo(week, names); out = {}
    for gid, mk in dk_games.items():
        dk = dk_quote(mk); refs = dict(an.get(gid, {}), DK=dk)
        out[gid] = game_block(refs, {b: q for b, q in (('BKR', bkr.get(gid)), ('BEO', beo.get(gid)), ('DK', dk)) if q})
    return out, dict(status='INFORMATION ONLY: not an input to fair_line, edge or any gate', script='scripts/intel/consensus_market.py',
                     reference=['DK'] + ['AN' + b for b in AN_BOOKS], shop=['BKR', 'BEO', 'DK'], min_reference_books=MIN_REF,
                     captured=dict(AN=an_at, DK=dk_at, BKR=bkr_at, BEO=beo_at), note='books captured at different times: re-check any positive EV against live prices')
