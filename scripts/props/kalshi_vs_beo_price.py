"""Compare BetOnline prop prices with Kalshi midpoints (free public API; read-only).
Usage: python3 scripts/props/kalshi_vs_beo_price.py <betonline-live-*.json> <KALSHI_GAMES comma list> <event words comma list>
e.g. ... data/generated/props/betonline-live-2026-12-25-week16.json 26DEC26CININD,26DEC26WASMIN Bengals,Vikings
Prints expected value per leg, best first. Yardage rungs are interpolated. Check the book file's capture time first."""
import sys
import json,subprocess,re,time
def g(u):
    try: return json.loads(subprocess.run(['curl','-s','--compressed','-m','25',u],capture_output=True).stdout)
    except Exception: return {}
S={'KXNFLREC':'rec','KXNFLRECYDS':'rec_yds','KXNFLRSHYDS':'rush_yds','KXNFLRSHATT':'carries','KXNFLPASSYDS':'pass_yds','KXNFLPASSTDS':'pass_td','KXNFLPASSCOMP':'pass_cmp','KXNFLPASSINT':'pass_int','KXNFLTD':'atd'}
N=lambda s:re.sub(r'[^a-z]','',s.lower().replace(' sr.','').replace('chig ','chigoziem '))
K={}
for gm in sys.argv[2].split(','):
  for s,m in S.items():
    for x in g(f'https://api.elections.kalshi.com/trade-api/v2/markets?limit=300&event_ticker={s}-{gm}').get('markets',[]):
      t=re.match(r'(.+): (\d+)\+',x.get('yes_sub_title') or '')
      b,a=float(x.get('yes_bid_dollars') or 0),float(x.get('yes_ask_dollars') or 0)
      if t and a>0 and a-b<=.08: K.setdefault((N(t[1]),m),{})[int(t[2])]=(a+b)/2
    time.sleep(.1)
def p(pl,m,line):
    L=K.get((N(pl),m));
    if not L: return None
    th=line+.5
    if th in L: return L[th]
    lo=[t for t in L if t<th]; hi=[t for t in L if t>th]
    if not lo or not hi: return None
    a,b=max(lo),min(hi); return L[a]+(L[b]-L[a])*(th-a)/(b-a)
dec=lambda o:1+(o/100 if o>0 else 100/-o)
d=json.load(open(sys.argv[1])); out=[]
for r in d['rows']:
    if r['player'] and r['market'] in S.values() and r['line'] is not None and any(k in r['game'] for k in sys.argv[3].split(',')):
        q=p(r['player'],r['market'],r['line'])
        if q is None: continue
        if r['side']=='Under': q=1-q
        out.append((q*dec(r['odds'])-1,r['player'],r['market'],r['side'],r['line'],r['odds'],round(q,3)))
out.sort(reverse=True)
for o in out[:34]: print(f"{o[0]*100:+.1f}% {o[1:]}")
print(len(out),'legs matched; positive:',sum(o[0]>0 for o in out))
