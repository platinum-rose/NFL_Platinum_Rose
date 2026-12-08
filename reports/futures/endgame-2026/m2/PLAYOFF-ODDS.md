# Playoff odds — futures endgame M2 (2026-12-08, after W13, before W14 TNF)

40,000 Monte Carlo seasons of the 79 remaining games (W14-18) through the official NFL tiebreaker engine (`scripts/tiebreakers.py`, 10/10 tests incl. 2025 seeds).
Game probabilities: `m2/game-probs.json` (fair-line model shrunk 50% to DraftKings lines for W14; model-only W15-18; sigma 13.5). Sources per game are recorded there.
Buckets: SAFE >= 90% playoffs · BUBBLE 20-90% · LONGSHOT 1-20% · DEAD < 1%. CLINCHED: none — the ESPN standings feed shows no clinch/elimination markers as of the 12/8 fetch.
Gap flags: |ours - public| > 8 pts. FPI = ESPN FPI projections page (12/3 snapshot, STALE: predates W13 results). Kalshi = mid of yes bid/ask, fetched 12/8 ~11:55 AM PT. NYT/Upshot simulator: no public 2026 page found (interactive/paywalled) - not compared.

## AFC

| team | rec | bucket | playoffs | division | #1 seed | seeds 1/2/3/4/5/6/7 | FPI po / div | Kalshi po / div | gaps > 8 | Andy pos |
|---|---|---|---|---|---|---|---|---|---|---|
| BUF | 10-2 | SAFE | 100.0 | 99.7 | 69.2 | 69/18/10/3/0/0/0 | 100.0 / 100.0 | 99.5 / 99.0 | - | 14 |
| KC | 9-3 | SAFE | 99.9 | 69.2 | 11.5 | 12/34/16/7/26/4/1 | 99.8 / 43.5 | 99.5 / 54.5 | div vs FPI +25.7; div vs Kalshi +14.7 | 7 |
| JAX | 8-4 | SAFE | 99.4 | 98.4 | 5.4 | 5/23/40/30/0/0/1 | 99.6 / 94.5 | 97.0 / 95.5 | - | 2 |
| DEN | 9-3 | SAFE | 98.0 | 30.7 | 11.9 | 12/12/5/2/48/14/5 | 99.7 / 56.5 | 98.5 / 45.5 | div vs FPI -25.8; div vs Kalshi -14.8 | 1 |
| CIN | 8-4 | SAFE | 94.4 | 55.4 | 1.2 | 1/8/15/30/7/20/11 | 99.7 / 87.8 | 93.5 / 63.5 | div vs FPI -32.4; div vs Kalshi -8.1 | 3 |
| PIT | 8-4 | BUBBLE | 88.0 | 32.9 | 0.7 | 1/4/12/16/11/27/17 | 93.5 / 11.9 | 81.5 / 26.5 | div vs FPI +21.0 | 2 |
| CLE | 7-5 | BUBBLE | 55.9 | 11.7 | 0.0 | 0/0/2/10/1/16/27 | 14.2 / 0.4 | 49.5 / 10.5 | FPI +41.7; div vs FPI +11.3 |  |
| NE | 7-5 | BUBBLE | 54.6 | 0.3 | 0.0 | 0/0/0/0/6/17/31 | 46.3 / 0.0 | 57.5 / 1.5 | FPI +8.3 |  |
| HOU | 5-7 | LONGSHOT | 5.1 | 1.6 | 0.0 | 0/0/0/2/0/0/3 | 44.2 / 5.5 | 11.5 / 5.5 | FPI -39.1 |  |
| LV | 5-7 | LONGSHOT | 3.7 | 0.0 | 0.0 | 0/0/0/0/0/1/3 | 1.7 / 0.0 | 5.5 / 0.5 | - |  |
| BAL | 4-8 | DEAD | 0.5 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.7 / 0.0 | 2.5 / 0.5 | - | 2 |
| NYJ | 4-8 | DEAD | 0.4 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.5 / 0.0 | 1.5 / 0.5 | - |  |
| MIA | 1-11 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.0 / 0.0 | 0.0 / 0.0 | - |  |
| IND | 3-9 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.1 / 0.0 | 0.5 / 0.5 | - |  |
| TEN | 2-10 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.0 / 0.0 | 0.0 / 0.0 | - |  |
| LAC | 1-11 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.0 / 0.0 | 0.0 / 0.0 | - |  |

