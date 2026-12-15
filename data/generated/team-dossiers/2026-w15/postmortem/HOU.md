# HOU Texans — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.711Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
5-8-0 · PF 314 PA 280 (+34) · streak L2 · net +2.6 pts/g (#12) · bye W8
Pythagorean 7.38 exp wins (delta -2.38) · one-score 2-7 · power model #12

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | BUF | H | L | 31-36 | -2.70 | -2 | 2.82 | result matched the yards battle |
| 2 | CIN | H | L | 6-20 | +0.30 | 0 | 0.46 | red-zone stalls |
| 3 | IND | A | L | 17-19 | +0.20 | +3 | 1.70 | turnover margin +3 |
| 4 | DAL | H | L | 30-34 | +2.10 | 0 | 2.73 | lost despite winning the yards-per-play battle |
| 5 | TEN | A | W | 26-3 | +2.00 | +2 | 2.60 | blowout win |
| 6 | JAX | A | W | 34-31 | +1.10 | 0 | 3.40 | result matched the yards battle |
| 7 | NYG | H | L | 21-27 | -2.10 | 0 | 2.10 | result matched the yards battle |
| 9 | LAC | A | W | 44-22 | +2.70 | +1 | 3.38 | blowout win |
| 10 | CLE | A | L | 24-27 | -1.10 | 0 | 1.85 | result matched the yards battle |
| 11 | IND | H | W | 26-3 | +1.90 | 0 | 2.60 | blowout win |
| 12 | BAL | H | W | 26-23 | -1.10 | 0 | 2.17 | won despite losing the yards-per-play battle; red-zone stalls; 8 sacks taken |
| 13 | PIT | A | L | 10-13 | -1.20 | 0 | 1.25 | red-zone stalls |
| 14 | WAS | A | L | 19-22 | -1.50 | -1 | 1.90 | red-zone stalls |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.03 | #10 | Def EPA/play allowed (FTN) | -0.01 | #15 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 41.8% | #17 | Def success % allowed (FTN) | 39.5% | #7 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 28.5% | #18 | Pressure % generated | 30.0% | #12 |
| YPP differential | 0.05 | #17 | Turnover margin | 3 | #13 |
| Points/drive | 2.23 | #11 | 3rd-down % | 0.43 | #8 |
| Red-zone TD % | 0.57 | #18 | Points/game | 24.15 | #10 |

## Trend (W1–W12 vs last 2)
Direction: **declining** · pts/g 25.9 → 14.5 · allowed 22.3 → 17.5 · YPP diff +0.30 → -1.35 · margin +3.6 → -3.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -2.38 wins vs Pythagorean.

## Week 15 opponent lens: vs JAX (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.03 | #10 | -0.11 | #4 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 28.5 | #18 | 29.7 | #15 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.01 | #15 | 0.1 | #7 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
