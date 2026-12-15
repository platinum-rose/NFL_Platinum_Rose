# NYG Giants — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.741Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
7-5-1 · PF 293 PA 315 (-22) · streak L2 · net -1.7 pts/g (#21) · bye W8
Pythagorean 5.94 exp wins (delta +1.56) · one-score 6-2-1 · power model #20

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | DAL | H | W | 28-20 | +1.10 | 0 | 4.00 | result matched the yards battle |
| 2 | LAR | A | L | 6-28 | -4.70 | +1 | 0.60 | blowout loss |
| 3 | TEN | H | W | 12-7 | -0.50 | +2 | 1.09 | won despite losing the yards-per-play battle |
| 4 | ARI | H | W | 36-24 | +0.90 | 0 | 3.00 | 1 defensive/ST TD |
| 5 | WAS | A | T | 27-27 | -1.40 | -2 | 2.08 | tied |
| 6 | NO | H | L | 27-34 | +1.70 | -3 | 1.69 | lost despite winning the yards-per-play battle; turnover margin -3; 5 sacks taken |
| 7 | HOU | A | W | 27-21 | +2.10 | 0 | 2.45 | result matched the yards battle |
| 9 | PHI | A | W | 19-11 | +0.50 | 0 | 1.58 | 6 sacks taken |
| 10 | WAS | H | L | 21-24 | +1.10 | 0 | 1.75 | lost despite winning the yards-per-play battle |
| 11 | JAX | H | W | 23-18 | -1.50 | +1 | 1.92 | won despite losing the yards-per-play battle |
| 12 | IND | A | W | 34-30 | +0.70 | 0 | 2.83 | 1 defensive/ST TD; red-zone stalls |
| 13 | SF | H | L | 23-33 | -1.70 | -1 | 2.30 | result matched the yards battle |
| 14 | SEA | A | L | 10-38 | -3.40 | -2 | 1.00 | blowout loss; red-zone stalls; 6 sacks taken |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.00 | #13 | Def EPA/play allowed (FTN) | -0.01 | #14 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 39.8% | #25 | Def success % allowed (FTN) | 42.2% | #13 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 28.8% | #19 | Pressure % generated | 27.9% | #21 |
| YPP differential | -0.39 | #22 | Turnover margin | -4 | #22 |
| Points/drive | 2.02 | #18 | 3rd-down % | 0.38 | #21 |
| Red-zone TD % | 0.61 | #10 | Points/game | 22.54 | #18 |

## Trend (W1–W12 vs last 2)
Direction: **declining** · pts/g 23.6 → 16.5 · allowed 22.2 → 35.5 · YPP diff 0.00 → -2.55 · margin +1.5 → -19.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +1.56 wins vs Pythagorean.
- Turnover margin -4 (20 give / 16 take): extreme margins tend to regress.

## Week 15 opponent lens: vs CLE (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0 | #13 | -0.05 | #9 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 28.8 | #19 | 32.9 | #4 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.01 | #14 | -0.05 | #23 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