## NFC

| team | rec | bucket | playoffs | division | #1 seed | seeds 1/2/3/4/5/6/7 | FPI po / div | Kalshi po / div | gaps > 8 | Andy pos |
|---|---|---|---|---|---|---|---|---|---|---|
| SF | 11-1 | SAFE | 100.0 | 100.0 | 91.3 | 91/9/0/0/0/0/0 | 100.0 / 99.8 | 99.5 / 99.0 | - | 1 |
| CHI | 10-2 | SAFE | 98.4 | 46.2 | 5.7 | 6/40/0/0/30/18/5 | 96.2 / 39.7 | 97.5 / 50.5 | - | 4 |
| MIN | 9-3 | SAFE | 96.9 | 25.3 | 0.3 | 0/25/0/0/30/30/12 | 96.0 / 30.9 | 95.5 / 29.0 | - |  |
| DET | 9-3 | SAFE | 94.1 | 28.1 | 2.7 | 3/25/0/0/32/23/12 | 92.7 / 28.9 | 87.5 / 17.5 | div vs Kalshi +10.6 | 2 |
| NYG | 7-4-1 | BUBBLE | 89.7 | 89.5 | 0.0 | 0/0/74/15/0/0/0 | 78.5 / 77.5 | 84.5 / 83.5 | FPI +11.2; div vs FPI +12.0 |  |
| CAR | 6-6 | BUBBLE | 86.7 | 86.7 | 0.0 | 0/0/20/67/0/0/0 | 84.9 / 84.8 | 83.5 / 84.5 | - |  |
| SEA | 7-5 | BUBBLE | 43.7 | 0.0 | 0.0 | 0/0/0/0/3/11/30 | 30.8 / 0.0 | 51.0 / 0.5 | FPI +12.9 | 5 |
| LAR | 7-5 | BUBBLE | 37.3 | 0.0 | 0.0 | 0/0/0/0/4/12/22 | 63.3 / 0.3 | 36.5 / 0.5 | FPI -26.0 | 2 |
| GB | 7-5 | BUBBLE | 29.0 | 0.4 | 0.0 | 0/0/0/0/2/7/19 | 18.1 / 0.4 | 31.5 / 0.5 | FPI +10.9 | 19 |
| TB | 4-8 | LONGSHOT | 10.7 | 10.5 | 0.0 | 0/0/1/10/0/0/0 | 12.8 / 12.7 | 14.5 / 12.5 | - |  |
| WAS | 5-6-1 | LONGSHOT | 9.4 | 9.1 | 0.0 | 0/0/5/4/0/0/0 | 18.0 / 17.1 | 12.5 / 12.5 | FPI -8.6 |  |
| ATL | 3-9 | LONGSHOT | 2.3 | 2.3 | 0.0 | 0/0/0/2/0/0/0 | 1.5 / 1.5 | 2.5 / 3.5 | - |  |
| DAL | 5-8 | LONGSHOT | 1.3 | 1.3 | 0.0 | 0/0/0/1/0/0/0 | 5.7 / 5.0 | 3.5 / 2.5 | - |  |
| NO | 3-9 | DEAD | 0.5 | 0.5 | 0.0 | 0/0/0/0/0/0/0 | 1.0 / 1.0 | 1.5 / 1.5 | - |  |
| PHI | 4-8 | DEAD | 0.1 | 0.1 | 0.0 | 0/0/0/0/0/0/0 | 0.4 / 0.4 | 1.5 / 0.5 | - | 1 |
| ARI | 4-9 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.0 / 0.0 | 0.5 / 0.5 | - |  |

## Highest-leverage games (expected playoff spots swung = sum over teams of |P(po | home W) - P(po | away W)| / 2)

