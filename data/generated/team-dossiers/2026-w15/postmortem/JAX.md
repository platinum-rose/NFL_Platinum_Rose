# JAX Jaguars — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.716Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
9-4-0 · PF 360 PA 223 (+137) · streak W1 · net +10.5 pts/g (#2) · bye W7
Pythagorean 9.84 exp wins (delta -0.84) · one-score 2-3 · power model #2

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | CLE | H | W | 34-10 | +0.80 | +2 | 3.78 | blowout win |
| 2 | DEN | A | L | 13-20 | -1.70 | 0 | 1.44 | result matched the yards battle |
| 3 | NE | H | W | 35-6 | -0.10 | +2 | 3.50 | blowout win |
| 4 | CIN | A | W | 22-17 | -0.20 | +2 | 2.44 | — |
| 5 | PHI | H | W | 19-17 | +2.10 | -1 | 1.58 | red-zone stalls |
| 6 | HOU | H | L | 31-34 | -1.10 | 0 | 3.10 | result matched the yards battle |
| 8 | IND | H | W | 42-7 | +2.90 | +2 | 3.50 | blowout win; 1 defensive/ST TD |
| 9 | BAL | A | W | 33-10 | +1.50 | +2 | 2.75 | blowout win |
| 10 | TEN | A | W | 40-23 | +0.70 | 0 | 4.00 | blowout win |
| 11 | NYG | A | L | 18-23 | +1.50 | -1 | 1.50 | lost despite winning the yards-per-play battle; red-zone stalls |
| 12 | TEN | H | W | 37-20 | +0.70 | 0 | 3.70 | blowout win |
| 13 | CHI | A | L | 9-27 | -1.30 | -4 | 0.60 | turnover margin -4; blowout loss |
| 14 | PIT | H | W | 27-9 | -0.30 | -1 | 2.70 | blowout win |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.10 | #7 | Def EPA/play allowed (FTN) | -0.11 | #4 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 45.8% | #8 | Def success % allowed (FTN) | 38.7% | #2 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 24.8% | #6 | Pressure % generated | 29.7% | #15 |
| YPP differential | 0.42 | #9 | Turnover margin | 3 | #13 |
| Points/drive | 2.66 | #6 | 3rd-down % | 0.42 | #9 |
| Red-zone TD % | 0.57 | #15 | Points/game | 27.69 | #6 |

## Trend (W1–W12 vs last 2)
Direction: **declining** · pts/g 29.5 → 18 · allowed 17 → 18 · YPP diff +0.65 → -0.80 · margin +12.5 → 0.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -0.84 wins vs Pythagorean.

## Week 15 opponent lens: @ HOU (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.1 | #7 | -0.01 | #15 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 24.8 | #6 | 30 | #12 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.11 | #4 | 0.03 | #10 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
