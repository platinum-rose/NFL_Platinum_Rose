# Defensive props research — 2026 through Week 9

Generated 2026-11-15T15:18:52.962Z. Source: ESPN game summaries (136 completed games). Tackles+assists = ESPN "TOT". Players listed need 3+ games.

## How to read this
- **Hit rate N+** = share of games the player reached N or more tackles+assists. Compare with the prop price's implied probability.
- **Opp group factor** = how many T+A this week's opponent offense gives to that position group vs. league average (1.20 = 20% more).
- **Crew factor** = home scorer's assist-crediting tendency, applied to the assist share of the player's average. Assists are the noisiest part of a T+A line.
- **Proj** = season average − 0.3 (defenders regress about that much week to week), plus a vacated-tackle bump when a 6+ T+A teammate in the unit is out (LB→LB +1.4, S→S +1.6, LB→S +0.4). Opponent and crew factors are shown for reference only: the backtests found they added error.
- **Compare book lines to the average, not the median.** Walk-forward over Weeks 3–7: a line 1 tackle under the average went over 63% of the time; 1 over, 31%. When the average sits 0.5+ above the median, a median-based line went over 69%.
- **↑role** = snap share jumped to 80%+ last game (25+ pts over his season share). Projection blends the season average with T+A per snap × new share × 63 plays, in place of the vacated bump.
- **Hit %** columns are calibrated (0.10 + 0.67 × raw season rate), because raw rates ran hot at the top and cold at the bottom in the backtest.
- **Line rule of thumb:** a book line half a tackle under the player's median went over 49% of the time — season form alone is not an edge. Edges come from opponent snap volume (more opponent plays = more tackles) and vacated tackles.

## Week 10 matchup sheet (top 60 by projection)

Gated on the ESPN roster (2026-11-15T03:45:35.932834+00:00) and player availability (2026-11-14T23:30:02.026Z): OUT/IR/PUP/Suspended/Doubtful and players no longer on the active roster are removed (73 removed). Questionable players are marked Q; players now on a new team are marked *. This is a research screen, not the strict pre-publication roster gate.

