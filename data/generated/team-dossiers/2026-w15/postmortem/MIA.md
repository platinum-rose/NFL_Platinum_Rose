# MIA Dolphins — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.729Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
1-12-0 · PF 202 PA 343 (-141) · streak L7 · net -10.8 pts/g (#31) · bye W6
Pythagorean 2.88 exp wins (delta -1.88) · one-score 1-5 · power model #32

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | LV | A | L | 13-27 | +0.90 | 0 | 1.18 | lost despite winning the yards-per-play battle; red-zone stalls; 5 sacks taken |
| 2 | SF | A | L | 13-35 | -2.70 | 0 | 1.62 | blowout loss |
| 3 | KC | H | L | 10-24 | -1.90 | -1 | 1.11 | result matched the yards battle |
| 4 | MIN | A | L | 10-15 | +0.70 | -1 | 1.11 | lost despite winning the yards-per-play battle |
| 5 | CIN | H | L | 24-31 | +0.30 | -2 | 2.40 | — |
| 7 | NYJ | A | W | 28-25 | -1.50 | +1 | 3.11 | won despite losing the yards-per-play battle |
| 8 | NE | H | L | 19-24 | -0.80 | 0 | 1.90 | 5 sacks taken |
| 9 | DET | H | L | 9-19 | -0.10 | 0 | 1.12 | red-zone stalls |
| 10 | IND | A | L | 22-24 | -0.10 | +1 | 1.83 | 1 defensive/ST TD |
| 11 | BUF | A | L | 9-26 | -1.90 | +1 | 0.90 | blowout loss |
| 12 | NYJ | H | L | 12-23 | -1.80 | -1 | 0.92 | 5 sacks taken |
| 13 | DEN | A | L | 10-41 | -1.90 | 0 | 1.11 | blowout loss |
| 14 | CHI | H | L | 23-29 | -0.40 | +1 | 2.09 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.13 | #30 | Def EPA/play allowed (FTN) | 0.05 | #27 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 35.8% | #32 | Def success % allowed (FTN) | 45.5% | #29 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 32.8% | #26 | Pressure % generated | 25.7% | #25 |
| YPP differential | -0.86 | #26 | Turnover margin | -1 | #18 |
| Points/drive | 1.57 | #32 | 3rd-down % | 0.33 | #31 |
| Red-zone TD % | 0.47 | #28 | Points/game | 15.54 | #32 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 15.4 → 16.5 · allowed 24.8 → 35 · YPP diff -0.81 → -1.15 · margin -9.5 → -18.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.88 wins vs Pythagorean.

## Week 15 opponent lens: @ GB (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.13 | #30 | -0.06 | #8 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 32.8 | #26 | 29.8 | #14 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.05 | #27 | -0.01 | #15 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
