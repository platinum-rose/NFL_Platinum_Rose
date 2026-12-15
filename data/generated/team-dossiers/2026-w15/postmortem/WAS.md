# WAS Commanders — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.760Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
6-6-1 · PF 287 PA 306 (-19) · streak W1 · net -1.5 pts/g (#20) · bye W7
Pythagorean 6.01 exp wins (delta +0.49) · one-score 4-4-1 · power model #21

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | PHI | A | L | 22-24 | -1.60 | 0 | 1.83 | result matched the yards battle |
| 2 | DAL | A | L | 20-37 | -0.30 | -1 | 2.22 | blowout loss; red-zone stalls |
| 3 | SEA | H | W | 33-31 | -2.80 | +3 | 2.54 | won despite losing the yards-per-play battle; turnover margin +3; 1 defensive/ST TD |
| 4 | IND | H | L | 13-30 | +1.30 | +1 | 1.08 | lost despite winning the yards-per-play battle; blowout loss |
| 5 | NYG | H | T | 27-27 | +1.40 | +2 | 2.08 | tied; 5 sacks taken |
| 6 | SF | A | L | 17-23 | -1.10 | +1 | 1.70 | result matched the yards battle |
| 8 | PHI | H | W | 27-10 | +2.00 | +1 | 2.45 | blowout win |
| 9 | LAR | H | L | 13-20 | +0.70 | 0 | 1.18 | lost despite winning the yards-per-play battle |
| 10 | NYG | A | W | 24-21 | -1.10 | 0 | 2.00 | won despite losing the yards-per-play battle |
| 11 | CIN | H | W | 22-20 | +1.20 | 0 | 2.20 | red-zone stalls |
| 12 | ARI | A | W | 27-17 | -1.30 | +5 | 2.25 | won despite losing the yards-per-play battle; turnover margin +5; 1 defensive/ST TD |
| 13 | TEN | A | L | 20-27 | +0.70 | -1 | 1.82 | lost despite winning the yards-per-play battle |
| 14 | HOU | H | W | 22-19 | +1.50 | +1 | 2.44 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.02 | #19 | Def EPA/play allowed (FTN) | 0.02 | #21 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 41.6% | #19 | Def success % allowed (FTN) | 44.5% | #27 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 32.1% | #25 | Pressure % generated | 28.3% | #20 |
| YPP differential | 0.05 | #16 | Turnover margin | 12 | #1 |
| Points/drive | 1.98 | #21 | 3rd-down % | 0.34 | #29 |
| Red-zone TD % | 0.50 | #25 | Points/game | 22.08 | #20 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 22.3 → 21 · allowed 23.6 → 23 · YPP diff -0.15 → +1.10 · margin -1.4 → -2.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin +12 (9 give / 21 take): extreme margins tend to regress.

## Week 15 opponent lens: vs ATL (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.02 | #19 | -0.01 | #16 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 32.1 | #25 | 30.5 | #11 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.02 | #21 | -0.12 | #29 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
