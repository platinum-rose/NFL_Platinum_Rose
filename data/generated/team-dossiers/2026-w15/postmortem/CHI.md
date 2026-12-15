# CHI Bears — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.694Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
11-2-0 · PF 357 PA 264 (+93) · streak W8 · net +7.2 pts/g (#6) · bye W10
Pythagorean 8.73 exp wins (delta +2.27) · one-score 6-1 · power model #6

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | CAR | A | W | 59-37 | +0.20 | +2 | 4.21 | blowout win |
| 2 | MIN | H | L | 3-9 | -0.60 | -2 | 0.30 | red-zone stalls |
| 3 | PHI | H | W | 27-7 | +0.10 | +3 | 3.00 | turnover margin +3; blowout win |
| 4 | NYJ | H | W | 23-12 | +0.60 | -2 | 2.56 | red-zone stalls |
| 5 | GB | A | L | 7-31 | -3.70 | -5 | 0.58 | turnover margin -5; blowout loss |
| 6 | ATL | A | W | 31-23 | -0.10 | +2 | 2.21 | — |
| 7 | NE | H | W | 30-24 | -1.50 | +1 | 3.00 | won despite losing the yards-per-play battle |
| 8 | SEA | A | W | 34-17 | +0.70 | 0 | 2.83 | blowout win |
| 9 | TB | H | W | 27-24 | +0.30 | -3 | 2.08 | turnover margin -3; 1 defensive/ST TD; red-zone stalls |
| 11 | NO | H | W | 21-13 | +1.10 | 0 | 1.91 | result matched the yards battle |
| 12 | DET | A | W | 39-35 | -1.70 | 0 | 3.25 | won despite losing the yards-per-play battle |
| 13 | JAX | H | W | 27-9 | +1.30 | +4 | 1.80 | turnover margin +4; blowout win |
| 14 | MIA | A | W | 29-23 | +0.40 | -1 | 2.64 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.01 | #12 | Def EPA/play allowed (FTN) | -0.08 | #6 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 44.9% | #9 | Def success % allowed (FTN) | 39.3% | #4 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 31.7% | #24 | Pressure % generated | 31.4% | #7 |
| YPP differential | -0.22 | #20 | Turnover margin | -1 | #18 |
| Points/drive | 2.34 | #8 | 3rd-down % | 0.44 | #6 |
| Red-zone TD % | 0.56 | #21 | Points/game | 27.46 | #7 |

## Trend (W1–W12 vs last 2)
Direction: **improving** · pts/g 27.4 → 28 · allowed 21.1 → 16 · YPP diff -0.42 → +0.85 · margin +6.3 → +12.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is ahead of point differential: +2.27 wins vs Pythagorean.

## Week 15 opponent lens: @ BUF (Sat 12/19 17:20)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.01 | #12 | -0.04 | #12 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 31.7 | #24 | 34.8 | #3 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.08 | #6 | 0.1 | #5 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
