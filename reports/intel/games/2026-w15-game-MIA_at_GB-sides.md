# MIA @ GB — Week 15 game synthesis, pass: sides
As of Fri 2026-12-18 ~6:20 PM PT · Kickoff Sun 12/20 10:00 AM PT (Lambeau, open air) · Packet built 2026-12-19T02:13:36Z · roster_vet PASS (roster source 2026-12-18T23:34Z, 1.9 h old at build)

## Recommendation box
- **SPREAD: MIA +14 -108 (BKR) | LEAN | model | fair GB -13.6 | edge 0.4 pts | becomes a PLAY only at MIA +15.5 or better (not offered); at +13.5 it's a coin flip (fair -13.6 shades GB by 0.1)**
- **TOTAL: Under 42.5 -113 (BKR) | PLAY (gate met: wind 19.2 km/h sustained, 35 km/h gusts) | news (weather forecast) | fair 41.5 | edge 1.0 pt | PLAY to 42 -115; LEAN at 41.5 or lower, or if the forecast wind drops below 15 km/h.** The price edge is thin, about 1 point of probability over no-vig.
- **MONEYLINE / SU: PASS | GB to win straight up** (GB -1006 / MIA +704; the sim gives MIA 15.6% raw, 13.8% after shrinking, vs 12.0% no-vig; at 14-point tails the margin model is least trustworthy, and there's no non-model reason)
- **SuperContest (GB -13.5): not a candidate.** Fair -13.6 vs -13.5 is no edge either way (sim at the contest line: GB 50.3% / MIA 49.7%).
- **Pool:** GB straight up, **confidence 16** (largest favorite on the BKR board; SEA -11 is next).
- Card-fit: spread `parlay_leg_ok` n (a LEAN is never a cash leg); total `parlay_leg_ok` y but thin, better as a straight bet; `standalone_preferred` n for both.

## Game script
GB should move the ball through the air against a Miami pass defense allowing 0.189 EPA per dropback and +2.0% CPOE [Source: FTN team-defense/passing-analytics, ftn-stats-iq-weekly-synthesis-context-latest.json, gen 2026-12-17T18:08Z]. Miami's offense scores 1.57 pts/drive, ranks #30 in EPA/play (-0.104) and is sacked on 9.4% of dropbacks [Source: team_dossiers MIA.md, through W14], while GB pressures 28.5% of dropbacks (FTN). BKR has GB -7.5 in the first half and a GB team total of 27.5 (over -129) vs Miami 13.5 [Source: prop_boards.bookmaker, capturedAt 2026-12-19T02:05:29Z]. The most likely path is GB up two scores at half and running the clock in 38°F with gusty wind (gusts 35 km/h), with Miami chasing backdoor points late. The median simulated margin is 14, exactly the number, and the push chance at 14 is 2.6%.

## QB / availability
- **MIA:** Kyle McCord starts (Andy-confirmed) [Source: qb_operator_notes, scratch/w15-qb-confirmations-1218.md]. Malik Willis is **Questionable** (groin; limited Wed/Thu/Fri) [Source: NFL.com official injury report, report_date 2026-12-18, via the nfl-com injury_report feed]. **If Willis is active and starts**, drop the model's -1.5 MIA QB adjustment: fair goes to about GB -12.8, the MIA +14 edge becomes 1.2 (sim MIA cover 53.7% excl. push), still a LEAN; the Under leans slightly weaker because of his running, but the wind basis holds. Inactives come out **Sun 8:30 AM PT**.
- MIA other: S Dante Trader Jr. **Doubtful**; RB Ollie Gordon II, LB Trey Moore and S Zayne Anderson **Q**. TE Greg Dulcich, WR Caleb Douglas and OT Austin Jackson carry no designation (NFL.com 12/18).
- **GB:** **OUT**: DT Warren Brinson, DT Karl Brooks, CB Brandon Cisse, LB Collin Oliver. **Q**: G Aaron Banks, CB Kamal Hadden, WR Skyy Moore. Micah Parsons (knee, limited all week) and Josh Jacobs carry **no designation**, so both are expected to play (NFL.com 12/18). TE Tucker Kraft is out for the season [Source: news_notes, PFT 2026-12-17].
- Two interior DTs out thins GB's run defense, but Miami's run game is poor (EPA/att -0.145, FTN), so the effect is small.

## Market
- **AN open** (Sun 12/13): GB -13.5 (-112), total 42.5, ML GB -1020 / MIA +730 [Source: market.an_opener]. **BKR now**: GB -14 -108 / MIA +14 -108, o42.5 -103 / u42.5 -113, ML GB -1006 / MIA +704 [Source: bookmaker-gamelines-2026-12-18-week15.raw.txt, 02:02:33Z; the per-game board at 02:05:29Z is identical]. The spread has moved 0.5 toward GB, through the 14 key number. The total is unchanged, but the Under is now juiced (-113), so the market drifted slightly toward the Under.
- **BKR vs SuperContest:** contest GB -13.5 vs BKR -14, so the contest gives GB 0.5 better and MIA 0.5 worse.
- Other BKR rows: 4Q GB -2.5 -116 / MIA +2.5 -101. BKR has **posted no Miami QB props** (only Love's: 280.5 yds, 2.5 TD u-184), consistent with the open QB question.
- Splits (AN 12/17): 81% of bets / 83% of money on GB, and 80% / 82% on the Over. **Context only (S13), not a reason.**

## Quantitative
- Power: SRS MIA -7.47 (#28) vs GB +1.83 (#13); model ranks #32 vs #15 [Source: power_ratings]. Fair-lines components: SRS 9.3, DVOA 11.1, YPP 9.9, HFA 1.5, MIA QB adjustment -1.5 → model -13.1 → **fair -13.6**, edge 0.4 to MIA; model fair total 43.1 (+0.6 Over; not a reason under the totals rule) [Source: reports/intel/w15-model/fair-lines-w15-fri2.json, 2026-12-19T02:13Z].
- Prediction markets: GB make-playoffs 20%; MIA median wins 2.27 [Source: prediction_markets]. Context only.
- Secondary: GB is missing CB Cisse (OUT, outside CB2), which boosts boundary and slot looks for MIA WRs. MIA is missing its slot CB (IR) and Trader (Doubtful), which boosts GB's slot and TE-middle routes, though Kraft's absence blunts the TE angle [Source: secondary_matchups, file mtime 2026-12-18T23:00Z].

| Sim run | MIA cover (excl push) | Under 42.5 | GB win |
|---|---|---|---|
| Baseline -14 / 42.5 | 0.500 (push 0.026) | 0.500 | 0.851 |
| Adjusted -14, margin -0.4, total -1.0 | **0.512** | **0.530** | 0.844 |
| SuperContest -13.5, margin +0.1, total -1.0 | 0.497 | 0.530 | 0.845 |
| Willis-in scenario -14, margin -1.2 | 0.537 | n/a | 0.830 |

Adjustments: margin -0.4 (model fair -13.6 vs -14); total -1.0 (wind 19.2 km/h sustained, 35 km/h gusts, 38°F, forecast as of Fri evening [Source: data/research-intel/review/2026-w15-weather-venue.json, captured 2026-12-19T01:53Z]). Shrunk probabilities: MIA cover 50.6% (raw 51.2%, no-vig 50.0%); Under 52.1% (raw 53.0%, no-vig 51.1%).

## Expert / podcast / article agreement
- **MIA side:** Dave Tuley (VSiN) best bet MIA +13.5. Priced at +13.5, now +14, so the number has moved 0.5 in his favor. Pat Fitzmaurice (BettingPros YouTube, approved) MIA +13.5, but his premise was Willis returning, and McCord now starts. Steve Fezzik (Ross Tucker show) MIA +3.5 in the 4Q, a parlay leg that isn't comparable to the full game (BKR 4Q is now +2.5). Andrew Erickson (BettingPros primer) MIA ML, from an unapproved transcript file.
- **GB side:** PFT projects GB 30-17. A 13-point margin would actually cover MIA +13.5, and their implied total of 47 points to the Over (expert total, flag only). VSiN survivor column: Packers.
- Under rules S6/S13, every expert spread and ML pick above (plus the AN/VSiN/Ross Tucker trends) is **context only** and appears in no pick's reasons.

## Counter-case
- **MIA +14:** GB is playing for its playoff life after blowing a 17-point lead to BUF. Love against the #27 EPA defense, missing its slot CB and strong safety, could reach 30+ while McCord's sack-prone offense stalls. A 28-13 type game covers GB -14, and the history of warm-weather teams in sub-40°F road games cuts against Miami (AN trend, context only).
- **Under 42.5:** 19 km/h is moderate (about 12 mph), not game-changing. GB's team total is juiced over 27.5. The model fair total is 43.1. Blowouts produce garbage-time scoring both ways, and if Willis plays he adds rushing yards and red-zone scoring.
- **ML PASS / GB SU:** Miami's staff knows GB's personnel (former GB DC Hafley is now MIA HC), and GB has collapsed late twice recently.

## Ambiguity / missing data
- The availability feed tags Willis's event_type as "IR" while its summary and NFL.com say Q (a known misclassification). The dossier (12/15) still lists Willis on IR.
- The AN primer lists total_open 44.5, while the openers file says 42.5 (12/14 01:09Z). Opener movement here uses the openers file.
- fair-lines-w15-fri2 uses DK-style prices (-106/-114); BKR is -108/-108.
- Weather is a max over kickoff plus 3 h from a Friday forecast, and the file labels materiality "low" even though 19.2 km/h clears the 15 km/h gate.
- Projected starters withheld Parsons "pending confirmation"; NFL.com shows him with no designation.
- McCord has no FTN QB table; the quantitative QB read relies on the fair-lines adjustment.

## Pre-kickoff delta checklist
1. Sun 8:30 AM PT inactives: if Willis is active and named the starter, MIA edge → 1.2 (still LEAN); the Under stays a PLAY unless the wind also drops.
2. If BKR moves to GB -13.5, the MIA lean is gone (coin flip). At MIA +15.5 or better, the spread upgrades to a PLAY.
3. Total at 42: still a PLAY. At 41.5 or lower: LEAN. If the Sat/Sun forecast shows sustained wind under 15 km/h: LEAN.
4. If Parsons is a surprise inactive, shade +0.5 to MIA and toward the Over.
5. MIA ML stays PASS unless a non-model reason appears.

## Gate notes
1. missing_inputs: none.
2. Roster: queue roster_vet PASS (1.9 h old at build; totals INFO 1 / UNVERIFIED 2, slate-wide).
3. Kickoff not passed.
4. Player statuses come from qb_operator_notes and the NFL.com official Friday report (report_date 2026-12-18), not memory.
5. Willis in/out scenarios are presented above.
6. Friday injury report: one web search returned stale or irrelevant results, so the official NFL.com injury feed (nfl-com provider) was used for both teams.
7. The secondary_matchups coverage notes carry stale coach names (Hafley listed as GB DC; the dossier has him as MIA HC); those names were ignored.
8. Podcast pick files are pending Andy's review and were treated as unapproved context.
