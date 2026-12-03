# Fair-line backtest — ridge weights + rest term (2026 W1-12 out of sample)
Run 2026-12-02 by Claude per docs/specs/fair-line-backtest-spec.md. Script: scripts/intel/fair_line_backtest.py (inputs built by scripts/intel/fair_line_team_games.py).
Train 2023-25 REG (816 games); test 2026 W1-12 (179 games). Ridge lambda picked on 2025 from a 2023-24 fit (100 / 100 / 300), never on 2026.

## Verdict: KEEP hand weights. Do NOT add the rest term yet. (Decision rule not met by any model.)
No fitted model beats the hand weights on both RMSE-vs-close and ATS with a bootstrap CI clear of zero. The fitted models are a bit closer to the close and slightly better on margin once rest is added, but every one of them is **worse ATS**. Ridge and ridge+rest+QB are significantly worse at |edge| >= 2: units CI [-23.1, -0.9] and [-29.5, -2.5].

## 2026 W1-12 (n=179; ROI per bet at -110, pushes count as bets)
| model | RMSE margin | RMSE vs close | ATS edge>=1 | ATS >=2 | ATS >=3 |
|---|---|---|---|---|---|
| a hand (0.4 SRS / 0.4 EPA / 0.2 YPP, HFA 1.5) | 12.43 | 3.16 | 58-70-5 (-13.0%) | 46-44-4 (-2.3%) | 32-27-4 (+3.3%) |
| b OLS | 12.48 | 3.14 | 62-71-5 (-10.6%) | 39-46-4 (-11.8%) | 25-31-4 (-13.8%) |
| c ridge | 12.49 | 3.12 | 59-69-5 (-11.6%) | 38-49-4 (-15.9%) | 23-31-4 (-17.4%) |
| d1 OLS + rest | 12.28 | 3.11 | 63-66-5 (-6.5%) | 42-47-4 (-9.5%) | 24-32-4 (-17.0%) |
| d2 ridge + rest | 12.31 | 3.08 | 61-61-5 (-4.4%) | 40-49-4 (-13.6%) | 24-31-4 (-15.6%) |
| f ridge + rest + QB change | 12.37 | 3.00 | 55-64-5 (-11.3%) | 35-50-4 (-20.4%) | 25-35-3 (-19.5%) |
| e market (closing spread_line) | **11.87** | 0 | - | - | - |
With the 50% shrink to market, |shrunk edge| >= 1 equals the raw >= 2 column; >= 2 equals raw >= 4 (hand 15-17-2; tiny samples for all models).

Bootstrap (2000 resamples, model minus hand; negative = better): RMSE d1 OLS+rest -0.15 [-0.36, +0.06], d2 ridge+rest -0.12 [-0.32, +0.08]; RMSE-vs-close all CIs span 0; market -0.56 [-0.97, -0.12].
2025 walk-forward (fit 2023-24): same picture. All models run 12.96-13.05 RMSE against the market's 12.27, and every model is negative ATS at every threshold (hand: -16% / -15% / -22% at >=1/2/3).

## Rest (WalrusQuant claim: +1.6 pts per home rest day, 2026)
| sample | margin per rest day (SE) | ATS residual (result - close) per rest day (SE) |
|---|---|---|
| 2023-25 | +0.36 (0.21) | +0.22 (0.19) |
| 2026 W1-12 | +1.22 (0.35) | +0.88 (0.31) |
| 2023-26 | +0.55 (0.19) | +0.36 (0.16) |
The 2026 effect does show up, about the size WalrusQuant reported, and the close has under-priced it this year (+0.9 pts ATS per rest day, ~2.8 SE). The three prior seasons are a third of that and not significant. Fitted rest coefficient over 2023-25 is ~0.3/day, so the most it adds is 1.5-2 pts in a bye-vs-short-week spot. **Watch item, not a model change**: treat a 3+ day rest gap as a tiebreak lean only, and re-test at season end. Rest gap is clipped to +/-7 days.

## Other findings
- Fitted weights (2023-25): SRS 0.30, net EPA/play 18.7 pts per 1.0, net YPP 2.0 pts/yd, **HFA 2.2** (hand uses 1.5). Raising HFA alone did not get tested as its own model.
- The fair line by itself is not a betting signal. Raw 2+ pt edges vs the close went 46-44 (2026) and 55-68 (2025). Keep the 50% shrink and use the model as one vote, not the trigger.
- Cross-check: nflverse spread_line vs our DK closing-lines-2026.json matched 132/179 games, mean |diff| 0.17 pts, 2 games > 1 pt. spread_line is usable as the close.

## Caveats
- The baseline rebuilds the inputs from nflverse PBP (net EPA/play play-weighted, net YPP game-mean, SRS on margins capped at 24). The live model uses FTN EPA/play and adds hand QB/injury ADJ, which can't be backtested here. The QB-change flag (f) is the cheap proxy, and it didn't help ATS.
- Early-week partial pooling: value = (n*cur + 4*0.6*prior)/(n+4), with prior = the previous season's full-year rating (40% regressed). Week 1 = 0.6*prior. These weights were not tuned.
- ATS is measured against the closing line. Andy's tickets are bet at earlier numbers, and CLV is a separate question.
Files: fair-line-backtest-coefs-2026.json (coefs, lambda grid, rest checks), *-2026-table.csv, *-2025-table.csv, fair-line-backtest-bootstrap-2026.json.

## HFA-only test: hand weights with HFA 2.2 vs 1.5 (run 2026-12-02 ~8:55 PM PT, Andy's request)
Same script (model `a_hand_hfa22`, `HFA_ALT = 2.2`), same 2026 W1-12 out-of-sample set (n=179), same bootstrap (2000, seed 13), same decision rule.

| model | RMSE margin | RMSE vs close | ATS >=1 | ATS >=2 | ATS >=3 |
|---|---|---|---|---|---|
| a hand, HFA 1.5 | **12.43** | **3.16** | 58-70-5 (-13.0%) | **46-44-4 (-2.3%)** | **32-27-4 (+3.3%)** |
| a hand, HFA 2.2 | 12.51 | 3.21 | 63-72-4 (-10.6%) | 42-51-4 (-13.2%) | 27-29-4 (-7.4%) |

Bootstrap (2.2 minus 1.5; negative = better): RMSE +0.08 [-0.01, +0.18]; RMSE-vs-close +0.05 [-0.04, +0.15]; ATS units at |edge|>=2 **-10.6 [-19.8, -1.9]** (significantly worse).
2025 walk-forward: RMSE 13.02 vs 13.05 (a hair better), RMSE-vs-close 3.24 vs 3.20 (worse), ATS >=2 51-70 vs 55-68 (worse).

**Verdict: KEEP HFA 1.5.** HFA 2.2 is worse on both decision measures and significantly worse ATS. Reason: 2026 home teams are winning by only +0.58 a game (non-neutral, n=170) against +1.7 to +2.7 in 2022-25, while closes still price about +1.8. The fitted 2.2 reflects 2023-25 and is too high this season. Re-test at season end; if 2026 home edge stays under 1, consider testing HFA 1.0 for 2027.
