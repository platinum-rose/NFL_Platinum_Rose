# PIT Steelers — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.748Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
8-5-0 · PF 263 PA 243 (+20) · streak L1 · net +1.5 pts/g (#13) · bye W9
Pythagorean 7.11 exp wins (delta +0.89) · one-score 5-2 · power model #13

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | ATL | H | W | 20-13 | -0.10 | +1 | 1.54 | 1 defensive/ST TD |
| 2 | NE | A | L | 3-20 | -2.70 | 0 | 0.25 | blowout loss |
| 3 | CIN | H | W | 30-27 | +0.70 | +1 | 3.00 | red-zone stalls |
| 4 | CLE | A | L | 24-27 | -0.40 | 0 | 2.00 | 5 sacks taken |
| 5 | IND | H | W | 34-22 | +1.70 | 0 | 3.40 | result matched the yards battle |
| 6 | TB | A | W | 26-19 | +0.80 | +1 | 1.73 | 5 sacks taken |
| 7 | NO | A | W | 16-10 | +0.50 | +1 | 2.29 | red-zone stalls |
| 8 | CLE | H | W | 27-6 | +1.10 | +1 | 2.45 | blowout win |
| 10 | CIN | A | L | 18-38 | -3.60 | 0 | 1.80 | blowout loss |
| 11 | PHI | A | L | 16-19 | -0.60 | +1 | 1.45 | 5 sacks taken |
| 12 | DEN | H | W | 27-5 | +2.30 | +2 | 2.70 | blowout win; 2 defensive/ST TD |
| 13 | HOU | H | W | 13-10 | +1.20 | 0 | 1.62 | red-zone stalls |
| 14 | JAX | A | L | 9-27 | +0.30 | +1 | 0.90 | blowout loss |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.05 | #22 | Def EPA/play allowed (FTN) | -0.05 | #10 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 39.5% | #27 | Def success % allowed (FTN) | 40.9% | #10 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 26.8% | #11 | Pressure % generated | 20.9% | #31 |
| YPP differential | 0.09 | #15 | Turnover margin | 9 | #2 |
| Points/drive | 1.93 | #23 | 3rd-down % | 0.39 | #15 |
| Red-zone TD % | 0.36 | #32 | Points/game | 20.23 | #25 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 21.9 → 11 · allowed 18.7 → 18.5 · YPP diff -0.03 → +0.75 · margin +3.2 → -7.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +0.89 wins vs Pythagorean.
- Turnover margin +9 (11 give / 20 take): extreme margins tend to regress.
- Red-zone TD rate 36% is low (league avg 58%).

## Week 15 opponent lens: vs BAL (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.05 | #22 | 0.01 | #19 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 26.8 | #11 | 29.9 | #13 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.05 | #10 | -0.01 | #16 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
