# BAL Ravens — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.686Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
4-9-0 · PF 297 PA 353 (-56) · streak L8 · net -4.3 pts/g (#23) · bye W13
Pythagorean 5.19 exp wins (delta -1.19) · one-score 3-6 · power model #23

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | IND | A | W | 41-23 | +3.20 | +1 | 3.15 | blowout win |
| 2 | NO | H | L | 17-24 | +0.90 | -1 | 2.12 | lost despite winning the yards-per-play battle |
| 3 | DAL | A | W | 34-31 | +0.70 | +1 | 2.83 | result matched the yards battle |
| 4 | TEN | H | W | 24-18 | +1.20 | +2 | 2.00 | result matched the yards battle |
| 5 | ATL | A | W | 30-23 | -0.20 | 0 | 2.73 | — |
| 6 | CLE | A | L | 10-13 | +0.10 | -1 | 0.91 | — |
| 7 | CIN | H | L | 13-35 | -1.50 | -1 | 1.30 | blowout loss; red-zone stalls |
| 8 | BUF | A | L | 10-36 | -2.70 | -1 | 0.77 | blowout loss; red-zone stalls |
| 9 | JAX | H | L | 10-33 | -1.50 | -2 | 0.83 | blowout loss |
| 10 | LAC | H | L | 20-23 | 0.00 | -2 | 1.67 | — |
| 11 | CAR | A | L | 33-35 | +1.30 | -3 | 2.75 | lost despite winning the yards-per-play battle; turnover margin -3; 1 defensive/ST TD |
| 12 | HOU | A | L | 23-26 | +1.10 | 0 | 1.92 | lost despite winning the yards-per-play battle; red-zone stalls |
| 14 | TB | H | L | 32-33 | +3.10 | -2 | 2.67 | lost despite winning the yards-per-play battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.01 | #16 | Def EPA/play allowed (FTN) | 0.01 | #19 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 43.0% | #13 | Def success % allowed (FTN) | 43.7% | #24 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 33.8% | #29 | Pressure % generated | 29.9% | #13 |
| YPP differential | 0.44 | #8 | Turnover margin | -9 | #29 |
| Points/drive | 1.97 | #22 | 3rd-down % | 0.37 | #23 |
| Red-zone TD % | 0.57 | #17 | Points/game | 22.85 | #15 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 22 → 27.5 · allowed 26.7 → 29.5 · YPP diff +0.14 → +2.10 · margin -4.7 → -2.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.19 wins vs Pythagorean.
- Turnover margin -9 (20 give / 11 take): extreme margins tend to regress.
- Pass protection among the worst: pressure allowed 33.8% (#29).

## Week 15 opponent lens: @ PIT (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.01 | #16 | -0.05 | #10 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 33.8 | #29 | 20.9 | #31 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.01 | #19 | -0.05 | #22 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
