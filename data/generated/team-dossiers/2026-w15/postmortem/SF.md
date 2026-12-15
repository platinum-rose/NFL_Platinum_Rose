# SF 49ers — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.753Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
12-1-0 · PF 396 PA 258 (+138) · streak W6 · net +10.6 pts/g (#1) · bye W8
Pythagorean 9.54 exp wins (delta +2.46) · one-score 5-0 · power model #1

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | LAR | A | W | 27-7 | +0.80 | +1 | 3.00 | blowout win |
| 2 | MIA | H | W | 35-13 | +2.70 | 0 | 4.38 | blowout win |
| 3 | ARI | H | W | 36-30 | +4.20 | -1 | 3.60 | result matched the yards battle |
| 4 | DEN | H | W | 24-14 | +0.90 | +1 | 2.18 | result matched the yards battle |
| 5 | SEA | A | W | 32-29 | +0.60 | +1 | 2.46 | 1 defensive/ST TD |
| 6 | WAS | H | W | 23-17 | +1.10 | -1 | 2.56 | result matched the yards battle |
| 7 | ATL | A | L | 20-29 | +1.50 | -4 | 2.22 | lost despite winning the yards-per-play battle; turnover margin -4 |
| 9 | LV | H | W | 38-17 | +0.90 | +4 | 4.22 | turnover margin +4; blowout win; 1 defensive/ST TD |
| 10 | DAL | A | W | 46-40 | +3.60 | +2 | 4.18 | 5 sacks taken |
| 11 | MIN | H | W | 35-10 | +1.50 | +2 | 3.89 | blowout win; 1 defensive/ST TD |
| 12 | SEA | H | W | 20-17 | +0.90 | +1 | 1.67 | result matched the yards battle |
| 13 | NYG | A | W | 33-23 | +1.70 | +1 | 3.67 | result matched the yards battle |
| 14 | LAR | H | W | 27-12 | +0.10 | +2 | 2.70 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.21 | #1 | Def EPA/play allowed (FTN) | -0.04 | #11 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 50.4% | #1 | Def success % allowed (FTN) | 42.9% | #17 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 24.4% | #4 | Pressure % generated | 30.8% | #10 |
| YPP differential | 1.58 | #1 | Turnover margin | 9 | #2 |
| Points/drive | 3.13 | #1 | 3rd-down % | 0.52 | #1 |
| Red-zone TD % | 0.78 | #1 | Points/game | 30.46 | #1 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 30.5 → 30 · allowed 20.3 → 17.5 · YPP diff +1.70 → +0.90 · margin +10.3 → +12.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +2.46 wins vs Pythagorean.
- Turnover margin +9 (13 give / 22 take): extreme margins tend to regress.
- Red-zone TD rate 78% is high (league avg 58%).
- One-score record 5-0: small-sample close-game swing.

## Week 15 opponent lens: @ LAC (Thu 12/17 17:15)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.21 | #1 | 0.02 | #22 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 24.4 | #4 | 29.7 | #15 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.04 | #11 | -0.19 | #32 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
