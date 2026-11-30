"""Grade W12 PENDING legs from an ESPN box-score JSON (pulled via Andy's Chrome) and settle tickets.
Usage: python3 scratch/w12_settle_from_box.py <box.json> [--apply]
box.json: {"NO @ CIN": {"completed": true, "eid": "...", "score": {"CIN":19,"NO":3}, "p": {"Name": {...}}}, ...}
Rule: a player missing from the final box score = LOST leg (Andy).
"""
import json, sys, datetime
WAGERS = 'data/official-picks/user-placed-wagers-2026.json'
box = json.load(open(sys.argv[1])); APPLY = '--apply' in sys.argv
ALIAS = {'WAS': 'WSH', 'LAR': 'LAR', 'JAC': 'JAX'}
def T(a): return ALIAS.get(a, a)
def stat(p, key):
    if p is None: return None
    if key in ('field_goals_made', 'fg_made'): return float(str(p.get('fg') or '0/0').split('/')[0])
    if key in ('td', 'rush_rec_td', 'anytime_td', 'touchdowns'): return (p.get('rtd') or 0) + (p.get('retd') or 0)
    m = {'pass_td': 'ptd', 'pass_int': 'int', 'receptions': 'rec', 'rush_yds': 'ryd', 'rec_yds': 'reyd', 'rush_att': 'car', 'carries': 'car', 'interceptions': 'int', 'interceptions_thrown': 'int', 'pass_interceptions': 'int', 'passing_touchdowns': 'ptd', 'rushing_yards': 'ryd', 'receiving_yards': 'reyd', 'sacks': 'sk', 'tackles_assists': 'tot', 'tackles': 'solo'}
    return float(p.get(m[key]) or 0)
def grade(l, g):
    sc = g['score']; teams = l['game'].split(' @ '); away, home = T(teams[0]), T(teams[1])
    tot = sc[away] + sc[home]; mk = l.get('market'); ts = l.get('target_stat')
    if mk == 'total':
        diff = tot - float(l['line']); diff = diff if l['direction'] == 'over' else -diff
        return ('WON' if diff > 0 else 'PUSH' if diff == 0 else 'LOST'), f'total {tot}'
    if mk in ('spread', 'moneyline'):
        tm = T(l['team']); opp = home if tm == away else away
        marg = sc[tm] - sc[opp] + (float(l['line']) if mk == 'spread' else 0)
        return ('WON' if marg > 0 else 'PUSH' if marg == 0 else 'LOST'), f"{tm} {sc[tm]}-{sc[opp]}"
    p = g['p'].get(l['player'])
    if p is None:  # name variants (Cam vs Cameron, Jr./Sr./III): unique last-name match on the same team
        import re
        norm = lambda n: re.sub(r'\b(jr|sr|ii|iii|iv)\b\.?', '', n.lower().replace("'", '')).split()
        last = norm(l['player'])[-1]; tm = T(l.get('team') or '')
        c = [n for n, v in g['p'].items() if norm(n) and norm(n)[-1] == last and (not tm or v.get('t') == tm)]
        if len(c) == 1: p = g['p'][c[0]]
    if p is None: return 'LOST', f"{l['player']} not in box"
    key = 'td' if mk == 'anytime_td' else ts
    v = stat(p, key)
    if v is None: v = 0
    diff = v - float(l['line']); diff = diff if l['direction'] == 'over' else -diff
    won = diff > 0 or (diff == 0 and key == 'sacks' and '+' in (l.get('selection') or ''))
    return ('WON' if won else 'LOST'), f"{l['player']} {key}={v}"
d = json.load(open(WAGERS)); now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
changed = []
for r in d:
    if str(r.get('week')) != '12': continue
    notes = []
    for l in r.get('legs', []):
        g = box.get(l.get('game'))
        if l.get('status') != 'PENDING' or not g or not g.get('completed'): continue
        st, why = grade(l, g); l['status'] = st; l['graded_note'] = why + f" (ESPN final {g['eid']})"; notes.append(f"{l['selection']}: {st} ({why})")
    if not notes: continue
    legs = [l.get('status') for l in r['legs']]
    msg = f"leg grades {now[:16]}Z: " + '; '.join(notes)
    if r['status'] == 'PENDING':
        if 'LOST' in legs:
            r.update(status='SETTLED', result='loss', settled_payout_usd=0, profit_usd=-float(r.get('stake_usd') or 0), graded_at=now)
            msg = 'SETTLED LOSS by Claude from ESPN finals. ' + msg
        elif all(s == 'WON' for s in legs) and (r.get('legacy_open_spot') or (r.get('open_spots') or 0) > 0):
            msg = 'Locked legs all WON; open spot(s) remain, ticket stays PENDING. ' + msg
        elif all(s == 'WON' for s in legs):
            pay = float(r['potential_payout_usd']); r.update(status='SETTLED', result='win', settled_payout_usd=pay, profit_usd=round(pay - float(r.get('stake_usd') or 0), 2), graded_at=now)
            msg = 'SETTLED WIN by Claude from ESPN finals. ' + msg
        elif 'PUSH' in legs:
            msg = 'PUSH leg — needs book reprice. ' + msg
    r['progress_notes'] = ((r.get('progress_notes') or '') + ' | ' + msg).strip(' |')
    changed.append((r['id'], r['status'], r.get('result'), notes))
for c in changed:
    print(c[1], c[2], c[0][:70]); [print('   ', n) for n in c[3]]
if APPLY:
    json.dump(d, open(WAGERS, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print('WROTE', WAGERS)
else: print('(dry run)')
