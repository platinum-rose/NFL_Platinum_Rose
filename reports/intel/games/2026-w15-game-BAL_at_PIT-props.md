# BAL @ PIT - Week 15, pass `props`

- As of Fri 12/18 ~6:55 PM PT (2026-12-19T02:55Z). Kickoff Sun 12/20 10:00 AM PT; inactives ~8:30 AM PT.
- Packet built 2026-12-19T02:13:36Z. roster_vet PASS (age 1.9 h; 1 INFO, 2 UNVERIFIED).
- QBs (Andy, qb_operator_notes): BAL Jacoby Brissett, PIT Mason Rudolph. Packet `projected_starters` still lists Rodgers; stale.
- All prices: Bookmaker per-game board captured 2026-12-19T02:03:48Z (`data/generated/props/bookmaker-live-2026-12-18-ravens-at-steelers.json`). Game: PIT -2.5 -113, o/u 39 (o -113/u -103). Sides pass (same game): PIT LEAN, Under 39 PLAY.

## Recommendation box (no PLAY; six LEANs, all model/matchup based)

| Player | Market | Line | Price | Book | capturedAt | Basis | Status | edge_prob (shrunk) | parlay_leg_ok |
|---|---|---|---|---|---|---|---|---|---|
| Rudolph | Pass TDs **Under** (core-four) | 1.5 | -167 | BKR | 02:03:48Z | matchup | LEAN | +3.4 (63.6% vs 60.2%) | y, heavy price |
| Brissett | Pass TDs **Under** (core-four) | 1.5 | -266 | BKR | 02:03:48Z | matchup | LEAN | +2.5 (72.5% vs 70.0%) | y, poor price |
| Rudolph | Pass yds **Under** | 203.5 | -107 | BKR | 02:03:48Z | matchup/wind | LEAN | +2.5 (53% vs 50.5%) | n |
| Brissett | Pass yds **Under** | 232.5 | -122 | BKR | 02:03:48Z | matchup/wind | LEAN | +2.5 (55.5% vs 53.0%) | n |
| Henry | Rush yds **Under** | 60.5 | -108 | BKR | 02:03:48Z | matchup | LEAN | +3.0 (53% vs 50%) | n |
| Flowers | Receptions **Over** (core-four) | 5.5 | -139 | BKR | 02:03:48Z | usage | LEAN | +2.0 (58% vs 56%) | y, but fights the Brissett Under |

Probabilities are my judgment, shrunk halfway to no-vig (raw: 67, 75, 56, 58, 56, 60%). Props have no calibrated model; none of these are model probabilities. Henry lower rung for any Over ticket: 51+ -181 (one notch under 61+ -114). Price sensitivity: each LEAN dies roughly 10-15 cents of juice worse (Rudolph TD U -185, Brissett yds u230.5, Henry u58.5).

**Passed:** Metcalf rec 3.5 (-108/-108), Andrews rec 2.5 (+100/-117) and yds 20.5, Rudolph cmp 18.5 (-106/-110), Warren (BKR carries/yards are ladders; no main O/U), Justice Hill rec 2.5 (-155 is an expert price; no Bookmaker row, so no pick).

## ATD / First-TD candidates (no Bookmaker or BetOnline TD rows; DraftKings Predictions, REFERENCE ONLY, 2026-12-19T01:48Z)
- **ATD for 7e (under +350 cash cap):** Henry -113, Warren +117, Flowers +213, Metcalf +270, Dowdle +317, Freiermuth +317 (also Action Network TD Show +320, unapproved/needs review). Over the cap, promo only: Hill +400, Andrews +525.
- **First TD for 8a (promo only):** Henry +426, Warren +488, Flowers +900, Metcalf +1150, Dowdle +1329. Bookmaker team-to-score-first: PIT -144 / BAL +114, which points to PIT-side first scorers.
- Henry's ATD price (-113) sits against a PIT run defense that allows a 32.6% success rate (FTN through W12, stale), so I would not call it value. No edge stated; unpriced on an executable book.

## Game script and availability
Two backup QBs, 43F, 18 km/h wind with 47 km/h gusts, open-air [weather packet field]. The sides pass expects a PIT one-score win near 20-17. PIT offense: #25 EPA/play, 36% red-zone TD rate; BAL: -9 turnover margin. Official Friday report (steelers.com 12/18, quoted in the sides report): PIT Out Murphy-Bunting, Sawyer, Kent; K Boswell Q. BAL Out Hendrickson (IR), Wiggins, Martin, Walker; K Loop Q; Flowers no designation. My one web search for final Friday reports returned no clearly dated page, so I rely on that official source. If Boswell is out, expect fewer points, which supports the Unders. Wind under 15 km/h weakens the pass-yardage Unders. If Walker's absence pushes more volume to Flowers/Andrews, that supports the Flowers Over.

## Market
AN open PIT -3 / 39.5 -> BKR PIT -2.5 / 39. Contest line -2.5. Splits are context only.

## Experts (props only)
Unders: Ammirante (Henry u62.5), K. Murray (Brissett yds u239.5), BettingPros column (Warren u73.5, Underdog). Overs: Cohen/VSiN (Freiermuth rec yds o24.5), Erickson and ESPN (Hill rec o2.5). The `youtube_picks_approved` field is mislabeled; its picks are **unapproved podcast context**, not expert support. Brissett "moving the ball" (Hunter) cuts against my Brissett Unders.

## Counter-case
The wind may not matter if the gusts die; both secondaries are decimated (3 PIT DBs and 2 BAL CBs Out), and both teams lead the NFL in 50+ yd plays. Any big play breaks the yardage Unders and a short-field TD breaks the TD Unders.

## Ambiguity / missing data
- BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR; the Bookmaker boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin. BAL@PIT Bookmaker has 268 rows; its BetOnline board is game lines and specials only.
- No executable ATD/First-TD rows. Kalshi/DK Predictions are reference only. Warren has ladder prices only.

## Pre-kickoff checklist
Inactives 8:30 AM PT; kickers Boswell/Loop; Sunday wind; Stanley/Campbell (BAL); QBs confirmed.

## Gate notes
Roster PASS. missing_inputs: BetOnline player-prop board thin. Kickoff not passed. No simulator run (props pass).
