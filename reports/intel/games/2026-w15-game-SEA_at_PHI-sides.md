# SEA @ PHI — Week 15 game synthesis, pass: sides

As of Fri 2026-12-18 ~6:20 PM PT · Kickoff Sat 12/19 2:00 PM PT (22:00Z), Lincoln Financial Field (open air, grass) · Packet built 2026-12-19T02:13:36Z · roster_vet PASS (roster 1.9 h old; 1 INFO, 2 UNVERIFIED) · Inactives about 12:30 PM PT Sat.

## Recommendation box

- **SPREAD: SEA -11 -107 (BKR) | LEAN | basis: model | fair SEA -12.0 (my view -13.0; fair-lines script fair -12.6) | edge 1.0 pt (script 1.6) | LEAN SEA down to -12.5. It becomes a PLAY only at SEA -9 or better. At -13.5 the lean flips to PHI.** Shrunk cover probability 52.9% (raw 56.0%, no-vig 49.8%).
- **TOTAL: Over 39 -108 (BKR) | LEAN | basis: news (PHI CB1 and CB2 OUT, Greenard on IR) | fair 40.0 | edge 1.0 pt | lean holds at 39.5. At 40.5 or higher it flips to Under.** Shrunk over probability 51.6% (raw 53.1%). It is not a PLAY: the injury reason is already public and probably priced, and the model's fair total is not a reason on its own.
- **MONEYLINE/SU: PASS on SEA -599.** Shrunk win probability 84.2% (raw 85.4%, no-vig 83.0%). The -599 price needs 85.7% to break even. Fair SEA about -533.
- **SuperContest: SEA -11.5. Fringe, not a top-5 candidate (n).** Shrunk cover probability 52.2% (raw 54.4%). The view edge is 1.5 pts vs the contest line, and the contest line is half a point worse than BKR.
- **Pool: SU SEA. Confidence 15 of 16** (only GB -1006 is a bigger favorite on the slate).
- 1H reference (BKR 6:02 PM PT): SEA -7 -103 / PHI +7 -113, 1H total 20. Team totals: SEA 25.5, PHI 13.5.

## Game script

Seattle has the #3 defense by EPA (-0.106/play) and allows a league-best 174 pass yds/g. It faces the #31 offense (-0.124 EPA/play, 1.38 pts per home drive, fewest 20+ yd plays) with Joe Milton at QB [Source: dossiers SEA.md/PHI.md, built 2026-12-15; packet article_notes (Sharp Football Worksheet 12/15)]. Seattle's passing game is hot: Darnold threw 5 TDs on 18 attempts in W14, and Smith-Njigba had 171 yds and 3 TDs [Source: packet availability, ESPN 12/14]. It now faces a PHI secondary with CB1 Riq Woolen and CB Kelee Ringo OUT, Jonathan Jones and Mac McWilliams Questionable, and edge Jonathan Greenard on season-ending IR [Source: packet availability/secondary_matchups, ESPN 12/17-18; news_notes ESPN 12/15]. The likely script: SEA builds a lead of two scores or more by halftime, then leans on Charbonnet and the run game (46.5% rush rate) to drain the clock. The main threats to SEA -11 are a slower second half and a PHI backdoor score against prevent defense. Milton's volatility, with big plays and turnovers, widens the margin distribution both ways.

## QB / availability

