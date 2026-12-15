# TEN Titans — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.758Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
2-11-0 · PF 268 PA 378 (-110) · streak L1 · net -8.5 pts/g (#30) · bye W9
Pythagorean 3.99 exp wins (delta -1.99) · one-score 2-6 · power model #30

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | NYJ | H | L | 10-23 | -1.80 | -1 | 1.00 | result matched the yards battle |
| 2 | PHI | H | L | 20-24 | +1.00 | +2 | 2.22 | lost despite winning the yards-per-play battle |
| 3 | NYG | A | L | 7-12 | +0.50 | -2 | 0.70 | lost despite winning the yards-per-play battle; red-zone stalls |
| 4 | BAL | A | L | 18-24 | -1.20 | -2 | 1.64 | result matched the yards battle |
| 5 | HOU | H | L | 3-26 | -2.00 | -2 | 0.33 | blowout loss |
| 6 | IND | A | W | 26-20 | -1.00 | +2 | 2.60 | won despite losing the yards-per-play battle; 1 defensive/ST TD |
| 7 | CLE | H | L | 24-27 | -2.20 | 0 | 2.40 | result matched the yards battle |
| 8 | CIN | A | L | 36-43 | -1.00 | +2 | 2.57 | result matched the yards battle |
| 10 | JAX | H | L | 23-40 | -0.70 | 0 | 2.30 | blowout loss |
| 11 | DAL | A | L | 30-51 | -2.10 | -1 | 3.33 | blowout loss; 5 sacks taken |
| 12 | JAX | A | L | 20-37 | -0.70 | 0 | 2.00 | blowout loss |
| 13 | WAS | H | W | 27-20 | -0.70 | +1 | 2.45 | won despite losing the yards-per-play battle |
| 14 | DET | A | L | 24-31 | -1.20 | 0 | 2.67 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.05 | #21 | Def EPA/play allowed (FTN) | 0.12 | #31 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 42.5% | #14 | Def success % allowed (FTN) | 48.5% | #32 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 26.9% | #12 | Pressure % generated | 19.6% | #32 |
| YPP differential | -1.01 | #31 | Turnover margin | -1 | #18 |
| Points/drive | 2.02 | #19 | 3rd-down % | 0.38 | #17 |
| Red-zone TD % | 0.56 | #20 | Points/game | 20.61 | #22 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 19.7 → 25.5 · allowed 29.7 → 25.5 · YPP diff -1.02 → -0.95 · margin -10.0 → 0.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.99 wins vs Pythagorean.

## Week 15 opponent lens: vs IND (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.05 | #21 | 0.03 | #24 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 26.9 | #12 | 23.9 | #28 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.12 | #31 | -0.14 | #31 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