| Game | Player | Pos | Avg | L3 | Med | Opp× | Crew× | Proj | Cal 4+ | Cal 5+ | Cal 6+ | Cal 7+ | Cal 8+ | Sack% | Vacated by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEA @ LV | Nakobe Dean (LV) | LB | 11 | 14.33 | 12 | 1.06 | 1.07 | **10.7** | 77% | 77% | 70% | 62% | 62% | 22% |  |
| KC @ ATL | Nick Bolton (KC) | LB | 10 | 10.67 | 11 | 1 | 1.01 | **9.7** | 77% | 69% | 69% | 69% | 69% | 0% |  |
| HOU @ CLE | Carson Schwesinger (CLE) | LB | 9.89 | 11 | 10 | 0.98 | 0.99 | **9.6** | 77% | 77% | 77% | 70% | 70% | 22% |  |
| MIA @ IND | Jacob Rodriguez (MIA) | LB | 9.88 | 7.33 | 9 | 0.95 | 1.02 | **9.6** | 77% | 69% | 69% | 60% | 60% | 13% |  |
| SEA @ LV | Ernest Jones IV (SEA) | LB | 9.78 | 9.67 | 9 | 1.02 | 1.06 | **9.5** | 77% | 77% | 77% | 77% | 70% | 33% |  |
| WAS @ NYG | Arvell Reese (NYG) | LB | 8.5 | 8.33 | 8 | 1 | 0.97 | **9.2** | 77% | 77% | 69% | 60% | 44% | 38% | Tremaine Edmunds (LB 8.33, played 75% of his games) |
| SF @ DAL | Fred Warner (SF) | LB | 9.5 | 8.67 | 9 | 1.01 | 0.98 | **9.2** | 77% | 77% | 60% | 60% | 52% | 13% |  |
| MIA @ IND | Jordyn Brooks (MIA) | LB | 9.38 | 10.67 | 9.5 | 0.95 | 1.02 | **9.1** | 69% | 69% | 69% | 69% | 69% | 0% |  |
| JAX @ TEN | Kevin Winston Jr. (TEN) | S | 8.5 | 9.67 | 8 | 0.67 | 1.02 | **8.6** | 77% | 66% | 66% | 66% | 55% | 0% | Anthony Hill Jr. (LB 10.25, played 100% of his games) |
| CAR @ NO | Devin Lloyd (CAR) | LB | 7.71 | 6.33 | 8 | 1.01 | 0.98 | **8.6** | 77% | 58% | 58% | 58% | 48% | 29% | Bobby Okereke (LB 7, played 86% of his games) |
| MIN @ GB | Evan Williams (GB) | S | 8.44 | 8 | 9 | 0.82 | 0.94 | **8.5** | 77% | 77% | 70% | 62% | 48% | 11% | Edgerrin Cooper (LB 7.5, played 44% of his games); Zaire Franklin (LB 6.83, played 67% of his games) |
| BUF @ NYJ | Minkah Fitzpatrick (NYJ) | S | 8.83 | 9 | 8.5 | 1.14 | 1.06 | **8.5** | 77% | 77% | 55% | 55% | 55% | 0% |  |
| BUF @ NYJ | Jamien Sherwood (NYJ) | LB | 8.56 | 10.33 | 8 | 1.16 | 1.06 | **8.3** | 77% | 62% | 62% | 55% | 55% | 0% |  |
| PIT @ CIN | Payton Wilson (PIT) | LB | 8.63 | 8.33 | 8.5 | 0.96 | 0.88 | **8.3** | 77% | 77% | 77% | 52% | 52% | 13% |  |
| PIT @ CIN | Barrett Carter (CIN) | LB | 8.5 | 9 | 8.5 | 0.93 | 0.85 | **8.2** | 77% | 77% | 69% | 60% | 60% | 25% |  |
| MIN @ GB | Isaiah McDuffie (GB) ↑role | LB | 5.89 | 10.33 | 5 | 0.82 | 0.91 | **8.1** | 62% | 48% | 39% | 32% | 32% | 11% | Edgerrin Cooper (LB 7.5, played 44% of his games); Zaire Franklin (LB 6.83, played 67% of his games) |
| BUF @ NYJ | Dane Belton (NYJ) | S | 8.44 | 9.67 | 8 | 1.14 | 1.05 | **8.1** | 70% | 70% | 70% | 62% | 55% | 11% |  |
| KC @ ATL | Drue Tranquill (KC) | LB | 8.25 | 10 | 7 | 1 | 1.01 | **8** | 77% | 77% | 69% | 69% | 35% | 0% |  |
| LAR @ ARI | Nate Landman (LAR) | LB | 8.25 | 8.33 | 8 | 1.15 | 1.02 | **8** | 69% | 69% | 69% | 69% | 52% | 0% |  |
| CAR @ NO | Kaden Elliss (NO) | LB | 8.2 | 8.67 | 9 | 0.87 | 0.98 | **7.9** | 77% | 77% | 77% | 50% | 50% | 20% |  |
| LAC @ BAL | Roquan Smith (BAL) | LB | 8.22 | 9 | 8 | 1.06 | 0.98 | **7.9** | 77% | 77% | 70% | 62% | 62% | 22% |  |
| CAR @ NO | Pete Werner (NO) | LB | 8.13 | 10 | 9 | 0.87 | 0.97 | **7.8** | 69% | 60% | 60% | 60% | 52% | 25% |  |
| SF @ DAL | Dre Greenlaw (SF) Q | LB | 8.14 | 7.67 | 8 | 1.01 | 0.98 | **7.8** | 68% | 68% | 68% | 58% | 58% | 0% |  |
| SEA @ LV | Quay Walker (LV) | LB | 8 | 10.67 | 8 | 1.06 | 1.07 | **7.7** | 77% | 70% | 70% | 48% | 48% | 22% |  |
| PIT @ CIN | Demetrius Knight Jr. (CIN) | LB | 7.88 | 7 | 8 | 0.93 | 0.87 | **7.6** | 77% | 77% | 69% | 60% | 52% | 0% |  |
| HOU @ CLE | Reed Blankenship (HOU) | S | 7.5 | 8 | 7.5 | 1.06 | 0.99 | **7.5** | 77% | 77% | 55% | 55% | 44% | 0% | Azeez Al-Shaair (LB 9.71, played 83% of his games) |
| MIN @ GB | Joshua Metellus (MIN) Q | S | 7.25 | 9.33 | 7 | 0.88 | 0.92 | **7.4** | 77% | 69% | 52% | 52% | 35% | 13% | Blake Cashman (LB 9.5, played 100% of his games) |
| MIN @ GB | Eric Wilson (MIN) | LB | 6.25 | 8 | 5.5 | 0.76 | 0.92 | **7.4** | 60% | 44% | 44% | 44% | 35% | 38% | Blake Cashman (LB 9.5, played 100% of his games) |
| KC @ ATL | Kendal Daniels (ATL) ↑role | LB | 6.78 | 10.67 | 7 | 1.08 | 1 | **7.3** | 62% | 48% | 48% | 48% | 39% | 11% |  |
| PIT @ CIN | Patrick Queen (PIT) | LB | 7.5 | 8.33 | 7.5 | 0.96 | 0.83 | **7.2** | 60% | 60% | 52% | 52% | 44% | 25% |  |
| BUF @ NYJ | Amani Hooker (BUF)* | S | 7.43 | 8 | 6 | 1.09 | 1.04 | **7.1** | 77% | 77% | 68% | 29% | 29% | 0% |  |
| JAX @ TEN | Foyesade Oluokun (JAX) | LB | 7.25 | 8 | 7 | 0.92 | 1.01 | **7** | 77% | 69% | 69% | 60% | 35% | 25% |  |
| NE @ DET | Christian Elliss (NE) | LB | 7.22 | 9 | 6 | 1.12 | 0.98 | **6.9** | 70% | 62% | 55% | 39% | 32% | 22% |  |
| HOU @ CLE | Henry To'oTo'o (HOU) | LB | 5.75 | 7 | 5.5 | 1.02 | 0.99 | **6.9** | 60% | 60% | 44% | 27% | 27% | 25% | Azeez Al-Shaair (LB 9.71, played 100% of his games) |
| SEA @ LV | Jeremy Chinn (LV) | S | 7.22 | 8.67 | 7 | 1.05 | 1.04 | **6.9** | 77% | 70% | 55% | 55% | 39% | 11% |  |
| HOU @ CLE | M.J. Stewart (HOU) | S | 6.67 | 6.67 | 5 | 1.06 | 0.99 | **6.8** | 55% | 55% | 32% | 32% | 32% | 67% | Azeez Al-Shaair (LB 9.71, played 100% of his games) |
| BUF @ NYJ | Terrel Bernard (BUF) | LB | 7.13 | 7 | 6.5 | 0.93 | 1.05 | **6.8** | 77% | 77% | 60% | 44% | 27% | 0% |  |
| LAR @ ARI | Jack Gibbens (ARI) | LB | 7.11 | 7.33 | 7 | 1.12 | 1.02 | **6.8** | 70% | 62% | 62% | 62% | 39% | 11% |  |
| LAR @ ARI | Andrew Wingard (ARI) Q | S | 7 | 6.67 | 7.5 | 1.06 | 1.02 | **6.7** | 66% | 55% | 55% | 55% | 44% | 0% |  |
| LAR @ ARI | Quentin Lake (LAR) | S | 7 | 7 | 7 | 1.02 | 1.02 | **6.7** | 77% | 77% | 77% | 55% | 17% | 0% |  |
| SF @ DAL | DeMarvion Overshown (DAL) | LB | 7 | 7 | 7 | 1.13 | 0.98 | **6.7** | 77% | 77% | 77% | 55% | 32% | 0% |  |
| HOU @ CLE | Quincy Williams (CLE) | LB | 6.89 | 7.33 | 6 | 0.98 | 0.99 | **6.6** | 77% | 62% | 55% | 39% | 32% | 11% |  |
| BUF @ NYJ | Demario Davis (NYJ) | LB | 6.89 | 6.33 | 7 | 1.16 | 1.05 | **6.6** | 70% | 55% | 55% | 55% | 39% | 22% |  |
| LAR @ ARI | Budda Baker (ARI) | S | 6.89 | 6.67 | 6 | 1.06 | 1.02 | **6.6** | 70% | 62% | 48% | 39% | 32% | 44% |  |
| LAR @ ARI | Mack Wilson Sr. (ARI) | LB | 6.78 | 5.67 | 7 | 1.12 | 1.02 | **6.5** | 70% | 70% | 70% | 48% | 32% | 0% |  |
| JAX @ TEN | Cedric Gray (TEN) | LB | 5.29 | 5 | 5 | 0.95 | 1.02 | **6.4** | 68% | 58% | 39% | 29% | 10% | 14% | Anthony Hill Jr. (LB 10.25, played 100% of his games) |
| LAC @ BAL | Kyle Hamilton (BAL) | S | 6.67 | 4.67 | 7 | 0.93 | 0.99 | **6.4** | 70% | 62% | 55% | 48% | 25% | 0% |  |
| JAX @ TEN | Tony Adams (TEN) ↑role | S | 4.67 | 8.33 | 3 | 0.67 | 1.02 | **6.3** | 44% | 32% | 32% | 32% | 32% | 17% | Anthony Hill Jr. (LB 10.25, played 100% of his games) |
| SEA @ LV | Drake Thomas (SEA) | LB | 6.57 | 5.33 | 7 | 1.02 | 1.06 | **6.3** | 77% | 68% | 48% | 48% | 29% | 14% |  |
| NE @ DET | Chuck Clark (DET) | S | 6.13 | 4.33 | 6 | 0.87 | 0.98 | **6.2** | 60% | 60% | 44% | 44% | 27% | 13% | Jack Campbell (LB 8.14, played 88% of his games) |
| MIA @ IND | Bryce Boettcher (IND) | LB | 5.29 | 6 | 5 | 0.83 | 1.02 | **6.2** | 58% | 48% | 29% | 29% | 19% | 0% | Akeem Davis-Gaither (LB 8.13, played 86% of his games) |
| BUF @ NYJ | Dorian Williams (BUF) | LB | 6.5 | 3.67 | 7 | 0.93 | 1.06 | **6.2** | 60% | 60% | 52% | 44% | 44% | 0% |  |
| PIT @ CIN | Jordan Battle (CIN) | S | 6.5 | 6.67 | 6 | 1.14 | 0.92 | **6.2** | 69% | 52% | 44% | 44% | 35% | 0% |  |
| KC @ ATL | Xavier Watts (ATL) | S | 6.44 | 7 | 7 | 1 | 1.01 | **6.1** | 70% | 62% | 48% | 48% | 32% | 11% |  |
| PIT @ CIN | Jaquan Brisker (PIT) | S | 6.38 | 5.67 | 7 | 1.08 | 0.87 | **6.1** | 69% | 69% | 69% | 52% | 19% | 0% |  |
| HOU @ CLE | Emmanuel McNeil-Warren (CLE) | S | 4.67 | 6 | 4 | 0.97 | 0.99 | **6** | 48% | 39% | 32% | 17% | 17% | 0% | Ronnie Hickman (S 6.33, played 100% of his games) |
| LAC @ BAL | Trenton Simpson (BAL) | LB | 6.33 | 5.33 | 6 | 1.06 | 0.98 | **6** | 77% | 62% | 62% | 39% | 25% | 11% |  |
| LAC @ BAL | Daiyan Henley (LAC) | LB | 6.25 | 6.33 | 5.5 | 0.96 | 0.98 | **6** | 69% | 60% | 44% | 35% | 35% | 13% |  |
| SEA @ LV | Devon Witherspoon (SEA) | CB | 6.22 | 6.33 | 6 | 0.99 | 1.05 | **5.9** | 77% | 62% | 48% | 39% | 32% | 0% |  |
| HOU @ CLE | Jake Hansen (HOU) | LB | 4.88 | 2.33 | 4 | 1.02 | 0.99 | **5.8** | 44% | 44% | 35% | 27% | 19% | 13% | Azeez Al-Shaair (LB 9.71, played 88% of his games) |