| wk | game | P(home) | spots swung | div swung | #1 swung | biggest movers (playoff pts, + = helped by home win) |
|---|---|---|---|---|---|---|
| 16 | LAR@SEA | 0.54 | 0.47 | 0.02 | 0.01 | LAR -44, SEA +43, GB +2 |
| 18 | SEA@LAR | 0.55 | 0.46 | 0.02 | 0.01 | LAR +43, SEA -42, GB -1 |
| 15 | CLE@NYG | 0.59 | 0.43 | 0.27 | 0.01 | CLE -28, NE +18, NYG +14 |
| 14 | MIN@NE | 0.37 | 0.38 | 0.19 | 0.01 | NE +32, CLE -15, PIT -6 |
| 18 | CLE@CIN | 0.72 | 0.37 | 0.47 | 0.02 | CLE -35, CIN +14, NE +14 |
| 17 | SEA@CAR | 0.44 | 0.36 | 0.12 | 0.01 | SEA -26, GB +13, CAR +10 |
| 14 | NYG@SEA | 0.69 | 0.36 | 0.13 | 0.01 | SEA +25, NYG -11, LAR -10 |
| 14 | LAR@SF | 0.69 | 0.35 | 0.03 | 0.19 | LAR -34, SEA +14, GB +13 |
| 18 | DET@GB | 0.46 | 0.35 | 0.20 | 0.05 | GB +34, SEA -13, DET -12 |
| 16 | GB@CHI | 0.60 | 0.34 | 0.24 | 0.08 | GB -33, SEA +15, LAR +7 |
| 17 | DEN@NE | 0.42 | 0.34 | 0.26 | 0.11 | NE +33, CLE -14, PIT -6 |
| 14 | ATL@CLE | 0.60 | 0.34 | 0.15 | 0.01 | CLE +30, NE -18, PIT -4 |
| 16 | CLE@BAL | 0.52 | 0.34 | 0.14 | 0.01 | CLE -33, NE +17, PIT +5 |
| 16 | NE@NYJ | 0.59 | 0.34 | 0.02 | 0.01 | NE -33, CLE +15, PIT +6 |
| 18 | MIA@NE | 0.69 | 0.34 | 0.03 | 0.01 | NE +32, CLE -15, PIT -6 |
| 17 | IND@CLE | 0.71 | 0.33 | 0.11 | 0.01 | CLE +31, NE -18, PIT -4 |
| 15 | NE@KC | 0.86 | 0.31 | 0.30 | 0.12 | NE -29, CLE +13, PIT +6 |
| 17 | HOU@GB | 0.57 | 0.29 | 0.05 | 0.01 | GB +20, SEA -9, HOU -9 |
| 16 | CAR@PIT | 0.52 | 0.28 | 0.35 | 0.02 | PIT +15, CAR -12, TB +8 |
| 17 | LAR@TB | 0.40 | 0.28 | 0.11 | 0.01 | LAR -18, TB +9, CAR -8 |

## Bubble paths (BUBBLE + LONGSHOT, plus SAFE teams under 97%)

must-win = playoff odds after a loss fall below half the current odds, or below 15%. Outside help = other games that move this team >= 2 pts; "root for" names the result that helps.

### MIN (9-3) — SAFE 96.9% playoffs, 25.3% division
Own games: W14 MIN@NE (win 63%: po 98.8 if W / 93.5 if L); W15 DET@MIN (win 46%: po 99.6 if W / 94.5 if L); W16 WAS@MIN (win 68%: po 99.1 if W / 92.0 if L); W17 MIN@NYJ (win 58%: po 99.0 if W / 93.9 if L); W18 CHI@MIN (win 48%: po 99.4 if W / 94.5 if L)
Playoff % by remaining wins: 0W 27% (n=547), 1W 81% (n=4045), 2W 99% (n=10518), 3W 100% (n=13833), 4W 100% (n=8858), 5W 100% (n=2199)
Outside help: W14: BUF@GB root BUF (2), LAR@SF root SF (2) | W16: GB@CHI root CHI (2)

