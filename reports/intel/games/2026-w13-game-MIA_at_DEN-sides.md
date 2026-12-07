# 2026 Week 13 — MIA @ DEN — pass: sides

As of 2026-12-05 ~20:55 PT · Kickoff Sun 12/06 13:05 PT (Empower Field, open air, altitude) · packet built 2026-12-06T04:29:56Z · roster_vet PASS (roster 7.8 h old; 6 UNVERIFIED, 1 INFO) · inactives due ~11:35 PT Sunday.

## Recommendation box

- **SPREAD: MIA +17 -113 (BKR) | LEAN | basis: model | fair DEN -16.0 | edge 1.0 pt | PLAY only at MIA +18.5 or better; LEAN at +17/+16.5; no read at +15 or lower.**
- **TOTAL: Under 36 -108 (BKR) | LEAN | basis: news | fair 35.0 | edge 1.0 pt | stays a LEAN at any number 35-37; Over only if a named DEN offense upgrade appears.**
- **MONEYLINE / SU: DEN -1704 / MIA +1021 | PASS | SU winner DEN.**
- **SuperContest (DEN -16.5, locked 2026-12-03):** MIA +16.5 is a weak lean (edge 0.75 pt vs the contest line). Not a candidate (`supercontest_candidate: n`).
- **Pool:** BUK BUK straight-up **DEN**; confidence **16** (top slot; the slate's largest favorite. Next is BUF -9.5).

Sim (BKR -17 / 36): baseline 50.0 / 50.0 → adjusted MIA cover 56.2% raw (excl. push; 2.6% push at 17), **stated 53.6%** (shrunk halfway to the no-vig 51.1%). Under 53.1% raw → **stated 51.6%** (no-vig 50.0%). DEN win 86.1% raw vs no-vig 91.4% → stated 88.7%. [Source: scripts/intel/margin-simulator.mjs runs, 2026-12-06T04:5xZ]

## Game script

DEN comes off a 27-5 loss at PIT on Black Friday and has 9 days' rest. MIA has 7 days and is on McCord's 4th career start. Likely shape: DEN builds a 10-14 point lead by halftime (1H line DEN -10), then runs the ball with Jonah Coleman and shortens the game. The cover of 17 hinges on whether DEN's below-average offense (EPA/play -0.045, #21; 4.61 YPP) scores 27+, which it has done 4 times in 11 games. **DEN has not won a game by 17+ all season.** Its largest wins were 14 points (30-16 ARI, 38-24 LV), and it is 17-5 SU over its last 22 games with an average margin of only +1.7. [Source: DEN.md game log, data through W12; an_primer row on 17-5 SU/+1.7, context only]

## QB / availability

- **MIA QB: Kyle McCord** (4th career start; Malik Willis on IR, groin/core, return no earlier than after W13). McCord took over at IND in W10 when injuries sidelined Willis and Zach Sieler. MIA under McCord: 22-24 @IND, 9-26 @BUF, 12-23 vs NYJ, about 14 PPG at -10/game, similar to MIA's season net of -9.5. The QB downgrade has been priced for three weeks. [Source: packet projected_starters/an_primer.game; news_notes Rotowire 2026-12-05; web search hit "Dolphins turn to Kyle McCord against Colts…" (wptv.com), "Willis to IR… McCord to start" (cbs12.com)]
- **MIA out/IR (packet):** WR Malik Washington (torn ACL W12; the team's leading WR), RB De'Von Achane, DT Zach Sieler, OT Austin Jackson (Out), P Bradley Pinion (Out; K Daniel Carlson signed to the active roster), WR Jared Wayne (Out). **Questionable:** LB Willie Gay Jr., CB JuJu Brents, S Zayne Anderson (Friday designations), C Aaron Brewer (12/02 entry, unconfirmed). [Source: packet availability (ESPN injuries API, 2026-12-04/05); ESPN "Broncos mourn Jamar Cain…" 2026-12-03]
- **DEN:** the team-site headline on the final report reads "All Broncos on active roster practice as full participants". RB RJ Harvey was activated from IR Saturday and is Questionable after full practices. J.K. Dobbins was waived Wednesday, so Coleman is the lead back. DL coach Jamar Cain died 11/30, an emotional factor I don't price. [Source: denverbroncos.com search-result title; news_notes Rotowire 2026-12-04, ESPN 2026-12-02/03]
- **If/then:** if MIA's C Brewer and both Questionable DBs sit, MIA's floor drops (move margin_adj to -1.5; the spread LEAN shrinks to ~0.75). If McCord is pulled for a third QB, the LEAN is void, so take DEN or no position.

## Market

- AN open (Sun 11/29 5:00 PM PT): DEN -14.5 (-112), total 37.5, ML DEN -1255. BKR now (2026-12-06T04:00:54Z paste; prop-board game rows 04:03:29Z identical): **DEN -17 -103 / MIA +17 -113, o/u 36 -108/-108, ML -1704/+1021**. The spread moved 2.5 pts toward DEN through 16 and to 17, and the total dropped 1.5. The AN primer's "total_open 41.5" conflicts with the 37.5 opener (look-ahead number?) and is logged as an ambiguity.
- BKR vs contest line: BKR is 0.5 pt higher (17 vs 16.5). The MIA price of -113 vs -103 on DEN means BKR has already shaded the dog side (no-vig MIA 51.1%).
- Team totals (BKR): DEN 26.5 (o-102/u-111), MIA 7.5 (o-130/u+113). 1H: DEN -10, total 19.
- Splits (context only, S13): spread bets 64% / money 77% on DEN; total bets 77% / money 69% on Over. Not used.

## Quantitative

- Power: DEN SRS +2.30 (#12), net +0.4 PPG, Pythag .510 (6-0 in one-score games; +2.39 wins of luck). MIA SRS -7.12 (#29), net -9.5, Pythag .243. [Source: packet power_ratings; dossiers]
- Efficiency: MIA EPA/play off -0.109 (#29), def +0.056 (#26), sack rate allowed 9.7%. DEN off -0.045 (#21), def -0.016 (#14), sack rate generated 7.5%. MIA allows sacks at a high rate and is now without OT Austin Jackson. [Source: dossiers, nflverse through W12]
- FTN (through W10, stale): MIA 3-and-out 24.5%, sack% allowed 8.7%. Secondary-matchup context: DEN man-heavy, single-high, blitz-heavy (coach names in that block ignored).
- Prediction markets (context only): DEN make-playoffs 99%, MIA median wins 2.46.
- Weather: 28°F, wind 5 mph (7.7 km/h, gusts 9 mph), 34% chance of light precip. Below the 15 km/h wind gate; materiality none.
- **My number:** SRS gap 9.4, plus 2.0 home/altitude, plus 0.5 rest, plus about 1.6 for MIA losses since the SRS sample (Washington, Achane, Sieler, A. Jackson, punter) = **DEN -13.5 raw**. I capped the adjustment at the soft cap: margin_adj **-2.0** (view DEN -15). Reasons: DEN's offense has produced 0 wins by 17+ in 8; there's a backdoor risk behind a 17-point number; and DEN's 8-3 record overstates its ratings. Fair line = midpoint of market 17 and view 15 = **16.0**. total_adj **-1.0** (view 35): MIA has gone 25 possessions without a TD, a clock-killing script is likely once DEN leads, and the weather is cold.

| Run | home line | adj | MIA cover | DEN cover | Under | DEN win |
|---|---|---|---|---|---|---|
| baseline | -17 / 36 | 0 / 0 | 50.0 | 50.0 | 50.0 | 89.0 |
| adjusted | -17 / 36 | -2.0 / -1.0 | 56.2 | 43.8 | 53.1 | 86.1 |
| sensitivity | -17 | -2.5 | 57.7 | 42.3 | — | 85.3 |
| contest | -16.5 | -1.5 | 54.5 | 45.5 | — | 86.2 |

(excl. push; raw, before shrink)

## Expert / podcast / article agreement

- **DEN -16.5:** Stuckey (Action Network six-pack best bet), Lock & Cash, Wes Reynolds (VSiN). Matt Perrault (BettingPros) and ESPN's survivor piece use DEN as a survivor pick. PFT's DEN pick parsed as "70-20", a scrape error.
- **MIA +16.5:** Dave Tuley (VSiN best bet; notes Dolphins 60/40 in ATS contests).
- All of these are spread/ML/best-bet/AN/VSiN rows, so all are **context_only (S6)**. None supports either pick. The experts lean DEN about 4-1. Nothing on the total from experts for this game; a "MIA struggles to reach 10" comment from Lock & Cash is context.
- Packet article_selections are mostly W12 MIA@NYJ or other games and were dropped as wrong matchup/week.

## Counter-case

- **Spread (MIA +17):** Bounce-back DEN at home (5-0 SU/ATS at home; 8 straight home covers; Payton 9-2 ATS after his team scored <10). Rested pass rush vs a 4th-start QB missing his top WR and right tackle could produce turnovers and short fields. The only comparable closer (spread ≥16.5, total ≤36.5) finished 31-3. If MIA's offense is as dead as its last 3 games (14 PPG with a non-scoring stretch), DEN needs only about 24-27 points.
- **Total (Under 36):** MIA giveaways or a pick-six can add 7 cheaply. The punter is out, so MIA flips field position. DEN's offense is 4-3 to the Over on extended prep (primer, context). MIA's garbage-time scoring vs prevent defense is real.
- **ML PASS:** the sim says MIA +1021 has thin positive value (stated 11.3% vs break-even 8.9%), but the simulator's tails aren't calibrated for 17-point games. It's not a cash play.

## Ambiguity / missing data

- packet missing_inputs: none. Availability feed has known misclassification bugs (e.g., Taylor Rapp tagged "setback" while practicing fully).
- AN primer total_open 41.5 vs AN opener 37.5.
- Final Friday report: WebFetch hit a usage limit and Firecrawl search was denied. The DEN status comes from the team-site headline; MIA designations come from the packet's ESPN feed (Friday reporters). Brewer's 12/02 Questionable is unconfirmed for Friday.
- The power-rating attribution note mentions "prior-season results" while showing current 2026 records. I treated it as current.

## Pre-kickoff delta checklist

1. **Inactives 11:35 PT:** if MIA C Brewer plus 2 of Gay/Brents/Anderson are out, the spread LEAN shrinks (still MIA, edge ~0.75). If McCord doesn't start, void the MIA LEAN.
2. If BKR moves to **MIA +18.5 or better**, the spread upgrades to PLAY. At +16 or lower it's a marginal LEAN; below +15, no read.
3. Total: if wind is forecast at 15+ km/h at kickoff, Under to PLAY. If it moves to 34.5 or lower, the Under LEAN is near zero; at 37.5 or higher, the Under LEAN strengthens.
4. If RJ Harvey is inactive, there's no change. A DEN QB change would flip everything.

## Gate notes

- Roster vet PASS (7.8 h). No props this pass. Kickoff not yet passed.
- qb_operator_notes empty; QB facts from projected_starters, an_primer.game and news_notes, corroborated by web-search titles.
- Final injury report: one WebSearch ran. WebFetch of denverbroncos.com and cbssports.com failed (usage limit), and Firecrawl search was denied by permissions. DEN status is from the result title only.
- Source policy applied: all expert spread/ML picks, AN primer trends and splits are context only.
- Margin adj held at the 2.0 soft cap (the raw view of -3.5 would exceed it; -2.5 shown as sensitivity only).