- **QBs:** SEA Sam Darnold, PHI Joe Milton (Andy-confirmed level; Hurts on IR) [Source: scratch/w15-qb-confirmations-1218.md, 12/18 3:28 PM PT; packet qb_operator_notes]. Sirianni kept Milton as starter after pulling him for Tanner McKee late in the 27-0 loss to IND [Source: news_notes PFT/Rotowire 12/15]. **If McKee starts or relieves early**, PHI's floor probably rises a little. nfelo rates Milton -4.2 vs an average starter [Source: article_notes]. That trims the SEA lean by about 0.5 pt but does not flip it.
- **SEA out (final designations, Thursday report for a Saturday game):** DeMarcus Lawrence (edge, listed LB), CB Nehemiah Pritchett, S Ty Okada. Questionable: DT Jarran Reed, RB Zach Charbonnet (expected to play). No designation: G Quenton Nelson, WR Irv Charles, OT Abraham Lucas [Source: packet availability, ESPN/Seahawks.com 12/17-18; web search 12/18 (newsbreak, sports-now) confirms Charbonnet Q/expected to play and 3 SEA ruled out]. **If Charbonnet is out**, Emanuel Wilson (10-72 in W14) takes the work. Small effect on the side; slightly more Under-friendly.
- **PHI out:** CB Riq Woolen, CB Kelee Ringo, TE Dallas Goedert, WR Darius Cooper. Greenard is on IR. Questionable: CB Jonathan Jones, CB Mac McWilliams, C Drew Kendall. Jalyx Hunt (broken hand) still needs confirmation. No designation: Jalen Carter, Jihaad Campbell, Jeremiah Trotter Jr. [Source: packet availability, ESPN 12/17; news_notes ESPN 12/14-15].
- **Watch:** if both Jones and McWilliams are also inactive, PHI is down to its 4th/5th corner. That is the one pre-game item that could push the Over toward a PLAY.

## Market

- **AN open** (Sun 12/13 5:00 PM PT): SEA -9.5, total 39.0, ML SEA -470. **SuperContest locked:** SEA -11.5 (captured 12/17). **BKR now:** SEA -11 -107 / PHI +11 -109, o/u 39 -108/-108, ML -599/+471. That is the 6:02 PM PT 12/18 prop-board capture; the gamelines raw file is from the same capture [Source: packet market; bookmaker-live-2026-12-18-seahawks-at-eagles.json capturedAt 2026-12-19T02:02:33Z].
- Movement: SEA is 1.5 pts stronger since the AN open. BKR's SEA -11 is half a point better than the contest line. The fair-lines consensus shows 11.5 / 38.5, with DK at 11.5 / 39.5 [Source: reports/intel/w15-model/fair-lines-w15-fri2.json, 02:13Z].
- The AN primer shows "total_open 42.5", which conflicts with the AN opener file (39.0). See Ambiguity.
- Splits (context only, S13): SEA 85% of bets / 90% of money on the spread; Over 75% / 82%. Splits are not a reason for either pick.

## Quantitative

