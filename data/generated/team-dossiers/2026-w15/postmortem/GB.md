# GB Packers — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.708Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
7-6-0 · PF 309 PA 307 (+2) · streak L1 · net +0.2 pts/g (#17) · bye W11
Pythagorean 6.55 exp wins (delta +0.45) · one-score 3-2 · power model #15

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | MIN | A | L | 22-39 | +2.40 | -1 | 1.83 | lost despite winning the yards-per-play battle; blowout loss; red-zone stalls |
| 2 | NYJ | A | W | 20-17 | 0.00 | -1 | 1.67 | — |
| 3 | ATL | H | L | 14-35 | -2.30 | 0 | 1.40 | blowout loss |
| 4 | TB | A | W | 17-14 | +0.60 | 0 | 1.70 | result matched the yards battle |
| 5 | CHI | H | W | 31-7 | +3.70 | +5 | 2.38 | turnover margin +5; blowout win |
| 6 | DAL | H | W | 23-13 | +0.20 | +1 | 2.30 | result matched the yards battle |
| 7 | DET | A | L | 17-20 | -1.30 | +1 | 1.70 | red-zone stalls |
| 8 | CAR | H | W | 27-19 | +1.60 | -1 | 2.25 | result matched the yards battle |
| 9 | NE | A | W | 45-27 | +1.20 | +4 | 3.21 | turnover margin +4; blowout win |
| 10 | MIN | H | L | 10-30 | -0.70 | -3 | 0.91 | turnover margin -3; blowout loss; 8 sacks taken |
| 12 | LAR | A | L | 13-26 | +0.20 | -2 | 1.30 | — |
| 13 | NO | A | W | 33-20 | +2.10 | +2 | 2.75 | result matched the yards battle |
| 14 | BUF | H | L | 37-40 | +0.50 | +2 | 3.36 | lost despite winning the yards-per-play battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.01 | #15 | Def EPA/play allowed (FTN) | -0.06 | #8 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 40.2% | #22 | Def success % allowed (FTN) | 43.2% | #19 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 28.4% | #17 | Pressure % generated | 29.8% | #14 |
| YPP differential | 0.63 | #6 | Turnover margin | 7 | #6 |
| Points/drive | 2.06 | #17 | 3rd-down % | 0.36 | #25 |
| Red-zone TD % | 0.56 | #22 | Points/game | 23.77 | #12 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 21.7 → 35 · allowed 22.5 → 30 · YPP diff +0.51 → +1.30 · margin -0.7 → +5.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin +7 (19 give / 26 take): extreme margins tend to regress.

## Week 15 opponent lens: vs MIA (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.01 | #15 | 0.05 | #27 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 28.4 | #17 | 25.7 | #25 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.06 | #8 | -0.13 | #30 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
