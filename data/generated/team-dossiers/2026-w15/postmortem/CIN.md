# CIN Bengals — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.696Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
9-4-0 · PF 357 PA 271 (+86) · streak W1 · net +6.6 pts/g (#7) · bye W6
Pythagorean 8.55 exp wins (delta +0.45) · one-score 3-3 · power model #7

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | TB | H | W | 33-27 | +0.20 | +3 | 3.67 | turnover margin +3; 1 defensive/ST TD |
| 2 | HOU | A | W | 20-6 | -0.30 | 0 | 1.54 | 5 sacks taken |
| 3 | PIT | A | L | 27-30 | -0.70 | -1 | 3.38 | result matched the yards battle |
| 4 | JAX | H | L | 17-22 | +0.20 | -2 | 1.89 | — |
| 5 | MIA | A | W | 31-24 | -0.30 | +2 | 3.10 | — |
| 7 | BAL | A | W | 35-13 | +1.50 | +1 | 3.50 | blowout win |
| 8 | TEN | H | W | 43-36 | +1.00 | -2 | 3.07 | result matched the yards battle |
| 9 | ATL | A | W | 34-17 | +1.30 | +1 | 3.78 | blowout win |
| 10 | PIT | H | W | 38-18 | +3.60 | 0 | 4.22 | blowout win |
| 11 | WAS | A | L | 20-22 | -1.20 | 0 | 2.00 | result matched the yards battle |
| 12 | NO | H | W | 19-9 | 0.00 | +1 | 2.11 | — |
| 13 | CLE | A | L | 10-27 | -1.60 | -1 | 0.83 | blowout loss; 5 sacks taken |
| 14 | KC | H | W | 30-20 | -0.10 | +2 | 3.33 | 1 defensive/ST TD |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.10 | #6 | Def EPA/play allowed (FTN) | -0.00 | #17 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 48.1% | #2 | Def success % allowed (FTN) | 42.6% | #15 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 26.6% | #10 | Pressure % generated | 28.4% | #19 |
| YPP differential | 0.28 | #10 | Turnover margin | 4 | #10 |
| Points/drive | 2.80 | #3 | 3rd-down % | 0.48 | #2 |
| Red-zone TD % | 0.69 | #5 | Points/game | 27.46 | #7 |

## Trend (W1–W12 vs last 2)
Direction: **declining** · pts/g 28.8 → 20 · allowed 20.4 → 23.5 · YPP diff +0.48 → -0.85 · margin +8.5 → -3.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin +4 (13 give / 17 take): extreme margins tend to regress.

## Week 15 opponent lens: @ CAR (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.1 | #6 | 0.02 | #23 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 26.6 | #10 | 26.7 | #24 |
| team defense EPA/play allowed vs opp offense EPA/play | 0 | #17 | 0.04 | #8 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
