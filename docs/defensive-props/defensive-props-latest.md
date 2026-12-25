# Defensive props research — 2026 through Week 15

Generated 2026-12-24T05:46:50.359Z. Source: ESPN game summaries (224 completed games). Tackles+assists = ESPN "TOT". Players listed need 3+ games.

## How to read this
- **Hit rate N+** = share of games the player reached N or more tackles+assists. Compare with the prop price's implied probability.
- **Opp group factor** = how many T+A this week's opponent offense gives to that position group vs. league average (1.20 = 20% more).
- **Crew factor** = home scorer's assist-crediting tendency, applied to the assist share of the player's average. Assists are the noisiest part of a T+A line.
- **Proj** = season average − 0.3 (defenders regress about that much week to week), plus a vacated-tackle bump when a 6+ T+A teammate in the unit is out (LB→LB +1.4, S→S +1.6, LB→S +0.4). Opponent and crew factors are shown for reference only: the backtests found they added error.
- **Compare book lines to the average, not the median.** Walk-forward over Weeks 3–7: a line 1 tackle under the average went over 63% of the time; 1 over, 31%. When the average sits 0.5+ above the median, a median-based line went over 69%.
- **↑role** = snap share jumped to 80%+ last game (25+ pts over his season share). Projection blends the season average with T+A per snap × new share × 63 plays, in place of the vacated bump.
- **Hit %** columns are calibrated (0.10 + 0.67 × raw season rate), because raw rates ran hot at the top and cold at the bottom in the backtest.
- **Line rule of thumb:** a book line half a tackle under the player's median went over 49% of the time — season form alone is not an edge. Edges come from opponent snap volume (more opponent plays = more tackles) and vacated tackles.

## Week 16 matchup sheet (top 60 by projection)

Gated on the ESPN roster (2026-12-24T00:35:16.353967+00:00) and player availability (2026-12-24T00:35:16.812Z): OUT/IR/PUP/Suspended/Doubtful and players no longer on the active roster are removed (111 removed). Questionable players are marked Q; players now on a new team are marked *. This is a research screen, not the strict pre-publication roster gate.

