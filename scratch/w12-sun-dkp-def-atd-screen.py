# W12 Sun afternoon DKP screen (Claude 11/29 ~10:05 AM): ATD, QB (pass TD/INT), DEF (sacks, tackles) vs PBP hit rates thru W11.
import json, collections, pandas as pd
use=['week','season_type','posteam','defteam','pass_attempt','interception','pass_touchdown','passer_player_name','td_player_name','td_team','sack_player_name','half_sack_1_player_name','half_sack_2_player_name',
     'solo_tackle_1_player_name','solo_tackle_2_player_name','solo_tackle_1_team','solo_tackle_2_team','assist_tackle_1_player_name','assist_tackle_2_player_name','assist_tackle_3_player_name','assist_tackle_4_player_name',
     'assist_tackle_1_team','assist_tackle_2_team','assist_tackle_3_team','assist_tackle_4_team','tackle_with_assist_1_player_name','tackle_with_assist_2_player_name','tackle_with_assist_1_team','tackle_with_assist_2_team','two_point_attempt','receiver_player_name','rusher_player_name']
d=pd.read_csv('data/nflverse/2026/play_by_play_2026.csv.gz',usecols=lambda c:c in use,low_memory=False); d=d[d.season_type=='REG']
S=collections.defaultdict(lambda: collections.defaultdict(collections.Counter)); played=collections.defaultdict(set)
def add(t,n,w,k,v=1):
    if isinstance(n,str) and isinstance(t,str): S[(t,n)][w][k]+=v; played[(t,n)].add(w)
for r in d.itertuples():
    w=r.week
    for c in ('receiver_player_name','rusher_player_name','passer_player_name'):
        n=getattr(r,c)
        if isinstance(n,str) and isinstance(r.posteam,str): played[(r.posteam,n)].add(w); S[(r.posteam,n)][w]['app']+=0
    if r.pass_attempt==1 and isinstance(r.passer_player_name,str):
        add(r.posteam,r.passer_player_name,w,'att',1)
        if r.interception==1: add(r.posteam,r.passer_player_name,w,'pass_int')
        if r.pass_touchdown==1: add(r.posteam,r.passer_player_name,w,'pass_td')
    if isinstance(r.td_player_name,str) and r.two_point_attempt!=1: add(r.td_team,r.td_player_name,w,'td')
    if isinstance(r.sack_player_name,str): add(r.defteam,r.sack_player_name,w,'sacks',1)
    for c in ('half_sack_1_player_name','half_sack_2_player_name'): add(r.defteam,getattr(r,c),w,'sacks',0.5)
    for i in (1,2):
        add(getattr(r,f'solo_tackle_{i}_team'),getattr(r,f'solo_tackle_{i}_player_name'),w,'tackles'); add(getattr(r,f'solo_tackle_{i}_team'),getattr(r,f'solo_tackle_{i}_player_name'),w,'tackles_assists')
        add(getattr(r,f'tackle_with_assist_{i}_team'),getattr(r,f'tackle_with_assist_{i}_player_name'),w,'tackles_assists')
    for i in (1,2,3,4): add(getattr(r,f'assist_tackle_{i}_team'),getattr(r,f'assist_tackle_{i}_player_name'),w,'tackles_assists')
# also count offensive games played via any appearance: use team weeks the player appears
def abbr(full):
    p=full.replace('.','').split(); return p[0][0]+'.'+' '.join(p[1:]) if len(p)>1 else full
av=json.load(open('data/player-availability/latest.json'))
OUT={e['player_name'] for e in av['events'] if e.get('normalized_status') in ('OUT','IR','DOUBTFUL') and e.get('published_at','')>='2026-11-20'}
rows=[]
for g in ['ne-at-lac','sea-at-sf','lv-at-cle','was-at-ari']:
    for r in json.load(open(f'data/generated/props/draftkings-predictions-feed-2026-11-28-{g}.json'))['rows']:
        m=r['market']; pl=r.get('player'); am=r.get('american')
        if m not in ('atd_1_plus','pass_int','pass_td','sacks','tackles','tackles_assists') or not pl or am is None: continue
        if m=='atd_1_plus':
            if r.get('side')!='Yes': continue
            thr,stat,lab=1,'td','ATD'
        elif m=='sacks':
            if r.get('label')!='0.5+': continue
            thr,stat,lab=0.5,'sacks','0.5+ sack'
        elif r.get('kind')=='milestone': thr,stat,lab=r['milestone'],m,r['label']
        elif r.get('kind')=='ou': thr,stat,lab=(r['line']+0.5 if r['side']=='Over' else None),m,f"{r['side']} {r['line']}"
        else: continue
        key=(r['team'],abbr(pl)); gl=S.get(key)
        if not gl: rows.append(dict(g=g,player=pl,team=r['team'],mkt=m,label=lab,am=am,imp=int(r['pct'].rstrip('%'))/100,n=0,hist=None,edge=None,L5=None,flag='no history'+(' OUT?' if pl in OUT else ''))); continue
        wk=sorted(played[key]); vals=[gl[w][stat] for w in wk]
        if thr is None: hit=[v<=r['line'] for v in vals]
        else: hit=[v>=thr for v in vals]
        L5=vals[-5:]; hp=(sum(hit)/len(hit)+sum(hit[-5:])/len(hit[-5:]))/2; imp=int(r['pct'].rstrip('%'))/100
        rows.append(dict(g=g,player=pl,team=r['team'],mkt=m,label=lab,am=am,imp=imp,n=len(vals),hist=round(hp,3),edge=round(hp-imp,3),L5=L5,flag=('OUT?' if pl in OUT else '')))
df=pd.DataFrame(rows); df.to_csv('scratch/w12-sun-dkp-def-atd-screen.csv',index=False)
pd.set_option('display.width',230); pd.set_option('display.max_rows',120)
ok=df[(df.n>=5)&(df.flag=='')&(df.am.between(-250,400))]
for m in ('atd_1_plus','pass_int','pass_td','sacks','tackles','tackles_assists'):
    x=ok[ok.mkt==m].sort_values('edge',ascending=False).groupby('player').head(1).head(8)
    print('==',m); print(x[['g','player','team','label','am','imp','hist','edge','n','L5']].to_string(index=False))
print('== QB rows'); print(df[df.mkt.isin(['pass_int','pass_td'])&df.player.str.contains('Uiagalelei|Jones|DeVito|Mendoza|Darnold|Watson')][['g','player','label','am','imp','n','hist','L5']].to_string(index=False))
