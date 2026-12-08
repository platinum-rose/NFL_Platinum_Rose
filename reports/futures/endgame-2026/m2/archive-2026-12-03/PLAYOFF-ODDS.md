# Playoff odds — futures endgame M2 (2026-12-03, after TNF)

40,000 Monte Carlo seasons of the 92 remaining games (13 rest-of-W13 + 79 W14-18) through the official NFL tiebreaker engine (`scripts/tiebreakers.py`, 10/10 tests incl. 2025 seeds).
Game probabilities: `m2/game-probs.json` (fair-line model shrunk 50% to DraftKings lines for W13-14; model-only W15-18; sigma 13.5). Sources per game are recorded there.
Buckets: SAFE >= 90% playoffs · BUBBLE 20-90% · LONGSHOT 1-20% · DEAD < 1%. CLINCHED: none — the ESPN standings feed shows no clinch/elimination markers as of 12/3.
Gap flags: |ours - public| > 8 pts. FPI = ESPN FPI projections page (updated 12/3, before TNF). Kalshi = mid of yes bid/ask, fetched 12/3 ~10:45 PM PT. NYT/Upshot simulator: no public 2026 page found (interactive/paywalled) - not compared.

## AFC

| team | rec | bucket | playoffs | division | #1 seed | seeds 1/2/3/4/5/6/7 | FPI po / div | Kalshi po / div | gaps > 8 | Andy pos |
|---|---|---|---|---|---|---|---|---|---|---|
| BUF | 10-1 | SAFE | 100.0 | 99.9 | 82.4 | 82/11/5/2/0/0/0 | 100.0 / 100.0 | 99.5 / 99.0 | - | 14 |
| KC | 9-3 | SAFE | 100.0 | 75.9 | 5.0 | 5/34/21/15/22/2/0 | 99.8 / 43.5 | 98.5 / 54.5 | div vs FPI +32.4; div vs Kalshi +21.4 | 7 |
| JAX | 8-3 | SAFE | 99.8 | 97.3 | 4.8 | 5/27/38/28/0/1/1 | 99.6 / 94.5 | 98.0 / 92.5 | - | 2 |
| CIN | 8-3 | SAFE | 99.2 | 86.8 | 3.4 | 3/18/25/40/4/7/2 | 99.7 / 87.8 | 98.0 / 87.5 | - | 3 |
| DEN | 8-3 | SAFE | 98.0 | 24.1 | 4.4 | 4/9/7/3/51/18/4 | 99.7 / 56.5 | 98.0 / 44.5 | div vs FPI -32.4; div vs Kalshi -20.4 | 1 |
| PIT | 7-4 | BUBBLE | 80.0 | 9.9 | 0.1 | 0/1/3/6/17/35/18 | 93.5 / 11.9 | 71.5 / 9.5 | FPI -13.5; Kalshi +8.5 | 2 |
| NE | 6-5 | BUBBLE | 40.4 | 0.1 | 0.0 | 0/0/0/0/3/12/26 | 46.3 / 0.0 | 39.5 / 1.0 | - |  |
| CLE | 6-5 | BUBBLE | 36.8 | 3.2 | 0.0 | 0/0/0/3/1/11/22 | 14.2 / 0.4 | 28.0 / 3.5 | FPI +22.6; Kalshi +8.8 |  |
| HOU | 5-6 | BUBBLE | 33.8 | 2.7 | 0.0 | 0/0/0/3/2/11/18 | 44.2 / 5.5 | 47.5 / 7.5 | FPI -10.4; Kalshi -13.7 |  |
| LV | 5-7 | LONGSHOT | 9.5 | 0.0 | 0.0 | 0/0/0/0/0/2/7 | 1.7 / 0.0 | 14.5 / 0.5 | - |  |
| NYJ | 4-8 | LONGSHOT | 1.4 | 0.0 | 0.0 | 0/0/0/0/0/0/1 | 0.5 / 0.0 | 3.5 / 0.5 | - |  |
| BAL | 4-8 | LONGSHOT | 1.0 | 0.0 | 0.0 | 0/0/0/0/0/0/1 | 0.7 / 0.0 | 4.0 / 0.5 | - | 2 |
| IND | 3-9 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.1 / 0.0 | 0.5 / 0.5 | - |  |
| MIA | 1-10 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.0 / 0.0 | 0.5 / 0.5 | - |  |
| TEN | 1-10 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.0 / 0.0 | 0.5 / 0.5 | - |  |
| LAC | 1-10 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.0 / 0.0 | 0.5 / 0.5 | - |  |