| Game | Player | Pos | Avg | L3 | Med | Opp× | Crew× | Proj | Cal 4+ | Cal 5+ | Cal 6+ | Cal 7+ | Cal 8+ | Sack% | Vacated by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BUF @ DEN | Alex Singleton (DEN) Q | LB | 11.07 | 8 | 12 | 1.07 | 0.98 | **10.8** | 77% | 77% | 72% | 63% | 63% | 29% |  |
| TEN @ LV | Nakobe Dean (LV) | LB | 10.57 | 9.67 | 11 | 0.94 | 1.01 | **10.3** | 77% | 77% | 72% | 68% | 68% | 21% |  |
| TEN @ LV | Anthony Hill Jr. (TEN) | LB | 10.15 | 11 | 10 | 1.09 | 1.01 | **9.9** | 77% | 77% | 72% | 67% | 67% | 8% |  |
| TB @ ATL | Josiah Trotter (TB) | LB | 10 | 10 | 10 | 1 | 1 | **9.7** | 77% | 77% | 77% | 72% | 62% | 23% |  |
| SF @ KC | Nick Bolton (KC) | LB | 9.93 | 10.33 | 11 | 1.08 | 1.05 | **9.6** | 77% | 72% | 68% | 68% | 68% | 7% |  |
| LAC @ MIA | Jacob Rodriguez (MIA) | LB | 9.71 | 11 | 10 | 0.97 | 1.06 | **9.4** | 72% | 68% | 68% | 63% | 63% | 14% |  |
| HOU @ PHI | Jeremiah Trotter Jr. (PHI) | LB | 8.64 | 10.33 | 10 | 1.08 | 0.97 | **9.1** | 59% | 59% | 53% | 47% | 47% | 18% | Zack Baun (LB 8.13, played 55% of his games) |
| WAS @ MIN | Blake Cashman (MIN) | LB | 9.36 | 9 | 9 | 1 | 0.97 | **9.1** | 77% | 77% | 77% | 77% | 71% | 45% |  |
| LAR @ SEA | Ernest Jones IV (SEA) | LB | 9.21 | 7 | 9 | 1.06 | 0.98 | **8.9** | 77% | 77% | 77% | 72% | 63% | 21% |  |
| CAR @ PIT | Payton Wilson (PIT) | LB | 9.21 | 10 | 8.5 | 0.97 | 1.06 | **8.9** | 72% | 72% | 72% | 58% | 53% | 7% |  |
| NYG @ DET | Arvell Reese (NYG) | LB | 8.57 | 8.33 | 7.5 | 1.08 | 0.97 | **8.9** | 77% | 77% | 72% | 68% | 44% | 21% | Tremaine Edmunds (LB 8.33, played 43% of his games) |
| HOU @ PHI | Jihaad Campbell (PHI) | LB | 8.17 | 11.33 | 9 | 1.08 | 0.97 | **8.6** | 72% | 72% | 60% | 60% | 55% | 17% | Zack Baun (LB 8.13, played 50% of his games) |
| LAC @ MIA | Jordyn Brooks (MIA) | LB | 8.86 | 8.67 | 9 | 0.97 | 1.06 | **8.6** | 72% | 72% | 72% | 68% | 68% | 7% |  |
| CIN @ IND | Akeem Davis-Gaither (IND) Q | LB | 8.13 | 7 | 7.5 | 0.99 | 1.03 | **8.5** | 77% | 77% | 69% | 69% | 44% | 0% | CJ Allen (LB 6.6, played 50% of his games) |
| SF @ KC | Drue Tranquill (KC) | LB | 8.57 | 9.67 | 8 | 1.08 | 1.05 | **8.3** | 77% | 77% | 72% | 72% | 48% | 7% |  |
| SF @ KC | Fred Warner (SF) | LB | 8.57 | 5.33 | 8 | 0.99 | 1.05 | **8.3** | 72% | 72% | 63% | 58% | 48% | 7% |  |
| NE @ NYJ | Jamien Sherwood (NYJ) | LB | 8.43 | 7.33 | 8.5 | 1.04 | 1.06 | **8.1** | 77% | 68% | 63% | 53% | 53% | 0% |  |
| GB @ CHI | Isaiah McDuffie (GB) ↑role | LB | 5.79 | 3 | 5 | 1.03 | 0.99 | **8** | 58% | 48% | 39% | 34% | 34% | 14% | Edgerrin Cooper (LB 7.5, played 29% of his games) |
| CLE @ BAL | Quincy Williams (CLE) Q | LB | 7 | 7.67 | 6.5 | 0.98 | 0.98 | **7.9** | 72% | 58% | 53% | 44% | 39% | 14% | Carson Schwesinger (LB 10, played 86% of his games) |
| CLE @ BAL | Roquan Smith (BAL) | LB | 8.07 | 7.33 | 8 | 1 | 0.98 | **7.8** | 77% | 72% | 68% | 63% | 63% | 21% |  |
| GB @ CHI | Evan Williams (GB) | S | 7.93 | 6 | 8.5 | 1.17 | 0.99 | **7.7** | 72% | 72% | 63% | 58% | 48% | 7% | Edgerrin Cooper (LB 7.5, played 29% of his games) |
| NE @ NYJ | Christian Elliss (NE) | LB | 8 | 10 | 8 | 1.08 | 1.06 | **7.7** | 72% | 68% | 63% | 53% | 44% | 14% |  |
| CIN @ IND | Barrett Carter (CIN) | LB | 7.86 | 7 | 8 | 0.98 | 1.04 | **7.6** | 77% | 77% | 68% | 53% | 48% | 14% |  |
| ARI @ NO | Budda Baker (ARI) | S | 7.07 | 8.33 | 6 | 0.91 | 0.97 | **7.6** | 68% | 63% | 53% | 39% | 34% | 29% | Andrew Wingard (S 7.57, played 50% of his games) |
| NE @ NYJ | Dane Belton (NYJ) | S | 7.86 | 7.33 | 7.5 | 0.87 | 1.06 | **7.6** | 72% | 72% | 72% | 58% | 44% | 7% |  |
| TEN @ LV | Quay Walker (LV) | LB | 7.79 | 6 | 7.5 | 0.94 | 1.01 | **7.5** | 77% | 68% | 68% | 53% | 44% | 21% |  |
| TB @ ATL | Kendal Daniels (ATL) Q ↑role | LB | 6.79 | 6.67 | 6.5 | 1.1 | 1 | **7.3** | 63% | 48% | 48% | 44% | 39% | 14% |  |
| JAX @ DAL | Foyesade Oluokun (JAX) | LB | 7.57 | 7.33 | 7 | 0.97 | 0.98 | **7.3** | 77% | 72% | 72% | 68% | 39% | 14% |  |
| GB @ CHI | Zaire Franklin (GB) | LB | 6.89 | 7 | 7 | 1.03 | 0.99 | **7.2** | 70% | 62% | 62% | 55% | 39% | 0% | Edgerrin Cooper (LB 7.5, played 44% of his games) |
| CIN @ IND | Bryce Boettcher (IND) | LB | 6.5 | 9.33 | 6.5 | 0.99 | 1.04 | **7.2** | 66% | 60% | 49% | 44% | 32% | 0% | CJ Allen (LB 6.6, played 75% of his games) |
| CIN @ IND | Demetrius Knight Jr. (CIN) | LB | 7.54 | 6.67 | 8 | 0.98 | 1.04 | **7.2** | 77% | 77% | 72% | 56% | 46% | 0% |  |
| CAR @ PIT | Patrick Queen (PIT) | LB | 7.5 | 7.33 | 7.5 | 0.97 | 1.07 | **7.2** | 68% | 58% | 48% | 48% | 44% | 21% |  |
| SF @ KC | Dre Greenlaw (SF) | LB | 7.5 | 6 | 8 | 0.99 | 1.05 | **7.2** | 66% | 66% | 66% | 55% | 49% | 8% |  |
| HOU @ PHI | Reed Blankenship (HOU) | S | 7 | 7.33 | 7 | 1 | 0.97 | **7.1** | 72% | 66% | 49% | 49% | 38% | 0% | Azeez Al-Shaair (LB 9.71, played 42% of his games); Henry To'oTo'o (LB 6.5, played 67% of his games) |
| NYG @ DET | Micah McFadden (NYG) | LB | 7 | 8.67 | 9 | 1.08 | 0.96 | **7.1** | 59% | 59% | 59% | 59% | 53% | 18% | Tremaine Edmunds (LB 8.33, played 27% of his games) |
| ARI @ NO | Kaden Elliss (NO) Q | LB | 7.27 | 4.33 | 6 | 1.09 | 0.97 | **7** | 71% | 65% | 59% | 34% | 34% | 27% |  |
| CLE @ BAL | Kyle Hamilton (BAL) Q | S | 7.29 | 8 | 7 | 1.06 | 0.99 | **7** | 72% | 68% | 63% | 58% | 34% | 0% |  |
| ARI @ NO | Pete Werner (NO) Q | LB | 7.17 | 5.33 | 6.5 | 1.09 | 0.97 | **6.9** | 72% | 66% | 49% | 44% | 38% | 17% |  |
| NE @ NYJ | Minkah Fitzpatrick (NYJ) | S | 7.18 | 6 | 8 | 0.87 | 1.05 | **6.9** | 65% | 65% | 53% | 47% | 47% | 9% |  |
| LAR @ SEA | Nate Landman (LAR) | LB | 7.08 | 6.67 | 7 | 1.06 | 0.98 | **6.8** | 67% | 67% | 52% | 52% | 41% | 0% |  |
| ARI @ NO | Jack Gibbens (ARI) | LB | 7.14 | 8 | 7 | 1.01 | 0.97 | **6.8** | 68% | 58% | 58% | 53% | 39% | 7% |  |
| ARI @ NO | Mack Wilson Sr. (ARI) | LB | 7.07 | 6.67 | 7 | 1.01 | 0.97 | **6.8** | 72% | 72% | 68% | 53% | 39% | 0% |  |
| HOU @ PHI | Jake Hansen (HOU) | LB | 5.18 | 6 | 5 | 0.86 | 0.96 | **6.7** | 47% | 47% | 34% | 28% | 22% | 9% | Azeez Al-Shaair (LB 9.71, played 64% of his games); Henry To'oTo'o (LB 6.5, played 64% of his games) |
| CAR @ PIT | Devin Lloyd (CAR) Q | LB | 7 | 5.67 | 7.5 | 0.97 | 1.05 | **6.7** | 72% | 55% | 55% | 49% | 44% | 25% |  |
| GB @ CHI | Dillon Thieneman (CHI) Q | S | 6.93 | 8.67 | 7 | 0.92 | 0.99 | **6.6** | 72% | 72% | 58% | 53% | 29% | 21% |  |
| CLE @ BAL | Trenton Simpson (BAL) | LB | 6.86 | 7 | 7 | 1 | 0.98 | **6.6** | 77% | 68% | 68% | 48% | 34% | 14% |  |
| JAX @ DAL | Caleb Downs (DAL) | S | 6.86 | 7.67 | 7 | 0.8 | 0.98 | **6.6** | 68% | 53% | 48% | 48% | 34% | 14% |  |
| LAR @ SEA | Quentin Lake (LAR) | S | 6.79 | 8.67 | 7 | 0.98 | 0.98 | **6.5** | 72% | 63% | 63% | 48% | 24% | 7% |  |
| LAC @ MIA | Daiyan Henley (LAC) Q | LB | 6.78 | 8.67 | 6 | 0.82 | 1.06 | **6.5** | 70% | 62% | 48% | 39% | 39% | 11% |  |
| TEN @ LV | Cedric Gray (TEN) | LB | 6.77 | 8.33 | 7 | 1.09 | 1 | **6.5** | 72% | 67% | 56% | 52% | 35% | 8% |  |
| BUF @ DEN | Terrel Bernard (BUF) | LB | 6.71 | 7 | 6.5 | 0.98 | 0.98 | **6.4** | 72% | 68% | 58% | 44% | 29% | 0% |  |
| BUF @ DEN | Dorian Williams (BUF) | LB | 6.69 | 7.33 | 7 | 0.98 | 0.98 | **6.4** | 67% | 62% | 56% | 52% | 41% | 8% |  |
| TEN @ LV | Kevin Winston Jr. (TEN) | S | 6.67 | 4.33 | 6 | 1.02 | 1 | **6.4** | 77% | 55% | 44% | 44% | 32% | 0% |  |
| HOU @ PHI | M.J. Stewart (HOU) | S | 6 | 5.33 | 4 | 1 | 0.97 | **6.3** | 44% | 44% | 32% | 32% | 32% | 33% | Azeez Al-Shaair (LB 9.71, played 50% of his games); Henry To'oTo'o (LB 6.5, played 100% of his games) |
| NE @ NYJ | Robert Spillane (NE) | LB | 6.57 | 9.33 | 6 | 1.08 | 1.06 | **6.3** | 77% | 68% | 53% | 39% | 29% | 7% |  |
| TEN @ LV | Tony Adams (TEN) ↑role | S | 4.82 | 4 | 4 | 1.02 | 1 | **6.3** | 47% | 40% | 40% | 28% | 22% | 9% |  |
| BUF @ DEN | Brandon Jones (DEN) | S | 6.5 | 6.33 | 5 | 1.11 | 0.98 | **6.2** | 72% | 55% | 38% | 38% | 38% | 0% |  |
| TB @ ATL | Tykee Smith (TB) | S | 6.5 | 8.67 | 6.5 | 1.07 | 1 | **6.2** | 72% | 63% | 53% | 44% | 29% | 7% |  |
| NE @ NYJ | Demario Davis (NYJ) | LB | 6.5 | 5.67 | 6.5 | 1.04 | 1.05 | **6.2** | 72% | 63% | 53% | 44% | 29% | 21% |  |
| TEN @ LV | Jeremy Chinn (LV) Q | S | 6.5 | 4 | 7 | 1.01 | 1 | **6.2** | 72% | 63% | 53% | 53% | 29% | 7% |  |

