#!/usr/bin/env python3
"""Grade betbig.ai NFL prop picks (PAPER ONLY) + our own props for the same week, with the same grader.

  python3 scripts/betbig/grade-betbig-picks.py --week 15

Inputs (data/betbig/nfl/<season>-wNN/):
  raw/prop-picks-nfl-<stamp>-<label>.json      betbig Intel list   (capture-betbig-nfl.mjs or the W14 scratch import)
  raw/research-weekly-nfl-<stamp>-<label>.json betbig weekly card  (movement pp + book count)
  ours/player-props-intel-*.json                our article props snapshot (newest used)
  data/official-picks/ai-proposals/<season>-wNN.json  our props proposals (prop legs of non-superseded proposals)
Settlement: reports/bets/season-recap/scripts/grade.py over reports/bets/season-recap/wNNgames.json (ESPN finals; build with
  postmortem.py --week N --fetch, or espn_week.py --week N once data/fantasy/boxscores is cached). Missing games -> pending.
Rules: line + best price are stored as of FIRST capture. A pick first seen after its kickoff is VOID (e.g. TNF picks in a
Friday pull). A player with no box-score line is VOID-check (DNP or zero-stat; books void inactive players) and is kept
out of the hit rate. Integer line hit exactly = push. Writes graded-wNN.json beside raw/. Never touches a ledger.
"""
import argparse, glob, importlib, json, os, re, sys
from datetime import datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
RECAP = os.path.join(ROOT, 'reports', 'bets', 'season-recap')
ap = argparse.ArgumentParser(); ap.add_argument('--week', type=int, required=True); ap.add_argument('--season', type=int, default=2026)
a = ap.parse_args(); W = a.week
WDIR = os.path.join(ROOT, 'data', 'betbig', 'nfl', f'{a.season}-w{W:02d}')
rel = lambda p: os.path.relpath(p, ROOT).replace('\\', '/')

BB_KEY = {'receptions': 'rec', 'receiving yards': 'rec_yds', 'rushing yards': 'rush_yds', 'rushing attempts': 'carries',
          'passing attempts': 'pass_att', 'passing yards': 'pass_yds', 'passing touchdowns': 'pass_td', 'passing interceptions': 'int_thrown',
          'touchdowns': 'atd', 'anytime touchdown': 'atd', 'pass completions': 'completions', 'passing completions': 'completions',
          'completions': 'completions', 'rushing + receiving yards': 'rush_rec_yds', 'rush + rec yards': 'rush_rec_yds'}
ART_KEY = {'receiving_yards': 'rec_yds', 'rushing_yards': 'rush_yds', 'passing_yards': 'pass_yds', 'anytime_td': 'atd', 'receptions': 'rec',
           'first_td': 'first_td', 'pass_attempts': 'pass_att', 'rush_attempts': 'carries', 'passing_tds': 'pass_td',
           'pass_completions': 'completions', 'interceptions': 'int_thrown', 'rush_rec_yards': 'rush_rec_yds'}

def implied(pr):
    try: pr = float(str(pr).replace('+', ''))
    except Exception: return None
    return 100 / (pr + 100) if pr > 0 else -pr / (-pr + 100)

def price_num(pr):  # '-115', '+150', 'DKP -133 (57%)', 'BEO -114' -> int; first signed 3-4 digit number, else a bare leading one
    s = str(pr if pr is not None else '')
    m = re.search(r'(?<![\d.])([+-]\d{3,4})(?![\d.])', s) or re.match(r'\s*(\d{3,4})(?![\d.%])', s)
    return int(m.group(1)) if m else None

KEY_ALIAS = {'anytime_td': 'atd', 'receptions': 'rec', 'receiving_yards': 'rec_yds', 'rushing_yards': 'rush_yds', 'passing_yards': 'pass_yds',
             'passing_tds': 'pass_td', 'pass_attempts': 'pass_att', 'rush_attempts': 'carries', 'interceptions': 'int_thrown'}
GRADEABLE = {'completions', 'pass_att', 'pass_yds', 'pass_td', 'int_thrown', 'rush_yds', 'carries', 'rec', 'rec_yds', 'rush_rec_yds',
             'sacks', 'tackles', 'def_int', 'kicking_points', 'fgm', 'atd', 'tds', 'first_td'}

# ---------- settlement ----------
GF = os.path.join(RECAP, f'w{W}games.json'); gr = None
if os.path.exists(GF):
    os.environ['WEEK'] = str(W); os.environ['RECAP_DIR'] = RECAP
    sys.path.insert(0, os.path.join(RECAP, 'scripts')); gr = importlib.import_module('grade')

