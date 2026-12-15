# ARI Cardinals — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.678Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
4-9-0 · PF 247 PA 388 (-141) · streak W1 · net -10.8 pts/g (#31) · bye W14
Pythagorean 3.32 exp wins (delta +0.68) · one-score 3-1 · power model #31

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | LAC | A | W | 26-14 | +0.20 | +2 | 2.36 | result matched the yards battle |
| 2 | SEA | H | L | 7-31 | -2.50 | 0 | 0.70 | blowout loss |
| 3 | SF | A | L | 30-36 | -4.20 | +1 | 3.00 | result matched the yards battle |
| 4 | NYG | A | L | 24-36 | -0.90 | 0 | 1.85 | result matched the yards battle |
| 5 | DET | H | L | 21-45 | -1.70 | -1 | 1.75 | blowout loss; 5 sacks taken |
| 6 | LAR | A | W | 18-16 | -0.30 | 0 | 1.80 | red-zone stalls |
| 7 | DEN | H | L | 16-30 | -2.00 | 0 | 1.45 | red-zone stalls |
| 8 | DAL | A | W | 33-30 | +2.40 | -2 | 2.54 | 5 sacks taken |
| 9 | SEA | A | L | 3-17 | -0.90 | 0 | 0.33 | result matched the yards battle |
| 10 | LAR | H | L | 6-34 | -2.30 | -1 | 0.67 | blowout loss; 5 sacks taken |
| 11 | KC | A | L | 7-34 | -2.30 | 0 | 0.78 | blowout loss |
| 12 | WAS | H | L | 17-27 | +1.30 | -5 | 1.31 | lost despite winning the yards-per-play battle; turnover margin -5 |
| 13 | PHI | H | W | 39-38 | +1.80 | 0 | 3.00 | red-zone stalls |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.08 | #25 | Def EPA/play allowed (FTN) | 0.09 | #29 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 43.2% | #12 | Def success % allowed (FTN) | 43.3% | #21 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 27.9% | #14 | Pressure % generated | 23.9% | #28 |
| YPP differential | -0.88 | #28 | Turnover margin | -6 | #24 |
| Points/drive | 1.66 | #31 | 3rd-down % | 0.37 | #22 |
| Red-zone TD % | 0.44 | #30 | Points/game | 19.00 | #28 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 17.4 → 28 · allowed 29.4 → 32.5 · YPP diff -1.32 → +1.55 · margin -12.0 → -4.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin -6 (19 give / 13 take): extreme margins tend to regress.
- Red-zone TD rate 44% is low (league avg 58%).

## Week 15 opponent lens: vs NYJ (Sun 12/20 13:05)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.08 | #25 | 0.03 | #26 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 27.9 | #14 | 23.5 | #30 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.09 | #29 | 0 | #14 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
