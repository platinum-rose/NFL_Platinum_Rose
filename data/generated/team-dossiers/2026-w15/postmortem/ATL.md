# ATL Falcons — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.683Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
3-10-0 · PF 240 PA 333 (-93) · streak L6 · net -7.2 pts/g (#27) · bye W11
Pythagorean 4.10 exp wins (delta -1.10) · one-score 0-4 · power model #27

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | PIT | A | L | 13-20 | +0.10 | -1 | 1.00 | — |
| 2 | CAR | H | L | 3-34 | -1.40 | -5 | 0.25 | turnover margin -5; blowout loss |
| 3 | GB | A | W | 35-14 | +2.30 | 0 | 3.18 | blowout win |
| 4 | NO | A | W | 45-24 | +2.90 | +1 | 4.09 | blowout win |
| 5 | BAL | H | L | 23-30 | +0.20 | 0 | 2.30 | 1 defensive/ST TD; red-zone stalls |
| 6 | CHI | H | L | 23-31 | +0.10 | -2 | 1.92 | 5 sacks taken |
| 7 | SF | H | W | 29-20 | -1.50 | +4 | 2.90 | won despite losing the yards-per-play battle; turnover margin +4 |
| 8 | TB | A | L | 0-16 | -1.10 | -3 | 0.00 | turnover margin -3 |
| 9 | CIN | H | L | 17-34 | -1.30 | -1 | 1.89 | blowout loss |
| 10 | KC | H | L | 13-35 | -1.70 | -2 | 0.87 | blowout loss; red-zone stalls |
| 12 | MIN | A | L | 14-28 | +0.60 | -3 | 1.40 | lost despite winning the yards-per-play battle; turnover margin -3 |
| 13 | DET | H | L | 12-20 | -0.70 | -2 | 0.92 | result matched the yards battle |
| 14 | CLE | A | L | 13-27 | -0.20 | +1 | 1.44 | result matched the yards battle |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.12 | #29 | Def EPA/play allowed (FTN) | -0.01 | #16 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 40.8% | #21 | Def success % allowed (FTN) | 44.2% | #25 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 19.0% | #1 | Pressure % generated | 30.5% | #11 |
| YPP differential | -0.13 | #19 | Turnover margin | -13 | #31 |
| Points/drive | 1.71 | #30 | 3rd-down % | 0.32 | #32 |
| Red-zone TD % | 0.58 | #13 | Points/game | 18.46 | #30 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 19.5 → 12.5 · allowed 26 → 23.5 · YPP diff -0.07 → -0.45 · margin -6.5 → -11.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Record is behind point differential: -1.10 wins vs Pythagorean.
- Turnover margin -13 (25 give / 12 take): extreme margins tend to regress.
- One-score record 0-4: small-sample close-game swing.

## Week 15 opponent lens: @ WAS (Sun 12/20 10:00)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.12 | #29 | 0.02 | #21 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 19 | #1 | 28.3 | #20 |
| team defense EPA/play allowed vs opp offense EPA/play | -0.01 | #16 | -0.02 | #19 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