### CIN (8-4) — SAFE 94.4% playoffs, 55.4% division
Own games: W14 KC@CIN (win 42%: po 98.3 if W / 91.6 if L); W15 CIN@CAR (win 57%: po 97.6 if W / 90.1 if L); W16 CIN@IND (win 79%: po 96.8 if W / 85.5 if L); W17 BAL@CIN (win 74%: po 97.3 if W / 86.1 if L); W18 CLE@CIN (win 72%: po 98.4 if W / 83.9 if L)
Playoff % by remaining wins: 0W 2% (n=143), 1W 35% (n=1725), 2W 88% (n=7296), 3W 100% (n=13975), 4W 100% (n=12711), 5W 100% (n=4150)
Outside help: W14: MIN@NE root MIN (4) | W15: NE@KC root KC (4), BAL@PIT root BAL (2) | W16: NE@NYJ root NYJ (4), CLE@BAL root BAL (2) | W17: DEN@NE root DEN (3) | W18: MIA@NE root MIA (4)

### DET (9-3) — SAFE 94.1% playoffs, 28.1% division
Own games: W14 TEN@DET (win 81%: po 95.1 if W / 89.5 if L); W15 DET@MIN (win 54%: po 99.0 if W / 88.2 if L); W16 NYG@DET (win 69%: po 96.9 if W / 87.8 if L); W17 DET@CHI (win 48%: po 98.9 if W / 89.5 if L); W18 DET@GB (win 54%: po 99.7 if W / 87.4 if L)
Playoff % by remaining wins: 0W 4% (n=255), 1W 48% (n=2539), 2W 91% (n=8835), 3W 100% (n=14315), 4W 100% (n=10827), 5W 100% (n=3229)
Outside help: W14: BUF@GB root BUF (3), LAR@SF root SF (3), NYG@SEA root NYG (2) | W15: MIA@GB root MIA (3), SEA@PHI root PHI (2), DAL@LAR root DAL (2) | W16: GB@CHI root CHI (4) | W17: HOU@GB root HOU (3), SEA@CAR root CAR (2)

### NYG (7-4-1) — BUBBLE 89.7% playoffs, 89.5% division
Own games: W14 NYG@SEA (win 31%: po 96.9 if W / 86.3 if L); W15 CLE@NYG (win 59%: po 95.4 if W / 81.2 if L); W16 NYG@DET (win 31%: po 97.3 if W / 86.3 if L); W17 NYG@DAL (win 48%: po 96.4 if W / 83.5 if L); W18 PHI@NYG (win 73%: po 94.1 if W / 77.8 if L)
Playoff % by remaining wins: 0W 18% (n=1106), 1W 66% (n=6652), 2W 93% (n=13615), 3W 100% (n=12568), 4W 100% (n=5243), 5W 100% (n=816)
Outside help: W14: HOU@WAS root HOU (11) | W15: ATL@WAS root ATL (10), DAL@LAR root LAR (2) | W16: WAS@MIN root MIN (13), JAX@DAL root JAX (2) | W17: WAS@JAX root JAX (12) | W18: DAL@WAS root DAL (9)

### PIT (8-4) — BUBBLE 88.0% playoffs, 32.9% division
Own games: W14 PIT@JAX (win 28%: po 96.6 if W / 84.7 if L); W15 BAL@PIT (win 61%: po 95.4 if W / 76.1 if L); W16 CAR@PIT (win 53%: po 95.2 if W / 80.0 if L); W17 PIT@TEN (win 71%: po 93.4 if W / 74.7 if L); W18 PIT@BAL (win 53%: po 95.9 if W / 79.0 if L)
Playoff % by remaining wins: 0W 2% (n=714), 1W 39% (n=4889), 2W 91% (n=11954), 3W 100% (n=13705), 4W 100% (n=7398), 5W 100% (n=1340)
Outside help: W14: MIN@NE root MIN (6), ATL@CLE root ATL (4) | W15: NE@KC root KC (6), CLE@NYG root NYG (3) | W16: NE@NYJ root NYJ (6), CLE@BAL root BAL (5) | W17: DEN@NE root DEN (6), IND@CLE root IND (4) | W18: MIA@NE root MIA (6), CLE@CIN root CIN (2)

