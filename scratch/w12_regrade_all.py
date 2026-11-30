"""Re-grade EVERY W12 Sunday (11/29) leg from final box JSONs and diff vs recorded status (Claude 11/29). Read-only."""
import json, importlib.util, sys
spec=importlib.util.spec_from_file_location('s','scratch/w12_settle_from_box.py')
src=open('scratch/w12_settle_from_box.py').read().split("d = json.load(open(WAGERS))")[0]
ns={}; sys.argv=['x','scratch/w12-box-1pm.json']; exec(src,ns)
box={}
for f in ['scratch/w12-box-10am.json','scratch/w12-box-10am-b.json','scratch/w12-box-1pm.json']: box.update(json.load(open(f)))
d=json.load(open('data/official-picks/user-placed-wagers-2026.json'))
for r in d:
    if str(r.get('week'))!='12': continue
    legs=[l for l in r['legs'] if l.get('game') in box]
    if not legs: continue
    tod = r.get('date')=='2026-11-29'
    rows=[]
    for l in legs:
        g=box[l['game']]
        if l.get('player') and l['player'] not in g['p'] and not any(n.split()[-1]==l['player'].split()[-1] for n in g['p']) and l.get('market') not in ('total','spread','moneyline'):
            rows.append(('NOBOX',l.get('status'),l['selection'])); continue
        st,why=ns['grade'](l,g)
        rows.append(('OK' if st==l.get('status') else 'DIFF',l.get('status'),st,l['selection'],why))
    if tod or any(x[0]=='DIFF' for x in rows):
        print('==',r['status'],r.get('result'),r['book'],r['id'][:75])
        for x in rows: print('   ',*x)