## Priced defensive offers (0 matched)

No saved defensive boards for this week yet. Capture: `npm run props:dkp:defense` (DK) and drop BetOnline parlay-builder text into `data/intake-drop/beo-sgp/`, then `npm run props:defense:boards`.

## Offenses: tackle environment they create

League avg offensive plays 62.1. Group factors vs. league.

| Offense | G | Plays | Plays× | Rush share | LB× | S× | CB× | EDGE× | DL× |
|---|---|---|---|---|---|---|---|---|---|
| CHI | 14 | 67.7 | 1.09 | 48% | 1.03 | 1.17 | 1.02 | null | 1.1 |
| LAR | 14 | 65.9 | 1.06 | 46% | 1.06 | 1.14 | 1.11 | null | 1.01 |
| NO | 14 | 65.7 | 1.06 | 41% | 1.01 | 0.91 | 1.3 | null | 0.94 |
| CAR | 14 | 65.2 | 1.05 | 42% | 0.97 | 1.04 | 1.06 | null | 1.14 |
| DET | 14 | 64.4 | 1.04 | 48% | 1.08 | 1 | 1.05 | null | 0.98 |
| TB | 14 | 64.4 | 1.04 | 50% | 1.1 | 1.01 | 1.15 | null | 0.97 |
| HOU | 14 | 64.1 | 1.03 | 39% | 1.08 | 1.06 | 1.03 | null | 0.92 |
| ARI | 14 | 63.7 | 1.03 | 42% | 1.09 | 1.01 | 1.1 | null | 0.94 |
| DAL | 14 | 64.1 | 1.03 | 43% | 0.97 | 1.03 | 1.11 | null | 0.96 |
| BUF | 14 | 63.5 | 1.02 | 52% | 1.07 | 1.11 | 0.92 | null | 1 |
| NYG | 14 | 63.1 | 1.02 | 47% | 1.01 | 0.99 | 0.9 | null | 1.09 |
| IND | 14 | 62.7 | 1.01 | 48% | 0.98 | 1.01 | 0.91 | null | 1.19 |
| LV | 14 | 62.6 | 1.01 | 43% | 1.09 | 1.02 | 0.98 | null | 0.9 |
| PIT | 14 | 62.1 | 1 | 42% | 0.97 | 1.08 | 1 | null | 1.06 |
| KC | 14 | 62 | 1 | 45% | 0.99 | 1.02 | 1.01 | null | 1.01 |
| NE | 14 | 61.5 | 0.99 | 48% | 1.04 | 0.87 | 0.94 | null | 1.08 |
| JAX | 14 | 61.6 | 0.99 | 49% | 0.93 | 0.8 | 1.26 | null | 0.96 |
| CLE | 14 | 61.7 | 0.99 | 46% | 1 | 1.06 | 0.92 | null | 1.15 |
| CIN | 14 | 61.4 | 0.99 | 38% | 0.99 | 1.04 | 1.05 | null | 0.93 |
| SF | 14 | 60.8 | 0.98 | 49% | 1.08 | 1.12 | 0.92 | null | 0.86 |
| LAC | 14 | 60.7 | 0.98 | 48% | 0.97 | 1.01 | 1.03 | null | 0.89 |
| MIN | 14 | 61.1 | 0.98 | 45% | 0.9 | 0.91 | 0.98 | null | 1.09 |
| GB | 14 | 60.8 | 0.98 | 39% | 0.84 | 0.92 | 0.97 | null | 0.83 |
| DEN | 14 | 61 | 0.98 | 44% | 0.98 | 0.75 | 1.07 | null | 0.85 |
| SEA | 14 | 60.4 | 0.97 | 51% | 1.06 | 0.98 | 0.93 | null | 1.04 |
| ATL | 14 | 60.4 | 0.97 | 46% | 1 | 1.07 | 0.9 | null | 0.92 |
| TEN | 14 | 60.4 | 0.97 | 44% | 0.94 | 1.01 | 0.91 | null | 0.98 |
| NYJ | 14 | 60.5 | 0.97 | 48% | 1.08 | 1.05 | 1.03 | null | 1.02 |
| WSH | 14 | 60.4 | 0.97 | 47% | 1.01 | 0.88 | 0.88 | null | 1.07 |
| BAL | 14 | 59.9 | 0.96 | 47% | 0.98 | 1.01 | 0.82 | null | 1.12 |
| PHI | 14 | 57.7 | 0.93 | 42% | 0.86 | 1 | 0.89 | null | 0.75 |
| MIA | 14 | 56.7 | 0.91 | 47% | 0.82 | 0.94 | 0.84 | null | 1.25 |

