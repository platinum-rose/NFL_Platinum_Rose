# DAL @ SEA — Week 13 game synthesis, PROPS pass

As of 2026-12-05 21:20 PT · Kickoff Mon 12/07 17:15 PT (MNF, Lumen Field, open air) · packet built 2026-12-06T04:30Z · roster_vet **PASS** (7.8h)
Boards: BKR `bookmaker-live-2026-12-05-cowboys-at-seahawks.json` (capturedAt 2026-12-06T04:05:16Z), BetOnline (BOL) `betonline-live-2026-12-06-cowboys-at-seahawks.json` (04:10:54Z), DK Predictions (reference only, 04:20:23Z). BKR has no JSN/Kupp/Shaheed receiving rows; those price on BOL.

## Recommendation box

| Player | Market | Line | Price | Book | capturedAt | Projection / basis | Status | edge_prob | parlay_leg_ok |
|---|---|---|---|---|---|---|---|---|---|
| Dak Prescott | Pass yds **Under** | 254.5 | -112 (BKR -123) | BOL | 04:10:54Z | ~230; SEA allows 172/g, never >247 / matchup | **PLAY** | +6.6 (vs BKR +4.9) | y |
| AJ Barner | Rec yds **Under** | 24.5 | -107 | BKR | 04:05:16Z | under in 9/11, median 16 / usage | **PLAY** | +8.1 | y |
| Rashid Shaheed | Rec yds **Under** | 24.5 | -112 | BOL | 04:10:54Z | under in 7/9, median 14; Horton role up / news | **PLAY** | +8.1 | y |
| Cooper Kupp | Receptions **Under** (core-four) | 2.5 | -123 | BOL | 04:10:54Z | <=2 in 7/11 / usage | **PLAY** (marginal) | +4.1 | y |
| Jaxon Smith-Njigba | Rec yds Over | 113.5 | -114 | BOL | 04:10:54Z | 121/g with Darnold; 10.6 tgt/g / usage | LEAN | +3.5 | y |
| Zach Charbonnet | Rush yds Over | 78.5 | -126 | BKR | 04:05:16Z | feature back after Price ACL / news | LEAN | +2.2 | y (rung: carries O18.5 -143) |
| Sam Darnold | Completions Under | 20.5 | -109 | BKR | 04:05:16Z | 5/7 starts under / usage | LEAN | +2.4 | y |
| Sam Darnold | Pass TDs Under (core-four) | 2.5 | -202 | BKR | 04:05:16Z | mean ~2.0 / matchup | LEAN | +1.8 | y (short leg) |

Probabilities are shrunk halfway to the no-vig price; raw values are in the JSON. Price-sensitivity: Dak PLAY to 249.5 -115 (LEAN at 244.5). Barner PLAY to 22.5. Shaheed PLAY to 22.5 -120. Kupp PLAY to -130. JSN becomes a PLAY at 109.5 or lower and a PASS at 116.5+. Charbonnet becomes a PLAY at 74.5. No alt rush-yards ladder was captured; the carries ladder (O18.5 -143 / O17.5 -218, BKR) is the lower rung.

**PASS:** Lamb 84.5 yds / 7.5 rec, Pickens 63.5 / 5.5, Javonte 55.5 rush / 16.5 car, Dak 1.5 TD (core-four, no-vig ~52/48, no edge), Darnold 245.5 yds (an Over needs a volume reason and has none), Emanuel Wilson (role unverified).

**7e ATD candidates (BKR, cash-eligible under +350):** JSN -209 (anchor; DKP ref -156, so BKR is expensive), Javonte Williams -145 (15 TD, scored in 10/12), Kupp +238 (scored in 3 of his last 4 games), Lamb +100 (PASS for cash; DKP +138), Pickens +160, Barner +180, Charbonnet -267 (avoid; 0 TD since his return, DKP -163). Dak +533 is promo-only.
**8a First-TD (promo-only):** JSN +489 (fair ~+400), Kupp +1053, Javonte +527 (pass), Dak +1395 longshot.