## NFC

| team | rec | bucket | playoffs | division | #1 seed | seeds 1/2/3/4/5/6/7 | FPI po / div | Kalshi po / div | gaps > 8 | Andy pos |
|---|---|---|---|---|---|---|---|---|---|---|
| SF | 10-1 | SAFE | 100.0 | 99.8 | 85.2 | 85/14/1/0/0/0/0 | 100.0 / 99.8 | 99.0 / 98.5 | - | 1 |
| CHI | 9-2 | SAFE | 96.2 | 40.2 | 7.6 | 8/32/1/0/28/19/8 | 96.2 / 39.7 | 95.5 / 44.5 | - | 4 |
| MIN | 8-3 | SAFE | 93.4 | 26.1 | 1.0 | 1/24/1/0/27/26/15 | 96.0 / 30.9 | 92.5 / 32.5 | - |  |
| DET | 8-3 | SAFE | 93.3 | 33.1 | 5.7 | 6/26/1/0/29/20/12 | 92.7 / 28.9 | 83.5 / 21.5 | Kalshi +9.8; div vs Kalshi +11.6 | 2 |
| CAR | 6-5 | SAFE | 90.4 | 90.3 | 0.0 | 0/0/20/69/0/0/0 | 84.9 / 84.8 | 84.5 / 81.5 | div vs Kalshi +8.8 |  |
| NYG | 7-3-1 | BUBBLE | 85.3 | 83.4 | 0.4 | 0/3/65/14/0/0/1 | 78.5 / 77.5 | 77.5 / 72.5 | div vs Kalshi +10.9 |  |
| LAR | 7-5 | BUBBLE | 50.0 | 0.2 | 0.0 | 0/0/0/0/10/17/23 | 63.3 / 0.3 | 43.0 / 1.0 | FPI -13.3 | 2 |
| SEA | 6-5 | BUBBLE | 36.2 | 0.0 | 0.0 | 0/0/0/0/3/10/23 | 30.8 / 0.0 | 45.5 / 0.5 | Kalshi -9.3 | 5 |
| GB | 6-5 | BUBBLE | 25.5 | 0.6 | 0.0 | 0/1/0/0/3/7/15 | 18.1 / 0.4 | 27.5 / 0.5 | - | 19 |
| WAS | 5-5-1 | LONGSHOT | 16.9 | 14.4 | 0.0 | 0/0/9/5/0/0/2 | 18.0 / 17.1 | 25.5 / 22.0 | Kalshi -8.6 |  |
| TB | 3-8 | LONGSHOT | 6.3 | 6.1 | 0.0 | 0/0/0/6/0/0/0 | 12.8 / 12.7 | 8.5 / 8.5 | - |  |
| ATL | 3-8 | LONGSHOT | 3.0 | 3.0 | 0.0 | 0/0/0/3/0/0/0 | 1.5 / 1.5 | 4.5 / 4.5 | - |  |
| DAL | 5-7 | LONGSHOT | 2.5 | 2.0 | 0.0 | 0/0/1/1/0/0/1 | 5.7 / 5.0 | 5.0 / 3.5 | - |  |
| NO | 3-8 | DEAD | 0.7 | 0.7 | 0.0 | 0/0/0/1/0/0/0 | 1.0 / 1.0 | 2.5 / 3.5 | - |  |
| PHI | 4-7 | DEAD | 0.4 | 0.3 | 0.0 | 0/0/0/0/0/0/0 | 0.4 / 0.4 | 3.5 / 2.5 | - | 1 |
| ARI | 3-9 | DEAD | 0.0 | 0.0 | 0.0 | 0/0/0/0/0/0/0 | 0.0 / 0.0 | 0.5 / 0.5 | - |  |

## Highest-leverage games (expected playoff spots swung = sum over teams of |P(po | home W) - P(po | away W)| / 2)

