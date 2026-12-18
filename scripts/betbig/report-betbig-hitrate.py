#!/usr/bin/env python3
"""betbig.ai paper-track hit-rate report (PAPER ONLY) from graded-wNN.json files.

  python3 scripts/betbig/report-betbig-hitrate.py --weeks 14,15 [--out reports/analysis/betbig-paper-track/betbig-paper-track-latest.md]

Hit rate = W / (W + L); pushes, voids, pending and ungraded are counted but kept out. ROI = 1u flat at the price stored
at first capture (betbig: best-of-N price; ours: proposal/article price where one was given). Implied = vig-inclusive
average of those prices. No player or team judgments are made here: names come from the sources only (roster rule).
"""
import argparse, json, os
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
ap = argparse.ArgumentParser(); ap.add_argument('--weeks', required=True); ap.add_argument('--season', type=int, default=2026)
ap.add_argument('--out', default='reports/analysis/betbig-paper-track/betbig-paper-track-latest.md'); a = ap.parse_args()
weeks = [int(x) for x in a.weeks.split(',')]
G = {}
for w in weeks:
    f = os.path.join(ROOT, 'data', 'betbig', 'nfl', f'{a.season}-w{w:02d}', f'graded-w{w:02d}.json')
    if os.path.exists(f): G[w] = json.load(open(f, encoding='utf-8'))

def implied(pr):
    try: pr = float(pr)
    except Exception: return None
    return 100 / (pr + 100) if pr > 0 else -pr / (-pr + 100)

def profit(r, pr):
    if r in ('P', 'V'): return 0.0
    if r == 'L': return -1.0
    try: pr = float(pr)
    except Exception: return None
    return pr / 100 if pr > 0 else 100 / -pr

def line(rows, label):
    c = defaultdict(int)
    for x in rows: c[x['result']] += 1
    w, l = c['W'], c['L']; dec = [x for x in rows if x['result'] in ('W', 'L')]
    imp = [implied(x.get('price')) for x in dec if implied(x.get('price')) is not None]
    pf = [profit(x['result'], x.get('price')) for x in rows if x['result'] in ('W', 'L', 'P') and profit(x['result'], x.get('price')) is not None]
    hr = f'{100 * w / (w + l):.0f}%' if w + l else '-'
    pd_ = [x for x in dec if implied(x.get('price')) is not None]; pw = sum(1 for x in pd_ if x['result'] == 'W')
    hp = f'{100 * pw / len(pd_):.0f}%' if pd_ else '-'
    return (f"| {label} | {len(rows)} | {w}-{l}-{c['P']} | {hr} | {hp} | {f'{100 * sum(imp) / len(imp):.0f}%' if imp else '-'} | "
            f"{f'{sum(pf):+.2f}u ({len(pf)})' if pf else '-'} | {c['V']} | {c['pending'] + c['ungraded']} |")

HDR = '| Group | Picks | W-L-P | Hit | Hit (priced) | Avg implied (priced) | ROI 1u (n priced) | Void | Pending/ungraded |\n|---|---|---|---|---|---|---|---|---|'
def table(title, groups):
    return [f'### {title}', HDR] + [line(rows, k) for k, rows in groups if rows] + ['']
def by(rows, f): d = defaultdict(list); [d[f(x)].append(x) for x in rows]; return sorted(d.items(), key=lambda kv: (-len(kv[1]), str(kv[0])))
def bucket(v, cuts, unit=''):
    if v is None: return 'unknown'
    lo = None
    for c in cuts:
        if v < c: return f'<{c}{unit}' if lo is None else f'{lo} to <{c}{unit}'
        lo = c
    return f'{lo}+{unit}'

BB = [dict(x, week=w) for w, g in G.items() for x in g['betbig']]
AI = [dict(x, week=w) for w, g in G.items() for x in g['ours']['ai_props']]
AR = [dict(x, week=w) for w, g in G.items() for x in g['ours']['articles']]
OV = [dict(x, week=w) for w, g in G.items() for x in g['overlaps']]
graded_weeks = [w for w, g in G.items() if any(x['result'] in ('W', 'L') for x in g['betbig'])]

L = [f'# betbig.ai NFL prop picks - paper-track hit rate ({", ".join(f"W{w}" for w in G)})', '',
     f'**PAPER ONLY.** Graded weeks so far: {len(graded_weeks)} ({", ".join(f"W{w}" for w in graded_weeks) or "none"}). Nothing here feeds a proposal until 2-3 graded weeks are in (Andy, 12/17).',
     'Hit = W/(W+L). ROI = 1u flat at the price stored at first capture (betbig = best of N books, so it overstates what one book would pay). '
     'Void = first captured after kickoff, or no box-score line (DNP / zero-stat; check). Samples are tiny: read every split as directional only.', '']
for w, g in G.items():
    cs = ', '.join(f"{c['stamp']} {c['label']}" + (' (scratch import)' if c['source'] != 'endpoint' else '') for c in g['captures'])
    L.append(f"- W{w}: captures {cs}; ESPN finals in games file: {g['games_final']}; articles file `{g['ours']['articles_file']}`.")
