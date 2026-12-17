# M7c: legacy BKR open spots -> SIDES ONLY, aimed at the futures positions (2026-12-16 PM PT). Proposal only; Andy places.
Supersedes the 12/15 W15-totals plan. The "one side + one total per two-spot ticket" rule in the ledger / open-parlays-2026.json was NOT Andy's rule (Andy 12/16): retracted. Totals have no place here.
Script m7/m7_legacy_sides.py -> legacy-sides-plan.json (40k worlds, exact for every leg). Prices: Kalshi game mids + 4.5% hold (W15-16), model (W18); ESTIMATED.

## Why two tiers
- The legacy pot ($1,134.55) is ~5x what the regular-season risk needs. Leverage of the pivotal games: BUF@DEN $102, GB@CHI $66, CHI@BUF (W15) $35, DEN@LV (W15) $30. Right-sized hedge equity is ~$150-250; putting the whole pot on hedge legs flips the book (bad worlds become the good ones).
- So: a HEDGE tier on the two small tickets (pivotal results), and a CARRY tier on the three big tickets: high-probability legs that are still on the hedge side, settled fast, whose proceeds move into January protection (fresh postseason open parlays / conference-weekend hedges).

## Fills (every leg a side; all settled by W18, inside the one-month window)
| ticket | equity | role | legs (est. price) | pays if both win | P(hit) | E[pay] if BUF loses #1 / GB out / fine |
|---|---|---|---|---|---|---|
| 731536472 | $77.01 | HEDGE: GB miss (CHI beats GB) + BUF-seed continuation | CHI ML v GB W16 -209 + DEN ML v LAC W18 -418 | $141 | 48% | $74 / $76 / $29 |
| 731062665 | $104.32 | HEDGE: BUF loses the #1 seed (DEN beats BUF, DEN wins W18) | DEN ML v BUF W16 +131 + DEN ML v LAC W18 -418 | $299 | 31% | $231 / $93 / $39 |
| 731063264 | $401.68 | CARRY: JAX @DAL (hedge side; model .66 vs market .62) | JAX ML @ DAL W16 -183 | $621 | 66% | $432 / $409 / $403 |
| 730888303 | $312.64 | CARRY: DEN @LV W15 + DET v NYG (both hedge sides) | DEN ML @ LV W15 -296 + DET ML v NYG W16 -304 | $556 | 46% | $302 / $262 / $223 |
| 730737412 | $238.90 | CARRY: CIN @IND + SF @KC (both hedge sides) | CIN ML @ IND W16 -500 + SF ML @ KC W16 -152 | $476 | 40% | $199 / $190 / $188 |
- Order: 730888303 first leg DEN @LV is W15 (Sun 12/20, fill before kickoff); then 12/25 (CHI v GB, DEN v BUF), 12/26-12/28 (CIN, JAX, SF, DET), W18 (DEN v LAC). Max 2 legs per open-spot fill window are not an issue (one leg per spot).
- Fill each spot before its game (BKR live board = main lines only). If a ticket's first leg loses it is dead; nothing else to do.

## Effect (model)
| E[book net] in | book alone | book + legacy fills |
|---|---|---|
| BUF loses the #1 seed | -132 | -28 |
| BUF falls to #3+ | -168 | -1 |
| GB misses | -52 | -156 |
| GB makes it | +190 | +18 |
| everything fine | +246 | -7 |
| all worlds | -6 | -122 |
- Spread between scenarios shrinks from ~$414 to ~$174; BUF-seed worlds are now roughly flat with fine worlds. GB-miss stays the weakest world by design (only $77 on CHI because of the M6 GB ladder).
- Expected cash back $1,074 at market prices ($1,018 at model odds: the model rates CIN/DET/DEN@LV a bit below Kalshi); P(every ticket loses) 4.4%.