| wk | game | P(home) | spots swung | div swung | #1 swung | biggest movers (playoff pts, + = helped by home win) |
|---|---|---|---|---|---|---|
| 16 | LAR@SEA | 0.50 | 0.46 | 0.02 | 0.01 | LAR -45, SEA +38, GB +5 |
| 18 | SEA@LAR | 0.59 | 0.46 | 0.02 | 0.01 | LAR +43, SEA -39, GB -4 |
| 15 | CLE@NYG | 0.64 | 0.43 | 0.23 | 0.01 | CLE -26, NYG +17, WAS -12 |
| 17 | HOU@GB | 0.54 | 0.43 | 0.07 | 0.01 | HOU -24, GB +19, NE +10 |
| 14 | HOU@WAS | 0.43 | 0.41 | 0.19 | 0.01 | HOU -23, WAS +18, NYG -11 |
| 13 | HOU@PIT | 0.45 | 0.39 | 0.16 | 0.01 | HOU -38, PIT +27, NE +7 |
| 14 | MIN@NE | 0.35 | 0.38 | 0.16 | 0.02 | NE +29, CLE -10, MIN -9 |
| 18 | CLE@CIN | 0.78 | 0.36 | 0.28 | 0.05 | CLE -33, NE +10, HOU +9 |
| 14 | LAR@SF | 0.62 | 0.35 | 0.03 | 0.21 | LAR -33, SEA +13, GB +10 |
| 14 | NYG@SEA | 0.67 | 0.35 | 0.17 | 0.01 | SEA +23, NYG -15, WAS +8 |
| 13 | CIN@CLE | 0.30 | 0.34 | 0.23 | 0.05 | CLE +32, NE -10, HOU -8 |
| 16 | NE@NYJ | 0.60 | 0.34 | 0.03 | 0.01 | NE -32, CLE +10, HOU +8 |
| 16 | CLE@BAL | 0.56 | 0.33 | 0.06 | 0.01 | CLE -32, NE +11, HOU +9 |
| 13 | BUF@NE | 0.24 | 0.33 | 0.02 | 0.27 | NE +31, CLE -10, HOU -8 |
| 16 | GB@CHI | 0.59 | 0.33 | 0.23 | 0.09 | GB -31, SEA +9, CHI +9 |
| 17 | DEN@NE | 0.44 | 0.32 | 0.22 | 0.06 | NE +31, CLE -10, HOU -7 |
| 15 | JAX@HOU | 0.36 | 0.31 | 0.10 | 0.07 | HOU +29, NE -11, CLE -7 |
| 17 | SEA@CAR | 0.46 | 0.31 | 0.09 | 0.01 | SEA -22, CAR +7, GB +7 |
| 15 | NE@KC | 0.87 | 0.30 | 0.25 | 0.06 | NE -29, CLE +9, HOU +7 |
| 18 | DET@GB | 0.45 | 0.30 | 0.20 | 0.07 | GB +29, DET -13, SEA -8 |

## Bubble paths (BUBBLE + LONGSHOT, plus SAFE teams under 97%)

must-win = playoff odds after a loss fall below half the current odds, or below 15%. Outside help = other games that move this team >= 2 pts; "root for" names the result that helps.

### CHI (9-2) — SAFE 96.2% playoffs, 40.2% division
Own games: W13 JAX@CHI (win 49%: po 98.8 if W / 93.7 if L); W14 CHI@MIA (win 83%: po 97.5 if W / 90.3 if L); W15 CHI@BUF (win 33%: po 98.9 if W / 95.0 if L); W16 GB@CHI (win 58%: po 99.8 if W / 91.1 if L); W17 DET@CHI (win 49%: po 99.3 if W / 93.4 if L); W18 CHI@MIN (win 50%: po 98.9 if W / 93.5 if L)
Playoff % by remaining wins: 0W 12% (n=248), 1W 61% (n=2452), 2W 96% (n=8192), 3W 100% (n=12841), 4W 100% (n=10877), 5W 100% (n=4630), 6W 100% (n=760)
Outside help: W13: GB@NO root NO (2) | W14: BUF@GB root BUF (2) | W15: MIA@GB root MIA (2) | W17: HOU@GB root HOU (2)

