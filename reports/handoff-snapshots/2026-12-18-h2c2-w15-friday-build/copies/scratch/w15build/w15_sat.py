# W15 Saturday section (Claude, Fri 12/18 ~7:40 PM PT, Andy asked): tickets that finish Saturday night + bridge tickets that run Saturday into SNF.
# Prices: Bookmaker Fri 6:00-6:09 PM PT, BetOnline Fri 5:48 PM PT, DK Predictions Fri 5:48 PM PT (reference). Probabilities = synthesis model_prob where one exists.
def _L(game, mkt, book, price, tier, why, p=None): return dict(game=game, mkt=mkt, book=book, price=price, tier=tier, why=why, p=p)
_sea = _L('SEA@PHI', 'SEA -11', 'BKR', -107, 'Platinum Rose (side PLAY)', 'fri3 fair SEA -13.1 vs BKR -11 (2.1 pts, thin, model-only); Darnold healthy, PHI CB1/CB2 OUT.', 0.524)
_chiu = _L('CHI@BUF', 'Under 56.5', 'BKR', -108, 'Platinum Rose (total PLAY)', 'Wind 17.4 km/h, gusts 44 at kickoff (S22 gate met); two cold-weather offenses.', 0.53)
_bufml = _L('CHI@BUF', 'BUF ML', 'BKR', -171, 'cap (Sat night)', 'Saturday-night ML cap on the synthesis straight-up winner; last-resolving leg, hedge CHI +154 if it survives.', 0.62)
_jax = _L('JAX@HOU', 'JAX +4', 'BKR', -106, 'Platinum Rose (side PLAY)', 'fri3 fair HOU -1.6 vs BKR -4 (2.4 pts); Ewers start priced in.', 0.525)
_bal = _L('BAL@PIT', 'Under 39', 'BKR', -103, 'Platinum Rose (total PLAY)', 'Wind 18.4 km/h, gusts 45; two backup QBs (Brissett, Rudolph).', 0.518)
_den = _L('DEN@LV', 'DEN ML', 'BKR', -310, 'easy ML (Sun 1:25)', 'Synthesis straight-up winner; DEN -7.', 0.74)
_min = _L('DET@MIN', 'MIN ML', 'BKR', -201, 'SNF cap', 'SNF ML cap on the synthesis straight-up winner (pool confidence 5); last-resolving leg, hedge DET +182 if alive. No other SNF or Monday leg on the ticket.', 0.64)
SAT_NOTE = ('**Straight first (R13-1):** SEA -11 (-107) and CHI@BUF Under 56.5 (-108) are Platinum Rose plays, so the $20 singles go in before any parlay below uses those games.')
ticket('SAT 2-Leg — Platinum Rose pair (finishes Sat night)', 'BKR', 10, [_sea, _chiu], 'Both Saturday plays; grades by about 8:45 PM PT Saturday. Cross-game, so no same-game issue at Bookmaker.')
ticket('SAT ML-Cap 2-Leg (finishes Sat night)', 'BKR', 10, [_sea, _bufml], 'Andy cap template on Saturday: the BUF ML is the last-resolving leg, so a live ticket can be hedged with CHI +154 before the night game. No CHI@BUF total on this ticket (cap must be the only leg from that game).')
ticket('SAT BetOnline Prop Stack 4-Leg (finishes Sat night)', 'BEO', 10, [
    _L('SEA@PHI', 'Sam Darnold under 0.5 interceptions', 'BEO', -115, 'synthesis LEAN', 'PHI defense has 5 INT in 12 games; Darnold off a 5-TD, 0-INT game.'),
    _L('SEA@PHI', 'Joe Milton under 168.5 passing yards', 'BEO', -125, 'synthesis LEAN', 'SEA allows a league-best 174 pass yds/g; PHI No. 31 offense; Milton could be pulled for McKee.'),
    _L('CHI@BUF', 'Caleb Williams under 1.5 passing TDs', 'BEO', 120, 'synthesis LEAN (core four)', 'Wind 17.4 km/h with 44 km/h gusts and cold; BUF defense at home.'),
    _L('CHI@BUF', 'Rome Odunze over 4.5 receptions', 'BEO', 100, 'synthesis LEAN (core four)', 'TE Loveland OUT concentrates targets on Odunze.')],
    'BetOnline is the only book with Saturday player props for both games (cross-game stacks go to BEO). Two legs per game, the standing BEO limit. BEO prices differ slightly from the BKR rows the syntheses priced.')
