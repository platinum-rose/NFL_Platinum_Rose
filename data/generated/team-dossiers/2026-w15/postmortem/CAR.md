# CAR Panthers — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.691Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
7-6-0 · PF 361 PA 354 (+7) · streak W1 · net +0.5 pts/g (#14) · bye W5
Pythagorean 6.65 exp wins (delta +0.35) · one-score 3-3 · power model #17

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | CHI | H | L | 37-59 | -0.20 | -2 | 2.85 | blowout loss |
| 2 | ATL | A | W | 34-3 | +1.40 | +5 | 3.09 | turnover margin +5; blowout win; 1 defensive/ST TD |
| 3 | CLE | A | L | 18-21 | +0.80 | 0 | 1.50 | lost despite winning the yards-per-play battle; red-zone stalls |
| 4 | DET | H | W | 32-26 | -0.40 | 0 | 3.20 | — |
| 6 | PHI | A | W | 25-14 | +1.80 | 0 | 2.08 | result matched the yards battle |
| 7 | TB | H | L | 13-43 | -0.50 | -4 | 1.30 | turnover margin -4; blowout loss; 5 sacks taken |
| 8 | GB | A | L | 19-27 | -1.60 | +1 | 1.46 | 6 sacks taken |
| 9 | DEN | H | L | 21-26 | +0.90 | -1 | 2.10 | lost despite winning the yards-per-play battle |
| 10 | NO | A | W | 20-17 | +0.80 | +2 | 1.82 | result matched the yards battle |
| 11 | BAL | H | W | 35-33 | -1.30 | +3 | 2.69 | won despite losing the yards-per-play battle; turnover margin +3 |
| 12 | TB | A | W | 38-20 | +2.10 | +1 | 3.80 | blowout win |
| 13 | MIN | A | L | 17-30 | -1.30 | +1 | 1.89 | result matched the yards battle |
| 14 | NO | H | W | 52-35 | +0.30 | +2 | 4.00 | blowout win |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | 0.04 | #8 | Def EPA/play allowed (FTN) | 0.02 | #23 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 42.3% | #15 | Def success % allowed (FTN) | 44.2% | #25 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 31.2% | #21 | Pressure % generated | 26.7% | #24 |
| YPP differential | 0.22 | #11 | Turnover margin | 8 | #4 |
| Points/drive | 2.44 | #7 | 3rd-down % | 0.38 | #20 |
| Red-zone TD % | 0.70 | #3 | Points/game | 27.77 | #5 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 26.5 → 34.5 · allowed 26.3 → 32.5 · YPP diff +0.35 → -0.50 · margin +0.3 → +2.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin +8 (14 give / 22 take): extreme margins tend to regress.

## Week 15 opponent lens: vs CIN (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | 0.04 | #8 | 0 | #17 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 31.2 | #21 | 28.4 | #19 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.02 | #23 | 0.1 | #6 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
