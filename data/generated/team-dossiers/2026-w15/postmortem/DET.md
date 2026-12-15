# DET Lions — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.706Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
10-3-0 · PF 374 PA 295 (+79) · streak W2 · net +6.1 pts/g (#8) · bye W6
Pythagorean 8.28 exp wins (delta +1.72) · one-score 6-2 · power model #8

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | NO | H | W | 31-30 | -0.40 | +2 | 2.21 | — |
| 2 | BUF | A | L | 31-41 | -0.80 | 0 | 3.44 | result matched the yards battle |
| 3 | NYJ | H | W | 31-24 | +0.50 | +1 | 3.44 | result matched the yards battle |
| 4 | CAR | A | L | 26-32 | +0.40 | 0 | 2.60 | — |
| 5 | ARI | A | W | 45-21 | +1.70 | +1 | 4.09 | blowout win |
| 7 | GB | H | W | 20-17 | +1.30 | -1 | 2.00 | result matched the yards battle |
| 8 | MIN | H | W | 19-15 | +0.30 | 0 | 1.73 | red-zone stalls |
| 9 | MIA | A | W | 19-9 | +0.10 | 0 | 2.38 | red-zone stalls |
| 10 | NE | H | W | 35-10 | +4.60 | -1 | 2.92 | blowout win |
| 11 | TB | H | W | 31-21 | +2.50 | 0 | 3.10 | result matched the yards battle |
| 12 | CHI | H | L | 35-39 | +1.70 | 0 | 2.92 | lost despite winning the yards-per-play battle |
| 13 | ATL | A | W | 20-12 | +0.70 | +2 | 1.43 | red-zone stalls |
| 14 | TEN | H | W | 31-24 | +1.20 | 0 | 3.44 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.11 | #4 | Def EPA/play allowed (FTN) | 0.01 | #20 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 48.1% | #2 | Def success % allowed (FTN) | 42.5% | #14 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 24.8% | #6 | Pressure % generated | 27.0% | #23 |
| YPP differential | 1.06 | #4 | Turnover margin | 4 | #10 |
| Points/drive | 2.75 | #5 | 3rd-down % | 0.40 | #14 |
| Red-zone TD % | 0.65 | #8 | Points/game | 28.77 | #4 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 29.4 → 25.5 · allowed 23.5 → 18 · YPP diff +1.08 → +0.95 · margin +5.8 → +7.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +1.72 wins vs Pythagorean.
- Turnover margin +4 (8 give / 12 take): extreme margins tend to regress.

## Week 15 opponent lens: @ MIN (Sun 12/20 17:20)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.11 | #4 | -0.1 | #5 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 24.8 | #6 | 36.9 | #1 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.01 | #20 | -0.1 | #27 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
