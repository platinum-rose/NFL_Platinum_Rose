# LAC Chargers — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.721Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
2-11-0 · PF 231 PA 339 (-108) · streak W1 · net -8.3 pts/g (#29) · bye W7
Pythagorean 3.73 exp wins (delta -1.73) · one-score 1-5 · power model #29

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | ARI | H | L | 14-26 | -0.20 | -2 | 1.40 | result matched the yards battle |
| 2 | LV | H | L | 14-26 | -0.10 | -2 | 1.08 | result matched the yards battle |
| 3 | BUF | A | L | 16-24 | -0.20 | +4 | 1.45 | turnover margin +4; red-zone stalls |
| 4 | SEA | A | L | 23-30 | -0.50 | -3 | 1.77 | turnover margin -3 |
| 5 | DEN | H | L | 17-23 | -0.10 | -2 | 1.31 | 5 sacks taken |
| 6 | KC | A | L | 6-22 | -3.30 | 0 | 0.50 | red-zone stalls |
| 8 | LAR | A | L | 9-24 | -0.30 | -1 | 0.82 | result matched the yards battle |
| 9 | HOU | H | L | 22-44 | -2.70 | -1 | 1.69 | blowout loss; 8 sacks taken |
| 10 | BAL | A | W | 23-20 | 0.00 | +2 | 2.09 | red-zone stalls |
| 11 | NYJ | H | L | 24-27 | -1.20 | 0 | 4.00 | 6 sacks taken |
| 12 | NE | H | L | 10-35 | -1.20 | -2 | 0.83 | blowout loss; red-zone stalls |
| 13 | TB | A | L | 12-20 | -0.20 | 0 | 1.71 | result matched the yards battle |
| 14 | LV | A | W | 41-18 | +1.70 | -1 | 4.10 | blowout win; 2 defensive/ST TD |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.19 | #32 | Def EPA/play allowed (FTN) | 0.02 | #22 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 36.2% | #30 | Def success % allowed (FTN) | 43.3% | #21 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 37.1% | #32 | Pressure % generated | 29.7% | #15 |
| YPP differential | -0.64 | #24 | Turnover margin | -8 | #28 |
| Points/drive | 1.75 | #27 | 3rd-down % | 0.38 | #17 |
| Red-zone TD % | 0.51 | #24 | Points/game | 17.77 | #31 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 16.2 → 26.5 · allowed 27.4 → 19 · YPP diff -0.89 → +0.75 · margin -11.2 → +7.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.73 wins vs Pythagorean.
- Turnover margin -8 (25 give / 17 take): extreme margins tend to regress.
- Pass protection among the worst: pressure allowed 37.1% (#32).

## Week 15 opponent lens: vs SF (Thu 12/17 17:15)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.19 | #32 | -0.04 | #11 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 37.1 | #32 | 30.8 | #10 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.02 | #22 | 0.21 | #1 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