## Priced defensive offers (0 matched)

No saved defensive boards for this week yet. Capture: `npm run props:dkp:defense` (DK) and drop BetOnline parlay-builder text into `data/intake-drop/beo-sgp/`, then `npm run props:defense:boards`.

## Offenses: tackle environment they create

League avg offensive plays 62.2. Group factors vs. league.

| Offense | G | Plays | Plays× | Rush share | LB× | S× | CB× | EDGE× | DL× |
|---|---|---|---|---|---|---|---|---|---|
| CHI | 9 | 70.6 | 1.13 | 49% | 1.09 | 1.28 | 1.15 | null | 1.17 |
| ARI | 9 | 67.6 | 1.09 | 39% | 1.15 | 1.02 | 1.18 | null | 0.95 |
| LAR | 9 | 67.1 | 1.08 | 41% | 1.12 | 1.06 | 1.13 | null | 0.81 |
| NO | 8 | 66.4 | 1.07 | 40% | 1.01 | 0.97 | 1.3 | null | 0.87 |
| CAR | 8 | 66 | 1.06 | 38% | 0.87 | 1.02 | 1.06 | null | 1.17 |
| NYG | 8 | 65.9 | 1.06 | 46% | 1.07 | 0.94 | 1.06 | null | 1.15 |
| DET | 8 | 65.4 | 1.05 | 46% | 1.12 | 1.16 | 1.04 | null | 0.95 |
| DAL | 9 | 64.8 | 1.04 | 41% | 1.01 | 1.09 | 1.06 | null | 0.99 |
| IND | 9 | 64.2 | 1.03 | 45% | 0.95 | 1.11 | 0.96 | null | 1.12 |
| BUF | 8 | 64.3 | 1.03 | 53% | 1.16 | 1.14 | 0.89 | null | 0.89 |
| PIT | 8 | 63.3 | 1.02 | 40% | 0.93 | 1.14 | 1.07 | null | 0.99 |
| SEA | 9 | 62.8 | 1.01 | 47% | 1.06 | 1.05 | 0.95 | null | 0.97 |
| HOU | 8 | 62 | 1 | 41% | 0.98 | 0.97 | 0.95 | null | 1 |
| TB | 9 | 62.3 | 1 | 55% | 1.08 | 0.89 | 1.13 | null | 1.11 |
| LAC | 8 | 62.3 | 1 | 48% | 1.06 | 0.93 | 1.02 | null | 0.91 |
| GB | 9 | 62.2 | 1 | 37% | 0.76 | 0.88 | 1.1 | null | 0.85 |
| WSH | 8 | 62 | 1 | 44% | 1.08 | 0.77 | 0.88 | null | 1.05 |
| NE | 9 | 61.9 | 0.99 | 48% | 1.07 | 0.87 | 0.93 | null | 1.11 |
| CLE | 9 | 61.6 | 0.99 | 45% | 1.02 | 1.06 | 0.86 | null | 1.14 |
| LV | 9 | 61.9 | 0.99 | 41% | 1.02 | 1.07 | 0.99 | null | 0.93 |
| KC | 8 | 61.4 | 0.99 | 45% | 1.08 | 1 | 1.14 | null | 0.87 |
| CIN | 8 | 61 | 0.98 | 37% | 0.96 | 1.08 | 1.03 | null | 0.93 |
| PHI | 9 | 60.7 | 0.97 | 41% | 0.89 | 1.06 | 0.86 | null | 0.78 |
| SF | 8 | 59.8 | 0.96 | 50% | 1.13 | 1.13 | 0.84 | null | 0.82 |
| BAL | 9 | 59.4 | 0.96 | 52% | 0.96 | 1.02 | 0.68 | null | 1.34 |
| ATL | 9 | 58.9 | 0.95 | 50% | 1 | 1.03 | 0.84 | null | 1.04 |
| NYJ | 9 | 58.9 | 0.95 | 46% | 0.93 | 1.09 | 1.04 | null | 1.07 |
| JAX | 8 | 58.8 | 0.94 | 50% | 0.95 | 0.67 | 1.27 | null | 0.84 |
| DEN | 9 | 57.9 | 0.93 | 44% | 0.93 | 0.74 | 1.05 | null | 0.79 |
| MIN | 8 | 57.4 | 0.92 | 48% | 0.82 | 0.82 | 0.85 | null | 1.22 |
| TEN | 8 | 56.3 | 0.9 | 43% | 0.92 | 0.88 | 0.87 | null | 0.92 |
| MIA | 8 | 56 | 0.9 | 51% | 0.83 | 1.04 | 0.82 | null | 1.22 |

