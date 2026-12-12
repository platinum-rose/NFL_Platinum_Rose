# Week 9 analytics-first fair lines and simulations (Sat 11/07, Bookmaker lines)

Model margin = 0.40 SRS + 0.40 FTN DVOA (in points) + 0.20 net yards/play (in points) + HFA 1.5 (Madrid neutral) + QB/injury adjustments.
DVOA -> points: 0.28 pts per DVOA pct (r = 0.886 vs net PPG); ypp: 5.131 pts per yard (r = 0.697).
Fair line = market (Bookmaker 2026-11-07 ~12:20-1:45 PM PT capture (AN splits Sat 12:50 PM PT)) + 50% toward the model. Simulator: `scripts/intel/margin-simulator.mjs`. Friday copy: `fair-lines-w09.fri.json`.

## Adjustments (points to team strength)

- SEA -2.5: Drew Lock for Sam Darnold (Darnold started W3-W8)
- MIN -1.5: Carson Wentz for Kyler Murray (Murray started W3-W8)
- CLE -1.0: Shedeur Sanders for Deshaun Watson
- ARI -1.0: Gardner Minshew for Jacoby Brissett (traded); Bam Knight OUT
- PHI -1.5: Joe Milton III starts (McKee benched Wed 11/04 per ESPN/NFL Network; season numbers include 5 Hurts starts); D. Smith OUT, Barkley no designation. Re-run Sat 6:45 PM PT: NYG@PHI Over 57.9% -> 57.4%, still above the 56% bar.
- TB +1.0: Baker Mayfield back; W4-W6 Jalon Daniels and 0 completions in W8 depress season numbers
- NE -1.0: A.J. Brown, Hunter Henry, TreVeyon Henderson OUT
- SF -0.5: Mike Evans OUT (Deebo already out W6-W7)
- NYJ -0.5: Garrett Wilson OUT
- HOU -0.3: David Montgomery OUT

## Games (home line; edge > 0 favors home)

| Game | Market | Model | Fair | Edge | Sim home cover | Fair total (mkt) | Sim over | SC line | SC home / away cover | Kalshi home (Fri) | Opener | Spread tix/money (home) | Podcast votes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CIN@ATL | +3 | +4.8 | +3.9 | -0.9 | 47.4% | 50.2 (52) | 44.5% | +3 | 47.4% / 52.6% | 39% | +3.5 | 54/40 | {'ATL': 3, 'CIN': 1} **DISSENT** |
| NYG@PHI | +3 | +3.7 | +3.3 | -0.3 | 49.0% | 41.1 (38.5) | 57.9% | +3.5 | 50.4% / 49.6% | 38% | +2.5 | 34/27 | {'NYG': 1, 'PHI': 1} |
| DEN@CAR | +2.5 | +0.3 | +1.4 | +1.1 | 52.9% | 45.8 (44) | 55.6% | +2.5 | 52.9% / 47.1% | 44% | +3 | 27/32 | {'CAR': 3, 'DEN': 1} |
| DET@MIA | +6 | +6.5 | +6.2 | -0.2 | 49.4% | 49.1 (49.5) | 48.7% | +7 | 52.3% / 47.7% | 26% | +7 | 15/13 | {'MIA': 3} |
| NYJ@KC | -9.5 | -8.6 | -9 | -0.5 | 48.7% | 45.7 (48) | 42.8% | -9.5 | 48.7% / 51.3% | 81% | -9.5 | 73/72 | {'NYJ': 2} |
| CLE@NO | -3 | +0.8 | -1.1 | -1.9 | 44.6% | 43.4 (42.5) | 52.8% | -3 | 44.6% / 55.4% | 61% | -2.5 | 37/45 | {'NO': 1} |
| LAR@WAS | +4 | +6.6 | +5.3 | -1.3 | 46.4% | 47.2 (47.5) | 49.2% | +5.5 | 50.5% / 49.5% | 34% | +5.5 | 34/29 | {'WAS': 2, 'LAR': 1} |
| DAL@IND | +4.5 | +2.8 | +3.7 | +0.8 | 52.3% | 51.2 (51.5) | 49.1% | +5.5 | 55.0% / 45.0% | 32% | +6 | 29/32 | - |
| HOU@LAC | +5 | +6.9 | +5.9 | -0.9 | 47.4% | 41.9 (40.5) | 54.3% | +4.5 | 46.1% / 53.9% | 32% | +4 | 36/22 | {'LAC': 1, 'HOU': 2} |
| LV@SF | -10 | -12.4 | -11.2 | +1.2 | 53.5% | 52.2 (52.5) | 49.1% | -9.5 | 54.8% / 45.2% | 80% | -9.5 | 53/55 | {'SF': 1, 'LV': 1} |
| ARI@SEA | -9 | -9 | -9 | +0 | 50.0% | 42.4 (39.5) | 58.6% | -12.5 | 39.9% / 60.1% | 78% | -11.5 | 53/52 | {'SEA': 4, 'ARI': 2} |
| GB@NE | -3 | -2.2 | -2.6 | -0.4 | 48.8% | 43.2 (44.5) | 46.2% | -3 | 48.8% / 51.2% | 62% | -2.5 | 28/24 | {'NE': 1} |
| TB@CHI | -6 | -0.8 | -3.4 | -2.6 | 42.8% | 45.7 (47.5) | 44.6% | -6.5 | 41.6% / 58.4% | 72% | -6 | 66/71 | {'TB': 4, 'CHI': 1} |
| BUF@MIN | +3 | +2.5 | +2.8 | +0.2 | 50.7% | 44.9 (44.5) | 51.2% | +3.5 | 52.0% / 48.0% | 39% | +3 | 32/21 | {'BUF': 2, 'MIN': 2} |

## SuperContest: every side ranked by simulated cover probability at the contest line

1. ARI +12.5 (ARI@SEA): 60.1%
2. TB +6.5 (TB@CHI): 58.4%
3. CLE +3 (CLE@NO): 55.4%
4. IND +5.5 (DAL@IND): 55.0%
5. SF -9.5 (LV@SF): 54.8%
6. HOU -4.5 (HOU@LAC): 53.9%
7. CAR +2.5 (DEN@CAR): 52.9%
8. CIN -3 (CIN@ATL): 52.6%
9. MIA +7 (DET@MIA): 52.3%
10. MIN +3.5 (BUF@MIN): 52.0%
11. NYJ +9.5 (NYJ@KC): 51.3%
12. GB +3 (GB@NE): 51.2%
13. WAS +5.5 (LAR@WAS): 50.5%
14. PHI +3.5 (NYG@PHI): 50.4%
