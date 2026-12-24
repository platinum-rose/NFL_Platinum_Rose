# HOU @ PHI: Week 16 game synthesis, pass SIDES

As of Wed 12/23 16:45 PT · Kickoff Thu 12/24 17:15 PT (Lincoln Financial Field, outdoors) · packet built 2026-12-24T00:37:49.372153+00:00 · roster_vet: MISSING · proposals only, no stakes

## 1. Recommendation box
- **SPREAD: HOU -7 -118 (Bookmaker 12/23 1:22 PM PT) | LEAN | model | fair HOU -7.9 | edge 0.9 | PLAY only at HOU -5.5 or better; flips to a PHI lean at HOU -8.5**
- **TOTAL: Under 35.5 -108 (Bookmaker 12/23 1:22 PM PT) | PLAY, thin | news (wind, rain, QB) | fair 34.0 (my view) | edge 1.5 | play to 35.5 -109; LEAN at 35 or lower**
- **MONEYLINE: PASS (HOU -360 / PHI +301). Straight-up winner HOU.**
- **SuperContest: not a candidate, no line yet.**
- **Pool: HOU straight up, confidence 14 of 16.**

DraftKings at 4:33 PM PT: HOU -7 -113, PHI +7 -106, Under 35.5 -107, HOU -359, PHI +287. Numbers match Bookmaker. HOU -7 is five cents cheaper and the Under one cent cheaper at DraftKings; PHI +7 is nine cents better at Bookmaker (+103). [Source: reports/intel/w16-model/dk-lines-2026-12-23-1633.json]

## 2. Game script
Two eliminated teams on a short week. Philadelphia starts Tanner McKee behind a line allowing a 9.1% sack rate, and Tank Bigsby becomes the lead back. Houston has the better roster but a poor run game: -0.218 EPA per attempt and a 24.4% stuff rate. [Source: team dossiers HOU/PHI, FTN tables through W15] Expect short throws in the rain, stalled drives and field position football. Houston most likely leads by one score and grinds. A 20-13 type game lands on the spread and under the total.

