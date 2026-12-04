"""M2 step 1: pull official ESPN scoreboard for 2026 REG W1-18 + ESPN standings; write m2/raw/*.json and m2/games-2026.json.
Usage: python3 scripts/m2_fetch_espn.py   (network: site.api.espn.com)"""
import json, os, urllib.request, datetime
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW = os.path.join(H, 'm2', 'raw')
ALIAS = {'WSH': 'WAS', 'LA': 'LAR'}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r: return json.load(r)
games = []
for wk in range(1, 19):
    d = get(f'https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?seasontype=2&week={wk}&dates=2026&limit=50')
    json.dump(d, open(os.path.join(RAW, f'scoreboard-w{wk:02d}.json'), 'w'))
    for e in d['events']:
        c = e['competitions'][0]; t = {x['homeAway']: x for x in c['competitors']}
        st = e['status']['type']
        ab = lambda s: ALIAS.get(t[s]['team']['abbreviation'], t[s]['team']['abbreviation'])
        g = dict(espn_id=e['id'], week=wk, kickoff_utc=e['date'], away=ab('away'), home=ab('home'), neutral=bool(c.get('neutralSite')),
                 completed=bool(st.get('completed')), state=st.get('state'))
        if g['completed']: g['away_score'] = int(t['away']['score']); g['home_score'] = int(t['home']['score'])
        games.append(g)
s = get('https://site.api.espn.com/apis/v2/sports/football/nfl/standings?season=2026&seasontype=2')
json.dump(s, open(os.path.join(RAW, 'standings.json'), 'w'))
out = dict(source='ESPN site API scoreboard seasontype=2 weeks 1-18 (official ESPN game feed)', fetched_utc=datetime.datetime.utcnow().isoformat() + 'Z', games=games)
json.dump(out, open(os.path.join(H, 'm2', 'games-2026.json'), 'w'), indent=1)
print(len(games), sum(g['completed'] for g in games), 'completed')
