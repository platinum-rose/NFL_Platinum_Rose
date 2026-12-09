#!/usr/bin/env python3
"""Build data/pickem/odds/odds-<season>-wNN-<tag>.json from the BKR gamelines raw + BOL pregate raw captures.
Usage: python3 scripts/pickem/captures-to-odds.py --week 12 --bkr <gamelines.raw.txt> --bol <pregate.raw.txt> --base <previous odds json> --out <odds json>
Moneyline rows only (what pickem-card.mjs reads). commence_time/home/away come from --base. Proposals tooling; no network.
captured_at is always a real ISO time: --captured-at if given, else the capture's own stamp (BKR: first ISO stamp in the file;
BOL: the EVENT| header stamp of the block the line came from), else the raw file's mtime (UTC), with a note printed."""
import argparse, json, os, re
from datetime import datetime, timezone
ap=argparse.ArgumentParser(); ap.add_argument('--week',type=int,required=True); ap.add_argument('--bkr'); ap.add_argument('--bol'); ap.add_argument('--base',required=True); ap.add_argument('--out',required=True); ap.add_argument('--captured-at',default=None)
a=ap.parse_args()
base=json.load(open(a.base)); games={}
for r in base: games.setdefault(r['game_id'],{k:r[k] for k in('game_id','home_team','away_team','commence_time')})
ISO=re.compile(r'\d{4}-\d\d-\d\dT[\d:.]+(?:Z|[+-]\d\d:\d\d)')
def mtime_iso(path):
    print(f"note: no capture stamp in {path}; using file mtime")
    return datetime.fromtimestamp(os.path.getmtime(path),timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]+'Z'
alias={'LAR':'LAR','WSH':'WSH','WAS':'WSH'}
def find(away,home):
    away,home=alias.get(away,away),alias.get(home,home)
    for g in games.values():
        if {alias.get(g['away_team'],g['away_team']),alias.get(g['home_team'],g['home_team'])}=={away,home}: return g
NICK={'Cardinals':'ARI','Falcons':'ATL','Ravens':'BAL','Bills':'BUF','Panthers':'CAR','Bears':'CHI','Bengals':'CIN','Browns':'CLE','Cowboys':'DAL','Broncos':'DEN','Lions':'DET','Packers':'GB','Texans':'HOU','Colts':'IND','Jaguars':'JAX','Chiefs':'KC','Raiders':'LV','Chargers':'LAC','Rams':'LAR','Dolphins':'MIA','Vikings':'MIN','Patriots':'NE','Saints':'NO','Giants':'NYG','Jets':'NYJ','Eagles':'PHI','Steelers':'PIT','49ers':'SF','Seahawks':'SEA','Buccaneers':'TB','Titans':'TEN','Commanders':'WSH'}
out=[]; seen=set()
def add(g,book,hp,ap_,ts):
    key=(g['game_id'],book)
    if key in seen: return
    seen.add(key); out.append({**g,'book':book,'market':'moneyline','home_price':hp,'away_price':ap_,'captured_at':ts})
if a.bkr:
    txt=open(a.bkr).read(); m0=ISO.search(txt); ts=a.captured_at or (m0[0] if m0 else mtime_iso(a.bkr))
    for m in re.finditer(r'^(\w+)@(\w+) .*?\| ML \w+ ([+-]\d+) \w+ ([+-]\d+)',txt,re.M):
        g=find(m[1],m[2])
        if g: add(g,'bookmaker',int(m[4]) if alias.get(g['home_team'],g['home_team'])==alias.get(m[2],m[2]) else int(m[3]),int(m[3]) if alias.get(g['home_team'],g['home_team'])==alias.get(m[2],m[2]) else int(m[4]),ts)
if a.bol:
    L=[]; S=[]; cur=None; fallback=None
    for l in open(a.bol).read().split('\n'):
        l=l.strip()
        if not l: continue
        if l.startswith('EVENT|'):
            m0=ISO.search(l); cur=m0[0] if m0 else cur
        L.append(l); S.append(cur)
    for i,l in enumerate(L):
        if l!='Total' or i+12>=len(L): continue
        t1,ml1,t2,ml2=L[i+1],L[i+4],L[i+7],L[i+10]
        n1,n2=NICK.get(t1.split()[-1]),NICK.get(t2.split()[-1])
        if not(n1 and n2 and re.fullmatch(r'[+-]\d+',ml1) and re.fullmatch(r'[+-]\d+',ml2)): continue
        g=find(n1,n2)
        if not g: continue
        home_is_2=alias.get(g['home_team'],g['home_team'])==n2
        add(g,'betonline',int(ml2) if home_is_2 else int(ml1),int(ml1) if home_is_2 else int(ml2),a.captured_at or S[i] or fallback or (fallback:=mtime_iso(a.bol)))
json.dump(out,open(a.out,'w'),indent=1)
miss=[g['game_id'] for g in games.values() if not any(r['game_id']==g['game_id'] for r in out)]
print(f"wrote {a.out}: {len(out)} rows, {len({r['game_id'] for r in out})}/{len(games)} games; missing: {miss}")
