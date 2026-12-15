# LV Raiders — post-mortem, W1–W14 (for Week 15 synthesis)
Built from dossier 2026-w15 (2026-12-15T20:46:56.726Z, git 50204937). No market data. No player names (roster gate not run). Ranks are 1=best of 32 on that metric.

## Season result
5-8-0 · PF 309 PA 381 (-72) · streak L1 · net -5.5 pts/g (#25) · bye W13
Pythagorean 4.92 exp wins (delta +0.08) · one-score 3-3 · power model #24

## Game by game
| Wk | Opp | H/A | Res | Score | YPP diff | TO mrg | Pts/drv | Read |
|---|---|---|---|---|---|---|---|---|
| 1 | MIA | H | W | 27-13 | -0.90 | 0 | 2.45 | won despite losing the yards-per-play battle |
| 2 | LAC | A | W | 26-14 | +0.10 | +2 | 2.00 | result matched the yards battle |
| 3 | NO | A | W | 35-27 | +0.10 | +3 | 2.92 | turnover margin +3 |
| 4 | KC | H | L | 27-30 | -1.30 | -2 | 2.25 | result matched the yards battle |
| 5 | NE | A | L | 17-45 | -2.70 | 0 | 1.55 | blowout loss |
| 6 | BUF | H | L | 30-33 | +0.80 | -1 | 3.00 | lost despite winning the yards-per-play battle |
| 7 | LAR | H | L | 21-35 | -0.20 | +2 | 1.91 | red-zone stalls |
| 8 | NYJ | A | W | 38-33 | -1.60 | +1 | 3.45 | won despite losing the yards-per-play battle; 2 defensive/ST TD |
| 9 | SF | A | L | 17-38 | -0.90 | -4 | 1.89 | turnover margin -4; blowout loss |
| 10 | SEA | H | L | 13-21 | -4.10 | +2 | 1.30 | red-zone stalls; 6 sacks taken |
| 11 | DEN | A | L | 24-38 | +0.60 | 0 | 1.85 | lost despite winning the yards-per-play battle; 5 sacks taken |
| 12 | CLE | A | W | 16-13 | -1.10 | +1 | 1.33 | won despite losing the yards-per-play battle; 6 sacks taken |
| 14 | LAC | H | L | 18-41 | -1.70 | +1 | 1.80 | blowout loss; red-zone stalls; 7 sacks taken |

## Underlying profile (season to date)
| Unit | Value | Rank | Unit | Value | Rank |
|---|---|---|---|---|---|
| Off EPA/play (FTN) | -0.04 | #20 | Def EPA/play allowed (FTN) | 0.09 | #30 |
| Off DVOA (FTN) | n/a | n/a | Def DVOA allowed (FTN) | n/a | n/a |
| Off success % (FTN) | 39.7% | #26 | Def success % allowed (FTN) | 46.8% | #30 |
| Pass offense DVOA | n/a | n/a | Pass defense DVOA allowed | n/a | n/a |
| Rush offense DVOA | n/a | n/a | Rush defense DVOA allowed | n/a | n/a |
| Pressure % allowed | 31.4% | #22 | Pressure % generated | 28.8% | #18 |
| YPP differential | -0.99 | #30 | Turnover margin | 5 | #8 |
| Points/drive | 2.13 | #14 | 3rd-down % | 0.42 | #9 |
| Red-zone TD % | 0.48 | #26 | Points/game | 23.77 | #12 |

## Trend (W1–W12 vs last 2)
Direction: **flat** · pts/g 25 → 17 · allowed 29.7 → 27 · YPP diff -0.92 → -1.40 · margin -4.7 → -10.0 (Two-game window on small samples; descriptive, not predictive.)

## Flags (explicit thresholds, descriptive)
- Turnover margin +5 (14 give / 19 take): extreme margins tend to regress.

## Week 15 opponent lens: vs DEN (Sun 12/20 13:25)
| Matchup | Team | Rank | Opp | Rank |
|---|---|---|---|---|
| team offense EPA/play vs opp defense EPA/play allowed | -0.04 | #20 | -0.03 | #13 |
| team offense DVOA vs opp defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pass offense DVOA vs opp pass defense DVOA allowed | n/a | n/a | n/a | n/a |
| team rush offense DVOA vs opp run defense DVOA allowed | n/a | n/a | n/a | n/a |
| team pressure allowed vs opp pressure generated | 31.4 | #22 | 31.2 | #8 |
| team defense EPA/play allowed vs opp offense EPA/play | 0.09 | #30 | -0.02 | #18 |

## Caveats
- 14-game samples; ranks move fast. nflverse null fields (success/explosive/pressure rates, etc.) are not imputed; FTN is the efficiency source of record.
- Coaching context is historical only; availability/priors layers are not built in dossier v1.
