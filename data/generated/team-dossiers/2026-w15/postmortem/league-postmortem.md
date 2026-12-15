# League post-mortem, W1–W14 (Week 15 synthesis input)
Built from dossier 2026-w15. No market data, no player names. Sorted by net points/game.

| Team | Rec | Net pts/g | YPP diff | Off EPA rk | Def EPA rk | Pythag delta | TO mrg | Trend | Flags |
|---|---|---|---|---|---|---|---|---|---|
| SF | 12-1-0 | +10.6 | +1.58 | #1 | #11 | +2.46 | +9 | flat | overperforming_results, positive_to_luck, rz_hot, close_game_lucky |
| JAX | 9-4-0 | +10.5 | +0.42 | #7 | #4 | -0.84 | +3 | declining | underperforming_results |
| BUF | 11-2-0 | +8.4 | +0.82 | #5 | #12 | +2.09 | -6 | declining | overperforming_results, negative_to_luck, pass_rush_strong |
| KC | 9-4-0 | +7.8 | +1.41 | #3 | #2 | -0.29 | +4 | flat | positive_to_luck |
| SEA | 8-5-0 | +7.6 | +1.38 | #17 | #2 | -1.24 | +1 | improving | underperforming_results, pass_pro_weak, pass_rush_strong |
| CHI | 11-2-0 | +7.2 | -0.22 | #12 | #6 | +2.27 | -1 | improving | overperforming_results |
| CIN | 9-4-0 | +6.6 | +0.28 | #6 | #17 | +0.45 | +4 | declining | positive_to_luck |
| DET | 10-3-0 | +6.1 | +1.06 | #4 | #20 | +1.72 | +4 | flat | overperforming_results, positive_to_luck |
| MIN | 10-3-0 | +4.1 | +0.16 | #27 | #5 | +1.74 | +7 | improving | overperforming_results, positive_to_luck, pass_rush_strong |
| LAR | 7-6-0 | +4.0 | +0.54 | #9 | #1 | -0.96 | -1 | declining | underperforming_results |
| DEN | 10-3-0 | +2.8 | -0.27 | #18 | #13 | +2.51 | +2 | improving | overperforming_results, close_game_lucky |
| HOU | 5-8-0 | +2.6 | +0.05 | #10 | #15 | -2.38 | +3 | declining | underperforming_results |
| PIT | 8-5-0 | +1.5 | +0.09 | #22 | #10 | +0.89 | +9 | flat | overperforming_results, positive_to_luck, rz_cold |
| CAR | 7-6-0 | +0.5 | +0.22 | #8 | #23 | +0.35 | +8 | flat | positive_to_luck |
| NE | 7-6-0 | +0.4 | -0.08 | #11 | #24 | +0.37 | -6 | declining | negative_to_luck |
| TB | 5-8-0 | +0.4 | -0.65 | #24 | #7 | -1.63 | +8 | flat | underperforming_results, positive_to_luck |
| GB | 7-6-0 | +0.2 | +0.63 | #15 | #8 | +0.45 | +7 | flat | positive_to_luck |
| DAL | 5-8-0 | -0.2 | -0.42 | #2 | #32 | -1.46 | -5 | flat | underperforming_results, negative_to_luck, rz_hot, pass_rush_strong |
| CLE | 8-5-0 | -0.3 | +0.16 | #23 | #9 | +1.62 | 0 | flat | overperforming_results, rz_cold, pass_pro_weak, pass_rush_strong |
| WAS | 6-6-1 | -1.5 | +0.05 | #19 | #21 | +0.49 | +12 | improving | positive_to_luck |
| NYG | 7-5-1 | -1.7 | -0.39 | #13 | #14 | +1.56 | -4 | declining | overperforming_results, negative_to_luck |
| NYJ | 4-9-0 | -3.7 | +0.18 | #14 | #26 | -1.24 | +5 | flat | underperforming_results, positive_to_luck, rz_cold |
| BAL | 4-9-0 | -4.3 | +0.44 | #16 | #19 | -1.19 | -9 | improving | underperforming_results, negative_to_luck, pass_pro_weak |
| IND | 4-9-0 | -4.8 | -1.14 | #31 | #24 | -0.91 | -11 | improving | underperforming_results, negative_to_luck |
| LV | 5-8-0 | -5.5 | -0.99 | #20 | #30 | +0.08 | +5 | flat | positive_to_luck |
| NO | 3-10-0 | -6.3 | -0.90 | #25 | #18 | -1.57 | -13 | flat | underperforming_results, negative_to_luck |
| ATL | 3-10-0 | -7.2 | -0.13 | #29 | #16 | -1.10 | -13 | flat | underperforming_results, negative_to_luck, close_game_unlucky |
| PHI | 4-9-0 | -7.5 | -0.87 | #28 | #28 | -0.05 | -6 | flat | negative_to_luck, pass_pro_weak |
| LAC | 2-11-0 | -8.3 | -0.64 | #32 | #22 | -1.73 | -8 | improving | underperforming_results, negative_to_luck, pass_pro_weak |
| TEN | 2-11-0 | -8.5 | -1.01 | #21 | #31 | -1.99 | -1 | flat | underperforming_results |
| ARI | 4-9-0 | -10.8 | -0.88 | #25 | #29 | +0.68 | -6 | improving | negative_to_luck, rz_cold |
| MIA | 1-12-0 | -10.8 | -0.86 | #30 | #27 | -1.88 | -1 | flat | underperforming_results |

## Regression watchlists (descriptive)
- Results ahead of underlying efficiency: —
- Results behind underlying efficiency: —
- Wins ahead of point differential: SF, BUF, CHI, DET, MIN, DEN, PIT, CLE, NYG
- Wins behind point differential: JAX, SEA, LAR, HOU, TB, DAL, NYJ, BAL, IND, NO, ATL, LAC, TEN, MIA
- Positive turnover luck: SF, KC, CIN, DET, MIN, PIT, CAR, TB, GB, WAS, NYJ, LV · negative: BUF, NE, DAL, NYG, BAL, IND, NO, ATL, PHI, LAC, ARI
- Weak pass protection: SEA, CLE, BAL, PHI, LAC · strong pass rush: BUF, SEA, MIN, DAL, CLE
- Trending up (last 2 games): SEA, CHI, MIN, DEN, WAS, BAL, IND, LAC, ARI · down: JAX, BUF, CIN, LAR, HOU, NE, NYG
