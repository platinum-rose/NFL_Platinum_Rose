"""M7 steps 1-2: live book + full-book value of every sim world + per-game book leverage + bad-world scenarios.
Usage (repo root): python3 reports/futures/endgame-2026/m7/m7_scenarios.py [chunk-glob]   (default m2/sim/chunk-[1-4].npz)
In : data/futures-imports/andy-portfolio-ledger-2026.json, endgame-2026/positions-reconciled.json, data/official-picks/legacy-open-spot-parlays.json,
     m2/sim chunks (seeds/divw/home_sign), m2/game-probs.json (power, HFA, sigma; 64 remaining games), m2/games-2026.json (completed results).
Book value of a world V(s) = E[book net | that regular-season outcome]: exact seeded bracket (1 bye; WC 2v7/3v6/4v5; reseed; higher seed hosts;
SB neutral; P = Phi(margin/sigma) with m2 power/HFA) over SB-winner, SB-exacta and Kalshi tickets, plus GB make-playoffs YES and BUF O10.5.
Convention (as M4-M6): promo-funded tickets return stake + win. PHI and BAL positions are dead (return 0; stake stays sunk).
Out: m7/live-book.json, m7/scenario-map.json, scratch/m7-worlds.npz (V, P(SB)/P(conf) per world). Prints <= 40 lines."""
import os, sys, json, math, glob, itertools, numpy as np
R = os.getcwd(); H = os.path.join(R, 'reports/futures/endgame-2026'); M7 = os.path.join(H, 'm7'); SCR = os.path.join(R, 'scratch')
sys.path.insert(0, os.path.join(H, 'scripts')); sys.path.insert(0, os.path.join(R, 'scripts/futures'))
from tiebreakers import TEAMS as T32, IDX, DIV_OF
import playoff_hedge_planner as php
CONF = {t: php.TEAMS[t][1] for t in T32}; DIV = {t: DIV_OF[IDX[t]] for t in T32}
DEAD = {'PHI', 'BAL'}
LEDGER = os.path.join(R, 'data/futures-imports/andy-portfolio-ledger-2026.json')
REG_MKT = {'bills_wins_over_10_5': ('WINS', 'BUF', 10.5), 'packers_make_playoffs_yes': ('PLAYOFFS', 'GB')}

# ---------------- step 1: live book
L = json.load(open(LEDGER)); REC = json.load(open(os.path.join(H, 'positions-reconciled.json')))['positions']
recby = {(r.get('group'), str(r.get('ticket'))): r for r in REC}
book, dead = [], []
for p in L['positions']:
    if p.get('status') != 'open': continue
    for t in (p.get('tickets') or [p]):
        if t.get('result_status', 'pending') != 'pending': continue
        tk = str(t.get('ticket_number') or p.get('ticket_number') or ''); r = recby.get((p['id'], tk), {})
        fund = str(t.get('funding') or r.get('funding') or 'cash/unspecified'); promo = any(s in fund for s in ('promo', 'free_money'))
        venue = 'Kalshi' if p.get('book') == 'kalshi' else ('BEO' if p.get('book') == 'betonline' else p.get('book'))
        exempt = bool(r.get('bankroll_exempt', promo)) if venue != 'Kalshi' else False
        st, win = float(t['stake_usd']), float(t['to_win_usd'])
        if p['market'] == 'superbowl': key = ('SB', php.team(p['selection']))
        elif p['market'] == 'superbowl_matchup':
            n, a = [php.team(x) for x in p['selection'].split(' vs ')]
            if CONF[n] == 'AFC': n, a = a, n
            key = ('PAIR', n, a)
        else: key = REG_MKT[p['id']]
        row = dict(id=p['id'], ticket=tk, venue=venue, market=p['market'], key=list(key), stake=st, to_win=win, ret=round(st + win, 2),
                   face=round(st + win, 2), funding=fund, bankroll_exempt=exempt)
        (dead if any(x in DEAD for x in key[1:] if isinstance(x, str)) else book).append(row)
STAKE = sum(b['stake'] for b in book) + sum(d['stake'] for d in dead)
LG = json.load(open(os.path.join(R, 'data/official-picks/legacy-open-spot-parlays.json')))
legacy = [dict(ticket=t['ticket_number'], stake=t['stake_usd'], open_spots=t['open_spots'] - len([f for f in t['fills'] if f.get('status') != 'OPEN']) if t['ticket_number'] == '731063264' else t['open_spots'],
               locked_value=round(t['locked_value_usd'] * (2.0 if t['ticket_number'] == '731063264' else 1.0), 2), fills=t['fills'], bankroll_exempt=True)
          for t in LG['tickets'] if t['status'] == 'open_spots_available']
nfl26 = [dict(ticket=t.get('ticket_number'), stake=t.get('stake_usd'), open_spots=t.get('open_spots'), status=str(t.get('status'))[:90]) for t in LG['nfl_2026_open_spot_tickets']]

