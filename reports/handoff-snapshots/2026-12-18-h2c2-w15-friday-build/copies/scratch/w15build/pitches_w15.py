# W15 Pitch / Pushback files from the per-game syntheses + fri3 quant refresh + coordinator overrides (Claude, Fri 12/18).
import json, re, glob
P = 'data/research-intel/proposed/games-w15/2026-w15-game-{}-sides.json'
SIMS = {r['game']: r for r in json.load(open('reports/intel/w15-model/margin-sims-w15-fri3.json'))['runs'] if 'type' not in r}
TSIMS = {r['game']: r for r in json.load(open('reports/intel/w15-model/margin-sims-w15-fri3.json'))['runs'] if 'type' in r}
WX = {r['game']: r for r in json.load(open('data/research-intel/review/2026-w15-weather-venue.json'))['rows']}
exec(open('scratch/w15build/w15_overrides_text.py', encoding='utf-8').read())
SRC = lambda gid: {'1': f"reports/intel/games/2026-w15-game-{gid.replace('@','_at_')}-sides.md (per-game synthesis, Fri 12/18 ~6:20 PM PT) + data/research-intel/proposed/games-w15/2026-w15-game-{gid.replace('@','_at_')}-sides.json",
                   '2': 'reports/intel/w15-model/fair-lines-w15-fri3.json (DK 17:50 + BKR 12/18 18:09; stale SEA Darnold ADJ removed)',
                   '3': 'data/research-intel/review/2026-w15-weather-venue.json (Open-Meteo, Windows curl, 2026-12-19T02:56Z)',
                   '4': 'reports/intel/w15-model/margin-sims-w15-fri3.json (scripts/intel/margin-simulator.mjs)',
                   '5': 'scratch/w15-qb-confirmations-1218.md (ESPN 12/18 15:28 PT + PFT/Rotowire) and the Friday team injury reports cited in the synthesis'}
def clean(t): return re.sub(r'\s*\[[^\]]*\]', '', str(t)).strip().rstrip('.;,') + '.'
def ref(t):
    t = t.lower(); r = []
    if re.search(r'fair|model|fri[23]|edge', t): r.append(2)
    if re.search(r'wind|gust|weather|km/h', t): r.append(3)
    if re.search(r'qb|lawrence|ewers|devito|morton|brissett|rudolph|darnold|milton|out\b|questionable|injur', t): r.append(5)
    return r or [1]
def rec(gid, mk): 
    d = json.load(open(P.format(gid.replace('@', '_at_'))))
    return d, next(x for x in d['recommendations'] if x['market'] in mk)
NOSC = re.compile(r'(?i)\b(under|over|total|prop|ml|moneyline|td|yards)\b')
def entry(gid, mk, pick, extra_pitch=(), extra_push=(), sc=False, sim_line=None, flip=False):
    d, r = rec(gid, mk)
    syn = [x for x in r.get('reasons') or [] if not re.search(r'NOT used', x)]
    reasons = list(extra_pitch) + ([] if flip else syn)
    if flip: extra_push = list(extra_push) + ['Synthesis case for the other side: ' + clean(x) for x in syn[:3]]
    if sc: reasons = [x for x in reasons if not NOSC.search(clean(x))]
    pitch = [dict(text=clean(x), ref=ref(x)) for x in reasons[:5]]
    if sim_line: pitch.append(dict(text=sim_line, ref=[4, 2]))
    cc = [s.strip() for s in re.split(r'(?<=[.;])\s+', str(r.get('counter_case') or '')) if s.strip()]
    push = list(extra_push) + cc
    if sc: push = [x for x in push if not NOSC.search(x)]
    push = [dict(text=clean(x), ref=ref(x)) for x in push[:4]]
    pt = r.get('playable_to')
    if pt and not sc: push.append(dict(text='Price sensitivity: ' + clean(pt), ref=[1]))
    amb = [a for a in d.get('ambiguities') or [] if not (sc and NOSC.search(a))][:1]
    push += [dict(text='Open question: ' + clean(a), ref=[1]) for a in amb]
    return dict(game=gid, pick=pick, pitch=pitch, pushback=push, sources=SRC(gid))
def ssim(gid, team, line, which):
    s = SIMS[gid]; k = which + '_adjusted'; home = gid.split('@')[1]
    p = s[k]['home_cover'] if team == home else s[k]['away_cover']; push = s[k]['side_push']
    return f"Simulator at the {'Bookmaker' if which == 'bkr' else 'contest'} number {team} {line:+g}, centred on the fri3 fair line: {100*p:.1f}% cover" + (f" ({100*push:.1f}% push)" if push > 0.01 else '') + '; raw, before any shrink toward 50%.'
def tsim(gid, line):
    w = WX[gid]; return f"Kickoff forecast {w['wind_kmh']} km/h sustained, gusts {w['gust_kmh']} km/h, {w['temp_f']}F (materiality {w['materiality']}); Bookmaker Under {line:g}."
