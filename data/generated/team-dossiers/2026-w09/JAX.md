# JAX Jaguars — dossier, target Week 9 (data through W8)
Built 2026-11-07T04:08:27.913Z · git c1f7caa0 · no market data (lines, ATS/OU, prices) in this file · roster_gate: passed — player names appear ONLY in the Availability section (roster-gated); never name players from anywhere else.
Freshness: standing current (W8) · ESPN game log current (W8) · nflverse efficiency current (W8) · FTN stale_1wk (through W7) · coaching historical_context_only · availability built · priors built.

## Identity [Source: schedules.csv/coaching/slate]
JAX · AFC AFC South · HC Liam Coen · EverBank Stadium (outdoors, grass) · W9: @ BAL Thu 11/5 17:15 · bye played W7

## Standing [Source: data/generated/team-profiles/team-standings-2026-w08.json, through W8]
5-2-0 (0.714) · PF 196 PA 111 (+85) · home 4-1-0 · away 1-1-0 · div 1-1-0 · conf 4-2-0 · streak W1 · div rank 1 · conf rank 4 (win% then point diff; not official tiebreakers)

## Game log (ESPN, W1–W8)
| Wk | Opp | H/A | Res | Score | Yds | YPP | Opp YPP | 3D% | RZ TD% | Sk (for/against) | TO (give/take) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CLE | H | W | 34-10 | 360 | 6.4 | 5.6 | 0.500 | 1 | 5/1 | 0/2 |
| 2 | DEN | A | L | 13-20 | 268 | 4.9 | 6.6 | 0.417 | 0.50 | 0/2 | 1/1 |
| 3 | NE | H | W | 35-6 | 315 | 5.2 | 5.3 | 0.667 | 1 | 2/1 | 1/3 |
| 4 | CIN | A | W | 22-17 | 323 | 6 | 6.2 | 0.455 | 0.50 | 2/4 | 0/2 |
| 5 | PHI | H | W | 19-17 | 408 | 6 | 3.9 | 0.312 | 0 | 1/2 | 1/0 |
| 6 | HOU | H | L | 31-34 | 412 | 6.1 | 7.2 | 0.583 | 0.75 | 0/0 | 1/1 |
| 7 | BYE | | | | | | | | | | |
| 8 | IND | H | W | 42-7 | 366 | 6.9 | 4 | 0.500 | 1 | 4/3 | 1/3 |
Season (ESPN, 7g): 28 PPG / 15.9 allowed · 350 yd/g (5.93 YPP) vs 331 allowed (5.54) · 3D 0.482 · RZ TD 0.684 · sacks 2 made / 1.9 taken per g · TO margin +7 (5 give / 12 take) · 2.76 pts/drive

