# Spec: fair-line model backtest (ridge weights + rest term)
Approved by Andy 12/2 (from the @WalrusQuant "10 model types" review). Build AFTER the W13 TNF card, in its own session.

## Why
The W13 fair line (reports/intel/w13-model/fair_lines_w13.py) uses hand-picked weights (0.40 SRS + 0.40 FTN EPA/play + 0.20 net YPP, HFA 1.5),
and the only fitting is an in-season OLS of each metric vs net points/game. The three inputs overlap heavily (the ridge case).
The model has no rest term; WalrusQuant reports +1.6 pts margin per extra home rest day (SE 0.4) on 2026 NFL (UNVERIFIED; test it).
His NFL out-of-sample results: straight line 12.9 RMSE beat trees/forest/boosting (13.1-19.1) and the average guess (13.5), so stay linear.

## Data (pull fresh; device reaches github.com)
- nflverse games (scores, away_rest/home_rest, spread_line, total_line, moneylines): our copy data/vault-seed/nflverse/games-full-1999-2026.csv is a 6/5 snapshot (2026 unscored). Re-download games.csv from nflverse.
- nflverse PBP 2023, 2024, 2025 (we only have 2026 in data/nflverse/2026/). Store under data/nflverse/<season>/.
- 2026: data/nflverse/2026/play_by_play_2026.csv.gz (thru W12), team-weeks.csv; closing lines data/official-picks/closing-lines-2026.json as a cross-check of spread_line.
- FTN EPA/play is 2026-only. For history, rebuild the same inputs from nflverse PBP (net EPA/play, net YPP, SRS-style margin rating) so all seasons match.

## Build: scripts/intel/fair_line_backtest.py
1. Per game, PREGAME inputs only (season-to-date through week N-1; no leakage): net EPA/play gap, net YPP gap, SRS gap (margins capped 24), rest gap (home_rest - away_rest), plus a QB-change flag if cheap.
   Early weeks: blend prior-season rating toward the mean (the partial-pooling idea); document the blend.
2. Models, fit on 2023-2025 (or 2024-25), scored on 2026 W1-12:
   a. Current hand weights (baseline, reproduce fair_lines_w13 inputs as closely as possible)
   b. OLS on the same three inputs
   c. Ridge on the same three (+rest); penalty chosen on 2025 held out from a 2023-24 fit, never on 2026
   d. (b)/(c) + rest term
   e. Market only (spread_line) as the reference
3. Score each on 2026: RMSE of margin; RMSE vs closing spread; ATS record and ROI at -110 for |model - close| >= 1, 2, 3 pts;
   also apply our 50% shrink-to-market and rerun the ATS check. Bootstrap CIs on the RMSE differences (151-ish games = noisy).
4. Write reports/intel/backtest/fair-line-backtest-2026.md (table + recommendation) and a JSON of fitted coefficients.

## Decision rule (Andy approves before any change to fair_lines_w13/w14)
Adopt fitted weights / rest only if they beat (a) on RMSE-vs-close AND ATS on 2026 out of sample, with the bootstrap CI not spanning zero; otherwise keep hand weights and log the result.

## Later (not in this build)
- Empirical-Bayes QB EPA/db shrinkage to replace the hand QB ADJ rule (fit prior on 2023-25 passers).
- Calibration buckets for model cover/over probabilities from data/official-picks/ai-proposals graded legs (Tuesday post-mortem).
- Negative binomial for count props (receptions, attempts) in prop ladders.
