# TB Buccaneers — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.756Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
5-8-0 · PF 296 PA 291 (+5) · streak W2 · net +0.4 pts/g (#15) · bye W10
Pythagorean 6.63 exp wins (delta -1.63) · one-score 3-6 · power model #16

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | CIN | A | L | 27-33 | -0.20 | -3 | 3.00 | turnover margin -3; 1 defensive/ST TD |
| 2 | CLE | H | L | 19-23 | +0.10 | -1 | 1.73 | red-zone stalls |
| 3 | MIN | H | L | 16-23 | -0.40 | -1 | 1.07 | 6 sacks taken |
| 4 | GB | H | L | 14-17 | -0.60 | 0 | 1.56 | result matched the yards battle |
| 5 | DAL | A | W | 24-16 | -0.30 | +3 | 2.18 | turnover margin +3 |
| 6 | PIT | H | L | 19-26 | -0.80 | -1 | 1.36 | 5 sacks taken |
| 7 | CAR | A | W | 43-13 | +0.50 | +4 | 4.30 | turnover margin +4; blowout win; 1 defensive/ST TD |
| 8 | ATL | H | W | 16-0 | +1.10 | +3 | 1.33 | turnover margin +3; red-zone stalls |
| 9 | CHI | A | L | 24-27 | -0.30 | +3 | 1.71 | turnover margin +3 |
| 11 | DET | A | L | 21-31 | -2.50 | 0 | 2.33 | result matched the yards battle |
| 12 | CAR | H | L | 20-38 | -2.10 | -1 | 1.82 | blowout loss; 6 sacks taken |
| 13 | LAC | H | W | 20-12 | +0.20 | 0 | 2.50 | result matched the yards battle |
| 14 | BAL | A | W | 33-32 | -3.10 | +2 | 3.30 | won despite losing the yards-per-play battle; 1 defensive/ST TD; 6 sacks taken |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.07 | #24 | Def EPA/play allowed (FTN) | -0.07 | #7 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 41.3% | #20 | Def success % allowed (FTN) | 41.0% | #11 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 31.4% | #22 | Pressure % generated | 31.9% | #6 |
| YPP differential | -0.65 | #25 | Turnover margin | 8 | #4 |
| Points/drive | 2.17 | #12 | 3rd-down % | 0.40 | #13 |
| Red-zone TD % | 0.57 | #18 | Points/game | 22.77 | #16 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 22.1 → 26.5 · allowed 22.5 → 22 · YPP diff -0.50 → -1.45 · margin -0.4 → +4.5 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.63 wins vs Pythagorean.
- Turnover margin +8 (19 give / 27 take): extreme margins tend to regress.

## Week 15 opponent lens: vs NO (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.07 | #24 | 0.01 | #18 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 31.4 | #22 | 25.1 | #26 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.07 | #7 | -0.08 | #25 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
