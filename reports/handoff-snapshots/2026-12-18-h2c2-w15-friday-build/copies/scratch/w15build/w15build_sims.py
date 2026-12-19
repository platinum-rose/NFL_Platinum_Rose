import json, subprocess, datetime
F = {g['game']: g for g in json.load(open('reports/intel/w15-model/fair-lines-w15-fri3.json'))['games']}
def sim(hl, tot, madj=0.0, tadj=0.0):
    o = subprocess.run(['node', 'scripts/intel/margin-simulator.mjs', '--home-line', str(hl), '--total', str(tot), '--margin-adj', f'{madj:.2f}', '--total-adj', f'{tadj:.2f}'], capture_output=True, text=True, check=True).stdout
    d = json.loads(o); return {k: round(d[k], 4) for k in ('home_cover', 'away_cover', 'side_push', 'over', 'under', 'total_push', 'home_win')}
out = {'generated_at': datetime.datetime.utcnow().isoformat() + 'Z', 'source': 'fair-lines-w15-fri3.json (SEA Darnold ADJ removed)', 'note': 'margin_adj = BKR(or SC) home line - fair home line (home-positive); totals at BKR with total_adj = fair_total - BKR (model total is NOT a reason, S22)', 'runs': []}
side = ['JAX@HOU', 'SEA@PHI', 'DET@MIN', 'NE@KC', 'IND@TEN', 'CLE@NYG', 'DAL@LAR', 'NO@TB']
for g in side:
    f = F[g]; bk = f['bkr_home_line']; sc = f['sc_home_line']; tot = f['bkr_total']
    r = {'game': g, 'fair_home': f['fair_line'], 'bkr_home': bk, 'sc_home': sc,
         'bkr_baseline': sim(bk, tot), 'bkr_adjusted': sim(bk, tot, bk - f['fair_line']),
         'sc_baseline': sim(sc, tot), 'sc_adjusted': sim(sc, tot, sc - f['fair_line'])}
    out['runs'].append(r)
for g in ['BAL@PIT', 'CHI@BUF', 'MIA@GB', 'NE@KC']:
    f = F[g]; r = {'game': g, 'type': 'total', 'bkr_total': f['bkr_total'], 'fair_total': f['fair_total'],
                   'baseline': sim(f['bkr_home_line'], f['bkr_total']), 'model_adj': sim(f['bkr_home_line'], f['bkr_total'], 0, f['fair_total'] - f['bkr_total'])}
    out['runs'].append(r)
json.dump(out, open('reports/intel/w15-model/margin-sims-w15-fri3.json', 'w'), indent=1)
for r in out['runs']:
    if 'type' in r: print(r['game'], 'TOT', r['bkr_total'], 'fair', r['fair_total'], 'under base', r['baseline']['under'], 'model', r['model_adj']['under'])
    else: print(r['game'], 'fair', r['fair_home'], '| BKR', r['bkr_home'], 'home/away adj', r['bkr_adjusted']['home_cover'], r['bkr_adjusted']['away_cover'], '| SC', r['sc_home'], 'adj', r['sc_adjusted']['home_cover'], r['sc_adjusted']['away_cover'], 'push', r['sc_adjusted']['side_push'])