## Home stat crews: assist crediting

League assist rate 46% of all T+A.

| Home team | Home G | Assist rate | vs league | T+A per game (both teams) |
|---|---|---|---|---|
| PIT | 7 | 51% | 1.12 | 138.1 |
| NYJ | 6 | 51% | 1.11 | 140.8 |
| MIA | 6 | 51% | 1.11 | 138 |
| KC | 6 | 50% | 1.1 | 146.3 |
| HOU | 7 | 50% | 1.09 | 145.7 |
| IND | 6 | 49% | 1.07 | 137.7 |
| SF | 8 | 49% | 1.07 | 135.5 |
| ARI | 7 | 49% | 1.07 | 141.4 |
| CLE | 7 | 48% | 1.04 | 137.1 |
| NE | 6 | 47% | 1.03 | 138 |
| JAX | 7 | 47% | 1.02 | 134 |
| WSH | 8 | 47% | 1.02 | 144.1 |
| CAR | 7 | 46% | 1.01 | 141.7 |
| LV | 7 | 46% | 1.01 | 137.9 |
| BUF | 7 | 46% | 1.01 | 135 |
| ATL | 7 | 46% | 1.01 | 141 |
| LAR | 8 | 46% | 1 | 137.8 |
| CHI | 7 | 45% | 0.98 | 133.3 |
| TEN | 7 | 44% | 0.97 | 136.4 |
| TB | 8 | 44% | 0.97 | 139.5 |
| SEA | 8 | 44% | 0.96 | 133.9 |
| NYG | 8 | 44% | 0.96 | 135.8 |
| BAL | 6 | 44% | 0.96 | 134 |
| DEN | 6 | 44% | 0.96 | 133.2 |
| DAL | 7 | 43% | 0.95 | 143.7 |
| NO | 7 | 43% | 0.95 | 142.3 |
| MIN | 7 | 43% | 0.94 | 131.6 |
| LAC | 7 | 42% | 0.93 | 136 |
| PHI | 8 | 43% | 0.93 | 133.9 |
| DET | 8 | 42% | 0.92 | 138.1 |
| CIN | 6 | 41% | 0.89 | 135.8 |
| GB | 7 | 40% | 0.87 | 133.1 |

