# HOU @ PIT — Week 13 game synthesis, pass: sides

- As of: 2026-12-05 20:54 PT · Kickoff: Sun 12/06 17:20 PT (SNF, Acrisure Stadium, open air, grass) · Inactives ~15:50 PT
- Packet built_at: 2026-12-06T04:29:56Z · roster_vet: PASS (roster 2026-12-05T20:43Z, 7.8 h; 6 UNVERIFIED rows)

## Recommendation box

- **SPREAD:** PIT +2 -108 (BKR) | **LEAN** | basis: model | fair PIT +1 | edge 1.0 pt | play-to: LEAN at any PIT +1.5 or better; would need PIT +3 or a confirmed HOU WR/OL loss to reach PLAY
- **TOTAL:** Under 36.5 -106 (BKR) | **PLAY** (non-model reasons: wind 24 mph with 47 mph gusts plus 90% rain, and a named QB downgrade from Rodgers to Rudolph) | fair 35.5 | edge 1.0 pt | PLAY to Under 36 at -115; LEAN at 35.5 or lower, or if the kickoff wind forecast drops under 15 km/h
- **MONEYLINE/SU:** PIT +113 | **PASS** (raw 50%, shrunk 47.8% vs 46.9% break-even; under 1 point) | SU winner: PIT (coin flip)
- **SuperContest:** PIT +2.5 = **candidate (LEAN-grade)**; sim 56.5% raw / 53.3% shrunk at the contest line
- **Pool:** BUK BUK SU PIT · confidence **3/16** (near pick'em)

## Game script

Both offenses are likely to run the ball in forecast wind of 38 km/h sustained, gusts of 75 km/h, rain and 57F [Source: packet.weather, Open-Meteo]. Pittsburgh is the better rushing team: EPA/att +0.048, aRYOE +0.7, versus Houston at -0.183 and -0.6 (FTN through W10, stale) [Source: team dossiers 2026-w13]. Houston's edge is Stroud's passing (EPA/DB 0.177, CPOE +7.2%), and the wind takes away the deep part of that, which is the very thing the PIT secondary injuries open up. Expect field-position football, Boswell and Fairbairn kicking into the wind, and drives that are short because of turnovers. A one-score game is the base case. Houston is 2-5 in one-score games and Pittsburgh is 4-2 [Source: dossiers].

## QB / availability

- **PIT QB: Mason Rudolph.** Aaron Rodgers was benched and then released the week of 11/24. Rudolph started the 27-5 win over Denver, with 247 yards on 48 snaps, an INT-return TD and a fumble-return TD [Source: packet.news_notes ESPN 11/30 and 12/03, PFT 11/30; an_primer.game.home_qb]. The packet's `projected_starters.PIT` still lists "Aaron Rodgers QB". That is **stale**; see Gate notes.
- **HOU QB: C.J. Stroud** [Source: an_primer, projected_starters].
- **HOU Out:** DE Danielle Hunter (hamstring), LB Jake Hansen, WR Kayshon Boutte, WR Nikko Remigio; Graham Mertz (QB) on IR. **Questionable:** WR Marvin Harrison Jr. (hamstring, expected to play), WR Tank Dell (shoulder, added Friday). **No designation:** DE Will Anderson Jr. (eye), RB David Montgomery (foot), G Rutledge and G Ingram [Source: packet.availability.HOU, Rotowire 12/04–12/05].
- **PIT Out:** LB Jack Sawyer, CB Brandin Echols; S DeShon Elliott and CB Israel Mukuamu on IR; CB Donte Kent PUP. **Questionable:** WR Michael Pittman Jr. and TE Pat Freiermuth (both full practice Friday); G Gennings Dunker activated from IR. **No designation:** DK Metcalf, Jaylen Warren back [Source: packet.availability.PIT; secondary_matchups].
- **If out/in:** If both Harrison Jr. and Dell are inactive, Houston's receivers are down to the depth chart (two practice-squad elevations Saturday), which strengthens PIT +2 and the Under. If Anderson is a late scratch along with Hunter (already out), HOU's pass rush falls apart, which strengthens PIT. Inactives come out about 15:50 PT Sunday.

## Market

- **AN open** (Sun 11/29): HOU -3 / total 41.5 / ML HOU -162 [Source: market.an_opener]. The AN primer also shows a 39.5 total open.
- **BKR now:** HOU -2 -108 / PIT +2 -108, o36.5 -110 / u36.5 -106, ML HOU -128 / PIT +113. The paste was captured 2026-12-06T04:00:54Z and the per-game board (04:04:56Z) has the same numbers [Source: bookmaker-gamelines-2026-12-05-week13.raw.txt; bookmaker-live-2026-12-05-texans-at-steelers.json].
- **Movement:** the spread has moved 1 point toward PIT and the total has fallen 5 points (41.5 → 36.5). Most of the weather and Rudolph news is already in the total.
- **Contest line** PIT +2.5 (captured 12/03), half a point better than BKR for PIT.
- BKR team totals: HOU 18.5, PIT 17.5. 1H: HOU -0.5, total 18.5.
- Splits (context only, S13): spread bets 58% HOU / money 56% PIT; total 82% of bets on the Over. No sharp-money flag is used.

## Quantitative

- **Power:** PIT SRS 2.31 (#11) vs HOU 1.75 (#13); net PPG 3.2 vs 3.6; Pythag 0.592 vs 0.589. On ratings alone PIT would be about -2 at home. The market is HOU -2, so it is pricing about 4 points for the Rodgers-to-Rudolph change plus the turmoil. Rodgers himself was below average this year (EPA -36.7, EPA/DB -0.091, FTN) [Source: power_ratings; PIT dossier]. I put the QB/turmoil downgrade nearer 2 to 2.5 points, and give PIT back about 0.5 for Hunter being out and the weather favoring the run.
- **Efficiency (nflverse W12):** HOU offense #12 / defense #12; PIT offense #22 (with Rodgers) / defense #7. Sack rate allowed: HOU 0.062 (8 sacks allowed in W12), PIT 0.077.
- **Secondary:** HOU pass offense vs PIT secondary rates **high severity (5.63)**: Echols out, Elliott and Mukuamu on IR, Kent on PUP; the coverage is man-heavy and blitz-heavy [Source: secondary_matchups]. This is the best argument for HOU, and the wind works against it.
- **Prediction markets** (context only): PIT playoff chance 72% vs HOU 46%.
- **Simulator** (`scripts/intel/margin-simulator.mjs`, self-test PASS):

| Run | home line | margin_adj | total_adj | PIT cover (ex-push) | Under |
|---|---|---|---|---|---|
| Baseline BKR | +2 | 0 | 0 | 50.0% | 50.0% |
| Adjusted BKR | +2 | +2.0 | -2.0 | **55.4%** (shrunk 52.7%) | **56.0%** (shrunk 52.8%) |
| Baseline contest | +2.5 | 0 | 0 | 50.0% | — |
| Adjusted contest | +2.5 | +2.5 | -2.0 | **56.5%** (shrunk 53.3%) | 56.0% |

Adjustment reasons: margin +2.0 (soft cap) because the market charges about 4 points for the QB change against my 2 to 2.5, plus Hunter out, PIT's run game in wind, and HOU's WR attrition. Total -2.0 because of the wind and rain, a backup-grade QB at PIT, and HOU's thin WR room.

## Expert / podcast / article agreement

- **Sides (context only, S6; they do not support the pick):** for PIT, Simon Hunter (PIT +2.5), Sharp or Square (PIT ML), VSiN (Steelers +2), PFT (Steelers 17-10), and teaser legs on PIT from Ross Tucker, Stuckey, Lock & Cash and VSiN. For HOU, Joe Gibbs (Sharp Football) and The Favorites, Action Network (HOU -2.5).
- **Totals (flag_only):** VSiN's Todd Wishnev has Under 39, which is now 2.5 points stale against 36.5; that flags the game as worth a look and nothing more. PFT's 17-10 score implies 27.
- **Rich Hribar's Worksheet** (Sharp Football, 12/03): PIT is 5-0 ATS at home; HOU has 5 outright losses as a favorite (2-2 as a road favorite) [Source: article_notes].
- **Prop-side context (props pass):** Chris Welsh has Stroud o32.5 attempts and Andrew Erickson has Montgomery u44.5 rush yards [Source: youtube_picks_approved].

## Counter-case

- **PIT +2:** Rudolph's 27-5 win came on two defensive TDs and 247 yards, so it says little about the offense. The PIT secondary is badly depleted and Stroud is playing at an MVP-candidate level. HOU beat this coaching/QB-era PIT team twice (Gibbs). A sharp 1-point move from HOU -3 still leaves Houston favored.
- **Under 36.5:** the total has already fallen 5 points, so the weather may be over-priced. Wind and rain also cause turnovers that give short fields, and both defenses score (PIT had 2 defensive TDs last week). Forecasts made 20 hours out often soften. One special-teams or defensive TD can go a long way toward 37.
- **ML PASS:** if the QB downgrade is really only about 1 point, PIT +113 has value. The edge is just too thin to call.

## Ambiguity / missing data

- `projected_starters.PIT` says Aaron Rodgers, while the AN primer and news say Rudolph. Rudolph is used here.
- The availability feed's final designations come from Rotowire (12/04–12/05). The web check against official reports was blocked (see Gate notes).
- FTN is stale (through W10, Rodgers era for PIT). The weather is a forecast (Open-Meteo), not an observation.
- Article selections in the packet are mostly multi-game or prior-week (BAL@HOU totals, Watson/Mendoza ATDs). They were dropped.

## Pre-kickoff delta checklist

1. Kickoff wind forecast under 15 km/h, or rain under 50%: Under drops to **LEAN**.
2. BKR total at 35.5 or lower: Under drops to LEAN. At 37 or higher: Under is stronger.
3. Spread at PIT +3: re-check whether it reaches PLAY (fair PIT +1 gives a 2.0 edge). At PIT +1 or HOU -1: still LEAN, smaller.
4. Inactives (~15:50 PT): Harrison Jr. or Dell inactive is positive for PIT and the Under. Anderson inactive is positive for PIT. Pittman or Freiermuth inactive is a small negative for PIT.
5. Any PIT QB change from Rudolph: re-run.

## Gate notes

- missing_inputs[]: none. expert_picks_pull is empty.
- Roster vet PASS (7.8 h). The 6 UNVERIFIED rows do not affect any sides pick.
- **Stale field:** `projected_starters.PIT.known` = "Aaron Rodgers QB" conflicts with the AN primer (Mason Rudolph) and ESPN/PFT news (Rodgers benched and released). Rudolph is used.
- `qb_operator_notes` is empty (no Andy-confirmed QB note).
- Final-injury web check: the web search returned only links (the Firecrawl search was denied) and WebFetch of steelers.com and rotowire hit the usage limit. Designations rely on the packet's Rotowire items from 12/04–12/05.
- Kickoff has not passed, so this is forward-looking.
- No wagers, stakes or ledger edits.