### MIN (8-3) — SAFE 93.4% playoffs, 26.1% division
Own games: W13 CAR@MIN (win 63%: po 97.2 if W / 87.0 if L); W14 MIN@NE (win 65%: po 96.5 if W / 87.8 if L); W15 DET@MIN (win 44%: po 98.4 if W / 89.5 if L); W16 WAS@MIN (win 65%: po 97.5 if W / 86.0 if L); W17 MIN@NYJ (win 57%: po 97.0 if W / 88.7 if L); W18 CHI@MIN (win 50%: po 98.3 if W / 88.6 if L)
Playoff % by remaining wins: 0W 0% (n=230), 1W 31% (n=1805), 2W 83% (n=6471), 3W 100% (n=11898), 4W 100% (n=12028), 5W 100% (n=6245), 6W 100% (n=1323)
Outside help: W13: GB@NO root NO (3) | W14: BUF@GB root BUF (3), LAR@SF root SF (3) | W15: DAL@LAR root DAL (2), SEA@PHI root PHI (2) | W16: GB@CHI root CHI (3) | W17: SEA@CAR root CAR (3), HOU@GB root HOU (2), LAR@TB root TB (2) | W18: DET@GB root DET (3)

### DET (8-3) — SAFE 93.3% playoffs, 33.1% division
Own games: W13 DET@ATL (win 67%: po 96.3 if W / 87.0 if L); W14 TEN@DET (win 86%: po 94.3 if W / 87.1 if L); W15 DET@MIN (win 55%: po 98.4 if W / 86.8 if L); W16 NYG@DET (win 68%: po 96.5 if W / 86.4 if L); W17 DET@CHI (win 51%: po 98.2 if W / 88.0 if L); W18 DET@GB (win 56%: po 98.8 if W / 86.2 if L)
Playoff % by remaining wins: 0W 0% (n=72), 1W 13% (n=793), 2W 60% (n=4035), 3W 97% (n=10188), 4W 100% (n=13284), 5W 100% (n=9202), 6W 100% (n=2426)
Outside help: W13: GB@NO root NO (2) | W14: LAR@SF root SF (3), BUF@GB root BUF (2) | W15: DAL@LAR root DAL (3), SEA@PHI root PHI (2) | W16: GB@CHI root CHI (4) | W17: LAR@TB root TB (3)

### CAR (6-5) — SAFE 90.4% playoffs, 90.3% division
Own games: W13 CAR@MIN (win 36%: po 95.7 if W / 87.3 if L); W14 NO@CAR (win 72%: po 95.3 if W / 77.8 if L); W15 CIN@CAR (win 39%: po 95.3 if W / 87.2 if L); W16 CAR@PIT (win 48%: po 95.1 if W / 85.8 if L); W17 SEA@CAR (win 46%: po 94.3 if W / 86.9 if L); W18 ATL@CAR (win 65%: po 97.2 if W / 77.5 if L)
Playoff % by remaining wins: 0W 3% (n=379), 1W 43% (n=3094), 2W 84% (n=9065), 3W 98% (n=13120), 4W 100% (n=9972), 5W 100% (n=3778), 6W 100% (n=592)
Outside help: W13: LAC@TB root LAC (4), DET@ATL root DET (3) | W14: TB@BAL root BAL (5), ATL@CLE root CLE (3) | W15: NO@TB root NO (5), ATL@WAS root WAS (2) | W16: TB@ATL root ATL (4) | W17: LAR@TB root LAR (5) | W18: TB@NO root NO (5)

### NYG (7-3-1) — BUBBLE 85.3% playoffs, 83.4% division
Own games: W13 SF@NYG (win 32%: po 94.8 if W / 80.8 if L); W14 NYG@SEA (win 33%: po 95.1 if W / 80.5 if L); W15 CLE@NYG (win 64%: po 91.5 if W / 74.1 if L); W16 NYG@DET (win 32%: po 94.7 if W / 80.9 if L); W17 NYG@DAL (win 47%: po 94.1 if W / 77.5 if L); W18 PHI@NYG (win 74%: po 90.1 if W / 71.1 if L)
Playoff % by remaining wins: 0W 6% (n=602), 1W 38% (n=4324), 2W 78% (n=11051), 3W 98% (n=13248), 4W 100% (n=8075), 5W 100% (n=2414), 6W 100% (n=286)
Outside help: W13: WAS@TEN root TEN (10) | W14: HOU@WAS root HOU (11) | W15: ATL@WAS root ATL (10) | W16: WAS@MIN root MIN (11), JAX@DAL root JAX (2) | W17: WAS@JAX root JAX (12) | W18: DAL@WAS root DAL (10)

