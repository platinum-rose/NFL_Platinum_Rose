# DAL Cowboys — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.701Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
5-8-0 · PF 385 PA 387 (-2) · streak L2 · net -0.2 pts/g (#18) · bye W14
Pythagorean 6.46 exp wins (delta -1.46) · one-score 2-6 · power model #19

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | NYG | A | L | 20-28 | -1.10 | 0 | 2.86 | result matched the yards battle |
| 2 | WAS | H | W | 37-20 | +0.30 | +1 | 4.62 | blowout win |
| 3 | BAL | H | L | 31-34 | -0.70 | -1 | 2.82 | result matched the yards battle |
| 4 | HOU | A | W | 34-30 | -2.10 | 0 | 3.40 | won despite losing the yards-per-play battle |
| 5 | TB | H | L | 16-24 | +0.30 | -3 | 1.60 | turnover margin -3 |
| 6 | GB | A | L | 13-23 | -0.20 | -1 | 1.30 | result matched the yards battle |
| 7 | PHI | A | W | 38-21 | +1.20 | +1 | 4.22 | blowout win |
| 8 | ARI | H | L | 30-33 | -2.40 | +2 | 2.31 | result matched the yards battle |
| 9 | IND | A | W | 27-23 | +2.60 | 0 | 1.93 | result matched the yards battle |
| 10 | SF | H | L | 40-46 | -3.60 | -2 | 3.33 | result matched the yards battle |
| 11 | TEN | H | W | 51-30 | +2.10 | +1 | 5.67 | blowout win |
| 12 | PHI | H | L | 38-39 | -0.70 | 0 | 2.92 | result matched the yards battle |
| 13 | SEA | A | L | 10-36 | -1.10 | -3 | 1.25 | turnover margin -3; blowout loss |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.13 | #2 | Def EPA/play allowed (FTN) | 0.13 | #32 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 47.3% | #4 | Def success % allowed (FTN) | 46.8% | #30 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 29.4% | #20 | Pressure % generated | 32.3% | #5 |
| YPP differential | -0.42 | #23 | Turnover margin | -5 | #23 |
| Points/drive | 2.94 | #2 | 3rd-down % | 0.46 | #3 |
| Red-zone TD % | 0.76 | #2 | Points/game | 29.61 | #3 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 30.6 → 24 · allowed 28.4 → 37.5 · YPP diff -0.33 → -0.90 · margin +2.3 → -13.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.46 wins vs Pythagorean.
- Turnover margin -5 (15 give / 10 take): extreme margins tend to regress.
- Red-zone TD rate 76% is high (league avg 58%).
- Elite pressure generation: 32.3% (#5).

## Week 15 opponent lens: @ LAR (Sun 12/20 13:25)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.13 | #2 | -0.14 | #1 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 29.4 | #20 | 25 | #27 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.13 | #32 | 0.03 | #9 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
