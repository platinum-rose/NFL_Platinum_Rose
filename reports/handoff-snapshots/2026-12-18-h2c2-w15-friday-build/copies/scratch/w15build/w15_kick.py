# W15 kicking pass (Claude, Fri 12/18 ~8 PM PT, Andy asked). Judgment reads, no calibrated kicker model: Poisson field goals made with
# lambda 3.4 per game (about 1.7 per team) as the baseline, adjusted for wind/cold and offense; raw probability shrunk halfway to the no-vig price.
# Only executable markets captured Friday: BetOnline game/team FG totals (SEA@PHI, CHI@BUF). Bookmaker FG specials (FG by quarter, 1st FG, longest FG) = PASS.
import math as _m
def _pois_le(lam, k): return sum(_m.exp(-lam) * lam ** i / _m.factorial(i) for i in range(k + 1))
def _nv(a, b): return imp(a) / (imp(a) + imp(b))
def _kpick(gid, line, under_px, over_px, lam, why, against, alt):
    raw = _pois_le(lam, int(line)); nv = _nv(under_px, over_px); sh = (raw + nv) / 2; edge = sh - nv
    call = f'{gid.replace("@", " @ ")} game Under {line:g} field goals made'
    ev = [dict(family='Kicking pass', direction='for', detail=why),
          dict(family='Math', direction='for', detail=f'Poisson lambda {lam:g} gives {100*raw:.1f}% for {int(line)} or fewer made; no-vig Under {100*nv:.1f}%; shrunk {100*sh:.1f}% (edge {100*edge:+.1f} pts, LEAN below the 4-pt PLAY bar). {alt}'),
          dict(family='Counter-case', direction='against', detail=against)]
    gp[gid]['picks'].append(dict(game=gid, player=f'{gid.replace("@", " @ ")} game', team='', market='fg_made', category='Kicking', label='field goals made', side='Under', line=line,
        call=call, best=dict(book='BetOnline', price=under_px, at='Fri 5:48 PM PT', fresh=True), books=[f'BetOnline {call} ({under_px:+d})'], implied=imp(under_px), no_vig=round(nv, 4),
        tier='Lean', n_for=2, n_against=1, strength=round(edge, 4), conditions=['Kicking legs are judgment reads (no kicker model); re-check the wind before placing'], evidence=ev, synthesis_tier='LEAN'))
    return edge
KICK = {}
KICK['CHI@BUF'] = _kpick('CHI@BUF', 3.5, -150, 120, 3.0,
    'Wind 17.4 km/h sustained with 44 km/h gusts and about 27F at kickoff (Open-Meteo Fri 6:56 PM): long attempts get shorter and rarer and coaches go for it on fourth down, so fewer field goals are made than in a normal game.',
    'A low-scoring, stalled-drive game can produce more short field goals, and both kickers are familiar with cold weather.',
    'Correlated alternative: Bears team Under 1.5 FG made -105 at BetOnline (use one, not both).')
KICK['SEA@PHI'] = _kpick('SEA@PHI', 3.5, -145, 115, 3.1,
    'Philadelphia scores only 1.38 points per home drive and rarely reaches field-goal range against the No. 3 defense; Seattle converts its red-zone trips into touchdowns. Wind is low (7.6 km/h), so this rests on drive quality, not weather.',
    'A 39 total is low: if Seattle stalls in the red zone, three or four field goals is a realistic outcome.',
    'Philadelphia team Under 1.5 FG made is -170 at BetOnline: same read, price too heavy for parlays.')