### CAR (6-6) — BUBBLE 86.7% playoffs, 86.7% division
Own games: W14 NO@CAR (win 71%: po 93.4 if W / 70.3 if L); W15 CIN@CAR (win 42%: po 92.8 if W / 82.2 if L); W16 CAR@PIT (win 47%: po 92.7 if W / 81.3 if L); W17 SEA@CAR (win 43%: po 92.4 if W / 82.3 if L); W18 ATL@CAR (win 64%: po 95.5 if W / 71.1 if L)
Playoff % by remaining wins: 0W 2% (n=752), 1W 48% (n=4817), 2W 85% (n=11896), 3W 98% (n=13588), 4W 100% (n=7395), 5W 100% (n=1552)
Outside help: W14: TB@BAL root BAL (8), ATL@CLE root CLE (3) | W15: NO@TB root NO (10) | W16: TB@ATL root ATL (11) | W17: LAR@TB root LAR (8) | W18: TB@NO root NO (11)

### CLE (7-5) — BUBBLE 55.9% playoffs, 11.7% division
Own games: W14 ATL@CLE (win 60%: po 67.9 if W / 37.8 if L); W15 CLE@NYG (win 40%: po 72.8 if W / 44.3 if L); W16 CLE@BAL (win 48%: po 73.0 if W / 40.2 if L); W17 IND@CLE (win 70%: po 65.1 if W / 33.9 if L); W18 CLE@CIN (win 27%: po 81.5 if W / 46.2 if L)
Playoff % by remaining wins: 0W 0% (n=1106), 1W 3% (n=6223), 2W 36% (n=13303), 3W 85% (n=12902), 4W 99% (n=5610), 5W 100% (n=856)
Outside help: W14: MIN@NE root MIN (15), PIT@JAX root JAX (4), LAC@LV root LAC (2) | W15: NE@KC root KC (13), BAL@PIT root BAL (7), CIN@CAR root CAR (3) | W16: NE@NYJ root NYJ (15), CAR@PIT root CAR (6), CIN@IND root IND (4) | W17: DEN@NE root DEN (14), PIT@TEN root TEN (8), BAL@CIN root BAL (3) | W18: MIA@NE root MIA (15), PIT@BAL root BAL (7), LV@KC root KC (6)

### NE (7-5) — BUBBLE 54.6% playoffs, 0.3% division
Own games: W14 MIN@NE (win 37%: po 74.7 if W / 42.9 if L); W15 NE@KC (win 14%: po 79.4 if W / 50.6 if L); W16 NE@NYJ (win 41%: po 73.9 if W / 41.1 if L); W17 DEN@NE (win 42%: po 73.8 if W / 40.8 if L); W18 MIA@NE (win 69%: po 64.7 if W / 32.5 if L)
Playoff % by remaining wins: 0W 0% (n=2335), 1W 12% (n=10120), 2W 57% (n=14904), 3W 94% (n=9708), 4W 100% (n=2676), 5W 100% (n=257)
Outside help: W14: ATL@CLE root ATL (18), PIT@JAX root JAX (5), HOU@WAS root WAS (4) | W15: CLE@NYG root NYG (18), BAL@PIT root BAL (5), JAX@HOU root JAX (4) | W16: CLE@BAL root BAL (17), CAR@PIT root CAR (5), CIN@IND root IND (3) | W17: IND@CLE root IND (18), PIT@TEN root TEN (6), HOU@GB root GB (4) | W18: CLE@CIN root CIN (14), PIT@BAL root BAL (4)

### SEA (7-5) — BUBBLE 43.7% playoffs, 0.0% division
Own games: W14 NYG@SEA (win 68%: po 51.5 if W / 26.7 if L); W15 SEA@PHI (win 77%: po 49.3 if W / 25.4 if L); W16 LAR@SEA (win 53%: po 63.6 if W / 21.0 if L, **MUST-WIN**); W17 SEA@CAR (win 57%: po 54.7 if W / 29.1 if L); W18 SEA@LAR (win 45%: po 66.9 if W / 24.8 if L)
Playoff % by remaining wins: 0W 0% (n=364), 1W 0% (n=2898), 2W 3% (n=9373), 3W 36% (n=14087), 4W 89% (n=10490), 5W 100% (n=2788)
Outside help: W14: LAR@SF root SF (14), BUF@GB root BUF (7) | W15: MIA@GB root MIA (9), DAL@LAR root DAL (5) | W16: GB@CHI root CHI (15), NYG@DET root NYG (4) | W17: HOU@GB root HOU (9), LAR@TB root TB (4), DET@CHI root CHI (2) | W18: DET@GB root DET (13)

