"""Week 9 refresh: append Week 8 finals + W9 TNF from cached ESPN summaries to games.csv (same columns as the Week 8 refresh).
Backups in reports/engineering/week9-profile-refresh/backups. Run from repo root."""
import csv, glob, json, datetime, zoneinfo, hashlib, sys
P='data/vault-seed/nflverse/games.csv'
rows=list(csv.DictReader(open(P,newline='',encoding='utf-8'))); fields=list(rows[0].keys())
A={'WSH':'WAS','LAR':'LA','JAX':'JAX'}
have={r['game_id'] for r in rows}
ET=zoneinfo.ZoneInfo('America/New_York'); add=[]
for f in sorted(glob.glob('data/fantasy/boxscores/espn-*.json')):
    try: d=json.load(open(f,encoding='utf-8'))
    except Exception: continue
    h=d.get('header',{}); c=(h.get('competitions') or [{}])[0]
    if h.get('season',{}).get('year')!=2026 or h.get('season',{}).get('type')!=2: continue
    w=h.get('week'); w=w.get('number') if isinstance(w,dict) else w
    if w not in (8,9) or not c.get('status',{}).get('type',{}).get('completed'): continue
    side={x['homeAway']:x for x in c['competitors']}
    ab=lambda t: A.get(t['team']['abbreviation'],t['team']['abbreviation'])
    aw,hm=ab(side['away']),ab(side['home']); sa,sh=int(side['away']['score']),int(side['home']['score'])
    gid=f"2026_{w:02d}_{aw}_{hm}"
    if gid in have: continue
    k=datetime.datetime.fromisoformat(c['date'].replace('Z','+00:00')).astimezone(ET)
    r={x:'' for x in fields}
    r.update(game_id=gid,season='2026',game_type='REG',week=str(w),gameday=k.strftime('%Y-%m-%d'),weekday=k.strftime('%A'),gametime=k.strftime('%H:%M'),
             away_team=aw,away_score=str(sa),home_team=hm,home_score=str(sh),location='Neutral' if c.get('neutralSite') else 'Home',
             result=str(sh-sa),total=str(sh+sa),espn=str(h['id']),source_provider='ESPN saved final summary',source_artifact=f.replace('\\','/'),
             source_updated_at=datetime.datetime.fromtimestamp(__import__('os').path.getmtime(f),datetime.timezone.utc).isoformat())
    add.append(r)
by={}
for r in add: by[r['week']]=by.get(r['week'],0)+1
assert by.get('8')==14 and by.get('9',0)==1, by
with open(P,'w',newline='',encoding='utf-8') as fh:
    wr=csv.DictWriter(fh,fieldnames=fields,lineterminator='\n'); wr.writeheader(); wr.writerows(rows+add)
cur=[r for r in rows+add if r['season']=='2026' and r['home_score']]
print('appended',by,'| 2026 completed games now',len(cur),'| teams',len({t for r in cur for t in (r['home_team'],r['away_team'])}))
for r in add: print(' ',r['game_id'],r['away_score'],'-',r['home_score'],r['location'])
