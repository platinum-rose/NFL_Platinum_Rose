# IND Colts — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.713Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
4-9-0 · PF 268 PA 331 (-63) · streak W1 · net -4.8 pts/g (#24) · bye W13
Pythagorean 4.91 exp wins (delta -0.91) · one-score 2-5 · power model #25

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | BAL | H | L | 23-41 | -3.20 | -1 | 1.92 | blowout loss |
| 2 | KC | A | L | 30-33 | -1.50 | -1 | 3.00 | result matched the yards battle |
| 3 | HOU | H | W | 19-17 | -0.20 | -3 | 1.90 | turnover margin -3; red-zone stalls |
| 4 | WAS | A | W | 30-13 | -1.30 | -1 | 2.31 | won despite losing the yards-per-play battle; blowout win |
| 5 | PIT | A | L | 22-34 | -1.70 | 0 | 2.20 | red-zone stalls |
| 6 | TEN | H | L | 20-26 | +1.00 | -2 | 1.82 | lost despite winning the yards-per-play battle; 6 sacks taken |
| 7 | MIN | A | L | 10-16 | -1.20 | -1 | 1.11 | result matched the yards battle |
| 8 | JAX | A | L | 7-42 | -2.90 | -2 | 0.50 | blowout loss |
| 9 | DAL | H | L | 23-27 | -2.60 | 0 | 1.64 | result matched the yards battle |
| 10 | MIA | H | W | 24-22 | +0.10 | -1 | 2.00 | 1 defensive/ST TD |
| 11 | HOU | A | L | 3-26 | -1.90 | 0 | 0.30 | blowout loss |
| 12 | NYG | H | L | 30-34 | -0.70 | 0 | 2.50 | result matched the yards battle |
| 14 | PHI | A | W | 27-0 | +1.30 | +1 | 2.70 | blowout win |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.14 | #31 | Def EPA/play allowed (FTN) | 0.03 | #24 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 40.0% | #24 | Def success % allowed (FTN) | 41.9% | #12 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 26.3% | #9 | Pressure % generated | 23.9% | #28 |
| YPP differential | -1.14 | #32 | Turnover margin | -11 | #30 |
| Points/drive | 1.84 | #25 | 3rd-down % | 0.35 | #26 |
| Red-zone TD % | 0.58 | #14 | Points/game | 20.61 | #22 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 19.2 → 28.5 · allowed 27 → 17 · YPP diff -1.40 → +0.30 · margin -7.8 → +11.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -0.91 wins vs Pythagorean.
- Turnover margin -11 (22 give / 11 take): extreme margins tend to regress.

## Week 15 opponent lens: @ TEN (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.14 | #31 | 0.12 | #31 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 26.3 | #9 | 19.6 | #32 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.03 | #24 | -0.05 | #21 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
