import json,re
G={'DET':'TEN@DET','MIA':'CHI@MIA','CAR':'NO@CAR','TB':'TB@BAL','LV':'LAC@LV','CLE':'ATL@CLE','JAX':'PIT@JAX','KC':'KC@CIN'}
d={p['matchup']:p for p in json.load(open('scratch/w14-game-synthesis-queue-sides.json'))['packets']}
fl={g['game']:g for g in json.load(open('reports/intel/w14-model/fair-lines-w14-wed-ftn14.json'))['games']}
ver=[r for r in json.load(open('data/generated/master-intel/w14-expert-verified.json'))['rows'] if r.get('verdict')=='verified' and r.get('market')=='spread']
def dos(t):
    s=open(f'data/generated/team-dossiers/2026-w14/{t}.md').read().splitlines()
    st=next((l for l in s if re.match(r'^\d+-\d+-\d+ \(',l)),'')[:70]
    epa=next((l for l in s if l.startswith('EPA/play')),'')[:90]
    gl=[l for l in s[10:30] if l.startswith('|') and re.search(r'W\d|L\d|\d+-\d+',l)][-3:]
    return f"{t}: {st} | {epa} | last3: "+' / '.join(re.sub(r'\s+',' ',x)[:60] for x in gl)
for team,gm in G.items():
    p=d[gm]; f=fl[gm]; mk=p['market']; sc=mk.get('supercontest_line') or {}; an=mk.get('an_opener') or {}
    print(f"##### {team} ({gm}) SC {sc.get('favorite_abbr')} {sc.get('contest_line')} | BKR {mk['bkr_current_line_text'].split(' ',1)[1][:60]} | AN open sp {an.get('sp')} {mk.get('an_opener_label','')[-22:]}")
    print(f"  fair home {f.get('fair_line')} model {f.get('model_line')} comps {f.get('components')} sim {f.get('sim_market',{}).get('home_cover')} mean_margin {f.get('sim_market',{}).get('mean_margin')} votes {f.get('expert_votes')} dissent {f.get('dissent_flag')}")
    sp=(p.get('splits') or [{}])[0]; print(f"  splits home spread bets {sp.get('spread_home_bettors')}% money {sp.get('spread_home_money')}% (captured {str(sp.get('captured_at'))[:10]})")
    ex=[f"{r['outlet']}: {r['selection']}{' *' if r.get('best_bet') else ''}" for r in ver if r['game']==gm]
    print("  experts(verified): "+' | '.join(ex)[:500])
    for t in (p['away'],p['home']):
        print("  "+dos(t))
        inj=[f"{x['player_name']} {x['position']} {x['normalized_status']}" for x in (p['availability'].get(t,{}).get('latest_by_player') or []) if x.get('normalized_status') in ('OUT','QUESTIONABLE','DOUBTFUL','IR','INJURED_RESERVE')][:7]
        print(f"   inj {t}: "+', '.join(inj))
    w=p.get('weather') or {}; print(f"  wx {w.get('materiality')} {w.get('temp_f')}F precip {w.get('precip_prob_pct')}%/{w.get('precip_mm')}mm wind {w.get('wind_kmh')}")
