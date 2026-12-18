#!/usr/bin/env python3
"""One-off importer: the W14 betbig scratch snapshot (markdown) -> raw JSON in the capture script's shape.

  python3 scripts/betbig/import-betbig-scratch-snapshot.py scratch/betbig-w14-picks-20261210.md --week 14 \
      --stamp 2026-12-09-2230 --generated 2026-12-10T06:10:00Z

Writes data/betbig/nfl/2026-w14/raw/{prop-picks-nfl,research-weekly-nfl}-<stamp>-pre.json, tagged _source = the md path.
The md has no kickoff times or ids; ids are rebuilt as player|market|line|side. openPrice 100 = no open recorded.
"""
import argparse, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
ap = argparse.ArgumentParser(); ap.add_argument('md'); ap.add_argument('--week', type=int, required=True)
ap.add_argument('--stamp', required=True); ap.add_argument('--generated', required=True); ap.add_argument('--season', type=int, default=2026)
a = ap.parse_args()
txt = open(os.path.join(ROOT, a.md), encoding='utf-8').read()
num = lambda s: None if s in ('', None) else float(s)
intel, card, sec = {'Over': [], 'Under': []}, [], None
for line in txt.splitlines():
    if line.startswith('## '): sec = 'intel' if 'Intel prop picks' in line else ('card' if 'Weekly card' in line else None); continue
    if not re.match(r'^[OU];', line): continue
    f = line.split(';'); side = 'Over' if f[0] == 'O' else 'Under'
    if sec == 'intel':
        _, player, market, ln, matchup, book, price, op, ol, inj = (f + [''] * 10)[:10]
        intel[side].append(dict(id=f'{player}|{market}|{ln}|{side}', player=player, side=side, market=market, line=float(ln), matchup=matchup,
                                start=None, best=dict(book=book, price=int(price), openPrice=int(op), openLine=num(ol)), injuryNote=inj or None))
    elif sec == 'card':
        _, player, market, ln, matchup, book, price, mv, books, model = (f + [''] * 10)[:10]
        card.append(dict(item=dict(id=f'{player}|{market}|{ln}|{side}', player=player, side=side, market=market, line=float(ln), matchup=matchup,
                                   start=None, best=dict(book=book, price=int(price)), movement=float(re.findall(r'[\d.]+', mv)[0])),
                         movementBooks=int(re.findall(r'\d+', books)[0]), modeledAverage=float(re.findall(r'[\d.]+', model)[0]), score=None))
out = os.path.join(ROOT, 'data', 'betbig', 'nfl', f'{a.season}-w{a.week:02d}', 'raw'); os.makedirs(out, exist_ok=True)
src = a.md.replace('\\', '/')
json.dump(dict(_source=src, day=None, generatedAt=a.generated, picks=intel), open(os.path.join(out, f'prop-picks-nfl-{a.stamp}-pre.json'), 'w', encoding='utf-8'), indent=1)
json.dump(dict(_source=src, generatedAt=a.generated, items=card), open(os.path.join(out, f'research-weekly-nfl-{a.stamp}-pre.json'), 'w', encoding='utf-8'), indent=1)
print(f'W{a.week}: intel {len(intel["Over"])}O/{len(intel["Under"])}U, card {len(card)} -> {os.path.relpath(out, ROOT)}')