# ---------------- worlds
meta = json.load(open(os.path.join(H, 'm2/game-probs.json'))); POW, HFA, SIG = meta['meta']['power'], meta['meta']['hfa'], meta['meta']['sigma']
GP = meta['games']
pat = sys.argv[1] if len(sys.argv) > 1 else 'm2/sim/chunk-[1-4].npz'
ch = [np.load(f) for f in sorted(glob.glob(os.path.join(H, pat)))]
S = np.concatenate([c['seeds'] for c in ch]); DW = np.concatenate([c['divw'] for c in ch]); HS = np.concatenate([c['home_sign'] for c in ch])
N = len(S)
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
pw = {(h, a): Phi((POW[h] - POW[a] + HFA) / SIG) for h in T32 for a in T32 if h != a}
psb = {(a, n): Phi((POW[a] - POW[n]) / SIG) for a in T32 for n in T32 if a != n}
_cache = {}
def champ(sd):
    if sd in _cache: return _cache[sd]
    rank = {t: i for i, t in enumerate(sd)}; res = {}
    wc = [(sd[1], sd[6]), (sd[2], sd[5]), (sd[3], sd[4])]
    for o in itertools.product((0, 1), repeat=3):
        p = 1.0; w = [sd[0]]
        for (h, a), x in zip(wc, o): q = pw[(h, a)]; p *= q if x == 0 else 1 - q; w.append(h if x == 0 else a)
        w.sort(key=rank.get)
        for o2 in itertools.product((0, 1), repeat=2):
            p2 = p; d = []
            for (h, a), x in zip([(w[0], w[3]), (w[1], w[2])], o2): q = pw[(h, a)]; p2 *= q if x == 0 else 1 - q; d.append(h if x == 0 else a)
            h, a = sorted(d, key=rank.get); q = pw[(h, a)]
            res[h] = res.get(h, 0) + p2 * q; res[a] = res.get(a, 0) + p2 * (1 - q)
    _cache[sd] = res; return res
SBRET = {}; PAIRRET = {}; GBP = 0.0; BUFW = 0.0
for b in book:
    k = b['key']
    if k[0] == 'SB': SBRET[k[1]] = SBRET.get(k[1], 0) + b['ret']
    elif k[0] == 'PAIR': PAIRRET[(k[1], k[2])] = PAIRRET.get((k[1], k[2]), 0) + b['ret']
    elif k[0] == 'PLAYOFFS': GBP += b['ret']
    elif k[0] == 'WINS': BUFW += b['ret']
PAIRS = sorted(PAIRRET); cur = {t: 0 for t in T32}
for g in json.load(open(os.path.join(H, 'm2/games-2026.json')))['games']:
    if g['completed'] and g['away_score'] != g['home_score']: cur[g['home'] if g['home_score'] > g['away_score'] else g['away']] += 1
gi = [(IDX[p['home']], IDX[p['away']]) for p in GP]
bufw = cur['BUF'] + sum(np.where(HS[:, k] == 1, 1, 0) * (h == IDX['BUF']) + np.where(HS[:, k] == -1, 1, 0) * (a == IDX['BUF']) for k, (h, a) in enumerate(gi))
Psb = np.zeros((N, 32), np.float32); Pcf = np.zeros((N, 32), np.float32); Ppr = np.zeros((N, len(PAIRS)), np.float32)
for s in range(N):
    sd = {}
    for c in ('AFC', 'NFC'):
        tm = sorted([t for t in T32 if CONF[t] == c and S[s, IDX[t]] > 0], key=lambda t: S[s, IDX[t]]); sd[c] = champ(tuple(tm))
    PA, PN = sd['AFC'], sd['NFC']
    for a, pa in PA.items():
        Pcf[s, IDX[a]] = pa
        for n, pn in PN.items():
            q = psb[(a, n)]; Psb[s, IDX[a]] += pa * pn * q; Psb[s, IDX[n]] += pa * pn * (1 - q)
    for n, pn in PN.items(): Pcf[s, IDX[n]] = pn
    for j, (n, a) in enumerate(PAIRS): Ppr[s, j] = PN.get(n, 0) * PA.get(a, 0)
sbv = np.array([SBRET.get(t, 0) for t in T32]); prv = np.array([PAIRRET[p] for p in PAIRS])
V = Psb @ sbv + Ppr @ prv + GBP * (S[:, IDX['GB']] > 0) + BUFW * (bufw >= 11) - STAKE
mu = float(V.mean()); short = np.maximum(0, mu - V); B = float(short.mean())
os.makedirs(SCR, exist_ok=True)
np.savez_compressed(os.path.join(SCR, 'm7-worlds.npz'), V=V.astype(np.float32), Psb=Psb, Pcf=Pcf, Ppr=Ppr, pairs=np.array([f'{n}-{a}' for n, a in PAIRS]))

