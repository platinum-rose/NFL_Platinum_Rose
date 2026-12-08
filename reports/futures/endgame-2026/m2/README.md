# Futures endgame — Milestone 2 (playoff odds engine) — 2026-12-03
| file | what |
|---|---|
| PLAYOFF-ODDS.md | main read: per-team odds (playoffs/div/#1/each seed), FPI + Kalshi comparison (gaps > 8 pts flagged), buckets, top-20 leverage games, bubble paths (must-wins, playoff % by wins, outside help by week) |
| W14-HEDGE-FLAG.md | Kalshi $25.01 bonus / BEO $17.39 candidates (flag only) |
| schedule-check.md | ESPN vs public/schedule.json vs nflverse: 272/272 games match; standings rebuilt from results = ESPN feed 32/32 |
| game-probs.json | P(home) for all 92 remaining games + source string per game, model powers, injury ADJ used |
| playoff-odds-2026-12-03.json | machine-readable odds, leverage, bubble data |
| test-output.txt | tiebreaker tests 10/10 (2025 official seeds, NFC South 3-way, sweep, 1-per-div, common-games min 4, shared ranks, 3->2 restart) |
| games-2026.json, raw/ | ESPN scoreboard W1-18 + standings, ESPN FPI page values, Kalshi playoff/division markets |
| sim/chunk-{1..4}.npz | 4 x 10,000 sims (chunk-99.npz = 400-sim smoke test, not used) |
Scripts (reports/futures/endgame-2026/scripts/): m2_fetch_espn.py -> m2_check_schedule.py -> m2_probs.py -> m2_sim.py N SEED W -> m2_analyze.py; m2_fetch_kalshi.py;
tiebreakers.py (engine, rules text cited from nfl.com/standings/tie-breaking-procedures) + test_tiebreakers.py. Run from repo root.

Re-run 2026-12-08 (W14 Tue v0, see W14-HEDGE-FLAG.md; 12/3 outputs in archive-2026-12-03/). Known limits: injury ADJ = W13 QB/long-term set carried for W14-18; W15-18 are model-only (no market yet); net-TD tiebreaker not simulated;
FPI snapshot predates TNF; NYT/Upshot not available. Biggest model-vs-market disagreement: KC wins AFC West 76% (Kalshi 55, FPI 44 pre-TNF) —
our ratings have KC +9.5 vs DEN -0.3 (DEN 8-3 on +4 point differential). CLE 37% vs FPI 14 / Kalshi 28; HOU 34% vs 44-48.