### PIT (7-4) — BUBBLE 80.0% playoffs, 9.9% division
Own games: W13 HOU@PIT (win 46%: po 94.6 if W / 67.8 if L); W14 PIT@JAX (win 26%: po 91.9 if W / 75.7 if L); W15 BAL@PIT (win 61%: po 88.7 if W / 66.3 if L); W16 CAR@PIT (win 51%: po 89.3 if W / 70.2 if L); W17 PIT@TEN (win 72%: po 86.2 if W / 64.2 if L); W18 PIT@BAL (win 52%: po 90.4 if W / 68.6 if L)
Playoff % by remaining wins: 0W 0% (n=420), 1W 5% (n=3150), 2W 55% (n=8903), 3W 96% (n=12993), 4W 100% (n=10068), 5W 100% (n=3903), 6W 100% (n=563)
Outside help: W13: CIN@CLE root CIN (6), BUF@NE root BUF (6) | W14: MIN@NE root MIN (5), ATL@CLE root ATL (4), HOU@WAS root WAS (4) | W15: NE@KC root KC (5), JAX@HOU root JAX (4), CLE@NYG root NYG (2) | W16: NE@NYJ root NYJ (6), CLE@BAL root BAL (5), HOU@PHI root PHI (5) | W17: HOU@GB root GB (5), IND@CLE root IND (5), DEN@NE root DEN (4) | W18: CLE@CIN root CIN (6), MIA@NE root MIA (5), LV@KC root KC (5)

### LAR (7-5) — BUBBLE 50.0% playoffs, 0.2% division
Own games: W14 LAR@SF (win 38%: po 70.4 if W / 37.3 if L); W15 DAL@LAR (win 69%: po 57.2 if W / 33.6 if L); W16 LAR@SEA (win 50%: po 72.4 if W / 27.7 if L); W17 LAR@TB (win 62%: po 57.9 if W / 36.8 if L); W18 SEA@LAR (win 59%: po 67.8 if W / 24.5 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=595), 1W 0% (n=4151), 2W 8% (n=10922), 3W 63% (n=14000), 4W 100% (n=8392), 5W 100% (n=1940)
Outside help: W13: DAL@SEA root DAL (9), GB@NO root NO (4), CAR@MIN root CAR (3) | W14: NYG@SEA root NYG (8), BUF@GB root BUF (5), TEN@DET root TEN (3) | W15: SEA@PHI root PHI (9), MIA@GB root MIA (3) | W16: GB@CHI root CHI (5), NYG@DET root NYG (3) | W17: SEA@CAR root CAR (6), HOU@GB root HOU (5), WAS@JAX root JAX (3) | W18: DET@GB root DET (3)

### NE (6-5) — BUBBLE 40.4% playoffs, 0.1% division
Own games: W13 BUF@NE (win 24%: po 63.8 if W / 33.0 if L); W14 MIN@NE (win 35%: po 59.1 if W / 30.5 if L); W15 NE@KC (win 13%: po 65.6 if W / 36.6 if L); W16 NE@NYJ (win 41%: po 59.4 if W / 27.3 if L); W17 DEN@NE (win 44%: po 57.8 if W / 27.0 if L); W18 MIA@NE (win 67%: po 49.9 if W / 21.4 if L)
Playoff % by remaining wins: 0W 0% (n=1857), 1W 1% (n=8567), 2W 23% (n=13956), 3W 75% (n=10659), 4W 98% (n=4119), 5W 100% (n=786), 6W 100% (n=56)
Outside help: W13: CIN@CLE root CIN (10), HOU@PIT root PIT (7) | W14: ATL@CLE root ATL (10), HOU@WAS root WAS (8), PIT@JAX root JAX (5) | W15: JAX@HOU root JAX (11), CLE@NYG root NYG (10), BAL@PIT root BAL (5) | W16: CLE@BAL root BAL (11), HOU@PHI root PHI (6), CAR@PIT root CAR (5) | W17: HOU@GB root GB (10), IND@CLE root IND (9), PIT@TEN root TEN (6) | W18: CLE@CIN root CIN (10), TEN@HOU root TEN (8), PIT@BAL root BAL (6)

