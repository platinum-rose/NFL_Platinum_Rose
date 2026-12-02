# W13 fair lines: v2, Wed 12/2 12:05 PM PT (FTN EPA/play replaces DVOA)
Script `reports/intel/w13-model/fair_lines_w13.py` -> `fair-lines-w13.json`. Model: 0.40 SRS + 0.40 FTN DVOA + 0.20 net YPP + HFA 1.5 + QB/injury ADJ, shrunk 50% to market.

## Re-run Wed 12/2 ~3:25 PM PT (market BOL 2:37 PM, availability 3 PM)
Market: `bol-lines-2026-12-02-1437.json` (BetOnline, with prices; from the line-movement BOL snapshot). The 11:16 AM DK run is kept as `fair-lines-w13-dk1115.json`. `MKT_FILE=dk-lines-2026-12-02-1115.json` reproduces it.
Availability changes applied: **SF -5 -> -3** (Purdy LIMITED Wed, Mac Jones also limited; ~50/50). **LAC -1.3 -> -0.8** (Herbert practiced Wed, concussion protocol). CHI scenario dropped (Caleb FULL). LAR Kyren scenario dropped (no designation for TNF). ARI unchanged (Beck DNP, Slovis prepping). CIN: Burrow Q but practicing (scenario only, base 0). Not modelled: HOU Danielle Hunter DNP, MIN CB Isaiah Rodgers DNP, JAX RB Tuten DNP.
| Game | BOL home | Fair | Edge | Side | Total / fair | Blend home cover / over |
|---|---|---|---|---|---|---|
| KC@LAR (TNF) | +2.5 | +2.6 | -0.1 | — | 43 / 42.2 | .504 / .485 |
| JAX@CHI | -3 | +0.3 | 3.3 | JAX | 45.5 / 46.3 | .450 / .517 |
| MIA@DEN | -16.5 | -13.0 | 3.5 | MIA | 35 / 38.0 | .454 / .552 |
| LAC@TB | -6.5 | -8.9 | 2.4 | TB | 40.5 / 42.0 | .535 / .523 |
| CAR@MIN | -7 | -4.7 | 2.3 | CAR | 44 / 44.0 | .470 / .501 |
| PHI@ARI | +4.5 | +3.0 | 1.5 | ARI | 38 / 41.0 | .520 / .547 |
| WAS@TEN | +4 | +5.0 | 1.0 | WAS | 45 / 46.2 | .487 / .516 |
| HOU@PIT | +2.5 | +1.6 | 0.9 | PIT | 38.5 / 41.2 | .518 / .546 |
| SF@NYG | +6.5 | +6.4 | 0.1 | — (was SF 1.1 on Jones base) | 45.5 / 46.0 | .503 / .511 |
Others within 0.6 pts: CIN@CLE, DET@ATL (total 55 vs fair 52.1), GB@NO, BUF@NE, DAL@SEA.
Moves from the DK run: TB edge unchanged at 2.4 (BOL -6.5 vs DK -7). WAS 0.7 -> 1.0 (BOL +4). SF side gone. TNF still no edge (BKR 3:18 PM KC -2 / 43; line-movement AN open +1.5 -> +2.5).
Totals lean over on low numbers (MIA@DEN, PHI@ARI, HOU@PIT +2.7 to +3). The totals model is the weaker half; context only.

Market: DK via ESPN scoreboard 12/2 11:16 AM (no prices, so no-vig = 0.5). No BOL/BKR full-slate W13 capture yet, no SC W13 sheet, no W13 podcasts (AssemblyAI out of credit). **Re-run once those land.**
**v2 (Andy 12/2):** FTN DVOA is locked to the premium tier, so the 40% team-strength term now uses FTN team EPA/play (offense minus defense allowed), current thru W12 (fresh 12/2 capture). Fit vs net points/game r=0.951 (DVOA 11-20 was 0.913). The DVOA run is kept as fair-lines-w13-dvoa1120.json (`FTN_METRIC=dvoa`); the table below is that v1 run, so see the v2 table at the end. Weather (JAX@CHI, CIN@CLE, WAS@TEN rain/gusts) is not in the model.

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

## v2 (EPA/play), the current primary
| Game | DK home | Fair v1 (DVOA) | Fair v2 (EPA) | Edge v2 |
|---|---|---|---|---|
| KC@LAR (TNF) | +2.5 | +2.1 | +2.6 | -0.1 |
| CIN@CLE | +7 | +8.2 | +7.3 | -0.3 |
| DET@ATL | +5.5 | +5.4 | +6.0 | -0.5 |
| GB@NO | +6 | +7.4 | +6.6 | -0.6 |
| JAX@CHI | -3 | -0.2 | +0.3 | **-3.3 (JAX)** |
| LAC@TB | -7 | -10.0 | -9.4 | **+2.4 (TB)** |
| SF@NYG | +6.5 | +6.5 | +5.4 | +1.1 (NYG) |
| WAS@TEN | +4.5 | +4.6 | +5.2 | -0.7 |
| MIA@DEN | -16.5 | -13.7 | -13.0 | **-3.5 (MIA)** |
| PHI@ARI | +4.5 | +2.5 | +3.0 | +1.5 (ARI) |
| BUF@NE | +9.5 | +9.9 | +10.0 | -0.5 |
| CAR@MIN | -7 | -5.6 | -4.7 | **-2.3 (CAR)** |
| HOU@PIT | +2.5 | +1.5 | +1.6 | +0.9 |
| DAL@SEA | -6.5 | -7.0 | -6.0 | -0.5 |
2+ pt sides under v2: JAX +3, MIA +16.5, TB -7, CAR +7. ARI +4.5 drops below the gate (1.5). TNF has no side edge under either version. Fair totals are unchanged (the totals path doesn't use the DVOA/EPA term). Note: the json's calibration keys still say dvoa_* but hold the EPA fit when FTN_METRIC=epa.
