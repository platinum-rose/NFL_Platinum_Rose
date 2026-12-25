"""Super Bowl payout matrix for the futures portfolio, Week 16 build (Sun 2026-12-20, after the W15 Sunday games). Read-only.
Copied from futures_matrix_w12.py. Matchup tickets pay when both teams reach the Super Bowl, whoever wins (per the ledger notes).
Changes from W12:
  - Prices: PRICES=kalshi (default) = Kalshi conference/SB mids pulled 12/20 ~6:15 PM PT, vig removed (data/futures-imports/kalshi/kalshi-futures-2026-12-20.json).
    BetOnline's SB/conference/exacta boards were off the site during Sunday's games, so the newest BEO file is betonline-2026-12-15.json (pre-W15).
    Run PRICES=beo to see the matrix on that file (reference only).
  - Kalshi positions (DET SB, BUF/CHI matchup) are now in the ledger and are included.
  - Regular-season tickets (BUF O10.5 wins: won; GB make playoffs) are reported separately, not inside the SB cells.
Usage (repo root): python3 reports/bets/futures_matrix_w16.py   -> reports/bets/futures-matrix-w16-2026-12-20.json"""
import json, collections, os, glob
KF = os.environ.get('KALSHI_FILE') or sorted(glob.glob('data/futures-imports/kalshi/kalshi-futures-2026-12-*.json'))[-1]; DAY = KF[-15:-5]   # newest Kalshi snapshot
SRC = os.environ.get('PRICES', 'kalshi')
d = json.load(open('data/futures-imports/andy-portfolio-ledger-2026.json'))
K = {'ARI': 'Arizona Cardinals', 'ATL': 'Atlanta Falcons', 'BAL': 'Baltimore Ravens', 'BUF': 'Buffalo Bills', 'CAR': 'Carolina Panthers', 'CHI': 'Chicago Bears',
     'CIN': 'Cincinnati Bengals', 'CLE': 'Cleveland Browns', 'DAL': 'Dallas Cowboys', 'DEN': 'Denver Broncos', 'DET': 'Detroit Lions', 'GB': 'Green Bay Packers',
     'HOU': 'Houston Texans', 'IND': 'Indianapolis Colts', 'JAC': 'Jacksonville Jaguars', 'KC': 'Kansas City Chiefs', 'LV': 'Las Vegas Raiders', 'LAC': 'Los Angeles Chargers',
     'LAR': 'Los Angeles Rams', 'MIA': 'Miami Dolphins', 'MIN': 'Minnesota Vikings', 'NE': 'New England Patriots', 'NO': 'New Orleans Saints', 'NYG': 'New York Giants',
     'NYJ': 'New York Jets', 'PHI': 'Philadelphia Eagles', 'PIT': 'Pittsburgh Steelers', 'SF': 'San Francisco 49ers', 'SEA': 'Seattle Seahawks', 'TB': 'Tampa Bay Buccaneers',
     'TEN': 'Tennessee Titans', 'WAS': 'Washington Commanders'}
AB = {v: ('JAX' if k == 'JAC' else k) for k, v in K.items()}
if SRC == 'kalshi':
    E = json.load(open(KF))['events']
    def dv(ev):
        mid = {K[t]: (q['bid'] + q['ask']) / 2 for t, q in E[ev].items() if q['status'] == 'active' and q['ask'] < 99}
        # a 0/1c quote is a tick floor, not a 0.5% price: count it at 0.1c
        mid = {t: (v if v > 0.5 else 0.1) for t, v in mid.items()}; z = sum(mid.values()); return {t: v / z for t, v in mid.items()}
    A, N, S = dv('KXNFLAFCCHAMP-27'), dv('KXNFLNFCCHAMP-27'), dv('KXSB-27')
else:
    rows = json.load(open('data/futures-imports/betonline-2026-12-15.json')); rows = rows if isinstance(rows, list) else next(v for v in rows.values() if isinstance(v, list))
    imp = lambda o: 100 / (o + 100) if o > 0 else -o / (-o + 100); M = {}
    for r in rows: M.setdefault(r['market_type'], {})[r['team']] = r['odds']
    def dv(m): z = sum(imp(o) for o in M[m].values()); return {t: imp(o) / z for t, o in M[m].items()}
    A, N, S = dv('conference_afc'), dv('conference_nfc'), dv('superbowl')
s = {t: min(0.95, S[t] / C[t]) for C in (A, N) for t in C if t in S}      # P(win SB | reach SB)
for C in (A, N):
    for t in C: s.setdefault(t, 0.35)
    # SB price sitting on the 0/1c tick floor says nothing about P(win SB | reach SB): use 0.35 (underdog) instead of the ratio. Matters for GB only.
    for t in C:
        if SRC == 'kalshi' and E['KXSB-27'][{v: k for k, v in K.items()}[t]]['bid'] == 0: s[t] = 0.35
def book(extra=()):
    stake = 0; win = collections.Counter(); mu = collections.Counter()
    for p in d['positions']:
        if p.get('status') != 'open': continue
        if p['market'] == 'superbowl':
            for t in p['tickets']: stake += t['stake_usd']; win[p['selection']] += t['stake_usd'] + t['to_win_usd']
        elif p['market'] == 'superbowl_matchup':
            stake += p['stake_usd']; mu[frozenset(x.strip() for x in p['selection'].split(' vs '))] += p['stake_usd'] + p['to_win_usd']
    for kind, sel, amt, odds in extra:
        stake += amt; ret = amt * (1 + odds / 100)
        if kind == 'sb': win[sel] += ret
        else: mu[frozenset(sel)] += ret
    return stake, win, mu