## Home stat crews: assist crediting

League assist rate 46% of all T+A.

| Home team | Home G | Assist rate | vs league | T+A per game (both teams) |
|---|---|---|---|---|
| PIT | 4 | 52% | 1.15 | 137 |
| MIA | 4 | 52% | 1.14 | 139 |
| LV | 4 | 51% | 1.12 | 141.8 |
| KC | 4 | 51% | 1.12 | 146.8 |
| NYJ | 4 | 51% | 1.11 | 139.5 |
| SF | 5 | 51% | 1.11 | 136.6 |
| LAR | 5 | 48% | 1.04 | 141.4 |
| TEN | 4 | 47% | 1.04 | 136 |
| CHI | 5 | 47% | 1.04 | 136.8 |
| ARI | 3 | 47% | 1.04 | 140 |
| IND | 4 | 47% | 1.03 | 136.8 |
| HOU | 4 | 47% | 1.03 | 143.5 |
| BUF | 4 | 47% | 1.03 | 136.8 |
| ATL | 5 | 46% | 1.01 | 141.2 |
| TB | 5 | 46% | 1.01 | 139.4 |
| JAX | 5 | 46% | 1 | 129.8 |
| NE | 4 | 46% | 1 | 139 |
| CAR | 4 | 45% | 0.98 | 138 |
| CLE | 3 | 45% | 0.98 | 137 |
| WSH | 5 | 45% | 0.98 | 142 |
| BAL | 4 | 44% | 0.96 | 132 |
| DAL | 4 | 44% | 0.96 | 144 |
| DET | 4 | 44% | 0.95 | 143 |
| NO | 5 | 44% | 0.95 | 141 |
| SEA | 6 | 43% | 0.94 | 133.3 |
| LAC | 4 | 43% | 0.94 | 134.5 |
| DEN | 4 | 43% | 0.94 | 134.3 |
| MIN | 4 | 43% | 0.93 | 128.8 |
| PHI | 5 | 41% | 0.91 | 133 |
| NYG | 4 | 41% | 0.89 | 136.3 |
| GB | 4 | 38% | 0.84 | 135.8 |
| CIN | 3 | 34% | 0.75 | 138.7 |

