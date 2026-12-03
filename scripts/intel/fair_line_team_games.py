"""Build per-team-game efficiency from nflverse PBP (2022-2026) for the fair-line backtest.
Out: data/nflverse/derived/team-games-2022-2026.csv  (season, week, game_id, team, opp, plays, epa, yds, opp_plays, opp_epa, opp_yds)
Plays = pass or run with non-null EPA (no penalties-only, kneels/spikes count as run/pass per nflverse play_type)."""
import pandas as pd, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out = []
for y in range(2022, 2027):
    p = os.path.join(R, f'data/nflverse/{y}/play_by_play_{y}.csv.gz')
    d = pd.read_csv(p, usecols=['game_id', 'season', 'week', 'season_type', 'posteam', 'defteam', 'play_type', 'epa', 'yards_gained'], low_memory=False)
    d = d[(d.season_type == 'REG') & d.play_type.isin(['pass', 'run']) & d.epa.notna() & d.posteam.notna()]
    o = d.groupby(['season', 'week', 'game_id', 'posteam', 'defteam']).agg(plays=('epa', 'size'), epa=('epa', 'sum'), yds=('yards_gained', 'sum')).reset_index()
    o = o.rename(columns={'posteam': 'team', 'defteam': 'opp'})
    dd = o.rename(columns={'team': 'opp', 'opp': 'team', 'plays': 'opp_plays', 'epa': 'opp_epa', 'yds': 'opp_yds'})
    out.append(o.merge(dd, on=['season', 'week', 'game_id', 'team', 'opp']))
    print(y, len(out[-1]), file=sys.stderr)
pd.concat(out).to_csv(os.path.join(R, 'data/nflverse/derived/team-games-2022-2026.csv'), index=False)