## Changes to the rest of the network
- M6's W18 legacy pair on 731536472 is dropped (ticket reassigned). The GB no-fault case is still covered by the M6 ladder (~$340 if it lands vs GB stake $235).
- 731536472's CHI v GB leg is the opposite side of the M6 ladder's GB @CHI leg: intended (they pay in opposite GB worlds; $77 vs M6's ~$9 rolled). Andy decides.
- F1 (N1 converted: DEN v BUF 12/25 + 2 OPEN kept for the playoffs), N3 and M6 unchanged; N4 withdrawn. Legacy proceeds (~$1,070 expected, mostly by 12/28) fund F2 at Wild Card weekend (1 WC hedge leg + 1-2 OPEN sides for conference weekend) and conference-weekend hedges.
- Check first: 2026 BKR open tickets 742743614 / 742857115 / 742857676 / 742857778 (status unknown since W13) may already be fresh open slots for January.
- The retracted rule still sits in data/futures-imports/andy-portfolio-ledger-2026.json (open_parlays.confirmed_rules) and open-parlays-2026.json; not edited (no ledger writes this lane) pending Andy's OK.

## With the forward GB pieces (M6 ladder + W16 opens), by GB world (m7_gb_combo.py -> gb-combo.json)
| GB world | P | GB positions | rest of book | M6 net | legacy net | combined |
|---|---|---|---|---|---|---|
| GB makes it | 19.1% | +71 | +119 | +8.8 | -172 | +27 |
| GB 4-0, misses (no-fault) | 0.9% | -215 | +165 | +252.8 | -152 | +51 |
| GB 3-1, misses | 22.3% | -215 | +162 | -7.1 | -116 | -177 |
| GB 2-2 or worse, misses | 57.7% | -215 | +164 | -6.0 | -98 | -156 |
- Only shared game with opposite sides: GB@CHI 12/25 (M6 GB, legacy 731536472 CHI): they pay in opposite GB worlds, never both. DET legs agree (M6 W15 DET @MIN, legacy DET v NYG). SEA/LAR legs are M6-only.
- Gap: GB 3-1 and misses (22%) is the worst world; M6 needs 4-0 and 731536472 only covers a loss to CHI. The switch below was tested and REJECTED.
- January: in GB-in worlds the legacy fills return ~$950 (12/16 prices) on average by 12/28 -> that cash is the GB-road hedge fund. An F-GB carrier (GB v DET W18 + 1 OPEN) is not worth it: it is a bet on GB, which the book already holds.

## M7d decision 1 (12/16 1:15 PM PT): 730737412 stays CIN @IND + SF @KC (Andy: keep)
Tested: 730737412 -> CHI ML v GB 12/25 + CIN @IND (LEGACY_VARIANT=chi -> legacy-sides-plan-chi.json, gb-combo-chi.json). Combined E by GB world, keep vs switch:
GB makes it +13 vs -88 | GB 4-0 misses +37 vs -142 | GB 3-1 misses -193 vs -244 | GB 2-2 or worse -173 vs -120. All-worlds E equal (-123).
Why it fails: in GB 3-1-miss worlds GB beat CHI 55% of the time, so the CHI leg dies there; the switch only helps 2-2-or-worse and stacks $316 of equity on GB@CHI.
Re-priced from Kalshi 20261216-1310 (book = mid + 4.5% hold, ESTIMATED; BKR prices not captured): CHI v GB -246 (was -209; CHI 69/70 from 65/67), SF @KC -168 (was -152),
CIN @IND -515, JAX @DAL -185, DEN v BUF +131, DET v NYG -304. E back $1,075 (mkt) / $1,002 (model). Combined by GB world now +13 / +37 / -193 / -173.
FIRST FILL (before Sun 12/20 kickoff): 730888303 spot 1 = DEN ML @ LV. Kalshi DEN 72/73 (fair ~-273); expected BKR ~-300/-310; FLOOR -330 (worse = skip and tell the futures lane).

## M7e W15 futures-defense build (12/16 4:10 PM PT; Andy: add as proposal) -> ai-proposals w15-m7-D1
Scripts m7/m7_w15_leverage.py (book swing per W15 game) + m7/m7_w15_builds.py (candidate builds; 12/15 worlds, Kalshi 20261216-1310 + 4.5% hold, ESTIMATED).
W15 swings: MIA@GB $43 (MIA; GB-out unhedged by design), CHI@BUF $35 (CHI), DEN@LV $30 (DEN, legacy 730888303), JAX@HOU $19 (JAX), SEA@PHI $18 + DET@MIN $9 (M6 Ticket A), DAL@LAR $13 (LAR).
D1 = CHI ML @ BUF + JAX ML @ HOU, $9, est +411, FLOOR +380; P(hit) .21 model; E[book] if hit -43 / miss +4; model EV +$0.63 per $10. BKR BetPoints / DKP winnings (off-bankroll).
Rejected: CHI single (-EV at +129), CHI+DEN (doubles DEN @LV legacy), MIA (anti-design, kills Ticket A). JAX single = model edge, Team 2's call (don't double JAX).
W15 new stake now M6 $2.50 + D1 $9 = $11.50; planned total through W17 ~$65 + $15 reserve (cap < $100).