## Efficiency (nflverse, through W8, current) [Source: data/generated/team-profiles/team-analytic-snapshots-2026-w8.json, data/generated/team-profiles/team-regression-snapshots-2026-w8.json]
EPA/play off 0.158 (#3) · def -0.096 (#4) · EPA/dropback 0.270 · CPOE 3.59 · neutral pass rate 0.517 · sack rate allowed 0.061 / generated 0.058
Pythag win% 0.794 (5.56 exp wins, delta -0.56, rank 22) · one-score 2-2
Unavailable in source (null, not imputed): dropback_success_rate, success_rate, explosive_play_rate, explosive_pass_rate, explosive_run_rate, pressure_rate_allowed, pressure_rate_generated, early_down_pass_rate, shotgun_rate, no_huddle_rate, play_action_rate, motion_rate, fumble_recovery_pct, takeaway_margin, rz_td_pct_off, rz_td_pct_def, third_down_over_expected.

## FTN Stats iQ (team tables; through W7, stale_1wk; statistical context only) [Source: data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json, generated 2026-11-07T02:01:31.380Z]
- team-defense/efficiency: GP 7 · EPA/PLY -0.092 · DVOA -13.9% · SUCC% 41.8% · EXP% 7.7% · CONV% 35.6% · TO 10 · TO% 2.4% · 3&O 18.1% · MTKL% 11.9% · PEN% 4.1% · PENY 27.1
- team-defense/overview: GP 7 · YD/PLY 5.8 · PT/GM 15.0 · FD% 28.6% · TO 10 · DPBK% 64.7% · YD 1,850 · TD 8 · INT 9 · RUSH% 35.3% · YD__2 542 · TD__2 4
- team-defense/pass-rush: GP 7 · DPBK 269 · SK 14 · SK% 5.2% · QBH% 15.6% · PRESS 82 · PRESS% 30.5% · QPRESS% 47.6% · TTPR 2.45 · DISR% 0.4% · BLZ% 30.1%
- team-defense/passing-analytics: GP 7 · EPA/DB -0.029 · SUCC% 45.4% · DVOA 0.9% · CPOE 5.78% · CBALL% 71.1% · EXP% 13.0% · INTW% 5.4% · TGHT% 27.7% · OPEN% 62.4% · TA% 4.5% · DROP% 2.1%
- team-defense/rush-analytics: GP 7 · EPA/ATT -0.208 · SUCC% 35.4% · DVOA -32.8% · aRYOE  · EXP% 7.5% · STF% 22.4% · YBCO 1.01 · YACO 1.82
- team-offense/efficiency: GP 7 · EPA/PLY 0.158 · DVOA 17.1% · SUCC% 46.7% · EXP% 10.8% · CONV% 47.8% · TO 5 · TO% 1.20% · PENY 41.0 · PEN% 9.16%
- team-offense/overview: GP 7 · YD/PLY 6.2 · PT/GM 27.1 · FD% 32.5% · TO 5 · DPBK% 54.0% · YD 1,698 · TD 17 · INT 4 · RUSH% 46.0% · YD__2 860 · TD__2 6
- team-offense/pass-protection: GP 7 · SK 13 · SK% 5.8% · QBSK% 23.1% · QBH% 15.2% · PRESS% 25.4% · UPRES% 28.8% · BLITZ% 29.9% · TTPR 2.55 · TTT 2.53 · EPA/DB -0.301 · DVOA -68.1% · SUCC% 33.3% · EPA/DB__2 0.458 · DVOA__2 53.8% · SUCC%__2 56.3%
- team-offense/passing-analytics: GP 7 · EPA/DB 0.265 · SUCC% 50.4% · DVOA 44.6% · CPOE 2.4% · CBALL% 72.8% · EXP% 19.1% · INTW% 3.5% · HLT% 2.0% · TA% 3.0% · DROP% 5.4% · aDOT 8.3 · aYAC 5.9
- team-offense/rushing-analytics: GP 7 · EPA/ATT 0.033 · SUCC% 42.4% · DVOA 5.2% · aRYOE  · EXP% 9.9% · STF% 17.3% · aYBCO 1.47 · aYACO 2.61 · CRT% 61.8%
- team-offense/tempo: GP 7 · PLY/GM 59.3 · TOP 29.82 · DRV/GM 10.4 · SEC/PLY 30.2 · PLY/DRV 5.7 · YD/DRV 35.0 · SEC/DRV 172 · 3&O 15.1% · SCD% 46.6%
- team-offense/tendencies: GP 7 · DPBK% 54.0% · RUSH% 46.0% · SHG% 52.5% · NH% 3.4% · MOT% 63.1% · PA% 24.6% · IZ% 33.0% · OZ% 31.9% · MD% 11.5% · PWR% 3.7% · CTR% 5.8%
- QB1 (Trevor Lawrence): air-yards [GP 7, aDOT 8.2, AIR 1,637, cAIR 1,100, cAIR% 67.2%, PRYD 537, PRYD% 32.8%, dAIR 91] · analytics [GP 7, EPA 60.9, EPA/DB 0.276, SUCC% 50.7%, ACOMP% 73.1%, DVOA 26.9%, DYAR 485, xCOMP 62.5%, CPOE 2.8%, aYDOE 0.966] · efficiency [GP 7, CBALL% 73.4%, INTW% 3.5%, HLT% 2.0%, EXP% 12.6%, DROP% 5.5%, TA% 3.0%, TD% 8.5%, INT% 2.0%, SK% 5.9%] · overview [GP 7, DPBK 221, ATT 199, COMP 130, COMP% 65.3%, YD 1,690, YD/ATT 8.5, TD 17, INT 4, FUML 1] · pressure [GP 7, SK 13, SK% 5.9%, QBSK% 23.1%, AVSK% 5.0%, QBH% 15.4%, TTPR 2.55, TTT 2.53, RATE 25.8%, EPA/DB -0.301, DVOA -68.1%, RATE__2 74.2%, EPA/DB__2 0.476, DVOA__2 55.1%]

## Power (separate signal, not a projection) [Source: data/generated/team-profiles/team-power-ratings-2026.json]
SRS 10.36 (#1) · net PPG 13.5 (#1) · Pythag 0.819 (#1) · model rank #1

## Scheme context (historical_context_only; historical context only, stale after 2026-11-21T04:06:10.000Z)
HC Liam Coen · neutral pass rate 0.517 · sample 2026-09-13 → 2026-11-01 (7g) · 4th-down, shotgun, no-huddle, play-action, motion, pace: unavailable (null in source)
Secondary-matchup context is manual_review_capped and keyed to source Week 9 — current. See JAX.json → scheme_context.secondary_matchup.

## Availability (built; intel only; roster_gate passed; ESPN 2026-11-07T04:06:48Z)
Names below are ESPN/operator data re-checked against the roster snapshot; ESPN statuses lag, official inactives decide.
QB: Trevor Lawrence [ok]
Out/IR: Wesley Williams DE Out; CJ Williams WR Out; Cam'Ron Silmon-Craig S Out; Alijah Huzzie CB Out; Eric Murray S Injured Reserve; DaVon Hamilton DT Injured Reserve
Questionable/Doubtful: none
Roster IR/Out group, unconfirmed (ESPN day-to-day, not confirmed Out): 10 players; skill: none
OL/DL cluster risk (derived): OL none, DL cluster
Impact digest (top by score): Bhayshul Tuten RB active_news/unknown
Projected starters: manual_and_estimated_signals, 1 players

## Priors (prior_season / preseason_prior; not current-season evidence)
2025 final [prior_season]: 13-4 · diff 138 · Pythag 0.693 · SRS #3 · EPA off #15 def #3 · DVOA 17.7 (#6) off 3.9 def -10.1
Camp notes [preseason_prior, Jul 31]: 1 kept, 1 withheld (player left the team)
Trench composite [preseason_prior, 2026-09-02]: #10 · run block z -0.42 · pass block z 0.51 · run D z 1 · pass rush z -0.51
