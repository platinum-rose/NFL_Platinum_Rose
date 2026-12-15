# NE Patriots — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.734Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
7-6-0 · PF 291 PA 286 (+5) · streak L1 · net +0.4 pts/g (#15) · bye W11
Pythagorean 6.63 exp wins (delta +0.37) · one-score 4-3 · power model #14

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | SEA | A | L | 10-13 | -1.80 | -3 | 1.11 | turnover margin -3 |
| 2 | PIT | H | W | 20-3 | +2.70 | 0 | 1.82 | blowout win; 1 defensive/ST TD |
| 3 | JAX | A | L | 6-35 | +0.10 | -2 | 0.60 | blowout loss; red-zone stalls |
| 4 | BUF | A | W | 29-26 | -0.80 | 0 | 2.42 | won despite losing the yards-per-play battle |
| 5 | LV | H | W | 45-17 | +2.70 | 0 | 4.09 | blowout win |
| 6 | NYJ | H | W | 26-19 | +0.20 | -1 | 2.36 | result matched the yards battle |
| 7 | CHI | A | L | 24-30 | +1.50 | -1 | 2.40 | lost despite winning the yards-per-play battle |
| 8 | MIA | A | W | 24-19 | +0.80 | 0 | 2.18 | result matched the yards battle |
| 9 | GB | H | L | 27-45 | -1.20 | -4 | 1.93 | turnover margin -4; blowout loss |
| 10 | DET | A | L | 10-35 | -4.60 | +1 | 0.83 | blowout loss; 5 sacks taken |
| 12 | LAC | A | W | 35-10 | +1.20 | +2 | 2.92 | blowout win |
| 13 | BUF | H | W | 26-24 | -0.20 | +1 | 2.60 | red-zone stalls; 6 sacks taken |
| 14 | MIN | H | L | 9-10 | -1.70 | +1 | 0.69 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.02 | #11 | Def EPA/play allowed (FTN) | 0.03 | #24 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 44.2% | #10 | Def success % allowed (FTN) | 43.3% | #21 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 33.1% | #27 | Pressure % generated | 30.9% | #9 |
| YPP differential | -0.08 | #18 | Turnover margin | -6 | #24 |
| Points/drive | 2.00 | #20 | 3rd-down % | 0.38 | #16 |
| Red-zone TD % | 0.58 | #12 | Points/game | 22.39 | #19 |

## Trend (W1–W12 vs last 2)
Direction: **declining** · pts/g 23.3 → 17.5 · allowed 22.9 → 17 · YPP diff +0.07 → -0.95 · margin +0.4 → +0.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin -6 (23 give / 17 take): extreme margins tend to regress.

## Week 15 opponent lens: @ KC (Mon 12/21 17:15)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.02 | #11 | -0.11 | #2 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 33.1 | #27 | 29.4 | #17 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.03 | #24 | 0.12 | #3 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
