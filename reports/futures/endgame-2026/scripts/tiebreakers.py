"""NFL standings + official tiebreaker engine (futures-endgame M2).

SOURCE (fetched 2026-12-03): https://www.nfl.com/standings/tie-breaking-procedures  ("NFL Tiebreaking Procedures | NFL.com")
Rules text as published (steps abbreviated only where noted). Tie games count as one-half win and one-half loss for both clubs.

DIVISION, two clubs: 1 head-to-head (W-L-T pct in games between the clubs); 2 pct in division games; 3 pct in common games;
  4 pct in conference games; 5 strength of victory in all games; 6 strength of schedule in all games; 7 best combined ranking
  among conference teams in points scored and points allowed in all games; 8 same among all teams; 9 best net points in common
  games; 10 best net points in all games; 11 best net touchdowns in all games; 12 coin toss.
DIVISION, three or more clubs: same 12 steps, step 1 = "best won-lost-tied percentage in games among the clubs".
  "If two clubs remain tied after one-or-more clubs are eliminated during any step, tiebreaker restarts at Step 1 of two-club
  format. If three clubs remain tied after a fourth club is eliminated during any step, tiebreaker restarts at Step 1 of
  three-club format."
WILD CARD: "1. If the tied clubs are from the same division, apply division tiebreaker. 2. If the tied clubs are from different
  divisions, apply the following steps."
WILD CARD, two clubs: 1 head-to-head, if applicable; 2 pct in conference games; 3 pct in common games, minimum of four;
  4 SOV; 5 SOS; 6 combined ranking conference points; 7 combined ranking all teams; 8 net points in conference games;
  9 net points all games; 10 net touchdowns all games; 11 coin toss.
WILD CARD, three or more clubs: 1 "Apply division tiebreaker to eliminate all but the highest ranked club in each division prior
  to proceeding to step 2. The original seeding within a division upon application of the division tiebreaker remains the same
  for all subsequent applications of the procedure"; 2 "Head-to-head sweep. (Applicable only if one club has defeated each of the
  others or if one club has lost to each of the others.)"; 3 pct in conference games; 4 pct in common games, minimum of four;
  5 SOV; 6 SOS; 7 combined ranking conference; 8 combined ranking all; 9 net points conference games; 10 net points all;
  11 net touchdowns; 12 coin toss. Note: "If two clubs remain tied after one-or-more clubs are eliminated during any step,
  tiebreaker restarts at Step 1 of two-club format. If three clubs remain tied after a fourth club is eliminated during any step,
  tiebreaker restarts at Step 2 of three-club format."
  "When the first Wild Card team has been identified, the procedure is repeated to name the second and third Wild Card (i.e.,
  eliminate all but the highest-ranked club in each division prior to proceeding to Step 2)."
OTHER: 1 "Only one club advances ... in any tie-breaking step. Remaining tied clubs revert to the first step of the applicable
  division or Wild Card tie-breakers ... When one club wins the tiebreaker, all other clubs revert to Step 1 of the applicable
  two-club or three-club format."  2 common opponents: best W-L-T pct decides (unequal game counts allowed).
  3 "To determine home-field priority among division winners, apply Wild Card tiebreakers."  4 wild-card qualifiers: division
  tiebreakers if same division, else Wild Card tiebreakers.  5 combined ranking = PF rank + PA rank, lowest wins; tied teams
  each get the rank "as if they held it solely" (A,B tied 1st -> both 1, next team 3).

IMPLEMENTATION NOTES / INTERPRETATIONS (documented, tested in test_tiebreakers.py):
- SOV = combined W-L-T pct of the opponents a club beat, counted once per win (tied games not counted as victories).
  SOS = combined W-L-T pct of all opponents, once per game. Both use aggregate records (sum credits / sum games).
- Common games = games vs opponents that every tied club played (the tied clubs themselves excluded). WC "minimum of four":
  step applies only if every tied club has >= 4 games vs those common opponents.
- Head-to-head (2-club) is "not applicable" if the clubs did not meet. Division 3+ step 1 uses pct among the clubs.
- WC 3+ sweep: a club that played and beat every other tied club wins; a club that played and lost to every other is eliminated.
- Net touchdowns: used only if a TD matrix is supplied (the Monte Carlo simulates points, not TDs) -> otherwise skipped to coin toss.
- 4+ club tie reduced to 3 in WC mode restarts at WC step 2 (equivalent to step 1 here: the set is already one-per-division).
"""
import numpy as np

