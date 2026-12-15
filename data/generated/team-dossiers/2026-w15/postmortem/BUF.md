# BUF Bills — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.689Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
11-2-0 · PF 390 PA 281 (+109) · streak W1 · net +8.4 pts/g (#3) · bye W7
Pythagorean 8.91 exp wins (delta +2.09) · one-score 6-2 · power model #3

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | HOU | A | W | 36-31 | +2.70 | +2 | 3.00 | red-zone stalls |
| 2 | DET | H | W | 41-31 | +0.80 | 0 | 4.56 | result matched the yards battle |
| 3 | LAC | H | W | 24-16 | +0.20 | -4 | 2.18 | turnover margin -4 |
| 4 | NE | H | L | 26-29 | +0.80 | 0 | 2.36 | lost despite winning the yards-per-play battle |
| 5 | LAR | A | W | 37-34 | +1.80 | -2 | 3.36 | result matched the yards battle |
| 6 | LV | A | W | 33-30 | -0.80 | +1 | 3.30 | won despite losing the yards-per-play battle |
| 8 | BAL | H | W | 36-10 | +2.70 | +1 | 2.77 | blowout win |
| 9 | MIN | A | W | 23-6 | +0.40 | +2 | 1.77 | blowout win; red-zone stalls |
| 10 | NYJ | A | W | 31-12 | +1.70 | 0 | 2.82 | blowout win |
| 11 | MIA | H | W | 26-9 | +1.90 | -1 | 2.36 | blowout win |
| 12 | KC | H | W | 13-10 | -1.30 | -2 | 1.18 | won despite losing the yards-per-play battle; red-zone stalls |
| 13 | NE | A | L | 24-26 | +0.20 | -1 | 2.67 | — |
| 14 | GB | A | W | 40-37 | -0.50 | -2 | 4.00 | won despite losing the yards-per-play battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.10 | #5 | Def EPA/play allowed (FTN) | -0.04 | #12 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 46.3% | #7 | Def success % allowed (FTN) | 42.6% | #15 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 28.1% | #15 | Pressure % generated | 34.8% | #3 |
| YPP differential | 0.82 | #5 | Turnover margin | -6 | #24 |
| Points/drive | 2.79 | #4 | 3rd-down % | 0.45 | #4 |
| Red-zone TD % | 0.65 | #8 | Points/game | 30.00 | #2 |

## Trend (W1–W12 vs last 2)
Direction: **declining** · pts/g 29.6 → 32 · allowed 19.8 → 31.5 · YPP diff +0.99 → -0.15 · margin +9.8 → +0.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +2.09 wins vs Pythagorean.
- Turnover margin -6 (21 give / 15 take): extreme margins tend to regress.
- Elite pressure generation: 34.8% (#3).

## Week 15 opponent lens: vs CHI (Sat 12/19 17:20)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.1 | #5 | -0.08 | #6 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 28.1 | #15 | 31.4 | #7 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.04 | #12 | 0.01 | #12 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