def evaluate(extra=()):
    stake, win, mu = book(extra); EV = 0; lose = 0; cells = []
    for a, pa in A.items():
        for n, pn in N.items():
            h = s[a] * (1 - s[n]) / (s[a] * (1 - s[n]) + s[n] * (1 - s[a])); pm = pa * pn
            for w, pw in ((a, h), (n, 1 - h)):
                net = win.get(w, 0) + mu.get(frozenset((a, n)), 0) - stake; P = pm * pw
                EV += P * net; lose += P * (net < 0); cells.append((P, a, n, w, round(net, 2)))
    return dict(stake=round(stake, 2), ev=round(EV, 2), p_loss=round(lose, 3), p_break_even_or_better=round(1 - lose, 3)), cells
def grp(cells, i):
    o = {}
    for c in cells: o.setdefault(c[i], []).append(c)
    r = [dict(team=AB[t], p=round(sum(c[0] for c in v), 4), avg_net=round(sum(c[0] * c[4] for c in v) / sum(c[0] for c in v), 1), p_lose_given=round(sum(c[0] for c in v if c[4] < 0) / sum(c[0] for c in v), 3)) for t, v in o.items()]
    return sorted(r, key=lambda x: -x['p'])
if __name__ == '__main__':
    base, cells = evaluate(); print('PRICES', SRC, 'BASE', base)
    win = grp(cells, 3); afc = grp(cells, 1); nfc = grp(cells, 2)
    print('by SB WINNER'); [print('  ', r) for r in win if r['p'] > .004]
    print('by AFC champ'); [print('  ', r) for r in afc if r['p'] > .005]
    print('by NFC champ'); [print('  ', r) for r in nfc if r['p'] > .005]
    st, w_, mu_ = book(); full = -round(st, 2)
    pair = [dict(pair=f'{AB[n]}-{AB[a]}', p=round(A[a] * N[n], 4), fair_american=round((1 / (A[a] * N[n]) - 1) * 100), net_if_nfc_wins=round(w_.get(n, 0) + mu_.get(frozenset((a, n)), 0) - st, 2),
                 net_if_afc_wins=round(w_.get(a, 0) + mu_.get(frozenset((a, n)), 0) - st, 2)) for a in A for n in N]
    pair.sort(key=lambda x: -x['p']); gaps = [x for x in pair if x['net_if_nfc_wins'] == full or x['net_if_afc_wins'] == full]
    print('PAIRS'); [print('  ', x) for x in pair[:26]]
    print('UNCOVERED (full loss at least one way), top 14, total p', round(sum(x['p'] for x in gaps), 3)); [print('  ', x) for x in gaps[:14]]
    J, F, CIN, DEN, KC, CHI, SEA, MIN = [K[x] for x in ('JAC', 'SF', 'CIN', 'DEN', 'KC', 'CHI', 'SEA', 'MIN')]
    c2o = lambda c, fee=True: round((100 / (c + (0.07 * c * (100 - c) / 100 if fee else 0)) - 1) * 100)    # cents -> American, taker fee 0.07*P*(1-P)
    C = {'JAX/SF matchup $20 @8c ask': [('mu', (J, F), 20, c2o(8))], 'JAX/SF matchup $20 resting 7c (no taker fee)': [('mu', (J, F), 20, c2o(7, False))],
         'DEN/SF matchup $20 @7c ask': [('mu', (DEN, F), 20, c2o(7))], 'DEN/SF matchup $20 resting 6c': [('mu', (DEN, F), 20, c2o(6, False))],
         'CIN/SF matchup $20 resting 4c': [('mu', (CIN, F), 20, c2o(4, False))], 'KC/SF matchup $20 resting 9c': [('mu', (KC, F), 20, c2o(9, False))],
         'JAX/SEA matchup $5 resting 1c': [('mu', (J, SEA), 5, c2o(1, False))], 'SF SB $20 @32c': [('sb', F, 20, c2o(32))], 'JAX SB $20 @9c': [('sb', J, 20, c2o(9))], 'DEN SB $20 @6c': [('sb', DEN, 20, c2o(6))],
         'package: JAX/SF $20 @7c + DEN/SF $20 @6c (both resting)': [('mu', (J, F), 20, c2o(7, False)), ('mu', (DEN, F), 20, c2o(6, False))]}
    cand = {}
    for k, v in C.items(): cand[k] = dict(evaluate(v)[0], odds=[x[3] for x in v]); print(f'{k:62}', cand[k])
    if SRC == 'kalshi':
        json.dump(dict(generated=DAY, prices='Kalshi mids, vig removed: ' + KF,
                       base=base, by_sb_winner=win, by_afc_champ=afc, by_nfc_champ=nfc, pairs=pair[:60], uncovered=gaps[:40], candidates=cand,
                       cells=[dict(p=round(c[0], 5), afc=c[1], nfc=c[2], winner=c[3], net=c[4]) for c in sorted(cells, reverse=True)[:120]]),
                  open(f'reports/bets/futures-matrix-w16-{DAY}.json', 'w'), indent=1)