## Season leaders (avg T+A, 3+ games)

| Player | Team | Pos | G | Avg | Med | L3 | Solo | Ast | Share | T+A/60 opp plays | Log |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Alex Singleton | DEN | LB | 14 | 11.07 | 12 | 8 | 4.79 | 6.29 | 15% | 10.29 | 16, 9, 8, 14, 8, 13, 19, 14, 6, 11, 13, 6, 13, 5 |
| Nakobe Dean | LV | LB | 14 | 10.57 | 11 | 9.67 | 5.29 | 5.29 | 16% | 10.02 | 6, 9, 12, 5, 12, 12, 12, 12, 19, 8, 12, 10, 10, 9 |
| Anthony Hill Jr. | TEN | LB | 13 | 10.15 | 10 | 11 | 4.85 | 5.31 | 14% | 9.68 | 16, 10, 8, 8, 5, 9, 12, 14, 6, 11, 12, 12, 9 |
| Carson Schwesinger | CLE | LB | 12 | 10 | 10 | 10.33 | 4.75 | 5.25 | 14% | 9.71 | 10, 10, 6, 9, 8, 13, 8, 10, 15, 13, 14, 4 |
| Josiah Trotter | TB | LB | 13 | 10 | 10 | 10 | 5.31 | 4.69 | 16% | 10.28 | 11, 13, 9, 7, 12, 10, 6, 8, 14, 10, 9, 7, 14 |
| Nick Bolton | KC | LB | 14 | 9.93 | 11 | 10.33 | 4.86 | 5.07 | 14% | 9.44 | 4, 13, 11, 9, 11, 11, 9, 12, 9, 5, 14, 11, 9, 11 |
| Azeez Al-Shaair | HOU | LB | 7 | 9.71 | 10 | 8.67 | 3.71 | 6 | 14% | 9.35 | 8, 12, 11, 11, 7, 9, 10 |
| Jacob Rodriguez | MIA | LB | 14 | 9.71 | 10 | 11 | 4.79 | 4.93 | 14% | 9.31 | 14, 8, 6, 18, 11, 4, 8, 10, 1, 13, 10, 11, 8, 14 |
| Blake Cashman | MIN | LB | 11 | 9.36 | 9 | 9 | 5 | 4.36 | 14% | 9.73 | 7, 10, 8, 8, 9, 12, 10, 12, 9, 8, 10 |
| Sonny Styles | WSH | LB | 14 | 9.29 | 8 | 13.67 | 4.21 | 5.07 | 12% | 8.17 | 4, 3, 5, 8, 13, 13, 8, 13, 13, 5, 4, 13, 8, 20 |
| Ernest Jones IV | SEA | LB | 14 | 9.21 | 9 | 7 | 4.5 | 4.71 | 14% | 9.3 | 13, 8, 8, 12, 9, 9, 9, 13, 7, 10, 10, 7, 8, 6 |
| Payton Wilson | PIT | LB | 14 | 9.21 | 8.5 | 10 | 4.57 | 4.64 | 13% | 8.91 | 13, 6, 6, 9, 10, 11, 6, 8, 19, 3, 8, 12, 7, 11 |
| Jordyn Brooks | MIA | LB | 14 | 8.86 | 9 | 8.67 | 4.07 | 4.79 | 13% | 8.77 | 9, 3, 10, 13, 8, 9, 11, 12, 9, 8, 6, 8, 9, 9 |
| Jeremiah Trotter Jr. | PHI | LB | 11 | 8.64 | 10 | 10.33 | 5.55 | 3.09 | 13% | 7.96 | 2, 2, 15, 6, 5, 10, 11, 13, 12, 3, 16 |
| Fred Warner | SF | LB | 14 | 8.57 | 8 | 5.33 | 4.14 | 4.43 | 12% | 8.16 | 11, 5, 17, 7, 10, 8, 13, 5, 11, 8, 9, 6, 7, 3 |
| Arvell Reese | NYG | LB | 14 | 8.57 | 7.5 | 8.33 | 4.93 | 3.64 | 13% | 8.55 | 5, 7, 13, 9, 9, 6, 7, 12, 13, 7, 7, 8, 10, 7 |
| Drue Tranquill | KC | LB | 14 | 8.57 | 8 | 9.67 | 4.43 | 4.14 | 12% | 8.3 | 7, 8, 7, 7, 7, 12, 5, 13, 9, 8, 8, 11, 11, 7 |
| Jamien Sherwood | NYJ | LB | 14 | 8.43 | 8.5 | 7.33 | 3.93 | 4.5 | 12% | 8.04 | 4, 6, 8, 13, 4, 11, 8, 14, 9, 9, 10, 5, 6, 11 |
| Tremaine Edmunds | NYG | LB | 6 | 8.33 | 9 | 9 | 5.33 | 3 | 13% | 8.38 | 8, 5, 10, 9, 9, 9 |
| Jihaad Campbell | PHI | LB | 12 | 8.17 | 9 | 11.33 | 4.08 | 4.08 | 11% | 7.37 | 9, 10, 9, 9, 5, 5, 2, 7, 8, 12, 13, 9 |
| Jack Campbell | DET | LB | 7 | 8.14 | 7 | 8.33 | 4.14 | 4 | 12% | 7.13 | 7, 6, 6, 13, 11, 11, 3 |
| Akeem Davis-Gaither | IND | LB | 8 | 8.13 | 7.5 | 7 | 4.13 | 4 | 12% | 8.41 | 8, 14, 7, 8, 7, 9, 7, 5 |
| Zack Baun | PHI | LB | 8 | 8.13 | 8 | 7.67 | 4.25 | 3.88 | 12% | 7.51 | 12, 4, 9, 11, 6, 9, 7, 7 |
| Roquan Smith | BAL | LB | 14 | 8.07 | 8 | 7.33 | 3.07 | 5 | 11% | 7.65 | 11, 8, 9, 6, 8, 5, 8, 11, 8, 8, 9, 9, 4, 9 |
| Christian Elliss | NE | LB | 14 | 8 | 8 | 10 | 4 | 4 | 12% | 7.76 | 4, 12, 3, 6, 7, 6, 13, 9, 5, 10, 7, 12, 9, 9 |
| Frankie Luvu | WSH | LB | 12 | 8 | 7.5 | 8 | 3.08 | 4.92 | 11% | 7.1 | 4, 5, 9, 8, 8, 15, 6, 12, 5, 5, 7, 12 |
| Evan Williams | GB | S | 14 | 7.93 | 8.5 | 6 | 4.86 | 3.07 | 11% | 7.21 | 7, 10, 10, 7, 12, 6, 9, 10, 5, 8, 9, 11, 5, 2 |
| Dane Belton | NYJ | S | 14 | 7.86 | 7.5 | 7.33 | 3.57 | 4.29 | 11% | 7.39 | 3, 6, 7, 14, 8, 9, 9, 12, 8, 6, 6, 7, 7, 8 |
| Barrett Carter | CIN | LB | 14 | 7.86 | 8 | 7 | 3.29 | 4.57 | 12% | 7.78 | 8, 5, 6, 11, 11, 9, 8, 10, 6, 10, 5, 7, 6, 8 |
| Quay Walker | LV | LB | 14 | 7.79 | 7.5 | 6 | 3.36 | 4.43 | 11% | 7.43 | 6, 10, 8, 6, 4, 6, 12, 9, 11, 8, 11, 7, 4, 7 |
| Jeremy Reaves | WSH | S | 14 | 7.71 | 7 | 11.33 | 4.36 | 3.36 | 10% | 6.96 | 5, 7, 7, 8, 7, 6, 7, 6, 9, 7, 5, 13, 13, 8 |
| Foyesade Oluokun | JAX | LB | 14 | 7.57 | 7 | 7.33 | 4.43 | 3.14 | 12% | 7.63 | 4, 7, 6, 7, 10, 8, 9, 7, 10, 9, 7, 7, 8, 7 |
| Andrew Wingard | ARI | S | 7 | 7.57 | 8 | 10 | 3.57 | 4 | 10% | 7.34 | 4, 8, 10, 1, 7, 12, 11 |
| Demetrius Knight Jr. | CIN | LB | 13 | 7.54 | 8 | 6.67 | 3.69 | 3.85 | 11% | 7.27 | 7, 12, 9, 6, 8, 8, 5, 8, 8, 7, 6, 6, 8 |
| Dre Greenlaw | SF | LB | 12 | 7.5 | 8 | 6 | 3.58 | 3.92 | 11% | 7.35 | 6, 8, 8, 12, 3, 12, 8, 8, 7, 9, 3, 6 |
| Patrick Queen | PIT | LB | 14 | 7.5 | 7.5 | 7.33 | 3 | 4.5 | 11% | 7.36 | 8, 2, 13, 5, 7, 3, 10, 12, 14, 4, 5, 4, 9, 9 |
| Edgerrin Cooper | GB | LB | 4 | 7.5 | 7.5 | 7.67 | 4.5 | 3 | 10% | 6.96 | 7, 8, 6, 9 |
| Kyle Hamilton | BAL | S | 14 | 7.29 | 7 | 8 | 4.86 | 2.43 | 10% | 6.79 | 5, 13, 8, 7, 6, 7, 4, 7, 3, 10, 8, 7, 10, 7 |
| Kaden Elliss | NO | LB | 11 | 7.27 | 6 | 4.33 | 3.55 | 3.73 | 10% | 6.8 | 9, 6, 9, 6, 11, 15, 5, 6, 4, 6, 3 |
| Minkah Fitzpatrick | NYJ | S | 11 | 7.18 | 8 | 6 | 3.64 | 3.55 | 9% | 6.42 | 16, 5, 5, 10, 9, 8, 2, 6, 8, 2, 8 |
| Pete Werner | NO | LB | 12 | 7.17 | 6.5 | 5.33 | 3.08 | 4.08 | 10% | 6.64 | 7, 11, 3, 4, 10, 11, 8, 11, 5, 5, 5, 6 |
| Jack Gibbens | ARI | LB | 14 | 7.14 | 7 | 8 | 3.21 | 3.93 | 10% | 6.99 | 7, 9, 8, 8, 3, 7, 7, 11, 4, 2, 10, 4, 6, 14 |
| Nate Landman | LAR | LB | 13 | 7.08 | 7 | 6.67 | 4 | 3.08 | 11% | 7.28 | 8, 7, 3, 10, 13, 10, 8, 7, 1, 5, 5, 10, 5 |
| Mack Wilson Sr. | ARI | LB | 14 | 7.07 | 7 | 6.67 | 3.29 | 3.79 | 10% | 6.85 | 6, 9, 6, 7, 7, 9, 3, 8, 6, 10, 8, 5, 7, 8 |
| Budda Baker | ARI | S | 14 | 7.07 | 6 | 8.33 | 3.21 | 3.86 | 10% | 6.77 | 5, 11, 4, 5, 11, 6, 2, 7, 11, 6, 6, 11, 3, 11 |
| Reed Blankenship | HOU | S | 12 | 7 | 7 | 7.33 | 3.83 | 3.17 | 10% | 6.86 | 7, 5, 9, 11, 8, 5, 2, 4, 11, 5, 10, 7 |
| Devin Lloyd | CAR | LB | 12 | 7 | 7.5 | 5.67 | 4 | 3 | 10% | 6.36 | 13, 9, 9, 4, 4, 7, 8, 9, 4, 6, 8, 3 |
| Quincy Williams | CLE | LB | 14 | 7 | 6.5 | 7.67 | 4.07 | 2.93 | 10% | 6.65 | 4, 6, 9, 4, 11, 6, 10, 5, 7, 9, 4, 13, 1, 9 |
| Micah McFadden | NYG | LB | 11 | 7 | 9 | 8.67 | 3.82 | 3.18 | 10% | 6.99 | 1, 2, 1, 10, 9, 10, 7, 11, 9, 8, 9 |
| Dillon Thieneman | CHI | S | 14 | 6.93 | 7 | 8.67 | 4 | 2.93 | 11% | 7.36 | 10, 7, 6, 7, 7, 2, 8, 5, 5, 7, 7, 10, 11, 5 |