### LAR (7-5) — BUBBLE 37.3% playoffs, 0.0% division
Own games: W14 LAR@SF (win 32%: po 60.1 if W / 26.6 if L); W15 DAL@LAR (win 70%: po 43.4 if W / 23.0 if L); W16 LAR@SEA (win 46%: po 60.7 if W / 16.8 if L, **MUST-WIN**); W17 LAR@TB (win 60%: po 44.2 if W / 26.6 if L); W18 SEA@LAR (win 55%: po 56.4 if W / 13.8 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=825), 1W 0% (n=4964), 2W 3% (n=12064), 3W 44% (n=13656), 4W 99% (n=7138), 5W 100% (n=1353)
Outside help: W14: NYG@SEA root NYG (10), BUF@GB root BUF (7) | W15: SEA@PHI root PHI (9), MIA@GB root MIA (5), SF@LAC root SF (3) | W16: GB@CHI root CHI (7), WAS@MIN root WAS (3), NYG@DET root NYG (2) | W17: SEA@CAR root CAR (6), HOU@GB root HOU (5), DET@CHI root CHI (2) | W18: DET@GB root DET (5)

### GB (7-5) — BUBBLE 29.0% playoffs, 0.4% division
Own games: W14 BUF@GB (win 41%: po 42.0 if W / 19.9 if L); W15 MIA@GB (win 82%: po 32.5 if W / 13.3 if L, **MUST-WIN**); W16 GB@CHI (win 40%: po 48.7 if W / 15.7 if L); W17 HOU@GB (win 57%: po 37.9 if W / 17.3 if L); W18 DET@GB (win 46%: po 47.2 if W / 13.6 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=611), 1W 0% (n=4769), 2W 4% (n=12312), 3W 30% (n=13723), 4W 77% (n=7149), 5W 100% (n=1436)
Outside help: W14: LAR@SF root SF (13), NYG@SEA root NYG (9), CHI@MIA root MIA (4) | W15: DAL@LAR root DAL (10), SEA@PHI root PHI (10), DET@MIN root MIN (4) | W16: NYG@DET root NYG (3) | W17: SEA@CAR root CAR (13), LAR@TB root TB (8)

### TB (4-8) — LONGSHOT 10.7% playoffs, 10.5% division
Own games: W14 TB@BAL (win 47%: po 15.3 if W / 6.5 if L, **MUST-WIN**); W15 NO@TB (win 73%: po 13.8 if W / 2.3 if L, **MUST-WIN**); W16 TB@ATL (win 52%: po 18.3 if W / 2.3 if L, **MUST-WIN**); W17 LAR@TB (win 39%: po 16.3 if W / 7.0 if L, **MUST-WIN**); W18 TB@NO (win 65%: po 15.0 if W / 2.6 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=571), 1W 0% (n=4159), 2W 0% (n=11424), 3W 6% (n=14009), 4W 28% (n=8039), 5W 61% (n=1798)
Outside help: W14: NO@CAR root NO (17) | W15: CIN@CAR root CIN (8) | W16: CAR@PIT root PIT (8) | W17: SEA@CAR root SEA (8) | W18: ATL@CAR root ATL (17)

### WAS (5-6-1) — LONGSHOT 9.4% playoffs, 9.1% division
Own games: W14 HOU@WAS (win 43%: po 16.3 if W / 4.2 if L, **MUST-WIN**); W15 ATL@WAS (win 55%: po 14.4 if W / 3.4 if L, **MUST-WIN**); W16 WAS@MIN (win 32%: po 19.0 if W / 4.9 if L, **MUST-WIN**); W17 WAS@JAX (win 19%: po 20.8 if W / 6.7 if L, **MUST-WIN**); W18 DAL@WAS (win 50%: po 15.5 if W / 3.4 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=2873), 1W 0% (n=10483), 2W 2% (n=14435), 3W 19% (n=9207), 4W 55% (n=2724), 5W 95% (n=278)
Outside help: W14: NYG@SEA root SEA (8) | W15: CLE@NYG root CLE (11) | W16: NYG@DET root DET (9) | W17: NYG@DAL root DAL (10) | W18: PHI@NYG root PHI (12)

