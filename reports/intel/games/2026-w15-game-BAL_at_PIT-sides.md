# BAL @ PIT — Week 15 game synthesis, pass `sides`

- As of: Fri 2026-12-18 ~6:20 PM PT (generated 2026-12-19T02:19Z)
- Kickoff: Sun 12/20 10:00 AM PT (18:00Z), Acrisure Stadium (open-air). Inactives are due about 8:30 AM PT Sunday.
- Packet built: 2026-12-19T02:13:36Z (`scratch/w15-game-synthesis-queue-sides.json`). roster_vet: **PASS** (roster age 1.9 h; 1 INFO, 2 UNVERIFIED)
- QBs (Andy-confirmed, `scratch/w15-qb-confirmations-1218.md`): **BAL Jacoby Brissett**, **PIT Mason Rudolph**

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **PIT -2.5 -113** | **LEAN** | model | PIT -3.25 | 0.75 pts | LEAN to -3 (-120). At -3.5 the lean flips to BAL. A PLAY would need about PIT pk, which won't happen. |
| TOTAL | **Under 39 -103** | **PLAY** (weather gate) | news | 38.25 | 0.75 pts | PLAY to u38.5 (-110). LEAN at 38 or lower, or if Sunday's forecast drops below 15 km/h sustained wind. |
| MONEYLINE / SU | PIT -144 | **PASS** | model | PIT -139 (58.1%) | +0.6 prob pts | Nothing playable. BAL +129 is not playable either. |
| SuperContest | PIT -2.5 (contest = BKR) | candidate: **n** | model | -3.25 | 0.75 pts | Use PIT only if a fifth pick is needed. |
| Pool | SU **PIT** | confidence **5/16** | | | | |

BKR prices come from the per-game prop board, captured 2026-12-19T02:03:48Z: PIT -2.5 -113 / BAL +2.5 -103, o39 -113 / u39 -103, ML PIT -144 / BAL +129. The game-lines paste, captured 02:02:33Z, shows the same numbers. [Source: data/generated/props/bookmaker-live-2026-12-18-ravens-at-steelers.json; bookmaker-gamelines-2026-12-18-week15.raw.txt]

## Game script
Both offenses are led by backup QBs. Expect a field-position game in 43°F with 18 km/h sustained wind and gusts to 47 km/h [Source: data/research-intel/review/2026-w15-weather-venue.json, built 2026-12-19T01:53Z]. PIT's defense is the better unit: EPA/play #8 against BAL's #25 [Source: team-dossiers/2026-w15 BAL.md, PIT.md, nflverse through W14]. PIT's offense is the weakest unit on the field. It ranks #25 in EPA/play, scores TDs on 36% of red-zone trips, and has scored 1.25 points per drive over the last three weeks (31st) [Source: dossier PIT.md; packet article_notes 17025, Hribar worksheet 12/16]. BAL creates more yardage (5.74 YPP), but its turnover margin is -9, and against teams with winning records it scores 1.20 points per drive (31st) [Source: dossier BAL.md; article_notes 17025]. The likely result is a one-score PIT win in the 20-17 range, so the 3-point margin matters a great deal [Source: simulator, P(margin = 3) = 15.6%].

