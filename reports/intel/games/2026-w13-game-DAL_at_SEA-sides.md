# 2026 W13 — DAL @ SEA — game synthesis, pass: sides

As-of: Sat 2026-12-05 ~21:00 PT · Kickoff: Mon 12/07 17:15 PT (MNF, Lumen Field, open air) · Packet built 2026-12-06T04:29:56Z · roster_vet PASS (roster 2026-12-05T20:43Z, 7.8h; 6 UNVERIFIED rows) [Source: scratch/w13-game-synthesis-queue-sides.json]

## Recommendation box

- **SPREAD: DAL +7 -109 (BKR) | LEAN | model | fair SEA -6.0 | edge 1.0 pt | PLAY at DAL +8 or better; LEAN at +7/+6.5; no edge at +6.** Model view SEA by 5.0. Sim, adjusted: DAL cover 52.7%, push 5.6% (55.8% excluding pushes; raw). Shrunk halfway to the no-vig 50.2%: 53.0%.
- **TOTAL: Under 51.5 -105 (BKR) | LEAN | news | fair 50.75 | edge 0.75 pt | LEAN at 51+; PLAY only if Monday's forecast confirms 15+ km/h sustained wind with rain.** Sim Under: 54.5% raw, 51.9% shrunk (no-vig 49.3%).
- **MONEYLINE/SU: PASS** (DAL +272: 32.8% raw excluding ties, 29.4% shrunk, against 26.9% breakeven. Thin, and the moneyline has no PLAY standard). **Straight-up winner: SEA.**
- **SuperContest: DAL +6.5 = n** (0.5-pt edge at the contest line; 54.1% raw, 52.0% shrunk; the contest line loses the 7).
- **Pool: SEA SU, confidence 10/16.**

## Game script
SEA's defense is elite (EPA/play allowed -0.097, #4; 1.49 points per drive allowed, 2nd), and its offense is weak (EPA -0.037, #19; 1.68 points per drive over the last six games, 22nd). DAL is the opposite: offense #2 (0.150) and defense #32 (0.121; 2.69 points per drive allowed, 31st) [Source: DAL.md/SEA.md nflverse W12; article_notes Sharp Football Worksheet]. Seattle's path is a run-heavy plan (45% rush rate) with Charbonnet, while Darnold works behind a damaged right side. DAL takes 1.5 sacks per game and should move the ball through Lamb and Pickens, but Ferguson, Turpin and Mingo are all out. Most likely result: SEA by 3–7 in a game in the high 40s to low 50s. SEA covering 7 needs a defensive takeaway or a short field. The Seahawks have 18 giveaways (TO margin -4) [Source: SEA.md ESPN log].

## QB / availability (from the packet; one web search done, but it found only Dec-2 and 2023 pages, see gate notes)
- **SEA QB: Sam Darnold starts** (Macdonald, 11/30). Drew Lock is on IR (elbow, season-ending surgery). Milroe is the No. 2 and Mullens was signed. A mid-game hook would go to Milroe, which is a downgrade [Source: availability.SEA; news_notes ESPN/PFT 11/30–12/4].
- **SEA OUT:** RT Abraham Lucas (ankle; DNP Friday, normalized OUT, confirm), G Anthony Bradford, DT Jarran Reed, RB Jadarian Price (ACL, season). G Quenton Nelson practiced fully Friday. Cooper Kupp has no designation. Darnold took 9 sacks in W12 [Source: availability.SEA 12/05; article_notes].
- **DAL OUT:** TE Jake Ferguson (knee/ankle), WR KaVontae Turpin, WR Jonathan Mingo, DT LT Overton. G T.J. Bass is out for the regular season. **Questionable:** G Tyler Booker (ankle, limited), DE Malachi Lawrence. Von Miller was waived [Source: availability.DAL 12/04–12/05].
- **Inactives post Mon 12/07 ~15:45 PT.** If Lucas plays, SEA's protection improves. That nudges toward SEA, but not enough to flip the spread lean. If Darnold is pulled early, the Under and DAL both strengthen.

## Market
- BKR paste 2026-12-06T04:00:54Z: DAL +7 -109 / SEA -7 -107, o/u 51.5 (-111/-105), ML DAL +272 / SEA -322. The BKR live board at 04:05:16Z shows the same numbers [Source: bookmaker-gamelines-2026-12-05-week13.raw.txt; bookmaker-live-…-cowboys-at-seahawks.json].
- AN open (Sun 11/29): SEA -6.5 -112, total 51.5, ML -301/+250. The spread moved half a point onto the 7. The total is unchanged. BetOnline shows SEA -7 -113, 51.5 [Source: market.an_opener; betonline-live-2026-12-06].
- SuperContest line: SEA -6.5 (locked 12/03). BKR is 0.5 points more favorable to DAL than the contest line.
- BKR team totals are SEA 30.5 and DAL 21.5. That implies a 9-point margin, which contradicts the -7 spread (see Ambiguity).
- Splits (context only, S13): 67% of spread money on DAL; 77% of total money on the Over; 86% of ML bets on SEA. No pick reason is drawn from these.

