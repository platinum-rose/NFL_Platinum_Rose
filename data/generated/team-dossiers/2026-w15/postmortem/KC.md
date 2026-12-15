# KC Chiefs — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.719Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
9-4-0 · PF 318 PA 216 (+102) · streak L1 · net +7.8 pts/g (#4) · bye W5
Pythagorean 9.29 exp wins (delta -0.29) · one-score 3-2 · power model #5

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | DEN | H | W | 31-10 | +2.20 | +1 | 2.58 | blowout win |
| 2 | IND | H | W | 33-30 | +1.50 | +1 | 3.00 | result matched the yards battle |
| 3 | MIA | A | W | 24-10 | +1.90 | +1 | 2.67 | result matched the yards battle |
| 4 | LV | A | W | 30-27 | +1.30 | +2 | 2.50 | result matched the yards battle |
| 6 | LAC | H | W | 22-6 | +3.30 | 0 | 2.00 | red-zone stalls |
| 7 | SEA | A | L | 3-20 | -1.60 | 0 | 0.38 | blowout loss |
| 8 | DEN | A | L | 24-28 | +0.80 | 0 | 2.18 | lost despite winning the yards-per-play battle |
| 9 | NYJ | H | W | 35-12 | +2.30 | -1 | 2.92 | blowout win |
| 10 | ATL | A | W | 35-13 | +1.70 | +2 | 2.69 | blowout win |
| 11 | ARI | H | W | 34-7 | +2.30 | 0 | 3.40 | blowout win |
| 12 | BUF | A | L | 10-13 | +1.30 | +2 | 1.00 | lost despite winning the yards-per-play battle; red-zone stalls |
| 13 | LAR | A | W | 17-10 | +1.20 | -2 | 1.89 | red-zone stalls |
| 14 | CIN | A | L | 20-30 | +0.10 | -2 | 2.00 | — |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.12 | #3 | Def EPA/play allowed (FTN) | -0.11 | #2 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 46.8% | #6 | Def success % allowed (FTN) | 39.4% | #5 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 27.7% | #13 | Pressure % generated | 29.4% | #17 |
| YPP differential | 1.41 | #2 | Turnover margin | 4 | #10 |
| Points/drive | 2.25 | #10 | 3rd-down % | 0.43 | #7 |
| Red-zone TD % | 0.57 | #15 | Points/game | 24.46 | #9 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 25.5 → 18.5 · allowed 16 → 20 · YPP diff +1.55 → +0.65 · margin +9.5 → -1.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin +4 (12 give / 16 take): extreme margins tend to regress.

## Week 15 opponent lens: vs NE (Mon 12/21 17:15)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.12 | #3 | 0.03 | #24 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 27.7 | #13 | 30.9 | #9 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.11 | #2 | 0.02 | #11 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