### CLE (6-5) — BUBBLE 36.8% playoffs, 3.2% division
Own games: W13 CIN@CLE (win 29%: po 59.6 if W / 27.3 if L); W14 ATL@CLE (win 54%: po 48.5 if W / 23.0 if L); W15 CLE@NYG (win 36%: po 53.2 if W / 27.6 if L); W16 CLE@BAL (win 44%: po 54.3 if W / 22.7 if L); W17 IND@CLE (win 68%: po 45.3 if W / 18.9 if L); W18 CLE@CIN (win 21%: po 62.7 if W / 29.7 if L)
Playoff % by remaining wins: 0W 0% (n=1145), 1W 0% (n=6261), 2W 7% (n=12523), 3W 53% (n=12240), 4W 92% (n=6184), 5W 100% (n=1485), 6W 100% (n=162)
Outside help: W13: BUF@NE root BUF (10) | W14: MIN@NE root MIN (10), HOU@WAS root WAS (6), PIT@JAX root JAX (4) | W15: NE@KC root KC (9), JAX@HOU root JAX (7), DEN@LV root DEN (5) | W16: NE@NYJ root NYJ (10), HOU@PHI root PHI (5), CAR@PIT root CAR (4) | W17: DEN@NE root DEN (10), HOU@GB root GB (5), PIT@TEN root TEN (5) | W18: MIA@NE root MIA (9), LV@KC root KC (7), TEN@HOU root TEN (6)

### SEA (6-5) — BUBBLE 36.2% playoffs, 0.0% division
Own games: W13 DAL@SEA (win 67%: po 44.2 if W / 20.1 if L); W14 NYG@SEA (win 67%: po 43.7 if W / 20.7 if L); W15 SEA@PHI (win 75%: po 41.6 if W / 19.6 if L); W16 LAR@SEA (win 50%: po 55.4 if W / 17.0 if L, **MUST-WIN**); W17 SEA@CAR (win 53%: po 46.5 if W / 24.3 if L); W18 SEA@LAR (win 41%: po 58.9 if W / 20.3 if L)
Playoff % by remaining wins: 0W 0% (n=153), 1W 0% (n=1454), 2W 0% (n=5922), 3W 5% (n=11665), 4W 48% (n=12478), 5W 93% (n=6827), 6W 100% (n=1501)
Outside help: W13: GB@NO root NO (8), DET@ATL root ATL (3), CAR@MIN root CAR (2) | W14: LAR@SF root SF (13), BUF@GB root BUF (5) | W15: MIA@GB root MIA (7), DAL@LAR root DAL (5), DET@MIN root MIN (2) | W16: GB@CHI root CHI (9), NYG@DET root NYG (2) | W17: HOU@GB root HOU (5), LAR@TB root TB (4), DET@CHI root CHI (3) | W18: DET@GB root DET (8)

### HOU (5-6) — BUBBLE 33.8% playoffs, 2.7% division
Own games: W13 HOU@PIT (win 54%: po 51.2 if W / 13.1 if L, **MUST-WIN**); W14 HOU@WAS (win 57%: po 43.8 if W / 20.6 if L); W15 JAX@HOU (win 36%: po 52.5 if W / 23.4 if L); W16 HOU@PHI (win 71%: po 39.8 if W / 19.0 if L); W17 HOU@GB (win 46%: po 46.9 if W / 22.7 if L); W18 TEN@HOU (win 83%: po 37.8 if W / 14.1 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=143), 1W 0% (n=1490), 2W 0% (n=6219), 3W 8% (n=12319), 4W 45% (n=12580), 5W 92% (n=6041), 6W 100% (n=1208)
Outside help: W13: CIN@CLE root CIN (8), BUF@NE root BUF (8), MIA@DEN root MIA (3) | W14: ATL@CLE root ATL (7), MIN@NE root MIN (6), PIT@JAX root JAX (4) | W15: CLE@NYG root NYG (8), NE@KC root KC (7), BAL@PIT root BAL (6) | W16: CLE@BAL root BAL (9), NE@NYJ root NYJ (8), CAR@PIT root CAR (6) | W17: IND@CLE root IND (8), DEN@NE root DEN (7), PIT@TEN root TEN (7) | W18: CLE@CIN root CIN (9), MIA@NE root MIA (6), PIT@BAL root BAL (6)