L.append('')
L += ['## betbig picks'] + table('Overall and by list', [('All betbig', BB)] + [(f'list: {k}', v) for k, v in by(BB, lambda x: x['list'])])
L += table('By week', [(f'W{k}', v) for k, v in by(BB, lambda x: x['week'])])
L += table('Over vs Under', by(BB, lambda x: x['side']))
L += table('By market', by(BB, lambda x: x['market']))
L += table('Intel list: line move since open (relative to their side)', by([x for x in BB if x['list'] == 'intel'], lambda x: x['line_move'] or 'unknown'))
L += table('Intel list: price move at best book, same line (pp toward their side; open recorded only)',
           by([x for x in BB if x['list'] == 'intel'], lambda x: bucket(x['price_move_pp'], [0, 5, 10], 'pp')))
L += table('Weekly card: market move (pp, their figure)', by([x for x in BB if x['list'] == 'card'], lambda x: bucket(x['movement_pp'], [5, 10], 'pp')))
L += table('Book count (card picks + Intel picks that are also on the card)', by(BB, lambda x: bucket(x['books'], [10, 12], ' books')))
L += ['## Ours, same weeks, same grader'] + table('Side by side', [('betbig (all)', BB), ('Our props proposals (unique legs, non-superseded)', AI), ('Our article props (unique)', AR)])
L += table('Ours by market', [(f'proposals: {k}', v) for k, v in by(AI, lambda x: x['key'])] + [(f'articles: {k}', v) for k, v in by(AR, lambda x: x['key'] or f"not gradeable ({x.get('category')})")])

opp = [x for x in OV if x['kind'] == 'opposite']; ten = [x for x in OV if x['kind'] == 'related_market_tension']; agr = [x for x in OV if x['kind'] == 'agree']
L += ['## Where we and they took opposite sides', f'Same player, same market, opposite side: **{len(opp)}**. Related-market tension (same player, opposite direction on linked stats such as receptions vs receiving yards or carries vs rushing yards): {len(ten)}. Same market, same side: {len(agr)}.', '']
if opp or ten:
    L += ['| Wk | Kind | Player | Matchup | betbig (result) | Ours (result) | Both can win? |', '|---|---|---|---|---|---|---|']
    L += [f"| W{x['week']} | {'opposite' if x['kind'] == 'opposite' else 'tension'} | {x['player']} | {x['matchup']} | {x['betbig']} | {x['ours']} | "
          f"{'' if x['both_can_win'] is None else ('yes (middle)' if x['both_can_win'] else 'no')} |" for x in opp + ten]
else:
    L.append('_None this period._')
if agr:
    L += ['', 'Agreements: ' + '; '.join(f"W{x['week']} {x['player']} {x['betbig']} / {x['ours']}" for x in agr)]
L.append('')

L.append('## List churn (re-capture near kickoff)')
for w, g in G.items():
    caps = g['captures']
    if len(caps) < 2: L.append(f'- W{w}: one capture only, no churn measured.'); continue
    lastc = caps[-1]['stamp'] + '-' + caps[-1]['label']
    drop = [x for x in g['betbig'] if not x['in_last_capture']]; add = [x for x in g['betbig'] if x['first_capture'] != caps[0]['stamp'] + '-' + caps[0]['label']]
    L.append(f"- W{w}: {len(caps)} captures; dropped before {lastc}: {len(drop)}; added after the first: {len(add)}. "
             f"Dropped picks graded: {line(drop, 'dropped').split('|')[3].strip() if drop else '-'}; kept: {line([x for x in g['betbig'] if x['in_last_capture']], 'kept').split('|')[3].strip()}.")
L.append('')

L.append('## Pick detail')
for w, g in G.items():
    L += [f'### W{w}', '| List | Side | Player | Market | Line | Matchup | Best (book) | Open | Move | Books | Result | Actual |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for x in sorted(g['betbig'], key=lambda x: (x['list'], x['side'], x['player'])):
        mv = f"{x['movement_pp']}pp" if x.get('movement_pp') is not None else (f"{x['price_move_pp']:+}pp" if x.get('price_move_pp') is not None else (x.get('line_move') or ''))
        op = f"{x.get('open_price') or ''} @ {x.get('open_line') if x.get('open_line') is not None else ''}".strip(' @')
        L.append(f"| {x['list']} | {x['side'][0]} | {x['player']} | {x['market']} | {x['line']} | {x['matchup']} | {x['price']} ({x['book']}) | {op} | {mv} | "
                 f"{x.get('books') or ''} | {x['result']}{' - ' + x['note'] if x.get('note') and x['result'] in ('V', 'pending', 'ungraded') else ''} | {'' if x.get('actual') is None else x['actual']} |")
    L.append('')
os.makedirs(os.path.dirname(os.path.join(ROOT, a.out)), exist_ok=True)
open(os.path.join(ROOT, a.out), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(f'report -> {a.out} | betbig {len(BB)} picks over {len(G)} weeks | graded weeks {graded_weeks} | opposite sides {len(opp)}')
