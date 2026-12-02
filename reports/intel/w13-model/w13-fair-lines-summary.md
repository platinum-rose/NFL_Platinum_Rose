# W13 fair lines: first pass, Wed 12/2 11:30 AM PT
Script `reports/intel/w13-model/fair_lines_w13.py` -> `fair-lines-w13.json`. Model: 0.40 SRS + 0.40 FTN DVOA + 0.20 net YPP + HFA 1.5 + QB/injury ADJ, shrunk 50% to market.
Market: DK via ESPN scoreboard 12/2 11:16 AM (no prices, so no-vig = 0.5). No BOL/BKR full-slate W13 capture yet, no SC W13 sheet, no W13 podcasts (AssemblyAI out of credit). **Re-run once those land.**
Caveats: FTN DVOA is still the 11-20 export (thru W10; newer exports have a blank DVOA column). Weather (JAX@CHI, CIN@CLE, WAS@TEN rain/gusts) is not in the model.

| Game | DK home | Fair | Edge | Model side | DK total | Fair total |
|---|---|---|---|---|---|---|
| KC@LAR (TNF) | +2.5 | +2.1 | +0.4 | - | 42.5 | 42.0 |
| CIN@CLE | +7 | +8.2 | -1.2 | CIN | 42.5 | 43.3 |
| DET@ATL | +5.5 | +5.4 | +0.1 | - | 54.5 | 51.9 |
| GB@NO | +6 | +7.4 | -1.4 | GB | 43.5 | 43.4 |
| JAX@CHI | -3 | -0.2 | **-2.8** | **JAX** | 45.5 | 46.3 |
| LAC@TB | -7 | -10.0 | **+3.0** | **TB** | 40.5 | 41.9 |
| SF@NYG | +6.5 | +6.5 | 0.0 | - | 45.5 | 45.4 |
| WAS@TEN | +4.5 | +4.6 | -0.1 | - | 44.5 | 45.9 |
| MIA@DEN | -16.5 | -13.7 | **-2.8** | **MIA** | 36.5 | 38.7 |
| PHI@ARI | +4.5 | +2.5 | **+2.0** | **ARI** | 38.5 | 41.3 |
| BUF@NE | +9.5 | +9.9 | -0.4 | - | 42.5 | 43.8 |
| CAR@MIN | -7 | -5.6 | -1.4 | CAR | 44.5 | 44.3 |
| HOU@PIT | +2.5 | +1.5 | +1.0 | PIT | 38.5 | 41.2 |
| DAL@SEA | -6.5 | -7.0 | +0.5 | SEA | 51.5 | 50.5 |

The 2+ pt side gate is passed by JAX +3, TB -7, MIA +16.5 and ARI +4.5. The rest are leans only. Model fair totals are not a reason to bet (W11-18 rules).
Swing scenarios are in the json: Burrow OUT -> CIN fair drops about 2.5; Caleb OUT -> CHI about 1.8; Purdy back -> SF about 2; Herbert back; Rodgers back.
ADJ table (QB EPA/db thru W12 + ESPN depth 12/2): SF -5 (Mac Jones), NE -4.5 (DeVito), NO -2.5 (Rattler), LAR -1.5 (Nacua + Adams out), MIA -1.5, ARI -1.5 (Beck D), LAC -1.3, PIT -1.0 (Rudolph QB1), SEA -1.0, CLE -0.5 (Shedeur), WAS -0.5, JAX -0.5, PHI -0.3, MIN +0.5, ATL +0.5.
