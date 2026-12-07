# HOU @ PIT — Week 13 game synthesis, pass: PROPS

As of Sat 12/05 21:07 PT (2026-12-06T05:07Z) · Kickoff Sun 12/06 17:20 PT (SNF, Acrisure Stadium, open air) · Packet built 2026-12-06T04:30:01Z · roster_vet PASS (roster 2026-12-05T20:43Z, 7.8h old; 6 UNVERIFIED / 1 INFO, none of them in these props)

## Recommendation box

| # | Player | Market | Line | Price | Book | capturedAt | Projection / basis | Status | edge_prob | parlay_leg_ok |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C.J. Stroud | Interceptions (core four) | U 0.5 | +100 | BetOnline | 2026-12-06T04:10Z | ~0.5 exp INT; usage | **PLAY** (to -115; LEAN at -120) | +6.5 | y (core four) |
| 2 | DK Metcalf | Receptions (core four) | U 2.5 | +105 | BKR | 2026-12-06T04:04Z | ~2.0 rec; usage | **PLAY** (to -115; LEAN at -120) | +6.5 | y (core four) |
| 3 | Mason Rudolph | Pass completions | U 15.5 | +104 | BKR | 2026-12-06T04:04Z | ~14 cmp; matchup | **PLAY** (to -105; LEAN at -110, BEO is -115) | +4.9 | y |
| 4 | Woody Marks | Rush yards | U 26.5 | -104 | BKR | 2026-12-06T04:04Z | ~20 yds; usage | **PLAY** (to -110; LEAN at -115 or 24.5) | +4.4 | y |
| 5 | Mason Rudolph | Pass yards | U 158.5 | -104 | BKR | 2026-12-06T04:04Z | ~140 yds; matchup | LEAN | +3.9 | n (correlated with #3) |
| 6 | Nico Collins | Receptions (core four) | U 4.5 | -126 | BKR | 2026-12-06T04:04Z | ~4.0 rec; usage | LEAN | +3.2 | n |
| 7 | C.J. Stroud | Pass TDs (core four) | O 1.5 | +184 | BKR | 2026-12-06T04:04Z | ~1.35 exp pass TD; usage | LEAN | +2.1 | n (plus-money standalone only) |
| 8 | Jaylen Warren | Carries | O 16.5 | -109 | BKR | 2026-12-06T04:04Z | ~17.5 car; usage (weather + backup QB = volume reason) | LEAN | +2.4 | n |

Probabilities are shrunk halfway to the no-vig price. Raw/shrunk/no-vig: #1 60/53.5/46.9 · #2 60/53.5/47.0 · #3 57/52.1/47.2 · #4 58/53.6/49.2 · #5 57/53.1/49.1 · #6 60/56.8/53.7 · #7 38/35.9/33.9 · #8 55/52.6/50.2. These are judgment estimates; props have no calibrated model. [Source: scratch/w13-props-HOU_at_PIT/edges.py]

**Anytime TD candidates (7e, 7-leg).** DraftKings Predictions prices only, which are reference and not executable. BKR had no Sunday ATD board in its 04:04Z capture, and BetOnline had no ATD rows. All are PASS until a BKR/BEO row is captured: 1 Jaylen Warren +150 · 2 David Montgomery +186 · 3 Nico Collins +233 · 4 Rico Dowdle +285 · 5 Woody Marks +355 (Erickson: lead goal-line back) · 6 DK Metcalf +400 (Bogman +390) · 7 Pat Freiermuth +567 (Q, illness; 5 rec TDs). Under P6 only the top four are cash-eligible (under +350). The wind tilts scoring toward running backs. [Source: data/generated/props/draftkings-predictions-live-2026-12-05-texans-at-steelers.json, 2026-12-06T04:20Z]

**First-TD candidates (8a, promo only).** Warren +567 · Montgomery +733 · Collins +900 · Dowdle +1150 (DKP reference). On BKR, HOU to score first is -127, and a HOU 1Q TD is +147 vs PIT +159.

## Game script

BKR has HOU -2 / total 36.5 (Over -110 / Under -106), down from the AN open of HOU -3 / 41.5. Team totals are HOU 18.5 and PIT 17.5 [Source: bookmaker-live-2026-12-05-texans-at-steelers.json, 04:04Z]. The Open-Meteo forecast for kickoff is wind 38 km/h (24 mph), gusts 75 km/h (47 mph), 90% rain, 57F [Source: packet.weather]. The likely result is a run-first game with few possessions and short passing.

Mason Rudolph has one start in the PBP data (W12 vs DEN): 9/15 for 142 yards in a 27-5 win. In that game Warren had 20 carries and Dowdle 11. HOU's pass rush brings 30% pressure and an 8.9% sack rate. With Will Anderson playing and Danielle Hunter out, that pressure makes long Rudolph drop-backs costly. [Source: data/nflverse/2026/play_by_play_2026.csv.gz thru W12; HOU.md FTN pass-rush]

## QB / availability

- PIT QB is **Mason Rudolph**. Aaron Rodgers was benched and left the team (ESPN 12/03 and 12/04; AN primer home_qb; BKR/BEO post Rudolph props). The packet's `projected_starters.PIT` still says "Aaron Rodgers QB", which is stale (gate note).
- Final reports [steelers.com Week 13 injury report, 12/04]:
  - HOU Out: Boutte, Remigio, Hunter, Hansen, Hummel.
  - HOU Questionable: Tank Dell (shoulder, limited) and Marvin Harrison Jr. (hamstring, "expected to play").
  - PIT Out: Echols, Sawyer.
  - PIT Questionable: Pittman, Freiermuth (both full practice Friday) and Dunker.
- With Boutte out, about 31 targets come free. No Dell or Harrison prop is recommended because both are Questionable. If Dell is inactive, Collins U4.5 (#6) gets worse: drop it to PASS.
- Stroud was a full participant all week and carries no designation. Montgomery was full on Friday and cleared.

## Market

- The game total fell 5 points from the open (41.5 to 36.5), so weather is largely priced in. Stroud's yardage line is 217.5 against a season average near 273, and Rudolph's is 158.5.
- For that reason I avoid **yardage** Unders on Stroud (U217.5 is only a +2.0 LEAN) and target **counting** stats where the price still lags: INTs, receptions and completions.
- Splits are context only: 82% of bets and 71% of money are on the Over.

## Quantitative

- Stroud INTs: 4 in 389 attempts (1.0%). FTN INT-worthy rate is 2.3%. PIT defense has 7 INTs in 10 games. The Sharp worksheet says HOU has the league-low turnover rate (4.9% of possessions). Assuming about 32 attempts and a weather bump, expected INTs are about 0.5, so P(0) is about 60%. BEO prices the Over at -130.
- Metcalf receptions over the last five games: 2, 1, 2, 1, 3. He is a boundary field-stretcher, the role wind hurts most.
- Collins receptions: 3, 2, 4, 9, 3, 6.
- Marks: 7 carries for 13 yards in W12 once Montgomery returned (Montgomery had 26 and 13 carries in W11–12).
- Stroud has 2+ passing TDs in six straight games (Sharp worksheet; PBP agrees). The HOU TD total is O1.5 -190 at BEO.
- Simulator, context only (`--home-line 2 --total 36.5`): baseline under 50.0%. With `--total-adj -1.5` (wind 24 mph), under is 54.5%. Self-test passed.

## Expert agreement vs disagreement

- **Agree:** Erickson Montgomery U44.5 (priced only on the BEO builder at 41.5, so not carded). The source policy makes the AN-feed Under calls context only: Ammirante's Stroud U221.5 and Rudolph U163.5, Carty's Harrison U1.5, samuelsfarley's Marks U26.5.
- **Disagree:**
  - Bogman: Metcalf ATD +390 (expects Rudolph deep shots) and Dell O34.5 yards.
  - Welsh: Stroud O32.5 attempts and Freiermuth O14.5 yards.
  - Walder: Marks O1.5 receptions.
  - Solak: Hutchinson O2.5 receptions (BEO builder only).
  - Erickson: Marks ATD +350 (goal-line role). This does not conflict with the Marks yardage Under.

## Counter-case

1. The wind forecast eases. Stroud has to force throws to come back from behind. PIT's 17 takeaways regress toward the mean.
2. Rudolph is "more willing to take deep shots" (Bogman), so 2 to 3 contested catches is enough for Metcalf.
3. Rudolph trails and has to throw 30+ times.
4. Rain hurts Montgomery's 3.1 YPC and HOU feeds Marks in space.
5–8. If the wind is lighter, the HOU offense (2.35 pts/drive) scores more through the air.

## Ambiguity / missing data

- `missing_inputs[]` is empty.
- No executable ATD or first-TD rows (BKR Sunday ATD board not posted).
- BEO player-yardage and receptions rows are Props Builder (SGP) prices; I treated them as reference.
- There is no Freiermuth, Pittman, Harrison or Hutchinson row on BKR.
- The weather is one Open-Meteo snapshot; the web check (BetMGM page) showed no live values.
- Rudolph's sample is one start.

## Pre-kickoff delta checklist

- Inactives at 15:50 PT Sunday:
  - Dell or Harrison out: move Collins U4.5 to PASS and reconsider Hutchinson O2.5.
  - Freiermuth out: Metcalf U2.5 stays.
- Wind forecast drops below 25 km/h: downgrade #3 and #5 to LEAN and #1 to LEAN.
- Price crossings:
  - Stroud INT Under worse than -115.
  - Metcalf U2.5 worse than -115.
  - Rudolph cmp moves to 14.5 or worse than -105.
  - Marks U moves to 24.5.
- The BKR ATD board posts: reprice ATD candidates 1–4 against +350.

## Gate notes

1. `projected_starters.PIT` lists Rodgers. It is stale; Rudolph is confirmed by news, primer and both books.
2. The roster gate was not rerun; packet PASS at 7.8h.
3. Source policy: I read "every Action Network pick" as covering the AN expert-feed props (Ammirante, Carty, samuelsfarley, TAN Pod). They are context only and are not counted.
4. BKR Sunday ATD/FTD boards are unposted. ATD is priced on DKP (reference only), so every ATD is PASS.
5. BEO Props Builder rows are SGP-builder prices, not straight-bet evidence.
6. The weather web search returned no live forecast values; the packet's Open-Meteo forecast is used.
7. The injury web check succeeded (steelers.com).
