# W12 Sunday prop screen (Claude 11/29 AM): BKR two-sided props vs player hit rates (nflverse PBP thru W11). Research context, not picks.
import json, collections, pandas as pd, re
cols=['week','posteam','pass_attempt','rush_attempt','complete_pass','receiving_yards','rushing_yards','pass_touchdown','two_point_attempt','receiver_player_name','rusher_player_name','passer_player_name','passing_yards','season_type']
d=pd.read_csv('data/nflverse/2026/play_by_play_2026.csv.gz',usecols=lambda c:c in cols,low_memory=False)
d=d[(d.season_type=='REG')&(d.two_point_attempt!=1)]
G=collections.defaultdict(lambda: collections.defaultdict(lambda: collections.Counter()))
for r in d.itertuples():
    if r.pass_attempt==1 and isinstance(r.passer_player_name,str):
        g=G[(r.posteam,r.passer_player_name)][r.week]; g['att']+=1
        if r.complete_pass==1: g['pass_cmp']+=1; g['pass_yds']+=(r.passing_yards if r.passing_yards==r.passing_yards else 0)
        if r.pass_touchdown==1: g['pass_td']+=1
        if isinstance(r.receiver_player_name,str):
            h=G[(r.posteam,r.receiver_player_name)][r.week]; h['tg']+=1
            if r.complete_pass==1: h['rec']+=1; h['rec_yds']+=(r.receiving_yards or 0)
    if r.rush_attempt==1 and isinstance(r.rusher_player_name,str):
        h=G[(r.posteam,r.rusher_player_name)][r.week]; h['carries']+=1; h['rush_yds']+=(r.rushing_yards or 0)
def abbr(full):
    p=full.replace('.','').split(); return p[0][0]+'.'+' '.join(p[1:]) if len(p)>1 else full
NICK={'Saints':'NO','Bengals':'CIN','Falcons':'ATL','Vikings':'MIN','Jets':'NYJ','Dolphins':'MIA','Raiders':'LV','Browns':'CLE','Giants':'NYG','Colts':'IND','Ravens':'BAL','Texans':'HOU','Titans':'TEN','Jaguars':'JAX','Commanders':'WAS','Cardinals':'ARI','Seahawks':'SEA','49ers':'SF','Patriots':'NE','Chargers':'LAC','Panthers':'CAR','Buccaneers':'TB'}
av=json.load(open('data/player-availability/latest.json'))
OUT={e['player_name'] for e in av['events'] if e.get('normalized_status') in ('OUT','IR','DOUBTFUL') and e.get('published_at','')>='2026-11-20'}
QBCHG={'SF','NE','LAC','IND','MIA','ARI','LV','SEA','BAL'}
B=json.load(open('data/generated/props/bookmaker-live-2026-11-28-week12.json'))['rows']
pairs=collections.defaultdict(dict)
for x in B:
    if x.get('market') not in ('rec','rec_yds','rush_yds','carries','pass_td','pass_cmp','pass_yds') or not x.get('player') or x.get('side') not in ('Over','Under'): continue
    pairs[(x['event'],x['player'],x['market'],x['line'])][x['side']]=x['odds']
imp=lambda o: 100/(o+100) if o>0 else -o/(-o+100)
rows=[]
for (ev,pl,mk,ln),s in pairs.items():
    if 'Over' not in s or 'Under' not in s: continue
    po,pu=imp(s['Over']),imp(s['Under']); nvo=po/(po+pu)
    a,h=[NICK[t.split()[-1]] for t in ev.split(' @ ')]
    key=next(((t,abbr(pl)) for t in (a,h) if (t,abbr(pl)) in G),None)
    if not key: continue
    gl=G[key]; wk=sorted(gl); vals=[gl[w][mk] for w in wk]
    if len(vals)<4: continue
    L5=vals[-5:]; ho=sum(v>ln for v in vals)/len(vals); h5=sum(v>ln for v in L5)/len(L5)
    po_hist=(ho+h5)/2
    for side,price,nv,hp in (('Under',s['Under'],1-nvo,1-po_hist),('Over',s['Over'],nvo,po_hist)):
        rows.append(dict(game=f'{a}@{h}',team=key[0],player=pl,mkt=mk,side=side,line=ln,price=price,novig=round(nv,3),histp=round(hp,3),edge=round(hp-nv,3),n=len(vals),L5=L5,
                         flag=('OUT?' if pl in OUT else '')+(' QBchg' if key[0] in QBCHG else ''),core4=(mk in ('rec','pass_td'))))
df=pd.DataFrame(rows); df=df[(df.price>=-200)&(df.price<=150)]
df['shrunk']=((df.histp+df.novig)/2-df.novig).round(3)
df.to_csv('scratch/w12-sun-prop-screen.csv',index=False)
pd.set_option('display.width',230); pd.set_option('display.max_rows',100)
best=df[df.flag==''].sort_values('edge',ascending=False).groupby(['player','mkt']).head(1)
print(best.head(45)[['game','player','mkt','side','line','price','novig','histp','edge','n','L5','core4']].to_string(index=False))
print('--- with flags'); print(df[df.flag!=''].sort_values('edge',ascending=False).groupby(['player','mkt']).head(1).head(15)[['game','player','mkt','side','line','price','novig','histp','edge','L5','flag']].to_string(index=False))
