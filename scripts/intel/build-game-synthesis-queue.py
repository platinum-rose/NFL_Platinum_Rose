#!/usr/bin/env python3
"""Build the per-game synthesis queue (one sliced packet per game) for frontier-model agents.

Usage:
  python3 scripts/intel/build-game-synthesis-queue.py --week 7 --pass sides [--date 2026-10-23] [--qb-notes scratch/w07-qb-confirmations-1023.md]
  python3 scripts/intel/build-game-synthesis-queue.py --week 7 --pass props --date 2026-10-24

Writes scratch/w{WW}-game-synthesis-queue-{pass}.json (gitignored scratch). Read-only on every source.
Each packet carries only the rows that touch its two teams, plus file paths for anything too big to embed
(prop boards, team dossiers, FTN team context). Missing sources are listed in packet.missing_inputs, never fatal.
"""
import argparse, glob, json, os, re, sys
from datetime import datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)

def load(p):
    try:
        with open(p, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None

def latest(pattern):
    hits = sorted(glob.glob(pattern), key=os.path.getmtime)
    return hits[-1] if hits else None

def mtime(p):
    return datetime.fromtimestamp(os.path.getmtime(p), timezone.utc).isoformat() if p and os.path.exists(p) else None

def trim(s, n=400):
    s = '' if s is None else str(s)
    return s if len(s) <= n else s[:n] + '...'

ap = argparse.ArgumentParser()
ap.add_argument('--week', type=int, required=True)
ap.add_argument('--season', type=int, default=2026)
ap.add_argument('--pass', dest='pass_', choices=['sides', 'props'], required=True)
ap.add_argument('--date', help='capture date YYYY-MM-DD for prop/gameline files (default: newest)')
ap.add_argument('--qb-notes', help='operator QB/availability notes file (md)')
ap.add_argument('--include-started', action='store_true')
ap.add_argument('--out')
ap.add_argument('--allow-stale', action='store_true', help='weekend build: proceed even if article review / props intel are older than 24 h')
a = ap.parse_args()
W, WW, S = a.week, f'{a.week:02d}', a.season
SOURCE_POLICY = {
    'rules': 'S6 + S13, Andy 2026-11-17',
    'context_only': 'Expert spread, moneyline and teaser picks; any pick labelled a best bet; every Action Network, Ross Tucker and VSiN pick; '
                    'betting splits and any public-side / fade-the-public argument. Read them for information, never count them toward a pick or cite them as a reason.',
    'flag_only': 'Expert totals: may mark a game as worth a look, never move or support a total pick.',
    'counts': 'Expert player props, the fair-line model, injuries, matchup and market data weigh as before.',
}
_OUT_SOURCES = re.compile(r'action ?network|\bross tucker\b|\btucker\b|\bvsin\b', re.I)
def source_weight(source, market, *text):
    """Tag a pick row per SOURCE_POLICY: 'context_only', 'flag_only' or 'counts'."""
    m = str(market or '').lower(); t = ' '.join(str(x or '') for x in text)
    if _OUT_SOURCES.search(str(source or '')) or re.search(r'best ?bet', t, re.I): return 'context_only (S6)'
    if m in ('spread', 'moneyline', 'teaser', 'ml', 'side', 'ats') or 'spread' in m: return 'context_only (S6)'
    if m in ('total', 'game_total') or m.endswith('total'): return 'flag_only (S6)'
    return 'counts'
now = datetime.now(timezone.utc)
D = a.date or '*'

src = {}
def use(key, path):
    src[key] = {'path': path, 'mtime_utc': mtime(path)} if path and os.path.exists(path) else {'path': path, 'missing': True}
    return load(path) if path and os.path.exists(path) else None

slate = use('slate', f'data/generated/team-dossiers/w{WW}-slate.json') or {'games': []}
pull = use('master_intel_pull', f'data/generated/master-intel/w{WW}-pull.json') or {}
openers = use('an_openers', f'data/odds/actionnetwork-openers-{S}-w{WW}.json') or {}
sc = use('supercontest_lines', f'data/supercontest/week-{WW}-lines.json') or {}
wx = use('weather', f'data/research-intel/review/{S}-w{WW}-weather-venue.json') or {}
PRIMER = use('an_primer', f'data/intel/extracted/{S}-w{WW}-primer-intel.json') or {}
yt = use('youtube_picks', f'data/podcasts/youtube-extracted-picks-{S}-w{WW}.json') or {}
try:  # 2026-10-30: Twitter/X video picks (Antigravity) ride the YouTube-picks path; dupes of Grok rows dropped
    import sys as _sys; _sys.path.insert(0, os.path.join(ROOT, 'scripts', 'master-intel')) if 'ROOT' in globals() else _sys.path.insert(0, 'scripts/master-intel')
    import twitter_picks as _tp; yt = _tp.merge(yt, ROOT if 'ROOT' in globals() else '.', S, WW)
except Exception as _e:
    print('twitter picks merge skipped:', _e)
sec = use('secondary', f'data/secondary-matchups/secondary-matchup-vulnerability-{S}-w{WW}.json') or {}
pr = use('power_ratings', 'data/generated/team-profiles/team-power-ratings-2026.json') or {}
av = use('availability', 'data/player-availability/latest.json') or {}
ps = use('projected_starters', f'data/projected-starters/{S}/latest.json') or {}
cm = use('prediction_markets', 'data/prediction-markets/cross-market-coherence-latest.json') or {}
art = use('article_review', 'data/research-intel/review/article-intel-review-latest.json') or {}
ppi = use('props_intel', 'data/research-intel/review/player-props-intel-latest.json') or {}
# Freshness preflight (Andy 2026-11-17, audit decision 10): W10's Saturday queue used an 83-hour-old
# article review and 29-hour-old props intel. On weekend builds (Sat/Sun PT) both must be under 24 h;
# toolbox --cadence saturday rebuilds them first. Other days only warn.
def _age_h(doc, key):
    ts = (doc or {}).get('generated_at')
    try: t = datetime.fromisoformat(str(ts).replace('Z', '+00:00'))
    except Exception: t = datetime.fromtimestamp(os.path.getmtime(src[key]['path']), timezone.utc) if not src[key].get('missing') else None
    return None if t is None else (now - t).total_seconds() / 3600
_stale = [(k, h) for k, h in (('article_review', _age_h(art, 'article_review')), ('props_intel', _age_h(ppi, 'props_intel'))) if h is None or h > 24]
if _stale:
    _msg = 'stale inputs: ' + ', '.join(f"{k} {'missing' if h is None else f'{h:.0f} h old'}" for k, h in _stale)
    try:
        from zoneinfo import ZoneInfo; _weekend = now.astimezone(ZoneInfo('America/Los_Angeles')).weekday() >= 5
    except Exception: _weekend = now.weekday() >= 5
    if _weekend and not a.allow_stale:
        sys.exit(f'PREFLIGHT FAILED, {_msg}. Run: node scripts/toolbox.mjs --cadence saturday (or rebuild them), or pass --allow-stale.')
    print('WARNING', _msg)
rv = use('roster_vet', f'data/generated/master-intel/w{WW}-roster-vet.json') or {}
ftn = use('ftn_context', 'data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json') or {}
gl_path = latest(f'data/generated/props/bookmaker-gamelines-{D}-week{W}.raw.txt') or latest(f'data/generated/props/bookmaker-gamelines-*-week{W}.raw.txt')
src['bkr_gamelines'] = {'path': gl_path, 'mtime_utc': mtime(gl_path)} if gl_path else {'missing': True}
qb_text = ''
if a.qb_notes and os.path.exists(a.qb_notes):
    qb_text = open(a.qb_notes, encoding='utf-8').read(); src['qb_notes'] = {'path': a.qb_notes, 'mtime_utc': mtime(a.qb_notes)}

# 2026-12-23 (Claude Team 2, W16 audit): hand-read article picks, the Action Network expert feed, outside ratings and
# this week's fair lines ride along as labelled context; the archive index is used to reject other weeks' picks.
HAND = use('hand_article_picks', f'data/intel/extracted/{S}-w{WW}-article-picks.json') or {}
ANX = use('an_expert_feed', f'data/research-intel/action-network-picks/an-expert-picks-{S}-week{W}.json') or {}
EXT = use('external_ratings', f'data/intel/extracted/{S}-w{WW}-external-ratings.json') or {}
ARCH = use('article_archive', f'data/intel/articles/{S}-w{WW}/index.json') or {}
_fl = [f for f in glob.glob(f'reports/intel/w{WW}-model/fair-lines*.json')]
FAIR = use('fair_lines', max(_fl, key=os.path.getmtime) if _fl else f'reports/intel/w{WW}-model/fair-lines.json') or {}
SIMS = use('margin_sims', f'reports/intel/w{WW}-model/margin-sims-w{WW}.json') or {}
_kos = [g.get('kickoff_utc') for g in (openers.get('games') or {}).values() if g.get('kickoff_utc')]
_first = min(_kos) if _kos else None
_MON = {'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12, 'jan': 1}
_BLOB = re.compile(r'Catch Rate|Per Route Run|Broken Tackle|% Snaps|of \$\d|Get \$\d|minimum of', re.I)
_NOTE = {r.get('url'): r for r in (pull.get('notes') or []) if r.get('url')}
_tue = datetime(2026, 9, 8, 8, tzinfo=timezone.utc).timestamp() + (W - 1) * 7 * 86400   # Tuesday 08:00Z that opens week W (2026)
def this_week(url, title='', published=None):
    """False when an article is clearly about another week, a college game or a game already played."""
    u, t = str(url or '').lower(), str(title or '').lower()
    if ((ARCH.get(url) or {}).get('class')) in ('prior_week_recap', 'out_of_window'): return False
    if re.search(r'bowl-picks|college-football|/ncaaf?/', u) or re.search(r'\bbowl picks\b', t): return False
    for txt, pat in ((u, r'week-(\d+)'), (t, r'week (\d+)')):
        wk = {int(x) for x in re.findall(pat, txt)}
        if wk and W not in wk: return False
    # No week named anywhere: anything published before this week's Tuesday was about last week's games.
    _t = t or str((_NOTE.get(url) or {}).get('title') or (ARCH.get(url) or {}).get('title') or '').lower()
    pub = published or (ARCH.get(url) or {}).get('published') or (_NOTE.get(url) or {}).get('published_at')
    if pub and S == 2026 and not re.search(rf'week[- ]{W}\b', u + ' ' + _t):
        try:
            if datetime.fromisoformat(str(pub).replace('Z', '+00:00')).timestamp() < _tue: return False
        except (ValueError, TypeError): pass
    m = re.search(r'(sep|oct|nov|dec|jan)[a-z]*-(\d{1,2})(?:$|[-/?])', u)
    if m and _first:
        y = S + 1 if m.group(1) == 'jan' else S
        try:
            if datetime(y, _MON[m.group(1)], int(m.group(2)), 23, 59, tzinfo=timezone.utc) < datetime.fromisoformat(_first.replace('Z', '+00:00')): return False
        except ValueError: pass
    return True
rejected = {'signals': 0, 'article_selections': 0}

# team nick map
nick = {ab: (t.get('team_nick') or ab) for ab, t in (av.get('teams') or {}).items()}

# BKR current game lines (Andy paste format)
bkr = {}
if gl_path:
    for line in open(gl_path, encoding='utf-8'):
        m = re.match(r'^([A-Z]{2,3})@([A-Z]{2,3})', line.strip())
        if m:
            bkr[f'{m.group(1)}@{m.group(2)}'] = line.strip()

pr_rows = {r.get('team_abbr'): r for r in (pr.get('rows') or [])}
cm_rows = {r.get('team'): r for r in (cm.get('teams') or [])} if isinstance(cm.get('teams'), list) else (cm.get('teams') or {})

def kickoff_utc(g):
    o = (openers.get('games') or {}).get(f"{g['away']}@{g['home']}") or {}
    return o.get('kickoff_utc')

def mentions(text, ab):
    if not text: return False
    n = nick.get(ab, ab)
    return bool(re.search(rf'\b({re.escape(n)}|{ab})\b', text))

def team_rows_for_game(rows, A, H, max_teams=4, need_both=False):
    out = []
    for r in rows or []:
        t = set(r.get('teams') or [])
        if not t or len(t) > max_teams: continue
        hit = {A, H} & t
        if (need_both and len(hit) == 2) or (not need_both and hit): out.append(r)
    return out

packets = []
for g in slate.get('games', []):
    # 2026-12-18 (Claude Team 2): the slate feed now says WSH; BKR lines, fair lines and the ledger use WAS -> normalize.
    _n = {'WSH': 'WAS', 'JAC': 'JAX', 'LA': 'LAR'}
    A, H = _n.get(g['away'], g['away']), _n.get(g['home'], g['home']); M = f'{A}@{H}'
    ko = kickoff_utc(g)
    started = bool(ko and datetime.fromisoformat(ko.replace('Z', '+00:00')) <= now)
    if started and not a.include_started:
        continue
    missing = []
    p = {'matchup': M, 'away': A, 'home': H, 'away_nick': nick.get(A), 'home_nick': nick.get(H),
         'kickoff_pt': g.get('kickoff_pt'), 'kickoff_utc': ko, 'pass': a.pass_}

    # market
    sc_row = next((x for x in sc.get('games', []) if x.get('favorite_abbr') in (A, H) and x.get('underdog_abbr') in (A, H)), None)
    p['market'] = {'bkr_current_line_text': bkr.get(M), 'bkr_source': gl_path,
                   'an_opener': (openers.get('games') or {}).get(M), 'an_opener_label': openers.get('label'),
                   'supercontest_line': sc_row, 'supercontest_captured_at': sc.get('captured_at')}
    if not bkr.get(M): missing.append('BKR current game line')

    # QB / availability
    p['qb_operator_notes'] = [l.strip() for l in qb_text.splitlines() if re.search(rf'\b({A}|{H})\b', l)]
    def team_av(ab):
        t = (av.get('teams') or {}).get(ab) or {}
        ev = [e for e in av.get('events', []) if (e.get('team_abbr') or e.get('primary_team')) == ab]
        ev = sorted(ev, key=lambda e: e.get('published_at') or '', reverse=True)
        keep = []
        seen = set()
        for e in ev:
            k = e.get('player_name')
            if k in seen: continue
            seen.add(k)
            st = str(e.get('normalized_status') or e.get('status_raw') or '').upper()
            if e.get('position') != 'QB' and (st in ('IR', 'PUP', 'NFI', 'RESERVE', 'SUSPENDED', 'RELEASED', 'ACTIVE', 'HEALTHY', '') or 'IR' == st.split()[0] if st else True):
                continue
            keep.append({kk: e.get(kk) for kk in ('player_name', 'position', 'normalized_status', 'event_type', 'availability_trend', 'short_summary', 'source', 'published_at', 'confidence', 'needs_human_review')})
        return {'summary': {k: t.get(k) for k in ('event_count', 'improving_count', 'worsening_count', 'major_count', 'cluster_risks')}, 'latest_by_player': keep[:40]}
    p['availability'] = {A: team_av(A), H: team_av(H), 'source_note': 'player-availability/latest.json has known misclassification bugs; confirm with official report / live search'}
    p['projected_starters'] = {ab: {k: (ps.get('teams') or {}).get(ab, {}).get(k) for k in ('coverage_status', 'known', 'estimated', 'missing')} for ab in (A, H)}

    # quantitative
    p['power_ratings'] = {ab: pr_rows.get(ab) for ab in (A, H)}
    p['prediction_markets'] = {ab: cm_rows.get(ab) for ab in (A, H)}
    p['ftn_team_context_selector'] = {'path': src['ftn_context']['path'], 'jq': f'.team_context.{A}, .team_context.{H}', 'record_counts': {ab: ((ftn.get('team_context') or {}).get(ab) or {}).get('record_count') for ab in (A, H)}}
    p['secondary_matchups'] = [m for m in (sec.get('matchups') or []) if {m.get('offense_team'), m.get('defense_team')} == {A, H}]
    p['team_dossiers'] = {ab: f'data/generated/team-dossiers/{S}-w{WW}/{ab}.md' for ab in (A, H)}

    # weather
    p['weather'] = next((r for r in wx.get('rows', []) if r.get('game') == M), None)

    # splits
    _ab = lambda t: {'WSH': 'WAS', 'JAC': 'JAX', 'LA': 'LAR'}.get(t, t)   # pull splits use WSH; schedule uses WAS
    gid_hit = [s for s in pull.get('splits', []) if _ab(s.get('home_team')) == H and _ab(s.get('away_team')) == A]
    p['splits'] = [dict(r, weight='context_only: not a reason (S13)') for r in gid_hit]
    # 2026-12-05 (Claude Team 2): Supabase game_splits is often empty; fall back to the Action Network primer's
    # public bets/money % (same AN source, refreshed by scripts/intel/primer_feed.py). Still context-only (S13).
    if not gid_hit:
        _pub = ((PRIMER.get('games') or {}).get(M) or {}).get('public')
        if _pub:
            p['splits'] = [dict(source='an_primer_public', away_team=A, home_team=H, public=_pub, fields='m=money%, b=bets%', weight='context_only: not a reason (S13)')]
    if not p['splits']: missing.append('bets-vs-money splits')

    # Source policy (Andy 2026-11-17, rules S6 = audit #18 and S13 = audit #25). Rows stay in the packet as context,
    # tagged so the synthesizer cannot count them: expert spreads/MLs/teasers and best bets were -48.5u on 441 with an
    # interval below zero; Action Network, Ross Tucker and VSiN likewise; expert totals 6-11 in W10; splits 46-44.
    p['source_policy'] = SOURCE_POLICY
    # expert / article / podcast / social
    def ex_match(r):
        return mentions(r.get('visitor'), A) or mentions(r.get('home'), H) or mentions(r.get('visitor'), H) or mentions(r.get('home'), A)
    p['expert_picks_pull'] = [dict(r, weight=source_weight(r.get('expert'), r.get('pick_type'), r.get('selection'), r.get('rationale'))) for r in pull.get('expert', []) if ex_match(r)]
    p['youtube_picks_approved'] = [r for r in yt.get('picks', []) if r.get('game') == M]
    # 2026-10-30: Evan Abrams' Action Network primer (scripts/intel/primer_feed.py) — trends, Bet Labs systems, QB/coach/ref, public splits
    p['an_primer'] = dict(game=(PRIMER.get('games') or {}).get(M), rows=[r for r in (PRIMER.get('rows') or []) if r.get('game') in (M, 'SLATE')])
    if not PRIMER: missing.append('Action Network primer (python3 scripts/intel/primer_feed.py --week N)')
    p['youtube_dropped'] = [{'game': r.get('game'), 'speaker': r.get('speaker'), 'reason': r.get('drop_reason') or r.get('reason')} for r in yt.get('dropped', []) if r.get('game') == M]
    sig = [r for r in pull.get('signals', []) if mentions(' '.join(str(r.get(k, '')) for k in ('team_or_market', 'lean', 'rationale')), A) or mentions(' '.join(str(r.get(k, '')) for k in ('team_or_market', 'lean', 'rationale')), H)]
    _keep = [r for r in sig if this_week(r.get('event_ref')) and str(r.get('team_or_market') or '') != str(r.get('lean') or '') or (this_week(r.get('event_ref')) and len(str(r.get('lean') or '')) <= 45)]
    rejected['signals'] += len(sig) - len(_keep); sig = _keep
    p['pick_signals'] = [{k: (trim(v, 500) if isinstance(v, str) else v) for k, v in r.items()} for r in sig][:60]
    notes = [r for r in pull.get('notes', []) if mentions((r.get('title') or '') + ' ' + (r.get('summary') or ''), A) or mentions((r.get('title') or '') + ' ' + (r.get('summary') or ''), H)]
    notes = sorted(notes, key=lambda r: r.get('published_at') or '', reverse=True)
    _seen = set(); _n = []
    for r in notes:
        key = re.sub(r'[^a-z]', '', (r.get('title') or '').lower())[:60]
        if key in _seen: continue
        _seen.add(key); _n.append(r)
    notes = _n
    p['news_notes'] = [{'source': r.get('source'), 'title': r.get('title'), 'summary': trim(r.get('summary'), 350), 'published_at': r.get('published_at'), 'url': r.get('url')} for r in notes][:50]
    _all = team_rows_for_game((art.get('tiered_picks') or []) + (art.get('analyst_selections') or []), A, H)
    _sel = [r for r in _all if this_week((r.get('source') or {}).get('url'), (r.get('source') or {}).get('title'), (r.get('source') or {}).get('published_at')) and not _BLOB.search(str(r.get('selection') or ''))]
    rejected['article_selections'] += len(_all) - len(_sel)
    p['article_selections'] = [{k: r.get(k) for k in ('item_id', 'teams', 'market', 'selection', 'side', 'line', 'price', 'book', 'analyst', 'tier', 'tier_label', 'evidence_status', 'source_article_id')} for r in _sel]
    for r in p['article_selections']: r['weight'] = source_weight(r.get('analyst'), r.get('market'), r.get('selection'), r.get('tier_label'))
    _an, _seen = [], set()
    for r in team_rows_for_game(art.get('analysis_notes'), A, H, max_teams=2):
        txt = ' '.join(str(r.get(k) or '') for k in ('topic', 'text', 'summary'))
        if not (mentions(txt, A) or mentions(txt, H)): continue
        key = (r.get('source_article_id'), re.sub(r'[^a-z]', '', txt.lower())[:50])
        if key in _seen: continue
        _seen.add(key); _an.append(r)
    p['article_notes'] = [{k: (trim(r.get(k), 400) if isinstance(r.get(k), str) else r.get(k)) for k in ('item_id', 'note_type', 'teams', 'players', 'topic', 'text', 'summary', 'source_article_id')} for r in _an][:25]
    p['hand_article_picks'] = [dict(r, weight=source_weight(r.get('person'), r.get('market'), r.get('side'), r.get('outlet'))) for r in (HAND.get('rows') or []) if r.get('game') == M]
    _anp = ANX.get('picks') or {}; _anp = list(_anp.values()) if isinstance(_anp, dict) else _anp
    p['an_expert_feed'] = [dict({k: r.get(k) for k in ('expert', 'play', 'type', 'value', 'odds', 'units', 'created_at')}, weight='context_only: Action Network (S6)')
                           for r in _anp if '@'.join(_ab(x) for x in str(r.get('game') or '').split('@')) == M]
    p['external_ratings'] = dict((EXT.get('games') or {}).get(M) or {}, note=EXT.get('note')) if EXT else None
    p['fair_line_model'] = next((r for r in (FAIR.get('games') or []) if r.get('game') == M), None)
    p['margin_sim'] = next((r for r in (SIMS.get('runs') or []) if r.get('game') == M), None)
    if not p['fair_line_model']: missing.append('fair-line model row')
    if not p['margin_sim']: missing.append('margin simulation row')
    p['props_intel_articles'] = [r for r in (ppi.get('props') or []) if r.get('team') in (A, H) and this_week(r.get('source_url'))]

    # props boards (paths only; agent reads them)
    pa, ph = (nick.get(A) or A).lower(), (nick.get(H) or H).lower()
    def board(prefix):
        # 2026-12-05 (Claude H2C2): BEO cron names files by UTC date, so an evening PT capture lands as D+1; take the newest of D / D+1.
        import datetime as _dt
        _d1 = (_dt.date.fromisoformat(D) + _dt.timedelta(days=1)).isoformat() if re.match(r'^\d{4}-\d{2}-\d{2}$', D or '') else None
        _c = [x for x in (latest(f'data/generated/props/{prefix}-{D}-{pa}-at-{ph}.json'), latest(f'data/generated/props/{prefix}-{_d1}-{pa}-at-{ph}.json') if _d1 else None) if x]
        f = max(_c, key=os.path.getmtime) if _c else latest(f'data/generated/props/{prefix}-*-{pa}-at-{ph}.json')
        if not f: return {'path': None, 'row_count': 0}
        d = load(f) or {}
        return {'path': f, 'capturedAt': d.get('capturedAt'), 'row_count': len(d.get('rows') or []), 'summary': d.get('summary')}
    p['prop_boards'] = {'bookmaker': board('bookmaker-live'), 'draftkings_predictions_reference_only': board('draftkings-predictions-live'), 'betonline': board('betonline-live')}
    # 2026-11-14 (Claude): Kalshi prop ladders + DKP event-feed are weekly files; point the agent at them with this game's row count.
    for _key, _pat in (('kalshi_reference_only', 'kalshi-props-*-week*.json'), ('draftkings_predictions_feed_reference_only', 'draftkings-predictions-feed-*-week*.json')):
        _f = latest(f'data/generated/props/{_pat}')
        _d = (load(_f) or {}) if _f else {}
        _n = sum(1 for r in (_d.get('rows') or []) if str(r.get('game') or '').replace('JAC', 'JAX') == f'{A}@{H}')
        p['prop_boards'][_key] = {'path': _f, 'capturedAt': _d.get('capturedAt'), 'row_count_this_game': _n,
                                  'note': f'weekly file; filter rows where game == "{A}@{H}". Kalshi odds: use american_ask_with_fee.' if _f else None}
    if a.pass_ == 'props':
        for b in ('bookmaker', 'betonline'):
            if not p['prop_boards'][b]['path'] or (p['prop_boards'][b]['row_count'] or 0) < 100:
                missing.append(f'{b} player-prop board thin/missing ({p["prop_boards"][b]["row_count"]} rows)')

    p['missing_inputs'] = missing
    packets.append(p)

out = a.out or f'scratch/w{WW}-game-synthesis-queue-{a.pass_}.json'
os.makedirs(os.path.dirname(out), exist_ok=True)
q = {'schema': 'game_synthesis_queue_v2', 'season': S, 'week': W, 'pass': a.pass_, 'built_at_utc': now.isoformat(),
     'roster_vet': {k: rv.get(k) for k in ('status', 'roster_source', 'roster_age_h', 'totals')},
     'sources': src, 'game_count': len(packets), 'games': [p['matchup'] for p in packets], 'packets': packets}
with open(out, 'w', encoding='utf-8') as f:
    json.dump(q, f, indent=1, default=str)
print('rejected as other-week, college or stat-table rows:', rejected)
_miss = [f"{k} ({v.get('path')})" for k, v in src.items() if v.get('missing')]
if _miss: print('WARNING missing source files (their packet sections are EMPTY):', '; '.join(_miss))
_empty = [k for k in ('pick_signals', 'news_notes', 'an_expert_feed', 'youtube_picks_approved', 'an_primer', 'article_selections') if packets and not any(p.get(k) for p in packets)]
if _empty: print('WARNING sections empty in EVERY packet:', _empty)
sizes = {p['matchup']: len(json.dumps(p, default=str)) // 1024 for p in packets}
print(f'wrote {out}: {len(packets)} packets; KB per packet {sizes}')
for p in packets:
    if p['missing_inputs']: print(' ', p['matchup'], 'missing:', p['missing_inputs'])
