"""M2 step 3: win probability for every remaining 2026 REG game, with its source recorded.
Model = the team's own W13 fair-line model (reports/intel/w13-model/fair_lines_w13.py: 0.40*SRS + 0.40*FTN EPA/play (OLS pts)
+ 0.20*net YPP (OLS pts) + HFA 1.5 + QB/injury ADJ), executed here up to its market-loading line so the ratings are identical.
Per game:  market (DraftKings via ESPN scoreboard, fetched in m2_fetch_espn.py) exists -> fair = market + 0.50*(model - market)
           (the team's standing 50% shrink, per fair-line-backtest-2026.md);  no market (W15-18) -> fair = model.
P(home win) = Phi(fair_home_margin / 13.5). ADJ overrides from ESPN injuries feed 12/3 PM PT are listed in ADJ_OVERRIDE.
Run from repo root. Out: reports/futures/endgame-2026/m2/game-probs.json"""
import os, json, math, sys
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026')
src = open(os.path.join(R, 'reports/intel/w13-model/fair_lines_w13.py'), encoding='utf-8').read()
ns = {'__file__': os.path.join(R, 'reports/intel/w13-model/fair_lines_w13.py')}
exec(compile(src[:src.index('MKT_P =')], 'fair_lines_w13.py(head)', 'exec'), ns)
SIGMA, HFA, SHRINK = 13.5, ns['HFA'], ns['SHRINK']
ADJ = {t: v[0] for t, v in ns['ADJ'].items()}
ADJ_OVERRIDE = {'LAC': (-0.3, "ESPN injuries 12/3: Herbert (concussion) FULL practice Thu -> use the W13 model's 'Herbert plays' scenario (-0.3)")}
for t, (v, why) in ADJ_OVERRIDE.items(): ADJ[t] = v
WATCH = ['LAR: Stafford (shoulder) questionable after TNF 12/3 (McVay expects him to play) - no extra ADJ applied',
         'SF: Purdy limited Thu 12/3 - W13 50/50 blend (-3.0) kept', 'NYG: Jameis Winston (hamstring) limited Thu - no ADJ',
         'BAL: Lamar Jackson IR (Brissett) - BAL was on bye W13, no W13 ADJ exists; ratings include Brissett starts already',
         'ADJ (injury/QB) values are the 12/2-3 W13 set held constant for W14-18; re-run weekly as statuses change.']
power = {t: ns['W_SRS'] * ns['srs'][t] + ns['W_DVOA'] * ns['K_DVOA'] * ns['dvoa'][t] + ns['W_YPP'] * ns['K_YPP'] * ns['net_ypp'][t] + ADJ.get(t, 0.0) for t in ns['srs']}
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
fx = {'WSH': 'WAS', 'LA': 'LAR'}
games = json.load(open(os.path.join(H, 'm2/games-2026.json')))['games']
mkt = {}
for wk in range(13, 19):
    for e in json.load(open(os.path.join(H, f'm2/raw/scoreboard-w{wk:02d}.json')))['events']:
        c = e['competitions'][0]; o = (c.get('odds') or [None])[0]
        t = {x['homeAway']: fx.get(x['team']['abbreviation'], x['team']['abbreviation']) for x in c['competitors']}
        if o and o.get('spread') is not None:
            mkt[(wk, t['away'], t['home'])] = (-float(o['spread']), o.get('overUnder'), f"{o.get('provider', {}).get('name')} via ESPN scoreboard: {o.get('details')}")
out = []
for g in games:
    if g['completed']: continue
    a, h, wk = g['away'], g['home'], g['week']
    model = power[h] - power[a] + (0 if g['neutral'] else HFA)
    m = mkt.get((wk, a, h))
    if m:
        fair = m[0] + SHRINK * (model - m[0]); srcs = f'fair-line model (W13 ratings) shrunk 50% to market [{m[2]}]'
    else:
        fair = model; srcs = 'fair-line model only (W13 ratings + ADJ; no market line posted yet)'
    out.append(dict(week=wk, away=a, home=h, kickoff_utc=g['kickoff_utc'], market_home_margin=m[0] if m else None, market_total=m[1] if m else None,
                    model_home_margin=round(model, 2), fair_home_margin=round(fair, 2), p_home=round(Phi(fair / SIGMA), 4), source=srcs))
meta = dict(generated_from='reports/futures/endgame-2026/scripts/m2_probs.py', sigma=SIGMA, hfa=HFA, shrink=SHRINK, ftn=ns['FTN_NOTE'],
            team_weeks_through=ns['WEEKS'], adj=ADJ, adj_override={k: v[1] for k, v in ADJ_OVERRIDE.items()}, watch=WATCH,
            power={t: round(v, 2) for t, v in sorted(power.items(), key=lambda x: -x[1])})
json.dump(dict(meta=meta, games=out), open(os.path.join(H, 'm2/game-probs.json'), 'w'), indent=1)
print(len(out), 'games;', sum(1 for x in out if x['market_home_margin'] is not None), 'with market')
for x in out[:28]: print(x['week'], f"{x['away']}@{x['home']}", x['market_home_margin'], x['model_home_margin'], x['fair_home_margin'], x['p_home'])
print({k: v for k, v in list(meta['power'].items())})
