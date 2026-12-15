# LAR Rams — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.724Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
7-6-0 · PF 296 PA 244 (+52) · streak L2 · net +4.0 pts/g (#10) · bye W11
Pythagorean 7.96 exp wins (delta -0.96) · one-score 2-4 · power model #10

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | SF | H | L | 7-27 | -0.80 | -1 | 0.70 | blowout loss; red-zone stalls |
| 2 | NYG | H | W | 28-6 | +4.70 | -1 | 2.55 | blowout win |
| 3 | DEN | A | L | 26-30 | +1.60 | -1 | 2.17 | lost despite winning the yards-per-play battle; red-zone stalls |
| 4 | PHI | A | W | 24-20 | +2.40 | -2 | 1.71 | result matched the yards battle |
| 5 | BUF | H | L | 34-37 | -1.80 | +2 | 3.40 | result matched the yards battle |
| 6 | ARI | H | L | 16-18 | +0.30 | 0 | 1.60 | — |
| 7 | LV | A | W | 35-21 | +0.20 | -2 | 3.18 | result matched the yards battle |
| 8 | LAC | H | W | 24-9 | +0.30 | +1 | 2.18 | result matched the yards battle |
| 9 | WAS | A | W | 20-13 | -0.70 | 0 | 1.82 | won despite losing the yards-per-play battle |
| 10 | ARI | A | W | 34-6 | +2.30 | +1 | 3.78 | blowout win |
| 12 | GB | H | W | 26-13 | -0.20 | +2 | 2.60 | — |
| 13 | KC | H | L | 10-17 | -1.20 | +2 | 1.11 | result matched the yards battle |
| 14 | SF | A | L | 12-27 | -0.10 | -2 | 1.20 | red-zone stalls |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.03 | #9 | Def EPA/play allowed (FTN) | -0.14 | #1 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 46.9% | #5 | Def success % allowed (FTN) | 39.5% | #7 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 22.9% | #2 | Pressure % generated | 25.0% | #27 |
| YPP differential | 0.54 | #7 | Turnover margin | -1 | #18 |
| Points/drive | 2.15 | #13 | 3rd-down % | 0.41 | #12 |
| Red-zone TD % | 0.61 | #11 | Points/game | 22.77 | #16 |

## Trend (W1–W12 vs last 2)
Direction: **declining** · pts/g 24.9 → 11 · allowed 18.2 → 22 · YPP diff +0.75 → -0.65 · margin +6.7 → -11.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -0.96 wins vs Pythagorean.

## Week 15 opponent lens: vs DAL (Sun 12/20 13:25)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.03 | #9 | 0.13 | #32 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 22.9 | #2 | 32.3 | #5 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.14 | #1 | 0.13 | #2 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