ticket('SAT TD Double (promo, finishes Sat night)', 'DKP ref / reprice at BEO', 10, [
    _L('SEA@PHI', 'Jaxon Smith-Njigba anytime TD', 'DKP ref', -127, 'TD market', 'SEA No. 1 target (171 yds, 3 TD in W14); Charbonnet QUESTIONABLE, so JSN is the SEA scorer leg.', imp(-127) * 0.95),
    _L('CHI@BUF', 'James Cook anytime TD', 'DKP ref', -223, 'TD market', 'BUF lead back, BUF -3; wind favours the run game.', imp(-223) * 0.95)],
    'Saturday scorer pair. DK Predictions reference prices; Bookmaker and BetOnline had no scorer boards Friday. Reprice Saturday morning; if Charbonnet is active, Charbonnet ATD (-133 ref) is the alternative SEA leg.', promo=True)
_t1 = [_sea, _L('SEA@PHI', 'Joe Milton under 168.5 passing yards', 'BKR', -108, 'synthesis LEAN', 'SEA pass defense No. 1 by yards allowed; PHI one-dimensional.')]
_t2 = _t1 + [_L('SEA@PHI', 'Jaxon Smith-Njigba over 6.5 receptions', 'BKR', -129, 'synthesis LEAN (core four)', 'PHI CBs Woolen and Ringo OUT.')]
_t3 = _t2 + [_L('SEA@PHI', 'Saquon Barkley under 43.5 rushing yards', 'BKR', -117, 'synthesis LEAN', 'Script: SEA leads, PHI abandons the run; SEA No. 3 defense by EPA.')]
ticket('SAT DAY Tier 1 (SEA@PHI)', 'BKR SGP', 10, _t1, 'Same-game parlay (est.): the side plus the Milton yards Under share one script (SEA controls the game).')
ticket('SAT DAY Tier 2 (SEA@PHI)', 'BKR SGP', 10, _t2, 'Same-game parlay (est.).', promo=True)
ticket('SAT DAY Tier 3 Moonshot (SEA@PHI)', 'BKR SGP', 10, _t3, 'Same-game parlay (est.).', promo=True)
# ---- bridges: Saturday legs first, SNF MIN ML cap last; no Monday legs ----
ticket('BRIDGE 4-Leg — Saturday plays to SNF cap', 'BKR', 10, [_sea, _chiu, _jax, _min], 'Starts Saturday 2:00 PM, needs JAX Sunday 10:00, ends on the SNF MIN ML (hedge DET +182). Three Platinum Rose plays plus the cap; R13-1 singles still come first.')
ticket('BRIDGE 4-Leg — Saturday side, Sunday total, easy ML, SNF cap', 'BKR', 10, [_sea, _bal, _den, _min], 'SEA Saturday, BAL@PIT Under Sunday 10:00, DEN ML Sunday 1:25, MIN ML cap Sunday night.')
ticket('BRIDGE BetOnline Prop Stack 4-Leg — Sat props to SNF cap', 'BEO', 10, [
    _L('SEA@PHI', 'Sam Darnold under 0.5 interceptions', 'BEO', -115, 'synthesis LEAN', 'PHI defense has 5 INT in 12 games.'),
    _L('CHI@BUF', 'Rome Odunze over 4.5 receptions', 'BEO', 100, 'synthesis LEAN (core four)', 'TE Loveland OUT.'),
    _L('CIN@CAR', 'Tee Higgins over 72.5 receiving yards', 'BEO', -115, 'synthesis LEAN', 'CAR secondary rated high vulnerability; Higgins back with Burrow out of the rain.'),
    _L('DET@MIN', 'MIN ML', 'BEO', -217, 'SNF cap', 'SNF ML cap at BetOnline (single-book rule); hedge DET +185 if alive.', 0.64)],
    'Single book (BEO). BetOnline has not posted DET@MIN player props, so the SNF leg is the MIN ML cap; swap in a DET@MIN prop Saturday if BEO posts one.')
ticket('BRIDGE ATD 4-Leg (promo) — Saturday to SNF', 'DKP ref / reprice at BEO', 10, [
    _L('SEA@PHI', 'Jaxon Smith-Njigba anytime TD', 'DKP ref', -127, 'TD market', 'SEA scorer leg (Charbonnet QUESTIONABLE).', imp(-127) * 0.95),
    _L('CHI@BUF', 'James Cook anytime TD', 'DKP ref', -223, 'TD market', 'BUF lead back.', imp(-223) * 0.95),
    _L('MIA@GB', 'Josh Jacobs anytime TD', 'DKP ref', -163, 'TD market', 'GB lead back, GB -14.', imp(-163) * 0.95),
    _L('DET@MIN', 'Jahmyr Gibbs anytime TD', 'DKP ref', -156, 'TD market', 'DET lead back off the ankle (limited all week); SNF last leg.', imp(-156) * 0.95)],
    'One scorer per game from Saturday afternoon to Sunday night. Gibbs carries the injury risk: check SNF inactives. DK Predictions reference prices.', promo=True)
SAT_NAMES = ('SAT ', 'BRIDGE ')