def settle(player, key, line, dirn, matchup):
    if key not in GRADEABLE: return dict(result='ungraded', note=f'market {key} not gradeable from box score')
    if gr is None: return dict(result='pending', note=f'no w{W}games.json yet')
    g = gr.game_by_str(matchup)
    if g is None: return dict(result='pending', note='game not final / not in games file')
    if key != 'first_td':
        _, pn, _ = gr.find_player(player, g)
        if pn is None: return dict(result='V', note='no box-score line (DNP or zero-stat) - check')
    try: r = gr.grade_prop(player, key, line, dirn, matchup)
    except (KeyError, TypeError) as e: return dict(result='ungraded', note=f'grader error {e!r}')
    if key != 'first_td' and line is not None and float(line).is_integer() and r.get('actual') == float(line): r['result'] = 'P'
    return dict(result=r['result'], actual=r.get('actual'), margin=r.get('margin'), box_name=r.get('pname'))

# ---------- betbig captures ----------
def stamp_of(f):
    m = re.search(r'-(\d{4}-\d{2}-\d{2})-(\d{4})-(\w+)\.json$', f); return (m.group(1) + '-' + m.group(2), m.group(3)) if m else (None, None)

def stamp_utc(st):  # PT stamp -> UTC (PST, UTC-8, covers the late season)
    d = datetime.strptime(st, '%Y-%m-%d-%H%M'); return d.replace(tzinfo=timezone.utc).timestamp() + 8 * 3600

caps, picks = [], {}
for f in sorted(glob.glob(os.path.join(WDIR, 'raw', 'prop-picks-nfl-*.json'))):
    st, lab = stamp_of(f); d = json.load(open(f, encoding='utf-8'))
    wf = f.replace('prop-picks-nfl-', 'research-weekly-nfl-'); rw = json.load(open(wf, encoding='utf-8')) if os.path.exists(wf) else {'items': []}
    t_cap = stamp_utc(st); caps.append(dict(stamp=st, label=lab, file=rel(f), generatedAt=d.get('generatedAt'), source=d.get('_source', 'endpoint')))
    if d.get('_source') and d.get('generatedAt'): t_cap = datetime.fromisoformat(d['generatedAt'].replace('Z', '+00:00')).timestamp()
    offers = {it['item']['id']: it for it in rw.get('items', []) if it.get('item')}
    rows = [('intel', x) for s in ('Over', 'Under') for x in d.get('picks', {}).get(s, [])]
    rows += [('card', dict(it['item'], _card=it)) for it in rw.get('items', []) if it.get('item')]
    for lst, x in rows:
        k = (lst, x['id'])
        if k in picks: picks[k]['seen_in'].append(f'{st}-{lab}'); continue
        b = x.get('best') or {}; c = x.get('_card') or offers.get(x['id'])
        start = x.get('start'); t_start = datetime.fromisoformat(start.replace('Z', '+00:00')).timestamp() if start else None
        op, ol = b.get('openPrice'), b.get('openLine')
        lm = None if ol is None else ('flat' if x['line'] == ol else ('with' if (x['line'] > ol) == (x['side'] == 'Over') else 'against'))
        pm = None
        if op not in (None, 100) and ol in (None, x['line']) and implied(b.get('price')) and implied(op):
            pm = round((implied(b['price']) - implied(op)) * 100, 1)
        n_books = (c.get('movementBooks') if c else None) or (len(c['item'].get('offers') or []) if c and c.get('item', {}).get('offers') else None)
        picks[k] = dict(source='betbig', list=lst, id=x['id'], player=x['player'], team=x.get('team'), market=x['market'],
                        key=BB_KEY.get(x['market'].lower()), side=x['side'], line=x['line'], matchup=x['matchup'], start=start,
                        first_capture=f'{st}-{lab}', seen_in=[f'{st}-{lab}'], book=b.get('book'), price=b.get('price'),
                        open_price=None if op == 100 else op, open_line=ol, line_move=lm, price_move_pp=pm,
                        movement_pp=round(c['item']['movement'], 1) if c and c.get('item', {}).get('movement') is not None else None,
                        books=n_books, modeled_avg=c.get('modeledAverage') if c else None, injury_note=x.get('injuryNote'),
                        void_reason='first captured after kickoff' if t_start and t_start <= t_cap else None)
last = caps[-1]['stamp'] + '-' + caps[-1]['label'] if caps else None
for p in picks.values():
    p['in_last_capture'] = last in p['seen_in']
    r = dict(result='V', note=p['void_reason']) if p['void_reason'] else settle(p['player'], p['key'], p['line'], p['side'].lower(), p['matchup'])
    p.update(r)

# ---------- ours ----------
def norm(s):
    if gr: return gr.norm(s)
    import unicodedata
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r"[\.'’]", '', s); s = re.sub(r'\b(jr|sr|ii|iii|iv)\b', '', s); return ' '.join(re.sub(r'[^a-z ]', ' ', s).split())