- Power: SEA SRS +7.48 (#4), model rank #4. PHI SRS -8.38 (#30), model rank #28. PHI's market-implied rank is #20, so the market rates PHI about 0.43 z better than the model does [Source: packet power_ratings].
- Fair-lines script: SRS -15.9, DVOA -16.0, YPP -14.9, plus HFA 1.5. Adjustments: PHI -0.5 (Milton) and SEA -1.0 ("CARRIED: Darnold"; reason unclear, see Ambiguity). Model line PHI +13.7, fair +12.6, edge 1.6 on SEA. Base total 41.9, fair total 40.2 [fair-lines-w15-fri2.json].
- FTN (through W12, stale): SEA defense 35.8% pressure rate with 30 sacks. PHI has allowed 39 sacks (8.7% sack rate) and has a 29.9% three-and-out rate [Source: dossiers].
- Secondary matchups: PHI's defense is in the "high" vulnerability tier (severity 6.6, elite absence Woolen). Kupp has an opportunity score of 9.0, Smith-Njigba 3.6 [Source: packet secondary_matchups; manual_review_required_not_a_pick].
- Game totals: the median SEA game total this season is about 46 and the median PHI game total about 44. Both are well above 39 [dossier game logs].

**Simulator** (selftest passed). Adjustments: margin -2.0 at the BKR line and -1.5 at the contest line, i.e. my view SEA -13. I trimmed 0.7 from the model's 13.7 because a 39 total compresses margins and raises backdoor risk. Total +1.0, i.e. view 40.

| Run | Home line | Adj (m / t) | SEA cover (excl push) | Over (excl push) | PHI win |
|---|---|---|---|---|---|
| Baseline | +11 / 39 | 0 / 0 | 50.0% | 50.0% | 18.0% |
| Adjusted | +11 / 39 | -2.0 / +1.0 | 56.0% | 53.1% | 14.6% |
| SC baseline | +11.5 | 0 | 50.0% | — | 17.2% |
| SC adjusted | +11.5 | -1.5 / +1.0 | 54.4% | 53.1% | 14.7% |

Push at exactly 11: 2.5%. Mean margin with adjustments: SEA by 13.9.

## Expert / podcast / article agreement

All spread and ML picks below are **context only** (S6/S13). Expert totals are flag-only. The YouTube rows are pending Andy's review and are treated as unapproved.
- **SEA side:** VSiN (Zachary Cohen) SEA -10.5; PFT predicts SEA 30-13; Matt Perrault (BettingPros) SEA -10.5; Brandon Kravitz (Action) SEA -9, but he would not lay -11.5; Steve Fezzik (Ross Tucker) has SEA in a 10-pt teaser; Chad Millman and Simon Hunter (Sharp or Square) take SEA 2H. These were priced at -9 to -10.5, so the line has moved 0.5-2 pts against them.
- **PHI side:** Tuley (VSiN) PHI +12 best bet. He noted ATS contest pools are 60/40 PHI.
- **Total flag:** PFT's 30-13 implies 43, which flags the Over as worth a look. The AN primer has Sirianni 20-6 to the Under off a loss (Action, context only).
- Props-relevant (for the props pass): Perrault Milton o0.5 INT; Woolcock Stowers ATD and First TD; article Charbonnet o74.5 rush yds.

## Counter-case

- **Spread (PHI +11):** 11 points is 28% of a 39 total. Big favorites in low-total games give up late backdoor scores. Since 2015, teams coming off a shutout are 37-18-3 ATS (Action, context only). Three of PHI's last four games were one-score results (W11-13 vs PIT/DAL/ARI), and they scored 39 and 38 against DAL and ARI. SEA is only 2-3 on the road. The model's SEA -1.0 carry could be removing a real Darnold factor or could be stale; I can't tell. Sirianni says PHI is "fighting for our lives."
- **Total (Under 39):** SEA's defense against the #31 offense could hold PHI under 13.5. A SEA lead turns into clock-killing runs. The weather is 35°F with gusts to 27 km/h. Sirianni Under trends (context only). And the total has dropped from 42.5 (if the primer's open is right), which says the market sees it the other way.
- **ML:** there is no value at -599. A Milton turnover-fest is the only real upset path.

## Ambiguity / missing data

- The packet lists no `missing_inputs`. The `expert_picks_pull` field is empty.
- The total open conflicts: AN opener file 39.0 vs AN primer `total_open` 42.5. I can't tell which number Action Network actually opened at.
- The fair-lines SEA -1.0 adjustment is labelled "CARRIED: Darnold". Darnold is healthy and PFF's highest-graded passer since W13. If the carry is stale, the model view becomes about 14.7 and the edge about 2.1 vs BKR. That would be borderline PLAY territory. **Andy should confirm.**
- Jalyx Hunt's final designation was not found in the packet's final-report rows.
- FTN data runs through W12, and the secondary-matchup notes are keyed to the prior week.
- `player-availability/latest.json` has known misclassification bugs. Designations here come from ESPN/team-site quotes inside it plus one corroborating web search.

## Pre-kickoff delta checklist

1. Sat ~12:30 PM PT inactives: if Jones **and** McWilliams are out, the Over firms up. If Charbonnet is out, trim the Over lean.
2. If McKee is named starter, the SEA lean narrows by about 0.5. If Milton starts, no change.
3. Price: SEA -10.5 or better = stronger LEAN. SEA -9 = PLAY. SEA -12.5 = still a LEAN. SEA -13.5 flips the lean to PHI. Total: lean Over at 39/39.5, flips to Under at 40.5+.
4. Wind: if sustained wind reaches 15+ km/h at kickoff (currently 12.5, gusts 27.4), drop the Over lean to neutral or Under.
5. If Andy confirms the SEA -1.0 carry is stale, re-check spread PLAY status.

## Gate notes

- Packet `missing_inputs[]` is empty. Roster vet PASS, 1.9 h old. Kickoff has not passed.
- Players' teams and statuses come only from the packet, the qb notes and one web search.
- I did one final-injury web search. For a Saturday game the Thursday report is the final one, and the results agree with the packet's ESPN rows.
- YouTube "approved" rows are treated as unapproved per the coordinator's instruction.
- I did not use OddsRelay.
