# PHI Eagles — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.746Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
4-9-0 · PF 244 PA 341 (-97) · streak L2 · net -7.5 pts/g (#28) · bye W10
Pythagorean 4.05 exp wins (delta -0.05) · one-score 4-4 · power model #28

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | WAS | H | W | 24-22 | +1.60 | 0 | 2.00 | result matched the yards battle |
| 2 | TEN | A | W | 24-20 | -1.00 | -2 | 3.00 | won despite losing the yards-per-play battle |
| 3 | CHI | A | L | 7-27 | -0.10 | -3 | 0.78 | turnover margin -3; blowout loss |
| 4 | LAR | H | L | 20-24 | -2.40 | +2 | 1.54 | result matched the yards battle |
| 5 | JAX | A | L | 17-19 | -2.10 | +1 | 1.55 | result matched the yards battle |
| 6 | CAR | H | L | 14-25 | -1.80 | 0 | 1.27 | result matched the yards battle |
| 7 | DAL | H | L | 21-38 | -1.20 | -1 | 2.33 | blowout loss |
| 8 | WAS | A | L | 10-27 | -2.00 | -1 | 0.83 | blowout loss; 5 sacks taken |
| 9 | NYG | H | L | 11-19 | -0.50 | 0 | 0.85 | 7 sacks taken |
| 11 | PIT | H | W | 19-16 | +0.60 | -1 | 1.58 | result matched the yards battle |
| 12 | DAL | A | W | 39-38 | +0.70 | 0 | 3.25 | 1 defensive/ST TD; 5 sacks taken |
| 13 | ARI | A | L | 38-39 | -1.80 | 0 | 3.45 | 1 defensive/ST TD |
| 14 | IND | H | L | 0-27 | -1.30 | -1 | 0.00 | blowout loss |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.11 | #28 | Def EPA/play allowed (FTN) | 0.05 | #28 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 36.1% | #31 | Def success % allowed (FTN) | 43.2% | #19 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 34.7% | #31 | Pressure % generated | 27.7% | #22 |
| YPP differential | -0.87 | #27 | Turnover margin | -6 | #24 |
| Points/drive | 1.73 | #28 | 3rd-down % | 0.34 | #30 |
| Red-zone TD % | 0.68 | #6 | Points/game | 18.77 | #29 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 18.7 → 19 · allowed 25 → 33 · YPP diff -0.75 → -1.55 · margin -6.3 → -14.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin -6 (16 give / 10 take): extreme margins tend to regress.
- Pass protection among the worst: pressure allowed 34.7% (#31).

## Week 15 opponent lens: vs SEA (Sat 12/19 14:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.11 | #28 | -0.11 | #2 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 34.7 | #31 | 35.8 | #2 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.05 | #28 | -0.01 | #17 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