### GB (6-5) — BUBBLE 25.5% playoffs, 0.6% division
Own games: W13 GB@NO (win 68%: po 32.5 if W / 10.7 if L, **MUST-WIN**); W14 BUF@GB (win 39%: po 38.0 if W / 17.5 if L); W15 MIA@GB (win 80%: po 28.8 if W / 11.9 if L, **MUST-WIN**); W16 GB@CHI (win 41%: po 43.7 if W / 12.6 if L, **MUST-WIN**); W17 HOU@GB (win 54%: po 34.1 if W / 15.5 if L); W18 DET@GB (win 44%: po 41.8 if W / 12.6 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=254), 1W 0% (n=2241), 2W 0% (n=7621), 3W 6% (n=12989), 4W 38% (n=11186), 5W 88% (n=4913), 6W 100% (n=796)
Outside help: W13: DAL@SEA root DAL (6), DET@ATL root ATL (3), CAR@MIN root CAR (3) | W14: LAR@SF root SF (10), NYG@SEA root NYG (6), CHI@MIA root MIA (3) | W15: DAL@LAR root DAL (8), SEA@PHI root PHI (5), CHI@BUF root BUF (2) | W16: LAR@SEA root SEA (5), NYG@DET root NYG (2) | W17: SEA@CAR root CAR (7), LAR@TB root TB (7), MIN@NYJ root NYJ (3) | W18: SEA@LAR root SEA (4)

### WAS (5-5-1) — LONGSHOT 16.9% playoffs, 14.4% division
Own games: W13 WAS@TEN (win 63%: po 22.7 if W / 6.7 if L, **MUST-WIN**); W14 HOU@WAS (win 43%: po 27.1 if W / 9.2 if L, **MUST-WIN**); W15 ATL@WAS (win 57%: po 24.0 if W / 7.6 if L, **MUST-WIN**); W16 WAS@MIN (win 35%: po 29.8 if W / 10.0 if L, **MUST-WIN**); W17 WAS@JAX (win 19%: po 34.7 if W / 12.7 if L, **MUST-WIN**); W18 DAL@WAS (win 49%: po 26.5 if W / 7.7 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=981), 1W 0% (n=5502), 2W 0% (n=11596), 3W 11% (n=12666), 4W 47% (n=7084), 5W 93% (n=1972), 6W 100% (n=199)
Outside help: W13: SF@NYG root SF (10) | W14: NYG@SEA root SEA (8) | W15: CLE@NYG root CLE (12) | W16: NYG@DET root DET (10) | W17: NYG@DAL root DAL (11) | W18: PHI@NYG root PHI (13)

### LV (5-7) — LONGSHOT 9.5% playoffs, 0.0% division
Own games: W14 LAC@LV (win 63%: po 14.0 if W / 1.8 if L, **MUST-WIN**); W15 DEN@LV (win 41%: po 18.8 if W / 3.0 if L, **MUST-WIN**); W16 TEN@LV (win 66%: po 13.4 if W / 1.8 if L, **MUST-WIN**); W17 LV@ARI (win 60%: po 13.9 if W / 2.8 if L, **MUST-WIN**); W18 LV@KC (win 12%: po 29.7 if W / 6.8 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=1052), 1W 0% (n=6284), 2W 0% (n=13846), 3W 6% (n=13224), 4W 51% (n=5132), 5W 93% (n=462)
Outside help: W13: BUF@NE root BUF (4), CIN@CLE root CIN (3) | W14: MIN@NE root MIN (4), HOU@WAS root WAS (3), ATL@CLE root ATL (2) | W15: NE@KC root KC (5), JAX@HOU root JAX (4), BAL@PIT root BAL (3) | W16: NE@NYJ root NYJ (4), CLE@BAL root BAL (3), CAR@PIT root CAR (2) | W17: DEN@NE root DEN (5), IND@CLE root IND (3), PIT@TEN root TEN (3) | W18: MIA@NE root MIA (5), TEN@HOU root TEN (4), CLE@CIN root CIN (3)