### HOU (5-7) — LONGSHOT 5.1% playoffs, 1.6% division
Own games: W14 HOU@WAS (win 57%: po 8.3 if W / 1.0 if L, **MUST-WIN**); W15 JAX@HOU (win 36%: po 12.5 if W / 1.0 if L, **MUST-WIN**); W16 HOU@PHI (win 70%: po 7.0 if W / 0.7 if L, **MUST-WIN**); W17 HOU@GB (win 43%: po 10.1 if W / 1.4 if L, **MUST-WIN**); W18 TEN@HOU (win 81%: po 6.2 if W / 0.7 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=399), 1W 0% (n=3313), 2W 0% (n=10603), 3W 0% (n=14763), 4W 9% (n=8955), 5W 62% (n=1967)
Outside help: W14: ATL@CLE root ATL (3), MIN@NE root MIN (2) | W15: CLE@NYG root NYG (3) | W16: CLE@BAL root BAL (3), NE@NYJ root NYJ (2), JAX@DAL root DAL (2) | W17: IND@CLE root IND (3), WAS@JAX root WAS (3) | W18: JAX@IND root IND (4), MIA@NE root MIA (2)

### LV (5-7) — LONGSHOT 3.7% playoffs, 0.0% division
Own games: W14 LAC@LV (win 63%: po 5.6 if W / 0.5 if L, **MUST-WIN**); W15 DEN@LV (win 39%: po 8.3 if W / 0.8 if L, **MUST-WIN**); W16 TEN@LV (win 66%: po 5.3 if W / 0.5 if L, **MUST-WIN**); W17 LV@ARI (win 55%: po 6.1 if W / 0.7 if L, **MUST-WIN**); W18 LV@KC (win 12%: po 14.2 if W / 2.2 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=1252), 1W 0% (n=6985), 2W 0% (n=14097), 3W 1% (n=12658), 4W 23% (n=4622), 5W 82% (n=386)
Outside help: W14: MIN@NE root MIN (2), ATL@CLE root ATL (2) | W15: CLE@NYG root NYG (2) | W16: NE@NYJ root NYJ (2) | W17: DEN@NE root DEN (2), IND@CLE root IND (2) | W18: MIA@NE root MIA (3)

### ATL (3-9) — LONGSHOT 2.3% playoffs, 2.3% division
Own games: W14 ATL@CLE (win 40%: po 4.5 if W / 0.9 if L, **MUST-WIN**); W15 ATL@WAS (win 45%: po 3.5 if W / 1.4 if L, **MUST-WIN**); W16 TB@ATL (win 48%: po 4.8 if W / 0.1 if L, **MUST-WIN**); W17 NO@ATL (win 67%: po 3.4 if W / 0.2 if L, **MUST-WIN**); W18 ATL@CAR (win 36%: po 6.5 if W / 0.0 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=1418), 1W 0% (n=7295), 2W 0% (n=13700), 3W 0% (n=11819), 4W 10% (n=4909), 5W 48% (n=859)
Outside help: W14: NO@CAR root NO (4) | W15: CIN@CAR root CIN (2) | W16: CAR@PIT root PIT (3)

### DAL (5-8) — LONGSHOT 1.3% playoffs, 1.3% division
Own games: W15 DAL@LAR (win 30%: po 3.6 if W / 0.4 if L, **MUST-WIN**); W16 JAX@DAL (win 30%: po 3.5 if W / 0.4 if L, **MUST-WIN**); W17 NYG@DAL (win 52%: po 2.6 if W / 0.0 if L, **MUST-WIN**); W18 DAL@WAS (win 50%: po 2.5 if W / 0.1 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=4733), 1W 0% (n=13748), 2W 0% (n=14525), 3W 4% (n=6084), 4W 32% (n=910)
Outside help: W15: CLE@NYG root CLE (3) | W18: PHI@NYG root PHI (3)