M = {}
M['JAX@HOU|Side'] = entry('JAX@HOU', ('spread',), 'JAX +4 (-106)', sim_line=ssim('JAX@HOU', 'JAX', 4, 'bkr'))
M['SEA@PHI|Side'] = entry('SEA@PHI', ('spread',), 'SEA -11 (-107)', extra_pitch=[OV['SEA']], extra_push=['The synthesis itself flagged SEA -11 as only borderline PLAY territory if the Darnold carry was stale; the edge is 2.1 and model-only, it is a LEAN at -11.5', 'PHI has played three of its last four as one-score games and a 39 total makes an 11-point margin about 28% of expected points'], sim_line=ssim('SEA@PHI', 'SEA', -11, 'bkr'))
for gid, ln, px in (('CHI@BUF', 56.5, -108), ('BAL@PIT', 39, -103), ('MIA@GB', 42.5, -113), ('NE@KC', 37, -104), ('CIN@CAR', 56, -116)):
    ex = [OV[gid]] if gid in OV else []
    M[f'{gid}|Total'] = entry(gid, ('total',), f'Under {ln:g} ({px:+d})', extra_pitch=ex + [tsim(gid, ln)], extra_push=(['Thin: the synthesis fair total is 55.5 (0.5-pt edge) and 16.9 km/h barely clears the gate; a calmer Sunday forecast drops it to a LEAN'] if gid == 'CIN@CAR' else []))
json.dump(dict(schema='master_pitch_v1', season=2026, week=15, as_of='2026-12-18T19:45:00-08:00',
               method='Friday build from the 30 per-game synthesis passes (Claude). Platinum Rose = synthesis PLAY (S14 side edge 2+ vs BKR; S22 Under with wind 15+ km/h) plus coordinator overrides: SEA -11 via fri3 fair lines (stale Darnold ADJ removed) and CIN@CAR Under via the refreshed wind forecast. Pitch items come from the synthesis reasons; Pushback from its counter-case and ambiguities.',
               picks=M), open('reports/intel/master-pitches-2026-w15.json', 'w', encoding='utf-8'), indent=1)
S = {}
for team, gid, line, alt in (('IND', 'IND@TEN', 1.5, False), ('DET', 'DET@MIN', 4.5, False), ('JAX', 'JAX@HOU', 3.5, False), ('KC', 'NE@KC', -10.5, False), ('CLE', 'CLE@NYG', 3, False), ('SEA', 'SEA@PHI', -11.5, True), ('TB', 'NO@TB', -6.5, True)):
    ex = {'IND': ['The contest posted TEN -1.5 while Bookmaker now has TEN +1: the market moved 2.5 points toward Indianapolis after the contest lines were set, and the fri3 fair line is TEN +1.1, so IND +1.5 at the contest number carries about 2.6 points of edge, the largest on the board'],
          'DET': ['fri3 fair line MIN -2.4 against the contest MIN -4.5 is a 2.1-point edge; the DET@MIN synthesis is more cautious (1.25 points after OL and Gibbs adjustments), so this is a secondary pick'],
          'JAX': ['fri3 fair line HOU -1.6 against the contest HOU -3.5 is 1.9 points of edge; the synthesis grades JAX +4 a PLAY at Bookmaker and +3.5 a LEAN'],
          'KC': ['fri3 fair line KC -12.2 against the contest KC -10.5 is 1.7 points; if NE starts backup Behren Morton the synthesis view moves to PLAY territory at -11.5'],
          'CLE': ['The CLE@NYG synthesis fair line NYG -1.3 against the contest NYG -3 is 1.7 points, and 3 is a key number'],
          'SEA': [OV['SEA']], 'TB': ['fri3 fair line TB -7.9 against the contest TB -6.5 is 1.4 points with Bucky Irving OUT already in the price']}[team]
    sim = ssim(gid, team, line, 'sc')
    e = entry(gid, ('spread',), f'{team} {line:+g}', extra_pitch=ex, sc=True, sim_line=sim, flip=(team == 'IND'))
    if team == 'IND': e['pushback'].insert(0, dict(text='The IND@TEN synthesis leans TEN +1 at Bookmaker (fair TEN +0.8): the IND edge exists only because the contest number is stale, not because the model likes Indianapolis to win by much.', ref=[1, 2]))
    if team == 'KC': e['pushback'].insert(0, dict(text='NE QB is unresolved until Monday (DeVito Questionable); heavy wind (38 km/h, gusts 73) compresses scoring, which makes a double-digit margin harder to cover.', ref=[5, 3]))
    e['alternate'] = alt
    S[team] = e
json.dump(dict(schema='supercontest_pitch_v1', season=2026, week=15, as_of='2026-12-18T19:45:00-08:00',
               method='Dashboard AI five (spread only, contest lines from data/supercontest/week-15-lines.json): IND +1.5, DET +4.5, JAX +3.5, KC -10.5, CLE +3; alternates SEA -11.5, TB -6.5. Ranked by fri3 fair-line edge vs the contest line, confirmed against each game synthesis; Pitch from synthesis reasons (spread-only filter), Pushback from counter-cases.',
               picks=S), open('reports/intel/supercontest-pitches-2026-w15.json', 'w', encoding='utf-8'), indent=1)
print(len(M), len(S)); print(json.dumps(S['IND'])[:900])
