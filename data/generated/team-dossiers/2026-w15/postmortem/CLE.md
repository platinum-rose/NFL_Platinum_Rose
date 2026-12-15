# CLE Browns — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.699Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
8-5-0 · PF 255 PA 259 (-4) · streak W2 · net -0.3 pts/g (#19) · bye W11
Pythagorean 6.38 exp wins (delta +1.62) · one-score 6-3 · power model #18

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | JAX | A | L | 10-34 | -0.80 | -2 | 1.11 | blowout loss; 5 sacks taken |
| 2 | TB | A | W | 23-19 | -0.10 | +1 | 1.92 | red-zone stalls |
| 3 | CAR | H | W | 21-18 | -0.80 | 0 | 1.62 | won despite losing the yards-per-play battle |
| 4 | PIT | H | W | 27-24 | +0.40 | 0 | 2.08 | result matched the yards battle |
| 5 | NYJ | A | L | 12-17 | -1.20 | 0 | 0.92 | 8 sacks taken |
| 6 | BAL | H | W | 13-10 | -0.10 | +1 | 1.18 | 5 sacks taken |
| 7 | TEN | A | W | 27-24 | +2.20 | 0 | 2.45 | result matched the yards battle |
| 8 | PIT | A | L | 6-27 | -1.10 | -1 | 0.50 | blowout loss; red-zone stalls; 8 sacks taken |
| 9 | NO | A | L | 22-23 | -0.40 | +2 | 1.69 | 5 sacks taken |
| 10 | HOU | H | W | 27-24 | +1.10 | 0 | 1.93 | result matched the yards battle |
| 12 | LV | H | L | 13-16 | +1.10 | -1 | 1.18 | lost despite winning the yards-per-play battle |
| 13 | CIN | H | W | 27-10 | +1.60 | +1 | 2.25 | blowout win |
| 14 | ATL | H | W | 27-13 | +0.20 | -1 | 3.38 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.05 | #23 | Def EPA/play allowed (FTN) | -0.05 | #9 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 41.7% | #18 | Def success % allowed (FTN) | 40.8% | #9 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 34.0% | #30 | Pressure % generated | 32.9% | #4 |
| YPP differential | 0.16 | #13 | Turnover margin | 0 | #17 |
| Points/drive | 1.71 | #29 | 3rd-down % | 0.38 | #19 |
| Red-zone TD % | 0.45 | #29 | Points/game | 19.61 | #26 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 18.3 → 27 · allowed 21.5 → 11.5 · YPP diff +0.03 → +0.90 · margin -3.2 → +15.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +1.62 wins vs Pythagorean.
- Red-zone TD rate 45% is low (league avg 58%).
- Pass protection among the worst: pressure allowed 34.0% (#30).
- Elite pressure generation: 32.9% (#4).

## Week 15 opponent lens: @ NYG (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.05 | #23 | -0.01 | #14 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 34 | #30 | 27.9 | #21 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.05 | #9 | 0 | #13 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
