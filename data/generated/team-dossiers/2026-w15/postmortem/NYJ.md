# NYJ Jets — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.744Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
4-9-0 · PF 266 PA 314 (-48) · streak L1 · net -3.7 pts/g (#22) · bye W13
Pythagorean 5.24 exp wins (delta -1.24) · one-score 2-6 · power model #22

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | TEN | A | W | 23-10 | +1.80 | +1 | 2.09 | result matched the yards battle |
| 2 | GB | H | L | 17-20 | 0.00 | +1 | 1.42 | — |
| 3 | DET | A | L | 24-31 | -0.50 | -1 | 2.67 | 5 sacks taken |
| 4 | CHI | A | L | 12-23 | -0.60 | +2 | 1.50 | result matched the yards battle |
| 5 | CLE | H | W | 17-12 | +1.20 | 0 | 1.31 | result matched the yards battle |
| 6 | NE | A | L | 19-26 | -0.20 | +1 | 1.73 | red-zone stalls |
| 7 | MIA | H | L | 25-28 | +1.50 | -1 | 2.78 | lost despite winning the yards-per-play battle |
| 8 | LV | H | L | 33-38 | +1.60 | -1 | 3.30 | lost despite winning the yards-per-play battle; red-zone stalls |
| 9 | KC | A | L | 12-35 | -2.30 | +1 | 1.09 | blowout loss; 5 sacks taken |
| 10 | BUF | H | L | 12-31 | -1.70 | 0 | 1.09 | blowout loss |
| 11 | LAC | A | W | 27-24 | +1.20 | 0 | 4.50 | result matched the yards battle |
| 12 | MIA | A | W | 23-12 | +1.80 | +1 | 1.64 | red-zone stalls |
| 14 | DEN | H | L | 22-24 | -1.50 | +1 | 1.69 | red-zone stalls |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.00 | #14 | Def EPA/play allowed (FTN) | 0.03 | #26 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 44.2% | #10 | Def success % allowed (FTN) | 44.5% | #27 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 24.4% | #4 | Pressure % generated | 23.5% | #30 |
| YPP differential | 0.18 | #12 | Turnover margin | 5 | #8 |
| Points/drive | 2.06 | #16 | 3rd-down % | 0.35 | #28 |
| Red-zone TD % | 0.40 | #31 | Points/game | 20.46 | #24 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 20.1 → 22.5 · allowed 25.3 → 18 · YPP diff +0.18 → +0.15 · margin -5.2 → +4.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.24 wins vs Pythagorean.
- Turnover margin +5 (10 give / 15 take): extreme margins tend to regress.
- Red-zone TD rate 40% is low (league avg 58%).

## Week 15 opponent lens: @ ARI (Sun 12/20 13:05)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0 | #14 | 0.09 | #29 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 24.4 | #4 | 23.9 | #28 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.03 | #26 | -0.08 | #25 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
