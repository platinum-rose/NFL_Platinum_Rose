import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sched_list = json.load(open(os.path.join(ROOT, 'public', 'schedule.json'), encoding='utf-8'))
sched = {f"{g['visitor']}@{g['home']}": g for g in sched_list if g.get('week') == 10 and g.get('season') == 2026}
d = json.load(open(os.path.join(ROOT, 'data', 'podcasts', 'youtube-extracted-picks-2026-w10.json'), encoding='utf-8'))

print('=== LINE MOVES CHECK (Spoken Line vs DK Tuesday Open & BetOnline Afternoon) ===\n')

# Known moves by BetOnline 1:10 PM PT 11/10:
# SEA@LV LV +3.5 -> +6.5, total 43.5 -> 40.5
# MIN@GB GB -5.5 -> -3.5, total 40.5 -> 42
# MIA@IND IND -2.5 -> -3.5, total 40.5 -> 38
# LAR@ARI total 40.5 -> 38.5
# CAR@NO NO -1.5 -> pick'em

betonline_moves = {
    'SEA@LV': {'spread': 6.5, 'total': 40.5, 'note': 'LV moved +3.5 -> +6.5 post-Cousins trade to MIN; total 43.5 -> 40.5'},
    'MIN@GB': {'spread': -3.5, 'total': 42.0, 'note': 'GB moved -5.5 -> -3.5 post-Cousins acquisition; total 40.5 -> 42.0'},
    'MIA@IND': {'spread': -3.5, 'total': 38.0, 'note': 'IND moved -2.5 -> -3.5; total 40.5 -> 38.0 on McCord start & Taylor staying'},
    'LAR@ARI': {'total': 38.5, 'note': 'total moved 40.5 -> 38.5 on Beck starting & Nacua doubtful'},
    'CAR@NO': {'spread': 0.0, 'note': 'NO moved -1.5 -> pick\'em'}
}

for p in d['picks']:
    game = p.get('game')
    g = sched.get(game)
    if not g:
        continue
    raw = p.get('raw', {})
    m = raw.get('market')
    spoken_line = raw.get('line')
    side = raw.get('side')
    team = raw.get('team')
    
    # DK spread is for home team
    # e.g. WAS@NYG spread=-2.5 means NYG -2.5, WAS +2.5
    dk_spread = g.get('spread')
    dk_total = g.get('over_under')
    
    if m == 'spread' and spoken_line is not None:
        home = g['home']
        visitor = g['visitor']
        dk_team_line = -dk_spread if team == visitor else dk_spread
        diff = abs(spoken_line - dk_team_line)
        flag = diff >= 1.0
        flag_str = ' [FLAGGED >= 1.0 pt MOVE]' if flag else ''
        print(f"{game:7} | {p['speaker']:30} | Pick: {team} {spoken_line:+g} | DK Open: {team} {dk_team_line:+g} | Diff: {diff:.1f} pts{flag_str}")
        if game in betonline_moves and 'spread' in betonline_moves[game]:
            bo = betonline_moves[game]
            print(f"        -> BetOnline Afternoon Move: {bo['note']}")

    elif m == 'total' and spoken_line is not None:
        diff_str = ''
        flag_str = ''
        if dk_total is not None:
            diff = abs(spoken_line - dk_total)
            if diff >= 1.0:
                flag_str = ' [FLAGGED >= 1.0 pt MOVE]'
            diff_str = f"| DK Open: {dk_total} | Diff: {diff:.1f} pts"
        else:
            diff_str = "| DK Open: None"
        print(f"{game:7} | {p['speaker']:30} | Pick: {side} {spoken_line:g} {diff_str}{flag_str}")
        if game in betonline_moves and 'total' in betonline_moves[game]:
            bo = betonline_moves[game]
            print(f"        -> BetOnline Afternoon Move: {bo['note']}")

    elif m == 'teaser_leg' and spoken_line is not None:
        print(f"{game:7} | {p['speaker']:30} | Teaser Leg: {team} {spoken_line:+g} (6-pt teaser)")