# ---------------- leverage per game
lev = []
for k, p in enumerate(GP):
    mh, ma = HS[:, k] == 1, HS[:, k] == -1
    eh, ea = float(V[mh].mean()), float(V[ma].mean()); d = eh - ea
    lev.append(dict(k=k, week=p['week'], game=f"{p['away']}@{p['home']}", kickoff_utc=p['kickoff_utc'], p_home_model=round(float(mh.mean()), 3),
                    ev_home_wins=round(eh, 2), ev_away_wins=round(ea, 2), delta=round(d, 2), book_roots_for=p['home'] if d > 0 else p['away'],
                    hedge_side=p['away'] if d > 0 else p['home'], var_contrib=round(float(mh.mean() * ma.mean() * d * d), 1)))
# ---------------- scenario candidates
ev = []
for t in T32:
    sd = S[:, IDX[t]]
    for nm, m in [('out', sd == 0), ('in', sd > 0), ('#1 seed', sd == 1), ('not #1', sd != 1), ('div', DW[:, IDX[t]]), ('no div', ~DW[:, IDX[t]]),
                  ('top 2', (sd >= 1) & (sd <= 2)), ('not top 2', (sd == 0) | (sd >= 3)), ('wild card', sd >= 5)]:
        pr = float(m.mean())
        if 0.01 <= pr <= 0.92:
            evm = float(V[m].mean()); ev.append(dict(team=t, event=nm, p=round(pr, 4), ev_given=round(evm, 2), hurt=round(mu - evm, 2),
                                                      captured=round(pr * (mu - evm), 2), bad_share=round(float((short * m).mean()) / B, 3)))
ev.sort(key=lambda e: -e['captured'])
seedpath = {}
for t in ['SF', 'CHI', 'MIN', 'DET', 'GB', 'SEA', 'LAR', 'BUF', 'DEN', 'KC', 'JAX', 'CIN', 'PIT']:
    sd = S[:, IDX[t]]; seedpath[t] = {str(k): [round(float((sd == k).mean()), 4), round(float(V[sd == k].mean()), 1) if (sd == k).any() else None] for k in range(8)}
expo = {}
for t in T32:
    r = SBRET.get(t, 0) + sum(PAIRRET[p] for p in PAIRS if t in p); s_ = sum(b['stake'] for b in book if t in b['key'][1:])
    if r: expo[t] = dict(stake=round(s_, 2), face_if_in_SB_max=round(r, 2), p_playoffs=round(float((S[:, IDX[t]] > 0).mean()), 4),
                         p_conf=round(float(Pcf[:, IDX[t]].mean()), 4), p_sb=round(float(Psb[:, IDX[t]].mean()), 4))
dead_teams = sorted([t for t in T32 if (S[:, IDX[t]] > 0).mean() < 0.02])
out = dict(generated='m7_scenarios.py', n=N, sims=pat, stake_total=round(STAKE, 2), mu=round(mu, 2), sd=round(float(V.std()), 1), p_V_neg=round(float((V < 0).mean()), 4),
           bad_world_loss=round(B, 2), sb_return=SBRET, pair_return={f'{n}-{a}': v for (n, a), v in PAIRRET.items()}, gb_playoffs_ret=GBP, buf_o105_ret=BUFW,
           buf_o105_p=round(float((bufw >= 11).mean()), 4), exposure=expo, dead_lt2pct=dead_teams, seed_path=seedpath,
           leverage=sorted(lev, key=lambda x: -abs(x['delta'])), events=ev[:60])
json.dump(dict(book=book, dead_ignored=dead, legacy_open_spot=legacy, nfl2026_open_spot=nfl26, stake_total=round(STAKE, 2),
               stake_live=round(sum(b['stake'] for b in book), 2), face_live=round(sum(b['ret'] for b in book), 2)), open(os.path.join(M7, 'live-book.json'), 'w'), indent=1)
json.dump(out, open(os.path.join(M7, 'scenario-map.json'), 'w'), indent=1)
print(f"N {N} stake {STAKE:.2f} (live {sum(b['stake'] for b in book):.2f}, dead {sum(d['stake'] for d in dead):.2f}) E[V] {mu:.1f} sd {V.std():.0f} P(V<0) {(V<0).mean():.3f} bad-world loss {B:.1f}")
print('dead (<2% playoffs):', dead_teams)
print('top leverage W15-18 (delta = E[V|home]-E[V|away]):')
for x in sorted(lev, key=lambda x: -abs(x['delta']))[:14]: print(f"  W{x['week']} {x['game']:8} pH {x['p_home_model']:.2f} d {x['delta']:+7.1f} hedge {x['hedge_side']}")
print('top bad events (captured = P x hurt):')
for e in ev[:14]: print(f"  {e['team']} {e['event']:9} p {e['p']:.3f} E[V|E] {e['ev_given']:+7.1f} hurt {e['hurt']:+6.1f} bad_share {e['bad_share']:.2f}")
