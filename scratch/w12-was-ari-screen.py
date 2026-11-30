# W12 WAS@ARI BEO prop screen vs 2026 PBP (Claude 11/29 1:15 PM)
import json, collections, pandas as pd
use=['week','season_type','posteam','complete_pass','receiver_player_name','receiving_yards','rusher_player_name','rushing_yards','rush_attempt','passer_player_name','pass_attempt','passing_yards','pass_touchdown','sack','two_point_attempt']
d=pd.read_csv('data/nflverse/2026/play_by_play_2026.csv.gz',usecols=lambda c:c in use,low_memory=False); d=d[(d.season_type=='REG')&(d.posteam.isin(['WAS','ARI']))&(d.two_point_attempt!=1)]
S=collections.defaultdict(lambda: collections.defaultdict(lambda: collections.Counter()))
for r in d.itertuples():
    w=r.week
    if isinstance(r.receiver_player_name,str) and r.pass_attempt==1:
        S[r.receiver_player_name][w]['tgt']+=1
        if r.complete_pass==1: S[r.receiver_player_name][w]['rec']+=1; S[r.receiver_player_name][w]['rec_yds']+=r.receiving_yards or 0
    if isinstance(r.rusher_player_name,str) and r.rush_attempt==1:
        S[r.rusher_player_name][w]['carries']+=1; S[r.rusher_player_name][w]['rush_yds']+=r.rushing_yards or 0
    if isinstance(r.passer_player_name,str) and r.pass_attempt==1 and r.sack!=1:
        S[r.passer_player_name][w]['pass_att']+=1; S[r.passer_player_name][w]['pass_cmp']+=int(r.complete_pass==1); S[r.passer_player_name][w]['pass_yds']+=r.passing_yards or 0; S[r.passer_player_name][w]['pass_td']+=int(r.pass_touchdown==1)
def key(full):
    p=full.replace('.','').split(); 
    for k in S:
        kp=k.replace('.','').split('.')
        if k.split('.')[-1].strip()==p[-1] or k.endswith(p[-1]) and k[0]==p[0][0]: return k
rows=json.load(open('data/generated/props/betonline-live-2026-11-29-commanders-at-cardinals.json'))['rows']
out=[]
for r in rows:
    m=r['market']; pl=r.get('player')
    if not pl or m not in ('rec','rec_yds','rush_yds','carries','pass_yds','pass_cmp','pass_td','pass_att'): continue
    k=key(pl)
    if not k: continue
    wk=sorted(S[k]); vals=[S[k][w][m] for w in wk]
    if len(vals)<3: continue
    side=(r.get('side') or r.get('selection') or ''); over='Over' in side or 'over' in side.lower() or '+' in str(r.get('selection',''))
    ln=r.get('line'); am=r.get('odds')
    if ln is None or am is None: continue
    hit=sum((v>ln) if over else (v<ln) for v in vals)/len(vals)
    imp=100/(am+100) if am>0 else -am/(-am+100)
    out.append((round(hit-imp,3),pl,m,('O' if over else 'U'),ln,am,round(imp,2),round(hit,2),len(vals),vals[-5:]))
for o in sorted(out,reverse=True)[:30]: print(o)