## Season leaders (avg T+A, 3+ games)

| Player | Team | Pos | G | Avg | Med | L3 | Solo | Ast | Share | T+A/60 opp plays | Log |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Alex Singleton | DEN | LB | 9 | 11.89 | 13 | 13 | 5.67 | 6.22 | 16% | 10.4 | 16, 9, 8, 14, 8, 13, 19, 14, 6 |
| Nakobe Dean | LV | LB | 9 | 11 | 12 | 14.33 | 5 | 6 | 15% | 10.24 | 6, 9, 12, 5, 12, 12, 12, 12, 19 |
| Anthony Hill Jr. | TEN | LB | 8 | 10.25 | 9.5 | 11.67 | 4.38 | 5.88 | 13% | 9.29 | 16, 10, 8, 8, 5, 9, 12, 14 |
| Nick Bolton | KC | LB | 8 | 10 | 11 | 10.67 | 4.88 | 5.13 | 14% | 9.44 | 4, 13, 11, 9, 11, 11, 9, 12 |
| Carson Schwesinger | CLE | LB | 9 | 9.89 | 10 | 11 | 4.44 | 5.44 | 14% | 9.45 | 10, 10, 6, 9, 8, 13, 8, 10, 15 |
| Jacob Rodriguez | MIA | LB | 8 | 9.88 | 9 | 7.33 | 4.38 | 5.5 | 14% | 9.79 | 14, 8, 6, 18, 11, 4, 8, 10 |
| Ernest Jones IV | SEA | LB | 9 | 9.78 | 9 | 9.67 | 4.89 | 4.89 | 15% | 9.9 | 13, 8, 8, 12, 9, 9, 9, 13, 7 |
| Azeez Al-Shaair | HOU | LB | 7 | 9.71 | 10 | 8.67 | 3.71 | 6 | 14% | 9.35 | 8, 12, 11, 11, 7, 9, 10 |
| Fred Warner | SF | LB | 8 | 9.5 | 9 | 8.67 | 4.63 | 4.88 | 14% | 9.09 | 11, 5, 17, 7, 10, 8, 13, 5 |
| Josiah Trotter | TB | LB | 8 | 9.5 | 9.5 | 8 | 4.63 | 4.88 | 15% | 9.7 | 11, 13, 9, 7, 12, 10, 6, 8 |
| Blake Cashman | MIN | LB | 8 | 9.5 | 9.5 | 11.33 | 5.13 | 4.38 | 14% | 9.75 | 7, 10, 8, 8, 9, 12, 10, 12 |
| Jordyn Brooks | MIA | LB | 8 | 9.38 | 9.5 | 10.67 | 4 | 5.38 | 13% | 9.55 | 9, 3, 10, 13, 8, 9, 11, 12 |
| Minkah Fitzpatrick | NYJ | S | 6 | 8.83 | 8.5 | 9 | 4.33 | 4.5 | 11% | 7.6 | 16, 5, 5, 10, 9, 8 |
| Payton Wilson | PIT | LB | 8 | 8.63 | 8.5 | 8.33 | 4.5 | 4.13 | 12% | 8.4 | 13, 6, 6, 9, 10, 11, 6, 8 |
| Jamien Sherwood | NYJ | LB | 9 | 8.56 | 8 | 10.33 | 4.11 | 4.44 | 12% | 7.95 | 4, 6, 8, 13, 4, 11, 8, 14, 9 |
| Kevin Winston Jr. | TEN | S | 6 | 8.5 | 8 | 9.67 | 4.5 | 4 | 11% | 7.8 | 10, 8, 4, 7, 14, 8 |
| Barrett Carter | CIN | LB | 8 | 8.5 | 8.5 | 9 | 3.5 | 5 | 12% | 8.47 | 8, 5, 6, 11, 11, 9, 8, 10 |
| Arvell Reese | NYG | LB | 8 | 8.5 | 8 | 8.33 | 6.13 | 2.38 | 13% | 8.5 | 5, 7, 13, 9, 9, 6, 7, 12 |
| Dane Belton | NYJ | S | 9 | 8.44 | 8 | 9.67 | 4.44 | 4 | 12% | 7.78 | 3, 6, 7, 14, 8, 9, 9, 12, 8 |
| Evan Williams | GB | S | 9 | 8.44 | 9 | 8 | 5.33 | 3.11 | 12% | 7.62 | 7, 10, 10, 7, 12, 6, 9, 10, 5 |
| Sonny Styles | WSH | LB | 8 | 8.38 | 8 | 11.33 | 4 | 4.38 | 12% | 7.48 | 4, 3, 5, 8, 13, 13, 8, 13 |
| Tremaine Edmunds | NYG | LB | 6 | 8.33 | 9 | 9 | 5.33 | 3 | 13% | 8.38 | 8, 5, 10, 9, 9, 9 |
| Nate Landman | LAR | LB | 8 | 8.25 | 8 | 8.33 | 4.63 | 3.63 | 12% | 8.26 | 8, 7, 3, 10, 13, 10, 8, 7 |
| Drue Tranquill | KC | LB | 8 | 8.25 | 7 | 10 | 4.13 | 4.13 | 11% | 7.91 | 7, 8, 7, 7, 7, 12, 5, 13 |
| Roquan Smith | BAL | LB | 9 | 8.22 | 8 | 9 | 3.56 | 4.67 | 13% | 8.1 | 11, 8, 9, 6, 8, 5, 8, 11, 8 |
| Kaden Elliss | NO | LB | 5 | 8.2 | 9 | 8.67 | 4.6 | 3.6 | 11% | 7.51 | 9, 6, 9, 6, 11 |
| Frankie Luvu | WSH | LB | 6 | 8.17 | 8 | 10.33 | 3.33 | 4.83 | 11% | 7.15 | 4, 5, 9, 8, 8, 15 |
| Dre Greenlaw | SF | LB | 7 | 8.14 | 8 | 7.67 | 3.86 | 4.29 | 12% | 8.1 | 6, 8, 8, 12, 3, 12, 8 |
| Jack Campbell | DET | LB | 7 | 8.14 | 7 | 8.33 | 4.14 | 4 | 12% | 7.13 | 7, 6, 6, 13, 11, 11, 3 |
| Akeem Davis-Gaither | IND | LB | 8 | 8.13 | 7.5 | 7 | 4.13 | 4 | 12% | 8.41 | 8, 14, 7, 8, 7, 9, 7, 5 |
| Pete Werner | NO | LB | 8 | 8.13 | 9 | 10 | 3.63 | 4.5 | 11% | 7.46 | 7, 11, 3, 4, 10, 11, 8, 11 |
| Zack Baun | PHI | LB | 8 | 8.13 | 8 | 7.67 | 4.25 | 3.88 | 12% | 7.51 | 12, 4, 9, 11, 6, 9, 7, 7 |
| Quay Walker | LV | LB | 9 | 8 | 8 | 10.67 | 3.11 | 4.89 | 11% | 7.56 | 6, 10, 8, 6, 4, 6, 12, 9, 11 |
| Demetrius Knight Jr. | CIN | LB | 8 | 7.88 | 8 | 7 | 3.88 | 4 | 11% | 7.63 | 7, 12, 9, 6, 8, 8, 5, 8 |
| Devin Lloyd | CAR | LB | 7 | 7.71 | 8 | 6.33 | 4.57 | 3.14 | 11% | 6.96 | 13, 9, 9, 4, 4, 7, 8 |
| Patrick Queen | PIT | LB | 8 | 7.5 | 7.5 | 8.33 | 2.5 | 5 | 10% | 7.47 | 8, 2, 13, 5, 7, 3, 10, 12 |
| Reed Blankenship | HOU | S | 6 | 7.5 | 7.5 | 8 | 4.17 | 3.33 | 11% | 7.08 | 7, 5, 9, 11, 8, 5 |
| Edgerrin Cooper | GB | LB | 4 | 7.5 | 7.5 | 7.67 | 4.5 | 3 | 10% | 6.96 | 7, 8, 6, 9 |
| Amani Hooker | TEN | S | 7 | 7.43 | 6 | 8 | 4.71 | 2.71 | 10% | 6.62 | 10, 6, 6, 6, 13, 5, 6 |
| Jeremiah Trotter Jr. | PHI | LB | 7 | 7.29 | 6 | 8.67 | 4.57 | 2.71 | 11% | 6.59 | 2, 2, 15, 6, 5, 10, 11 |
| Foyesade Oluokun | JAX | LB | 8 | 7.25 | 7 | 8 | 4.63 | 2.63 | 11% | 7.38 | 4, 7, 6, 7, 10, 8, 9, 7 |
| Joshua Metellus | MIN | S | 8 | 7.25 | 7 | 9.33 | 3.63 | 3.63 | 11% | 7.22 | 4, 7, 9, 5, 5, 7, 13, 8 |
| Christian Elliss | NE | LB | 9 | 7.22 | 6 | 9 | 3.78 | 3.44 | 11% | 7.14 | 4, 12, 3, 6, 7, 6, 13, 9, 5 |
| Jeremy Chinn | LV | S | 9 | 7.22 | 7 | 8.67 | 4.89 | 2.33 | 10% | 6.81 | 5, 4, 8, 5, 7, 10, 7, 10, 9 |
| Terrel Bernard | BUF | LB | 8 | 7.13 | 6.5 | 7 | 3.63 | 3.5 | 11% | 6.82 | 12, 5, 5, 7, 7, 9, 6, 6 |
| Jack Gibbens | ARI | LB | 9 | 7.11 | 7 | 7.33 | 2.89 | 4.22 | 11% | 7.18 | 7, 9, 8, 8, 3, 7, 7, 11, 4 |
| Quentin Lake | LAR | S | 9 | 7 | 7 | 7 | 4.11 | 2.89 | 10% | 6.94 | 10, 7, 6, 6, 6, 7, 7, 7, 7 |
| Bobby Okereke | CAR | LB | 7 | 7 | 7 | 7.67 | 4.43 | 2.57 | 11% | 6.51 | 6, 9, 4, 7, 8, 10, 5 |
| Andrew Wingard | ARI | S | 6 | 7 | 7.5 | 6.67 | 3.33 | 3.67 | 10% | 7.08 | 4, 8, 10, 1, 7, 12 |
| Derwin James Jr. | LAC | S | 3 | 7 | 7 | 7 | 4 | 3 | 10% | 6.38 | 10, 7, 4 |
