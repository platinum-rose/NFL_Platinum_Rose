import json,re,collections,sys
R='scratch/w14-game-synthesis-queue-sides.json'
d=json.load(open(R))
fl={g['game']:g for g in json.load(open('reports/intel/w14-model/fair-lines-w14-wed-ftn14.json'))['games']}
out=[]
def num(x):
    try: return float(x)
    except: return None
for p in d['packets']:
    m=p['matchup']; a,h=p['away'],p['home']; mk=p['market']; t=mk.get('bkr_current_line_text','')
    hs=re.search(r'\b'+h+r' ([+-]\d+\.?\d*) ([+-]\d+)',t); tot=re.search(r'o(\d+\.?\d*) ([+-]\d+) \| u\S+ ([+-]\d+)',t)
    bh=num(hs.group(1)) if hs else None; btot=num(tot.group(1)) if tot else None
    f=fl.get(m,{}); fair=f.get('fair_line'); ft=f.get('fair_total')
    edge = round(bh-fair,1) if (bh is not None and fair is not None) else None  # + => home side value
    sc=mk.get('supercontest_line') or {}
    out.append(f"=== {m} {p['kickoff_pt']} | BKR: {t.split(' ',1)[1] if ' ' in t else t}")
    out.append(f"  fair(home) {fair} vs BKR {bh} -> edge {edge} ({'HOME' if edge and edge>0 else 'AWAY' if edge and edge<0 else '-'}); fair tot {ft} vs {btot}; SC {sc.get('favorite_abbr')} {sc.get('contest_line')}; votes {f.get('expert_votes')} sim_cov_h {(f.get('sim_market') or {}).get('home_cover')}")
    w=p.get('weather') or {}
    if w.get('materiality') in ('high','moderate','mod'): out.append(f"  WX {w.get('materiality')}: {w.get('temp_f')}F precip {w.get('precip_prob_pct')}%/{w.get('precip_mm')}mm wind {w.get('wind_kmh')}kmh")
    pr=p.get('power_ratings') or {}
    out.append("  PR srs "+", ".join(f"{k} {((v or {}).get('power_rating') or {}).get('srs')}({(v or {}).get('record')})" for k,v in pr.items()))
    if p.get('qb_operator_notes'): out.append("  QBnote "+json.dumps(p['qb_operator_notes'])[:200])
    sig=collections.Counter()
    for s in p.get('pick_signals') or []:
        sig[f"{s.get('team_or_market')}: {s.get('lean')}"]+=1
    for e in p.get('expert_picks_pull') or []:
        sig[f"{e.get('selection')}"]+=1
    out.append("  SIG "+" | ".join(f"{k} x{v}" if v>1 else k for k,v in sig.most_common(12)))
    yt=p.get('youtube_picks_approved') or []
    ytc=collections.Counter((y.get('pick') or y.get('selection') or y.get('lean') or '?') for y in yt)
    if yt: out.append("  YT "+" | ".join(f"{k} x{v}" for k,v in ytc.most_common(8)))
    if p.get('missing_inputs'): out.append("  MISSING "+json.dumps(p['missing_inputs'])[:200])
open('scratch/w14-sat-compact.txt','w').write("\n".join(out))
print(len(out),'lines')
