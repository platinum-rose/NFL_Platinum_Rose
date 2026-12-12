import json,sys
names=[n.lower() for n in sys.argv[1].split(',')]
d=json.load(open('data/generated/props/betonline-propsbuilder-raw-2026-12-12.json'))
def am(o): return round((o-1)*100) if o>=2 else round(-100/(o-1))
def walk(x):
    if isinstance(x,dict):
        if 'name' in x and 'markets' in x and isinstance(x['markets'],list): yield x
        for v in x.values(): yield from walk(v)
    elif isinstance(x,list):
        for v in x: yield from walk(v)
seen=set()
for p in walk(d['markets']):
    if not any(n in p['name'].lower() for n in names) or p['name'] in seen: continue
    seen.add(p['name'])
    ms=sorted(set((m['statistic']['title'],m['value'],{1:'o',3:'u'}.get(m['condition'],m['condition']),am(m['odds'])) for m in p['markets'] if m.get('isActive')))
    print('PB',p['name'],p.get('team'),'|',' ; '.join(f"{a} {c}{b} {o:+d}" for a,b,c,o in ms)[:500])