DIVS = {'AFC East': ['BUF', 'MIA', 'NE', 'NYJ'], 'AFC North': ['BAL', 'CIN', 'CLE', 'PIT'], 'AFC South': ['HOU', 'IND', 'JAX', 'TEN'],
        'AFC West': ['DEN', 'KC', 'LV', 'LAC'], 'NFC East': ['DAL', 'NYG', 'PHI', 'WAS'], 'NFC North': ['CHI', 'DET', 'GB', 'MIN'],
        'NFC South': ['ATL', 'CAR', 'NO', 'TB'], 'NFC West': ['ARI', 'LAR', 'SF', 'SEA']}
TEAMS = [t for d in DIVS.values() for t in d]
IDX = {t: i for i, t in enumerate(TEAMS)}
DIV_OF = {IDX[t]: d for d, ts in DIVS.items() for t in ts}
CONF_OF = {i: d.split()[0] for i, d in DIV_OF.items()}
DIV_MEMBERS = {d: [IDX[t] for t in ts] for d, ts in DIVS.items()}
CONF_MEMBERS = {c: [i for i in range(32) if CONF_OF[i] == c] for c in ('AFC', 'NFC')}
ALIAS = {'LA': 'LAR', 'WSH': 'WAS', 'JAC': 'JAX', 'OAK': 'LV', 'SD': 'LAC', 'STL': 'LAR'}
EPS = 1e-9


def norm(t): return ALIAS.get(t, t)