ai, seen = [], {}
apf = os.path.join(ROOT, 'data', 'official-picks', 'ai-proposals', f'{a.season}-w{W:02d}.json')
if os.path.exists(apf):
    for pr in json.load(open(apf, encoding='utf-8')).get('proposals', []):
        if pr.get('status') == 'superseded': continue
        for l in pr.get('legs', []):
            if l.get('kind') != 'prop': continue
            key = KEY_ALIAS.get(l.get('key'), l.get('key'))
            k = (norm(l.get('player')), key, l.get('dir'), l.get('line'))
            if k in seen: seen[k]['proposals'].append(pr['id']); continue
            seen[k] = dict(source='ai_props', player=l.get('player'), key=key, side=(l.get('dir') or '').title(), line=l.get('line'),
                           matchup=l.get('game'), price=price_num(l.get('price')), proposals=[pr['id']])
            ai.append(seen[k])
arts, seen = [], set(); snaps = sorted(glob.glob(os.path.join(WDIR, 'ours', 'player-props-intel-*.json')))
art_file = snaps[-1] if snaps else None
if not art_file:
    lf = os.path.join(ROOT, 'data', 'research-intel', 'review', 'player-props-intel-latest.json')
    if os.path.exists(lf) and int(json.load(open(lf, encoding='utf-8')).get('week') or 0) == W: art_file = lf
if art_file:
    for x in json.load(open(art_file, encoding='utf-8')).get('props', []):
        side = {'anytime': 'Over', 'yes': 'Over'}.get(x.get('side'), (x.get('side') or '').title()); key = ART_KEY.get(x.get('category'))
        try: line = float(x.get('line'))
        except Exception: line = 0.5 if key in ('atd', 'first_td') else None
        k = (norm(x['player']), key, side, line)
        if k in seen: continue
        seen.add(k); arts.append(dict(source='articles', player=x['player'], key=key, category=x.get('category'), side=side, line=line,
                                      matchup=x.get('game'), price=price_num(x.get('price')), analyst=x.get('analyst'), tier=x.get('tier')))
for o in ai + arts:
    o.update(settle(o['player'], o['key'], o['line'], o['side'].lower(), o['matchup']) if o['line'] is not None or o['key'] in ('atd', 'first_td')
             else dict(result='ungraded', note='no line'))

# ---------- overlaps: same player in betbig and ours ----------
# related = stats that move together, so opposite sides pull against each other (the W14 Raridon receptions vs rec-yds case)
RELATED = {frozenset(x) for x in [('rec', 'rec_yds'), ('carries', 'rush_yds'), ('pass_att', 'pass_yds'), ('pass_att', 'completions'),
                                  ('completions', 'pass_yds'), ('rush_yds', 'rush_rec_yds'), ('rec_yds', 'rush_rec_yds')]}
overlaps = []
for p in picks.values():
    for o in ai + arts:
        if norm(o['player']) != norm(p['player']) or not o['key'] or not p['key']: continue
        opp = o['side'] != p['side']
        if o['key'] == p['key']: kind = 'opposite' if opp else 'agree'
        elif frozenset((o['key'], p['key'])) in RELATED: kind = 'related_market_tension' if opp else 'related_market_same_dir'
        else: continue
        mid = None
        if kind == 'opposite' and o['line'] is not None:
            ov, un = (p['line'], o['line']) if p['side'] == 'Over' else (o['line'], p['line']); mid = ov < un
        overlaps.append(dict(kind=kind, player=p['player'], matchup=p['matchup'], betbig=f"{p['list']} {p['side']} {p['line']} {p['market']} ({p['result']})",
                             ours=f"{o['source']} {o['side']} {o['line']} {o['key']} ({o['result']})", both_can_win=mid,
                             betbig_result=p['result'], ours_result=o['result'], ours_source=o['source']))

out = dict(paper_only=True, season=a.season, week=W, graded_at=datetime.now(timezone.utc).isoformat(timespec='seconds'),
           games_file=rel(GF) if gr else None, games_final=len(gr.G) if gr else 0, captures=caps,
           betbig=list(picks.values()), ours=dict(ai_props_file=rel(apf) if os.path.exists(apf) else None, ai_props=ai,
           articles_file=rel(art_file) if art_file else None, articles=arts), overlaps=overlaps)
of = os.path.join(WDIR, f'graded-w{W:02d}.json'); json.dump(out, open(of, 'w', encoding='utf-8'), indent=1, default=str)
cnt = lambda L: {r: sum(1 for x in L if x['result'] == r) for r in ('W', 'L', 'P', 'V', 'pending', 'ungraded') if any(x['result'] == r for x in L)}
print(f'W{W}: games final {out["games_final"]} | captures {len(caps)} | betbig {len(picks)} {cnt(list(picks.values()))}'
      f' | ai_props {len(ai)} {cnt(ai)} | articles {len(arts)} {cnt(arts)} | overlaps {len(overlaps)}'
      f' (opposite {sum(1 for x in overlaps if x["kind"] == "opposite")}) -> {rel(of)}')