### TB (3-8) — LONGSHOT 6.3% playoffs, 6.1% division
Own games: W13 LAC@TB (win 73%: po 7.6 if W / 2.6 if L, **MUST-WIN**); W14 TB@BAL (win 48%: po 9.4 if W / 3.4 if L, **MUST-WIN**); W15 NO@TB (win 72%: po 8.3 if W / 1.0 if L, **MUST-WIN**); W16 TB@ATL (win 52%: po 11.1 if W / 0.9 if L, **MUST-WIN**); W17 LAR@TB (win 37%: po 10.4 if W / 3.8 if L, **MUST-WIN**); W18 TB@NO (win 64%: po 9.0 if W / 1.4 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=165), 1W 0% (n=1654), 2W 0% (n=6147), 3W 0% (n=11981), 4W 4% (n=12489), 5W 20% (n=6316), 6W 54% (n=1248)
Outside help: W13: CAR@MIN root MIN (5) | W14: NO@CAR root NO (10) | W15: CIN@CAR root CIN (5) | W16: CAR@PIT root PIT (6) | W17: SEA@CAR root SEA (4) | W18: ATL@CAR root ATL (10)

### ATL (3-8) — LONGSHOT 3.0% playoffs, 3.0% division
Own games: W13 DET@ATL (win 33%: po 5.6 if W / 1.7 if L, **MUST-WIN**); W14 ATL@CLE (win 46%: po 4.9 if W / 1.4 if L, **MUST-WIN**); W15 ATL@WAS (win 43%: po 4.4 if W / 2.0 if L, **MUST-WIN**); W16 TB@ATL (win 47%: po 5.8 if W / 0.4 if L, **MUST-WIN**); W17 NO@ATL (win 66%: po 4.3 if W / 0.5 if L, **MUST-WIN**); W18 ATL@CAR (win 34%: po 8.6 if W / 0.1 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=957), 1W 0% (n=5353), 2W 0% (n=11385), 3W 0% (n=12366), 4W 5% (n=7409), 5W 28% (n=2259), 6W 72% (n=271)
Outside help: W13: CAR@MIN root MIN (3) | W14: NO@CAR root NO (4) | W15: CIN@CAR root CIN (2) | W16: CAR@PIT root PIT (3)

### DAL (5-7) — LONGSHOT 2.5% playoffs, 2.0% division
Own games: W13 DAL@SEA (win 33%: po 6.2 if W / 0.7 if L, **MUST-WIN**); W15 DAL@LAR (win 30%: po 6.4 if W / 0.8 if L, **MUST-WIN**); W16 JAX@DAL (win 30%: po 5.8 if W / 1.1 if L, **MUST-WIN**); W17 NYG@DAL (win 53%: po 4.6 if W / 0.2 if L, **MUST-WIN**); W18 DAL@WAS (win 51%: po 4.6 if W / 0.4 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=3059), 1W 0% (n=10592), 2W 0% (n=14200), 3W 1% (n=9013), 4W 23% (n=2789), 5W 78% (n=347)
Outside help: W15: CLE@NYG root CLE (3) | W18: PHI@NYG root PHI (3)

### NYJ (4-8) — LONGSHOT 1.4% playoffs, 0.0% division
Own games: W14 DEN@NYJ (win 45%: po 2.9 if W / 0.1 if L, **MUST-WIN**); W15 NYJ@ARI (win 68%: po 1.9 if W / 0.2 if L, **MUST-WIN**); W16 NE@NYJ (win 59%: po 2.3 if W / 0.0 if L, **MUST-WIN**); W17 MIN@NYJ (win 43%: po 2.8 if W / 0.3 if L, **MUST-WIN**); W18 NYJ@BUF (win 19%: po 5.8 if W / 0.3 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=1327), 1W 0% (n=7251), 2W 0% (n=14011), 3W 0% (n=12113), 4W 5% (n=4700), 5W 55% (n=598)
Outside help: 

### BAL (4-8) — LONGSHOT 1.0% playoffs, 0.0% division
Own games: W14 TB@BAL (win 52%: po 1.8 if W / 0.1 if L, **MUST-WIN**); W15 BAL@PIT (win 39%: po 2.6 if W / 0.0 if L, **MUST-WIN**); W16 CLE@BAL (win 55%: po 1.8 if W / 0.0 if L, **MUST-WIN**); W17 BAL@CIN (win 22%: po 3.7 if W / 0.2 if L, **MUST-WIN**); W18 PIT@BAL (win 48%: po 2.1 if W / 0.0 if L, **MUST-WIN**)
Playoff % by remaining wins: 0W 0% (n=2212), 1W 0% (n=8933), 2W 0% (n=13992), 3W 0% (n=10570), 4W 3% (n=3816), 5W 58% (n=477)
Outside help: 