## Quantitative
- Power: SRS SEA 4.50 (#10) vs DAL -0.64 (#18) gives SEA ~7 with home field. Net PPG +4.1 vs +2.0 gives ~3.8. A per-play EPA net with home field gives ~5.7. **Blend: SEA by 5.0.** DAL's Pythag gap (-1.47 wins, 2-6 in one-score games) suggests DAL is better than its 5-7 record [Source: power_ratings; dossiers].
- FTN (through W11, stale by 1 week): SEA pass protection allows 6.2% sacks and 32% pressure. DAL's pass rush generates 6.6% sacks and 31.9% pressure, but that was before Miller was waived and Overton went out. SEA's defense allows 4.3 yards per play and 17.5 points per game [Source: FTN selector via dossiers].
- Total view: an additive points-for/points-allowed model gives ~54. A points-per-drive model gives ~48. **Blend: 50.0**, i.e. total-adj -1.5. Under S20 the model is not the reason for the total pick.
- Simulator (scripts/intel/margin-simulator.mjs, self-tests passed):

| Run | home line | margin adj | total adj | DAL cover | push | SEA win | Under |
|---|---|---|---|---|---|---|---|
| baseline | -7 | 0 | 0 | 47.2% | 5.6% | 72.9% | 50.0% |
| adjusted | -7 | -2.0 | -1.5 | 52.7% (55.8% excl. push) | 5.6% | 68.3% | 54.5% |
| contest | -6.5 | -1.5 | -1.5 | 54.1% | 0 | 67.1% | 54.5% |

Margin-adj reason: the model blend is SEA by 5.0 against the market's 7. Total-adj reason: the model blend of 50.0 plus SEA's OL losses and DAL's missing TE and WRs.

## Expert / article agreement
- **DAL side (all context only, S6):** Steve Makinen (VSiN) DAL +6.5 "competitive game"; ESPN early bets DAL +6.5; BettingPros 1H DAL +3.5 (YouTube).
- **SEA side (context only):** PFT predicted score 34-20 SEA; Dave Tuley (VSiN) SEA -0.5 in teasers.
- **Total (flag only):** BettingPros MNF show "the only play for me is the over" 51.5. Andrew Erickson Over 51.5. PFT's score implies 54. The expert lean is Over, which runs against my Under lean; under the source policy it only flags the total.
- Article selections for SEA +3.5 and Cardinals +7.5 are prior-week pieces and were dropped.

## Counter-cases
- **Spread (DAL +7):** SEA was the 2025 champion with the #1 SRS, and its defense is elite at home. DAL's defense is last in EPA and allows the most 20+ yard plays. Seattle has covered the last five meetings. If Darnold's turnovers flip to DAL's, SEA wins by 10+.
- **Total (Under):** DAL games are 5-1 to the Over in the last six, averaging 60.6 combined. SEA's weak OL can still produce short fields through sacks and turnovers, and JSN against the #32 pass defense is explosive. The additive model says ~54.
- **ML pass:** a DAL outright win needs SEA's offense to stall. That is plausible, since SEA has scored 17 or fewer points in 5 of 11 games.

## Ambiguity / missing data
- `missing_inputs[]` is empty.
- The final official injury report (DAL Saturday, SEA Friday) was not confirmed by web; the web search returned only Dec-2 and 2023 pages. Lucas being OUT comes from a DNP-Friday item that may be misclassified.
- The BKR team totals (SEA 30.5 / DAL 21.5) do not reconcile with -7 / 51.5. That may be a scrape or label issue; I did not rely on them.
- The power-rating attribution note cites prior-season nflverse games; the dossier values are current through W12. FTN is through W11.
- The weather forecast is 2 days out: 16 km/h, gusts 36 km/h, 38% rain. Packet materiality is "none".
- Secondary-matchup context is keyed to stale W12 data.

## Pre-kickoff delta checklist
1. SEA moves to -7.5: DAL edge reaches 1.5 (still LEAN). At **DAL +8 → PLAY**. If it moves back to -6.5, keep the LEAN; the SC line is unchanged.
2. Lucas active → slight SEA nudge, LEAN unchanged. Lucas and Nelson both out → strengthens the Under.
3. Booker or Lawrence inactive (DAL) → small extra Under nudge.
4. Monday forecast: sustained wind 15+ km/h with rain confirmed → Under can upgrade to PLAY. Calm and dry → keep LEAN.
5. Total moves to 52.5+ → Under edge grows (consider PLAY with the wind). At 50 or lower → Under edge is gone; keep the LEAN direction but flat.
6. Any Darnold injury or benching news → Under and DAL strengthen.

## Gate notes
- Roster vet PASS (7.8h old); no gate blocked the run.
- Kickoff is still in the future (Mon 17:15 PT), so this is a forward pick.
- QB/status come from the packet (qb_operator_notes is empty; projected_starters lists Darnold and Prescott). JSN's status in the availability feed is UNKNOWN, but he is treated as active per 12/03 ESPN coverage; confirm at inactives.
- Web search for the final injury report returned only stale pages (SI 12/02 and 2023). I relied on the packet's 12/04–12/05 feed and noted the misclassification risk.
- Under wind gate: technically met at 16 km/h, but held at LEAN because the forecast is 2 days out, packet materiality is none, and the edge is under 1 point.
- Housekeeping: simulator JSON outputs went to `scratch/dalsea13/` (3 files). Deletion is not permitted from this bridge, so the coordinator can remove them; they are not deliverables.
