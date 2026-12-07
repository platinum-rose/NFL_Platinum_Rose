#!/usr/bin/env python3
"""Backfill the week's pull.json when Supabase game_splits / user_picks(EXPERT) are empty (W13, Claude Team 2).
splits  <- per-game synthesis packets' an_primer_public (Action Network public betting %, context only)
expert  <- packets' article_selections (named analyst picks from ingested articles), deduped by item_id
Rows are tagged source='packet_backfill' so they can be told apart. verify_expert_rows.py still checks every pick.
Usage: python3 scripts/master-intel/pull_backfill_from_packets.py --week 13"""
import argparse, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
a = argparse.ArgumentParser(); a.add_argument('--week', type=int, required=True); a.add_argument('--season', type=int, default=2026); a = a.parse_args()
WW = f'{a.week:02d}'
pp = ROOT / f'data/generated/master-intel/w{WW}-pull.json'; pull = json.load(open(pp, encoding='utf-8'))
q = json.load(open(ROOT / f'scratch/w{WW}-game-synthesis-queue-sides.json', encoding='utf-8')); pk = q['packets'] if isinstance(q, dict) else q
built = (q.get('built_at') if isinstance(q, dict) else None) or '2026-12-06T04:29:56Z'
sched = {(g['visitor'], g['home']): g for g in json.load(open(ROOT / 'public/schedule.json')) if g.get('season') == a.season and g.get('week') == a.week}
ALIAS = {'WAS': 'WSH', 'LAR': 'LA'}
def names(aw, hm):
    g = sched.get((aw, hm)) or sched.get((ALIAS.get(aw, aw), ALIAS.get(hm, hm))) or {}
    return g.get('visitorName', aw), g.get('homeName', hm)
RM = json.load(open(ROOT / 'data/nfl-rosters/roster-map-latest.json'))['players']
def foreign_player(text, aw, hm):  # article rows that glue another game's pick into the selection (W13: McBride/Pollard/Stevenson)
    return any(n in str(text) and RM[n].get('team') not in (aw, hm, ALIAS.get(aw), ALIAS.get(hm)) for n in RM if len(n) > 6)
splits, expert, seen = [], [], set()
for p in pk:
    aw, hm = p['away'], p['home']
    for s in p.get('splits') or []:
        pub = s.get('public') or {}
        sp, ml, tt = pub.get('spread', {}), pub.get('ml', {}), pub.get('total', {})
        if not sp: continue
        splits.append(dict(game_id=f"{a.season}_{a.week}_{aw}_{hm}", season=a.season, week=a.week, home_team=hm, away_team=aw,
                           spread_home_bettors=sp.get('h', {}).get('b'), spread_home_money=sp.get('h', {}).get('m'),
                           total_over_bettors=tt.get('over', {}).get('b'), total_over_money=tt.get('over', {}).get('m'),
                           ml_home_bettors=ml.get('h', {}).get('b'), ml_home_money=ml.get('h', {}).get('m'),
                           source='actionnetwork_primer (packet_backfill)', captured_at=s.get('captured_at') or built, updated_at=built))
    vis, hom = names(aw, hm)
    for r in p.get('article_selections') or []:
        k = r.get('item_id') or json.dumps(r, sort_keys=True)[:200]
        if k in seen or not r.get('analyst') or r.get('market') not in ('spread', 'total', 'moneyline', 'player_prop', 'prop'): continue
        if foreign_player(r.get('selection'), aw, hm): continue
        seen.add(k)
        try: ln = float(str(r.get('line')).replace('+', '').split()[0]) if r.get('line') not in (None, '') else None
        except ValueError: ln = None
        expert.append(dict(expert=r['analyst'], pick_type=r['market'], selection=r.get('selection'), line=ln, visitor=vis, home=hom,
                           rationale=f"{r.get('tier_label', '')} · {r.get('book', '')} {r.get('price', '')} · article {r.get('source_article_id', '')}".strip(' ·'),
                           created_at=r.get('published_at') or r.get('captured_at') or built, source='packet_backfill', item_id=k))
if not pull.get('splits'): pull['splits'] = splits
pull['expert'] = [e for e in pull.get('expert', []) if e.get('source') != 'packet_backfill'] + expert
pull['backfill_note'] = f'splits {len(splits)} rows and expert {len(expert)} rows added from scratch/w{WW}-game-synthesis-queue-sides.json (packet_backfill)'
json.dump(pull, open(pp, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(pull['backfill_note'])
