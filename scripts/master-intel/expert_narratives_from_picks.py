#!/usr/bin/env python3
"""Per-expert narrative summaries for the Master Intel expert section (Claude Team 2, W13).
Inputs: data/podcasts/youtube-extracted-picks-<s>-w<NN>.json (approved podcast/YouTube picks with rationale),
data/generated/master-intel/w<NN>-expert-verified.json (matchup-verified article/feed rows), sim-w<N>-sat.json (Bookmaker now),
data/research-intel/proposed/games-w<NN>/*-sides.json (synthesis grade, for the agree/disagree note).
Output: reports/intel/expert-narratives-<s>-w<NN>.md
Usage: python3 scripts/master-intel/expert_narratives_from_picks.py --week 13"""
import argparse, glob, json, re, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
a = argparse.ArgumentParser(); a.add_argument('--week', type=int, required=True); a.add_argument('--season', type=int, default=2026); a = a.parse_args()
W, WW, S = a.week, f'{a.week:02d}', a.season
J = lambda p: json.load(open(ROOT / p, encoding='utf-8'))
yt = J(f'data/podcasts/youtube-extracted-picks-{S}-w{WW}.json'); ver = J(f'data/generated/master-intel/w{WW}-expert-verified.json')
sim = J(f'reports/intel/w{W}-model/sim-w{W}-sat.json')['games']
SYN = {}
for f in glob.glob(str(ROOT / f'data/research-intel/proposed/games-w{WW}/*-sides.json')):
    d = json.load(open(f, encoding='utf-8'))
    for r in d['recommendations']:
        if r['market'] in ('spread', 'total') and (d['game'], r['market']) not in SYN: SYN[(d['game'], r['market'])] = r
def norm_game(g):
    g = (g or '').replace(' ', '').upper()
    return g if g in sim else next((k for k in sim if set(k.split('@')) == set(g.split('@'))), None)
def moved(game, market, side, line):
    s = sim.get(game)
    if not s or line is None: return None
    if market == 'spread':
        now = (s['prices']['spread'].get(side) or [None])[0]
        if now is None: return None
        d = now - line
        return f"{side} {line:+g} is now {now:+g}" + ('' if d == 0 else f" ({abs(d):g} pt {'better' if d > 0 else 'worse'})")
    if market == 'total':
        now = s['market_total']; d = (line - now) if side == 'Over' else (now - line)
        return f"{side} {line:g} is now {now:g}" + ('' if d == 0 else f" ({abs(d):g} pt {'better' if d > 0 else 'worse'})")
    return None
def syn_note(game, market, side):
    r = SYN.get((game, market))
    if not r: return ''
    agree = r['selection'].split()[0].lower() == str(side).lower()
    return f"synthesis {'agrees' if agree else 'is on the other side'} ({r['selection']} {r['tier']})"
def clip(t, n=230):
    t = re.sub(r'\s+', ' ', str(t or '')).strip(); return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '…'
people = collections.defaultdict(list)
for p in yt.get('picks', []):
    raw = p.get('raw') or {}; g = norm_game(p.get('game') or raw.get('game'))
    if not g: continue
    mk = (raw.get('market') or '').lower(); side = raw.get('team') or (raw.get('side') or '').title()
    ln = raw.get('line'); ln = float(ln) if isinstance(ln, (int, float)) or re.match(r'^[+-]?\d+(\.\d+)?$', str(ln or '')) else None
    who = p.get('speaker') or p.get('show'); show = re.split(r' [—-] ', p.get('show') or '')[0]
    people[(who, show)].append(dict(game=g, pick=re.sub(r'\bplayer_', '', str(p.get('pick') or '')).replace('_', ' ') or f"{side} {ln if ln is not None else ''}".strip(), why=p.get('rationale'), mk=mk, side=side, line=ln,
                                    url=p.get('timestamp_url'), kind='podcast'))
for r in ver.get('rows', []):
    if r.get('verdict') != 'verified' or r.get('market') not in ('spread', 'total', 'moneyline'): continue
    who = (r.get('persons') or [None])[0] or r.get('outlet'); g = r['game']
    side = r.get('side'); side = side.title() if side in ('over', 'under', 'OVER', 'UNDER') else side
    pick = f"{side} {r['line']:+g}" if r['market'] == 'spread' and r.get('line') is not None else f"{side} {r['line']:g}" if r.get('line') is not None else f"{side} ML"
    people[(who, 'articles')].append(dict(game=g, pick=pick + (' (best bet)' if r.get('best_bet') else ''), why=r.get('quote') if 'Tier' not in str(r.get('quote')) else '',
                                          mk=r['market'], side=side, line=r.get('line'), url=r.get('url'), kind='article'))
L = [f'# Week {W} Expert Narratives: who is on what, and why', '',
     f"Compiled Saturday night {S}-12-05 by Claude Team 2 from the approved Week {W} podcast/YouTube picks ({len(yt.get('picks', []))} picks with rationale and timestamps) "
     f"and the matchup-verified article and feed rows (`reports/intel/expert-verification-{S}-w{WW}.md`: {sum(r.get('verdict') == 'verified' for r in ver.get('rows', []))} verified, {sum(r.get('verdict') == 'rejected' for r in ver.get('rows', []))} rejected). "
     'Each expert\'s picks are grouped with their stated reason; **Moved** compares the number they cited with the Bookmaker board of Sat 8:00 PM PT, and each side/total notes whether the per-game synthesis agrees. '
     'Experts are a dissent check on the synthesis, not a vote. Podcast spreads are context and podcast totals are flags (source policy).', '', '---', '']
for title, kind in (('Podcast and YouTube hosts', 'podcast'), ('Article and feed writers', 'article')):
    grp = sorted(((k, v) for k, v in people.items() if v and v[0]['kind'] == kind), key=lambda kv: -len(kv[1]))
    if not grp: continue
    L += [f'## {title}', '']
    for (who, show), picks in grp:
        L.append(f"### {who}" + (f" ({show})" if show and show != 'articles' and show not in str(who) else ''))
        by_g = collections.defaultdict(list)
        for p in picks: by_g[p['game']].append(p)
        sent = []
        for g, ps in by_g.items():
            bits = []
            for p in ps:
                note = syn_note(g, p['mk'], p['side']) if p['mk'] in ('spread', 'total') else ''
                bits.append(f"**{p['pick']}**" + (f" — {clip(p['why'])}" if p['why'] else '') + (f" [{note}]" if note else '') + (f" ([clip]({p['url']}))" if p['url'] else ''))
            sent.append(f"{g}: " + '; '.join(bits))
        L += ['- ' + x for x in sent]
        mv = [m for p in picks if p['mk'] in ('spread', 'total') for m in [moved(p['game'], p['mk'], p['side'], p['line'])] if m]
        if mv: L.append('- **Moved:** ' + '; '.join(dict.fromkeys(mv)) + '.')
        L.append('')
(ROOT / f'reports/intel/expert-narratives-{S}-w{WW}.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
print(f"experts {len(people)} · podcast picks {sum(len(v) for v in people.values() if v[0]['kind'] == 'podcast')} · article picks {sum(len(v) for v in people.values() if v[0]['kind'] == 'article')}")