## Game script
The sides pass on this game leans DAL +7 and Under 51.5. SEA (the #4 EPA defense) should hold Dallas's #2 offense below its 31 PPG while leaning on Charbonnet against a run defense allowing 145 yds/g. Darnold throws mostly to JSN. Every PLAY is an Under on a secondary pass-catcher or on Dak against Seattle's pass defense. All of them fit a 27-20 type of game.

## QB / availability
- Darnold starts (Macdonald 11/30). Lock is out for the season (elbow), Milroe is QB2 and Mullens was signed. **If Darnold is pulled**, kill the JSN Over. The Darnold Unders and Kupp/Barner Unders get stronger.
- Official report [seahawks.com, cached 2026-12-06T01:57Z]: **SEA OUT** Lucas (RT), Bradford (G), Reed, Price (RB, out for the season with a torn ACL). Nelson (LG) returns. **DAL OUT** Ferguson (TE1), Turpin, Mingo, Overton, Bass. **Questionable:** Booker (G), Lawrence (DE). Kupp (hip) has no designation. Charbonnet (shoulder) was a full participant Thu/Fri [CBS].
- Darnold was sacked 9 times in W12 and has been pressured on 43% of dropbacks [article_notes, Sharp Worksheet]. He has thrown an INT in all 7 of his starts (11 INT). No INT row was captured, so there is no pick.

## Market
- JSN yards opened at 105.5 and moved to 109.5 (AN primer, Evan Abrams), then to 113.5 at BOL. Charbonnet rush yards moved from 68.5 to 78.5 after the Price news. Dak 254.5 has not moved between BKR and BOL; the BOL Under is cheaper.
- Splits: 77% of the money is on the game Over (context only, S13).

## Quantitative
- Seattle has allowed 178/95/183/189/189/107/165/247/166/143/225 passing yards, against a league average of 233. Opposing QBs include Mahomes, Herbert, Purdy (twice) and Nix. Dak's mean of 278 came mostly against bottom-10 defenses [PFF note].
- Dallas allows 258 pass yds/g, 2.0 pass TD/g and the most 20+ yard plays (58). It also has only 5 INTs [nflverse pbp; FTN through W11].
- Barner's yardage: 13, 8, 69, 12, 20, 16, 42, 23, 7, 19, 16. Shaheed's: 4, 35, 14, 20, 23, 66, 1, 8, 0. Kupp's receptions: 2, 2, 4, 1, 2, 5, 2, 1, 3, 1, 4.
- No simulator run: props have no calibrated joint model.

## Experts (this matchup, Week 13)
- **For:** Alex Hinton (o109.5), Doug Kezirian (o109.5) and Frank Ammirante (o110.5) on the JSN yards Over. They priced 3-4 yards under today's number. Ammirante also has Darnold o244.5, which is a PASS here. Warren Sharp has JSN longest reception o30.5 (not on any captured board). Judah Fortgang (PFF) has ATD on Javonte (tier 1) and JSN. Scott Bogman (BettingPros) has Charbonnet o68.5, which is now stale by 10 yards.
- **Against these picks:** Chris Welsh (BettingPros) is on Kupp o23.5 yds; this report has the Kupp receptions Under. Bogman is on Dak o1.5 TD (PASS here). The TAN Pod has Pickens ATD +160 and Barner ATD +185, both fades at BKR prices.
- Dropped: a JSN 90+ selection that was from W12 vs SF, plus the other-game rows in article_selections.

## Counter-case
- **Dak U254.5:** He has cleared it in 9 of 12 games. As a 7-point dog he may throw 40+ times, and garbage time inflates yardage.
- **Barner / Shaheed Unders:** One seam or deep ball clears 24.5, and Dallas gives up explosive plays.
- **Kupp U2.5:** He has 4 catches in 2 of his last 3 games, and Dallas leaves receivers open on 68.7% of targets.
- **JSN Over:** This is the highest WR line in 4 seasons. A 9-sack-type game caps him (51 yards in W9).
- **Charbonnet Over:** Two OL starters are out, Seattle's run game is poor (EPA/att -0.197) and Wilson/Jones may vulture carries.
- **Darnold Unders:** If Dallas leads, Darnold throws 35+ times.

## Ambiguity / missing data
- BKR has no rows for JSN/Kupp/Shaheed, INT, tackles or longest reception.
- Emanuel Wilson had 0 carries W8-W12 and his role is unverified.
- ATD no-vig figures are estimates: the board is one-way, so ~5% hold is assumed.
- The pbp data excludes kneels and 2-pt plays. FTN data is stale (W10/W11).

## Pre-kickoff delta checklist
1. Inactives at ~15:45 PT Mon: check Darnold, JSN, Kupp, Shaheed, Horton, Charbonnet, Barner, Booker and Lawrence.
2. QB change: kill the JSN Over and upgrade the Darnold Unders.
3. Price crossings: Dak 249.5 / 244.5, JSN 109.5 / 116.5, Charbonnet 74.5.
4. If BKR posts Kupp or Shaheed rows, re-price and take the better number.
5. If sustained wind goes above 25 km/h (forecast is 16, gusts 36), the passing Unders get stronger.

## Gate notes
- missing_inputs flagged the BOL board as thin (98 rows). It still has 72 props-builder rows that cover the players BKR lacks.
- roster_vet is PASS. The only DAL/SEA flag is Irvin Charles (UNVERIFIED), who is not used.
- The availability feed marks JSN UNKNOWN (a misclassification); he has no designation on the official report.
- Kickoff has not passed. Web search worked (Firecrawl). No gate stopped the run.