## QB and availability (official Friday report: steelers.com/team/injury-report, 12/18)
- **PIT Out:** CB Sean Murphy-Bunting, LB Jack Sawyer, CB Donte Kent. **Questionable:** K Chris Boswell (back; limited all week). G Mason McCormick is on IR [dossier]. S DeShon Elliott is on IR [packet secondary_matchups, FantasyPros; needs review].
- **BAL Out:** LB/edge Trey Hendrickson (IR, per Andy's note), CB Nate Wiggins (concussion), CB Keyon Martin (concussion), WR Devontez Walker. **Questionable:** LB Mike Green, CB Bilhal Kone, K Tyler Loop (returning from IR; Riley Patterson is not expected to kick) [packet availability, ESPN 12/18 19:17Z]. Zay Flowers has no designation (full practice Friday). **Watch:** LT Ronnie Stanley and DE Calais Campbell both missed Friday practice but carry no designation, which may be rest. Nnamdi Madubuike was limited.
- **Lamar Jackson is on IR.** The Ravens have "not closed the door" on a return this season, but that has no bearing on Sunday [packet news_notes, PFT 12/15]. Mike McCarthy says PIT is "preparing Mason Rudolph to go beat Baltimore." Aaron Rodgers' relationship with the team has broken down publicly [packet news_notes, PFT 12/15]. Note that the packet's `projected_starters` still lists Rodgers. That is stale, and Andy's note governs.
- **If Boswell is OUT:** PIT kicks with a replacement in gusty wind. Field goals are worth less, which pushes the game further toward the Under and narrows PIT's margin. The spread lean goes neutral, so drop it toward BAL +2.5 or pass, and the Under PLAY firms up. **If Stanley is OUT:** BAL loses about 0.3 pts against a blitz-heavy front. That nudges the spread toward PIT and the total down.

## Market
- Movement: AN open PIT -3 (-105) / 39.5 (Sun 12/13 5 PM PT) → BKR PIT -2.5 -113 / 39. The spread moved half a point toward BAL even after Hendrickson went on IR. The price on PIT -2.5 is juiced, so the market is sitting near -2.75. The total dropped half a point. The AN primer lists a pre-QB-news total of 43.5 [Source: packet market.an_opener; an_primer.game.total_open].
- BKR vs SuperContest: the contest line is PIT -2.5, so there is no gap.
- Splits (context only, S13): 54% of spread bets and 67% of spread money on PIT; 74% of bets and 68% of money on the Over (AN 12/17 05:19Z). Splits are not a reason for any pick.

## Quantitative
- **Power ratings:** PIT SRS +1.53 (#14) vs BAL -5.08 (#25). Pythag: PIT .547, BAL .399. Prediction-market win-total medians: PIT 10.7, BAL 6.17 (context only).
- **Fair-lines model** (`reports/intel/w15-model/fair-lines-w15-fri2.json`, 02:13Z): model PIT -3.9 (SRS 6.62, DVOA +0.49, YPP -2.29, HFA 1.5, PIT -1.0 for Rudolph, BAL -1.0 for Brissett) → fair -3.2, a 0.7-pt edge on PIT. The model's fair total is 41.4 (Over by 1.9), but **that is not a reason to bet the total**: the backtest of fair-total edges of 2+ points went 11-23.
- **My view:** PIT -4.0 / 37.5. Hendrickson OUT plus both concussed BAL CBs, which came after the 12/15 adjustments, are worth +0.3. Boswell being Q in wind and PIT's three defensive Outs are worth -0.2. The total view comes from wind, two backup QBs, and PIT's red-zone failure.
- **FTN** (through W12; stale): BAL pressure rate allowed 33.8%. PIT allows 20.9% pressure. PIT's run defense is elite (32.6% success rate allowed). PIT's QB1 table still holds Rodgers' stats, and Rudolph's own splits are not in the packet.
- **Secondary matchups:** both secondaries rate "high" vulnerability, with BAL missing two CBs and PIT missing three CBs and S Elliott. This leans toward explosive plays (both teams have 8 plays of 50+ yards, tied for most in the NFL) and is the main risk to the Under. The coach names in that file are stale and were ignored.

**Simulator** (`scripts/intel/margin-simulator.mjs`; self-test passed)

| Run | Home line / total | margin_adj / total_adj | PIT cover | BAL cover | Over | Under (push) | PIT win |
|---|---|---|---|---|---|---|---|
| Baseline | -2.5 / 39 | 0 / 0 | 50.0% | 50.0% | 48.5% | 48.5% (3.0%) | 56.1% |
| Adjusted (BKR = SC line) | -2.5 / 39 | +1.5 / -1.5 | **53.9%** | 46.1% | 44.0% | **53.0%** (3.0%); 54.7% excluding push | 59.9% |
| Sensitivity | -3 / 39 | +1.0 / -1.5 | 48.5% (8.2% push) | 43.3% | | | |
| Sensitivity | -3.5 / 39 | +0.5 / -1.5 | 51.3% | 48.7% | | | |

Shrinking halfway to no-vig: PIT -2.5 is 53.9% raw against 51.1% no-vig, stated as **52.5%**. Under 39 is 54.7% raw (excluding push) against 48.9% no-vig, stated as **51.8%**. PIT ML is 58.8% raw (excluding ties) against 57.5% no-vig, stated as **58.1%**.

## Expert, podcast and article agreement (all context only; podcast files are pending Andy's review)
- **PIT:** Andrew Erickson (BettingPros primer, -2.5), Steve Makinen (VSiN best bet, -2.5), PFT score prediction PIT 19-13, Matt Perrault (BettingPros YT, -3; taped before W14 MNF), Kendra Middleton (Action Network YT).
- **BAL:** Simon Hunter (Sharp or Square, +2.5; two episodes, counted as one opinion), Chad Millman (Sharp or Square, +2.5; Nick Giffen's luck-ranking side), Dave Tuley and Wes Reynolds (VSiN, Ravens +8.5 teaser legs; those aren't comparable to the full-game number).
- The expert vote in the fair-lines file is 2-2. On totals, PFT's 19-13 implies 32, which flags the Under. The AN Bet Labs "Low Totals, High Wind" Under system (199-144) is context only. **Neither drives the pick.**

## Counter-case
- **PIT -2.5:** BAL is the more efficient offense by YPP and EPA. Brissett just threw for 303 yards and 3 TDs against TB. Rudolph has 2 TDs in three games and drew a public sideline rebuke from DK Metcalf after his Week 14 interception. PIT's offense is 31st in points per drive over three weeks. Short divisional lines in this series land within 7 points, and a 20-17 or 17-14 PIT win is a push or loss at -3. PIT's three CB Outs face BAL's healthy top WR (Flowers) and Bateman.
- **Under 39:** Both secondaries are depleted, Hendrickson's absence weakens BAL's rush, and these teams have the most 50+ yard plays in the league. The model's fair total is 41.4. One short field off a turnover (BAL has given the ball away 20 times) can push the game past 39 even in wind. Gust forecasts are noisy.
- **ML PASS:** if Boswell plays and BAL keeps leaking turnovers, PIT at -144 is fair to slightly cheap. The edge is too small to act on.

## Ambiguity and missing data
- The packet's `projected_starters` lists Rodgers as PIT QB, which is stale. Andy's note (Rudolph) governs. Rudolph-specific efficiency is not in the packet.
- FTN data is stale (through W12). The coverage notes in `secondary_matchups` carry stale coach names. S DeShon Elliott's IR status comes from FantasyPros only.
- The availability feed showed Kone on IR in the 12/15 dossier, but the official Friday report lists him as Questionable. Stanley and Campbell missed Friday practice without a designation.
- Weather is a single Open-Meteo hourly forecast, about 40 hours before kickoff.
- AN primer `total_open` 43.5 vs AN opener 39.5. The 43.5 most likely predates the QB news.
- `expert_picks_pull` is empty. The YouTube rows were labeled approved, but per the coordinator they are unapproved context.

## Pre-kickoff delta checklist
1. **Boswell inactive** → spread goes to neutral or BAL lean; Under firms up.
2. **Sunday wind forecast below 15 km/h sustained** → Under drops to LEAN.
3. **PIT -3 (-120 or longer)** → still LEAN. **PIT -3.5** → flip to a BAL +3.5 LEAN.
4. **Total at 38 or lower** → Under drops to LEAN. **40 or higher** → Under PLAY strengthens if the wind holds.
5. **Stanley OUT** → small PIT and Under nudge. **Loop inactive** → BAL kicking downgrade (Patterson).
6. Any PIT QB change away from Rudolph (Allar, or a Rodgers surprise) → rerun the side.
7. Inactives at about 8:30 AM PT Sunday.

## Gate notes
- missing_inputs: none. roster_vet PASS (1.9 h). Kickoff has not passed.
- QB facts come from Andy's operator notes, which override the stale Rodgers entry in `projected_starters`.
- I pulled the Friday injury report live from steelers.com (game-status page dated 12/18). The packet's availability feed has known misclassification bugs, so the official report took precedence.
- Podcast and YouTube picks were treated as unapproved context. Expert sides and splits are context only (S6/S13).
- FTN is stale through W12 and was not refreshed (weekly only, by design).
