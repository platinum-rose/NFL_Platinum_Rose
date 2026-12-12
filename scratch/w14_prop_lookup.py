import json,sys,collections
names=[n.lower() for n in sys.argv[1].split(',')]
mk=sys.argv[2].lower() if len(sys.argv)>2 else ''
def load(f):
    d=json.load(open(f)); return d['rows'] if isinstance(d,dict) and 'rows' in d else (d if isinstance(d,list) else [])
out=collections.defaultdict(list)
for book,f in [('BEO','data/generated/props/betonline-live-2026-12-12-week14.json'),('BKR','data/generated/props/bookmaker-live-2026-12-12-week14.json')]:
    for r in load(f):
        p=(r.get('player') or '').lower()
        if not p: continue
        if any(n in p for n in names):
            m=f"{r.get('market')}/{r.get('bet')}"
            if mk and mk not in m.lower() and mk not in (r.get('marketTitle') or '').lower(): continue
            out[(r.get('player'),book)].append(f"{r.get('market')}:{r.get('side') or ''} {r.get('line')} {r.get('odds')}")
for k,v in sorted(out.items()):
    print(k[1],k[0],'|',' ; '.join(sorted(set(v)))[:600])
