# DEN Broncos — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.704Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
10-3-0 · PF 306 PA 269 (+37) · streak W2 · net +2.8 pts/g (#11) · bye W10
Pythagorean 7.49 exp wins (delta +2.51) · one-score 7-0 · power model #11

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | KC | A | L | 10-31 | -2.20 | -1 | 0.83 | blowout loss |
| 2 | JAX | H | W | 20-13 | +1.70 | 0 | 2.22 | result matched the yards battle |
| 3 | LAR | H | W | 30-26 | -1.60 | +1 | 3.00 | won despite losing the yards-per-play battle; 1 defensive/ST TD |
| 4 | SF | A | L | 14-24 | -0.90 | -1 | 1.56 | result matched the yards battle |
| 5 | LAC | A | W | 23-17 | +0.10 | +2 | 1.77 | result matched the yards battle |
| 6 | SEA | H | W | 17-14 | -1.40 | +3 | 1.31 | won despite losing the yards-per-play battle; turnover margin +3 |
| 7 | ARI | A | W | 30-16 | +2.00 | 0 | 2.50 | result matched the yards battle |
| 8 | KC | H | W | 28-24 | -0.80 | 0 | 2.55 | won despite losing the yards-per-play battle |
| 9 | CAR | A | W | 26-21 | -0.90 | +1 | 2.60 | won despite losing the yards-per-play battle |
| 11 | LV | H | W | 38-24 | -0.60 | 0 | 2.92 | won despite losing the yards-per-play battle; 1 defensive/ST TD |
| 12 | PIT | A | L | 5-27 | -2.30 | -2 | 0.38 | blowout loss |
| 13 | MIA | H | W | 41-10 | +1.90 | 0 | 4.10 | blowout win |
| 14 | NYJ | A | W | 24-22 | +1.50 | -1 | 1.85 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.02 | #18 | Def EPA/play allowed (FTN) | -0.03 | #13 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 39.3% | #28 | Def success % allowed (FTN) | 38.9% | #3 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 23.8% | #3 | Pressure % generated | 31.2% | #8 |
| YPP differential | -0.27 | #21 | Turnover margin | 2 | #15 |
| Points/drive | 2.12 | #15 | 3rd-down % | 0.35 | #27 |
| Red-zone TD % | 0.69 | #4 | Points/game | 23.54 | #14 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 21.9 → 32.5 · allowed 21.5 → 16 · YPP diff -0.63 → +1.70 · margin +0.4 → +16.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +2.51 wins vs Pythagorean.
- One-score record 7-0: small-sample close-game swing.

## Week 15 opponent lens: @ LV (Sun 12/20 13:25)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.02 | #18 | 0.09 | #30 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 23.8 | #3 | 28.8 | #18 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.03 | #13 | -0.04 | #20 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