## 3. QB and availability
Final designations, packet and web agree. [Source: qb_operator_notes, ESPN 2026-12-24T00:33Z; [TeamRankings injury page](https://www.teamrankings.com/nfl/matchup/texans-eagles-week-16-2026/injuries), stored 12/23 3:31 PM PT]
- **PHI out:** RB Barkley (IR), QB Milton (IR), DT Byron Young (IR), CB Woolen, RB Shipley, WR Darius Cooper. **Questionable:** DT Jalen Carter (no practice all week), CB Jonathan Jones, CB Ringo. DeVonta Smith and Goedert carry no designation.
- **HOU out:** G Ed Ingram, LB To'oTo'o, DT Togiai, TE Klein. **Questionable:** WR Tank Dell.
- **If Carter is out:** I would add about 0.5 to Houston before the halfway shrink (fair near HOU -8.2). Still a LEAN. **If Carter plays,** Houston's run game has even less to offer and the Under gains slightly.
- **If Jones and Ringo are both out** with Woolen already out, Houston's passing game improves. That is the main injury threat to the Under.
- **If Dell is out,** Houston loses its best recent separator; small help to the Under.

## 4. Market
- Action Network open (12/20 5:00 PM PT cutoff): HOU -8, total 37.5. Now HOU -7 and 35.5. The side moved one point toward PHI and the total fell two points. [Source: market.an_opener]
- The spread has stayed at 7 through the Barkley IR news, so the market treated that loss as small.
- Bookmaker's two-sided price (-118 / +103) shades to HOU: no-vig HOU cover is 52.4%.
- BetOnline is at HOU -7.5 +100 / PHI +7.5 -120. [Source: fair_line_model.consensus_info] That is another half point across the key number 7, information only.
- Splits (context only): HOU 51% of spread bets and 59% of money; Over 80% of bets and 69% of money. Not used as a reason.
- SuperContest line: missing, so no contest gap can be computed.

## 5. Quantitative
| Item | HOU | PHI |
|---|---|---|
| SRS (rank) | +1.03 (15) | -7.97 (29) |
| Net points per game | +2.0 | -7.5 |
| EPA/play offense | 0.005 (15) | -0.110 (31) |
| EPA/play defense | -0.015 (12) | 0.077 (28) |
| One-score record | 2-8 | 4-5 |

[Source: power_ratings; team dossiers, through W15]

**Fair line.** Model HOU -8.9; halfway to market gives HOU -7.9. It already carries PHI -1.5 for McKee, Barkley and Carter's missed practices. I add nothing: Houston's losses (Ingram, To'oTo'o, Togiai) and Philadelphia's extra losses (Woolen, Young) roughly cancel, and neither group is in the model. [Source: fair_line_model; fair_lines_w16.py ADJ]

**Fair total.** The model says 39.6, which points Over by 4.1. Under the rules that is not a reason (edges of 2+ went 11-23), and it contains no weather input. My 34.0 is a separate view versus market: -1.5 for wind, rain and McKee. The market has already moved two points, so I kept the adjustment small.

**Base rates I ran** on the repo's play-by-play files, 2022 through 2026 W15, against closing totals: outdoor games with recorded wind of 11+ mph went 94-71 Under; totals of 38 or less went 63-47 Under; games whose weather text mentions rain went 51-24 Under. The rain sample is small and uses observed weather, not a forecast. In 2026 alone the wind sample is only 4-4. [Source: data/nflverse/2022-2026 play_by_play]

| Simulator at PHI +7, total 35.5 | Baseline | Adjusted (margin -0.9, total -1.5) |
|---|---|---|
| HOU cover, pushes excluded | 50.0% | 52.6% |
| Under | 50.0% | 54.5% |
| HOU wins, ties excluded | 73.9% | 75.8% |
| Push on 7 | 5.6% | 5.5% |

Shrunk halfway to no-vig: HOU cover 52.5%, Under 52.3%, HOU win 75.8%. Break-even at -118 is 54.1%, so **HOU -7 at Bookmaker's price is not a good bet even though the direction is right.** Break-even at -108 is 51.9%, so the Under clears by a sliver.

**Weather row:** 52F, 100% rain chance, 4.3 mm in the kickoff hour, wind 18.2 km/h, gusts 37.4 km/h, materiality high. This passes the 15 km/h Under gate. [Source: weather, file 2026-12-24T00:35Z] An older forecast quoted by [Covers](https://www.covers.com/nfl/texans-vs-eagles-prediction-picks-odds-early-leans-week-16-2026) on 12/21 had winds up to 12 mph (about 19 km/h).

## 6. Expert, podcast and article views
Context only for sides, flag only for totals; none counts toward a pick. YouTube picks are **pending Andy's review**, and most predate the Barkley news.
- **HOU:** Tara Roberts and Scott Bogman (BettingPros) -7; Joe Holka moneyline, copying a trader; Simon Hunter, second half. Doug Ziefel (Action Network) moved from PHI +7 on 12/22 to HOU -7 on 12/23.
- **PHI:** Steve Fezzik and Ross Tucker +7, two units each; Zachary Cohen (VSiN) +7.5 and moneyline; Walter Football +7, zero units.
- **Under:** Ryan Wormeli and Andrew Erickson at 37.5; Walter Football at 36.5. Bogman said Houston and the Under, then advised avoiding the total. All were priced one to two points higher than today.
- **External ratings (context):** Koerner HOU -6.9, made before the Barkley IR. The luck score is a mild lean toward HOU, below its own threshold.

## 7. Counter-case
- **Against HOU -7:** Houston has scored 10, 19 and 10 in its last three and is 2-8 in one-score games. Seven points is large against a 35.5 total, and rain compresses margins. Koerner's number sits below 7. PHI +7 +103 is the better price if you dislike the model.
- **Against the Under:** two points of value are gone. Philadelphia allows 26.1 per game and is missing corners, Houston's defense is without To'oTo'o and Togiai, and short fields from wet-ball turnovers score quickly. The model disagrees by four points.
- **Against HOU straight up:** McKee was named the starter on Tuesday, so he had the week's practice reps, and Houston has lost three straight.

## 8. Ambiguity and missing data
- Roster vet and SuperContest files are missing. Named players were checked in the ESPN roster file (2026-12-24T00:35Z).
- Bookmaker is about three hours older than DraftKings; no recapture was possible.
- The packet's Action Network open is 37.5 but its primer block says 38.5. I used 37.5.
- The coverage note names a Philadelphia coordinator that the dossier does not confirm; ignored. It also lists Darius Cooper, who is out, as a target.
- A primer system tag says Houston opened as an underdog, which conflicts with the HOU -8 open; ignored.

## 9. Pre-kickoff delta checklist
1. Inactives at 3:45 PM PT: Carter, Jones, Ringo, Dell.
2. Recheck wind. Below 15 km/h with light rain, the Under drops to LEAN.
3. Total 35 or lower: LEAN. Total 36.5 or higher with the forecast unchanged: stronger PLAY.
4. HOU -5.5 or better: PLAY. HOU -8.5: PHI becomes the lean.
5. McKee or Stroud scratched: rerun everything.

## 10. Gate notes
- roster_vet missing: advisory, treated as unverified and hand checked.
- SuperContest line missing: supercontest_candidate false.
- Spread edge is model-only and below 2.0, so LEAN. Backtest of 2+ edges is 24-16, not yet proven.
- Under passes on wind. McKee for Milton is a small downgrade (model rule -0.6), so weather carries this pick.
- No gate stopped the run.
