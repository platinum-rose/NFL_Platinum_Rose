# NO Saints — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.737Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
3-10-0 · PF 279 PA 361 (-82) · streak L5 · net -6.3 pts/g (#26) · bye W8
Pythagorean 4.57 exp wins (delta -1.57) · one-score 3-5 · power model #26

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | DET | A | L | 30-31 | +0.40 | -2 | 2.14 | 5 sacks taken |
| 2 | BAL | A | W | 24-17 | -0.90 | +1 | 2.67 | won despite losing the yards-per-play battle |
| 3 | LV | H | L | 27-35 | -0.10 | -3 | 2.45 | turnover margin -3 |
| 4 | ATL | H | L | 24-45 | -2.90 | -1 | 2.40 | blowout loss |
| 5 | MIN | H | L | 13-23 | -2.10 | -1 | 1.44 | 1 defensive/ST TD |
| 6 | NYG | A | W | 34-27 | -1.70 | +3 | 2.12 | won despite losing the yards-per-play battle; turnover margin +3 |
| 7 | PIT | H | L | 10-16 | -0.50 | -1 | 1.67 | red-zone stalls |
| 9 | CLE | H | W | 23-22 | +0.40 | -2 | 1.92 | 5 sacks taken |
| 10 | CAR | H | L | 17-20 | -0.80 | -2 | 1.55 | result matched the yards battle |
| 11 | CHI | A | L | 13-21 | -1.10 | 0 | 1.18 | 6 sacks taken |
| 12 | CIN | A | L | 9-19 | 0.00 | -1 | 1.00 | red-zone stalls |
| 13 | GB | H | L | 20-33 | -2.10 | -2 | 1.54 | result matched the yards battle |
| 14 | CAR | A | L | 35-52 | -0.30 | -2 | 2.92 | blowout loss |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.08 | #25 | Def EPA/play allowed (FTN) | 0.01 | #18 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 40.2% | #22 | Def success % allowed (FTN) | 43.0% | #18 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 28.2% | #16 | Pressure % generated | 25.1% | #26 |
| YPP differential | -0.90 | #29 | Turnover margin | -13 | #31 |
| Points/drive | 1.92 | #24 | 3rd-down % | 0.44 | #5 |
| Red-zone TD % | 0.67 | #7 | Points/game | 21.46 | #21 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 20.4 → 27.5 · allowed 25.1 → 42.5 · YPP diff -0.85 → -1.20 · margin -4.7 → -15.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.57 wins vs Pythagorean.
- Turnover margin -13 (25 give / 12 take): extreme margins tend to regress.

## Week 15 opponent lens: @ TB (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.08 | #25 | -0.07 | #7 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 28.2 | #16 | 31.9 | #6 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.01 | #18 | -0.07 | #24 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
