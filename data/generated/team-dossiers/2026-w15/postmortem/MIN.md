# MIN Vikings — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.732Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
10-3-0 · PF 254 PA 201 (+53) · streak W3 · net +4.1 pts/g (#9) · bye W6
Pythagorean 8.26 exp wins (delta +1.74) · one-score 5-1 · power model #9

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | GB | H | W | 39-22 | -2.40 | +1 | 3.00 | won despite losing the yards-per-play battle; blowout win |
| 2 | CHI | A | W | 9-3 | +0.60 | +2 | 1.00 | result matched the yards battle |
| 3 | TB | A | W | 23-16 | +0.40 | +1 | 1.77 | 1 defensive/ST TD |
| 4 | MIA | H | W | 15-10 | -0.70 | +1 | 1.50 | won despite losing the yards-per-play battle; red-zone stalls |
| 5 | NO | A | W | 23-13 | +2.10 | +1 | 2.09 | result matched the yards battle |
| 7 | IND | H | W | 16-10 | +1.20 | +1 | 1.78 | result matched the yards battle |
| 8 | DET | A | L | 15-19 | -0.30 | 0 | 1.36 | result matched the yards battle |
| 9 | BUF | H | L | 6-23 | -0.40 | -2 | 0.50 | blowout loss |
| 10 | GB | A | W | 30-10 | +0.70 | +3 | 2.50 | turnover margin +3; blowout win; red-zone stalls |
| 11 | SF | A | L | 10-35 | -1.50 | -2 | 1.00 | blowout loss; red-zone stalls |
| 12 | ATL | H | W | 28-14 | -0.60 | +3 | 2.55 | won despite losing the yards-per-play battle; turnover margin +3; 2 defensive/ST TD |
| 13 | CAR | H | W | 30-17 | +1.30 | -1 | 3.00 | red-zone stalls |
| 14 | NE | A | W | 10-9 | +1.70 | -1 | 0.77 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.10 | #27 | Def EPA/play allowed (FTN) | -0.10 | #5 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 38.4% | #29 | Def success % allowed (FTN) | 39.4% | #5 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 25.4% | #8 | Pressure % generated | 36.9% | #1 |
| YPP differential | 0.16 | #14 | Turnover margin | 7 | #6 |
| Points/drive | 1.75 | #26 | 3rd-down % | 0.37 | #23 |
| Red-zone TD % | 0.47 | #27 | Points/game | 19.54 | #27 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 19.5 → 20 · allowed 15.9 → 13 · YPP diff -0.08 → +1.50 · margin +3.5 → +7.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +1.74 wins vs Pythagorean.
- Turnover margin +7 (16 give / 23 take): extreme margins tend to regress.
- Elite pressure generation: 36.9% (#1).

## Week 15 opponent lens: vs DET (Sun 12/20 17:20)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.1 | #27 | 0.01 | #20 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 25.4 | #8 | 27 | #23 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.1 | #5 | 0.11 | #4 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
