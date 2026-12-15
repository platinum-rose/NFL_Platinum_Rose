# SEA Seahawks — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.750Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
8-5-0 · PF 314 PA 215 (+99) · streak W2 · net +7.6 pts/g (#5) · bye W11
Pythagorean 9.24 exp wins (delta -1.24) · one-score 3-4 · power model #4

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | NE | H | W | 13-10 | +1.80 | +3 | 1.30 | turnover margin +3 |
| 2 | ARI | A | W | 31-7 | +2.50 | 0 | 3.10 | blowout win |
| 3 | WAS | A | L | 31-33 | +2.80 | -3 | 2.38 | lost despite winning the yards-per-play battle; turnover margin -3 |
| 4 | LAC | H | W | 30-23 | +0.50 | +3 | 2.14 | turnover margin +3 |
| 5 | SF | H | L | 29-32 | -0.60 | -1 | 1.93 | 5 sacks taken |
| 6 | DEN | A | L | 14-17 | +1.40 | -3 | 1.17 | lost despite winning the yards-per-play battle; turnover margin -3; 5 sacks taken |
| 7 | KC | H | W | 20-3 | +1.60 | 0 | 2.50 | blowout win; red-zone stalls |
| 8 | CHI | H | L | 17-34 | -0.70 | 0 | 1.55 | blowout loss; red-zone stalls |
| 9 | ARI | H | W | 17-3 | +0.90 | 0 | 1.89 | result matched the yards battle |
| 10 | LV | A | W | 21-13 | +4.10 | -2 | 1.91 | result matched the yards battle |
| 12 | SF | A | L | 17-20 | -0.90 | -1 | 1.42 | 9 sacks taken |
| 13 | DAL | H | W | 36-10 | +1.10 | +3 | 4.50 | turnover margin +3; blowout win |
| 14 | NYG | H | W | 38-10 | +3.40 | +2 | 4.22 | blowout win |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.01 | #17 | Def EPA/play allowed (FTN) | -0.11 | #2 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 41.9% | #16 | Def success % allowed (FTN) | 38.5% | #1 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 33.2% | #28 | Pressure % generated | 35.8% | #2 |
| YPP differential | 1.38 | #3 | Turnover margin | 1 | #16 |
| Points/drive | 2.31 | #9 | 3rd-down % | 0.42 | #11 |
| Red-zone TD % | 0.56 | #22 | Points/game | 24.15 | #10 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 21.8 → 37 · allowed 17.7 → 10 · YPP diff +1.22 → +2.25 · margin +4.1 → +27.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.24 wins vs Pythagorean.
- Pass protection among the worst: pressure allowed 33.2% (#28).
- Elite pressure generation: 35.8% (#2).

## Week 15 opponent lens: @ PHI (Sat 12/19 14:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.01 | #17 | 0.05 | #28 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 33.2 | #28 | 27.7 | #22 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.11 | #2 | -0.11 | #28 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