class Standings:
    """Season state from game results. games: iterable of (away, home, away_pts, home_pts). Optional td: dict (team_i, opp_j)->net TDs."""

    def __init__(self, games=None, mats=None, rng=None, td=None):
        self.rng = rng if rng is not None else np.random.default_rng()
        if mats is not None:
            self.Wn, self.Tn, self.NP, self.PF, self.PA = mats
        else:
            self.Wn = np.zeros((32, 32)); self.Tn = np.zeros((32, 32)); self.NP = np.zeros((32, 32)); self.PF = np.zeros(32); self.PA = np.zeros(32)
            for a, h, sa, sh in games: add_game(self.Wn, self.Tn, self.NP, self.PF, self.PA, IDX[norm(a)], IDX[norm(h)], sa, sh)
        self.td = td
        self.G = self.Wn + self.Wn.T + self.Tn
        self.credit = self.Wn.sum(1) + 0.5 * self.Tn.sum(1)
        self.games = self.G.sum(1)
        self.pct = np.divide(self.credit, self.games, out=np.zeros(32), where=self.games > 0)
        self._cache = {}

    # ---- primitives
    def rec(self, i, J):
        J = list(J); g = self.G[i, J].sum()
        return None if g == 0 else (self.Wn[i, J].sum() + 0.5 * self.Tn[i, J].sum()) / g

    def sov(self, i):
        w = self.Wn[i]; d = (w * self.games).sum()
        return 0.0 if d == 0 else (w * self.credit).sum() / d

    def sos(self, i):
        g = self.G[i]; d = (g * self.games).sum()
        return 0.0 if d == 0 else (g * self.credit).sum() / d

    def _ranks(self, members):
        key = tuple(members)
        if key not in self._cache:
            pf = self.PF[members]; pa = self.PA[members]
            rpf = {m: 1 + int((pf > pf[k] + EPS).sum()) for k, m in enumerate(members)}
            rpa = {m: 1 + int((pa < pa[k] - EPS).sum()) for k, m in enumerate(members)}
            self._cache[key] = {m: rpf[m] + rpa[m] for m in members}
        return self._cache[key]

    def common_opps(self, T):
        T = list(T); s = None
        for t in T:
            o = set(np.nonzero(self.G[t])[0].tolist())
            s = o if s is None else s & o
        return sorted(s - set(T))

    # ---- tiebreak steps: each returns a value per team (higher = better) or None if not applicable
    def _steps(self, T, mode):
        conf = lambda t: [j for j in CONF_MEMBERS[CONF_OF[t]] if j != t]
        allx = list(range(32))
        def h2h():
            if len(T) == 2:
                a, b = T; v = self.rec(a, [b])
                return None if v is None else {a: v, b: 1 - v}
            if mode == 'div':
                v = {t: self.rec(t, [o for o in T if o != t]) for t in T}
                return None if any(x is None for x in v.values()) else v
            # WC 3+: sweep
            for t in T:
                others = [o for o in T if o != t]
                if all(self.G[t, o] > 0 and self.Wn[t, o] == self.G[t, o] for o in others): return {x: (1 if x == t else 0) for x in T}
            losers = [t for t in T if all(self.G[t, o] > 0 and self.Wn[t, o] == 0 and self.Tn[t, o] == 0 for o in T if o != t)]
            return {x: (0 if x in losers else 1) for x in T} if losers else None
        def division():
            return {t: self.rec(t, [j for j in DIV_MEMBERS[DIV_OF[t]] if j != t]) or 0.0 for t in T}
        def common(minimum):
            def f():
                J = self.common_opps(T)
                if not J: return None
                if minimum and any(self.G[t, J].sum() < minimum for t in T): return None
                return {t: self.rec(t, J) for t in T}
            return f
        def conference(): return {t: self.rec(t, conf(t)) or 0.0 for t in T}
        def sov(): return {t: self.sov(t) for t in T}
        def sos(): return {t: self.sos(t) for t in T}
        def rank_conf():
            r = self._ranks(CONF_MEMBERS[CONF_OF[T[0]]]) if len({CONF_OF[t] for t in T}) == 1 else None
            return None if r is None else {t: -r[t] for t in T}
        def rank_all():
            r = self._ranks(allx); return {t: -r[t] for t in T}
        def net_common():
            J = self.common_opps(T); return {t: self.NP[t, J].sum() for t in T} if J else None
        def net_conf(): return {t: self.NP[t, conf(t)].sum() for t in T}
        def net_all(): return {t: self.PF[t] - self.PA[t] for t in T}
        def net_td(): return None if self.td is None else {t: self.td.get(t, 0) for t in T}
        if mode == 'div':
            return [('head-to-head', h2h), ('division pct', division), ('common games pct', common(0)), ('conference pct', conference),
                    ('strength of victory', sov), ('strength of schedule', sos), ('combined rank conf', rank_conf), ('combined rank all', rank_all),
                    ('net points common', net_common), ('net points all', net_all), ('net TDs', net_td)]
        return [('head-to-head' if len(T) == 2 else 'head-to-head sweep', h2h), ('conference pct', conference), ('common games pct (min 4)', common(4)),
                ('strength of victory', sov), ('strength of schedule', sos), ('combined rank conf', rank_conf), ('combined rank all', rank_all),
                ('net points conference', net_conf), ('net points all', net_all), ('net TDs', net_td)]

    def break_tie(self, T, mode, log=None):
        """Return the single club that wins the tie among T (list of team idx) under 'div' or 'wc' procedures."""
        T = list(T)
        if len(T) == 1: return T[0]
        if mode == 'wc' and len({DIV_OF[t] for t in T}) == 1: mode = 'div'
        for name, f in self._steps(T, mode):
            v = f()
            if v is None or any(x is None for x in v.values()): continue
            best = max(v.values()); keep = [t for t in T if v[t] >= best - EPS]
            if len(keep) < len(T):
                if log is not None: log.append((tuple(TEAMS[t] for t in T), name, tuple(TEAMS[t] for t in keep)))
                return keep[0] if len(keep) == 1 else self.break_tie(keep, mode, log)
        w = T[int(self.rng.integers(len(T)))]
        if log is not None: log.append((tuple(TEAMS[t] for t in T), 'coin toss', (TEAMS[w],)))
        return w

    def order(self, T, mode, log=None):
        """Full order of T: by pct, ties broken by repeatedly picking the tiebreak winner (others revert to step 1)."""
        T = sorted(T, key=lambda t: -self.pct[t]); out = []
        while T:
            top = self.pct[T[0]]; tied = [t for t in T if abs(self.pct[t] - top) < EPS]
            w = self.break_tie(tied, mode, log); out.append(w); T.remove(w)
        return out

    def seed(self, conf, log=None):
        """Returns dict: seeds (list of 7 team idx), div_order {div: [idx...]}, div_winners."""
        div_order = {d: self.order(DIV_MEMBERS[d], 'div', log) for d in DIVS if d.startswith(conf)}
        winners = [o[0] for o in div_order.values()]
        top4 = self.order(winners, 'wc', log)
        rank_in_div = {t: k for o in div_order.values() for k, t in enumerate(o)}
        pool = [t for t in CONF_MEMBERS[conf] if t not in winners]; wcs = []
        while len(wcs) < 3:
            top = max(self.pct[t] for t in pool); tied = [t for t in pool if abs(self.pct[t] - top) < EPS]
            best_per_div = {}
            for t in tied:
                d = DIV_OF[t]
                if d not in best_per_div or rank_in_div[t] < rank_in_div[best_per_div[d]]: best_per_div[d] = t
            red = list(best_per_div.values())
            w = red[0] if len(red) == 1 else self.break_tie(red, 'wc', log)
            wcs.append(w); pool.remove(w)
        return dict(seeds=top4 + wcs, div_order=div_order, div_winners=winners)


def add_game(Wn, Tn, NP, PF, PA, a, h, sa, sh):
    PF[a] += sa; PA[a] += sh; PF[h] += sh; PA[h] += sa; NP[a, h] += sa - sh; NP[h, a] += sh - sa
    if sa > sh: Wn[a, h] += 1
    elif sh > sa: Wn[h, a] += 1
    else: Tn[a, h] += 1; Tn[h, a] += 1
