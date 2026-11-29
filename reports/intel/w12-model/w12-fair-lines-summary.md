# W12 fair lines + sim — Sun/MNF (11 games)

Built 2026-11-29T06:19:12+00:00 by Claude (Sat 11/28 ~10:45 PM PT). Script `reports/intel/w12-model/fair_lines_w12.py`; data `fair-lines-w12.json`. Research context, not picks.

**Method** — W10/W11 weights (0.40 SRS / 0.40 FTN DVOA / 0.20 net YPP, HFA 1.5), fair = market + 50% of (model − market); margin-simulator on the market line with that shift; "blend" = sim averaged 50/50 with BetOnline no-vig.

**Inputs** — market BetOnline 2026-11-29 04:10Z (Sat 8:10 PM PT); BKR 5:13 PM PT shown as cross-check (edge vs BKR column). SRS/YPP W1-11 team-weeks. **FTN: the 11-24 export has a blank DVOA column, so DVOA is the 11-20 export (thru W10).** Podcasts: none staged for W12 (no expert dissent counts). QB EPA/db from nflverse PBP thru W11.

| Game | BOL home | BKR home | Model | Fair | Edge vs BOL | Edge vs BKR | Model side | SC home line | SC cover (away/home) | Mkt total | Fair total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ATL@MIN | -7.0 | -7.0 | -4.8 | -5.9 | -1.1 | -1.1 | ATL | -7.0 | 0.532 / 0.468 | 41.5 | 40.8 |
| BAL@HOU | -7.0 | -7.0 | -7.8 | -7.4 | +0.4 | +0.4 | — | -6.5 | 0.476 / 0.524 | 47.5 | 47.4 |
| NO@CIN | -10.0 | -10.0 | -15.2 | -12.6 | +2.6 | +2.6 | CIN | -10.0 | 0.424 / 0.576 | 48.0 | 48.6 |
| NYG@IND | +5.5 | +5.5 | +4.8 | +5.1 | +0.4 | +0.4 | — | 7.0 | 0.446 / 0.554 | 42.0 | 43.4 |
| NYJ@MIA | +5.5 | +5.5 | +2.8 | +4.1 | +1.4 | +1.4 | MIA | 3.5 | 0.517 / 0.483 | 40.0 | 41.1 |
| TEN@JAX | -14.0 | -14.0 | -17.9 | -16.0 | +2.0 | +2.0 | JAX | -14.5 | 0.456 / 0.544 | 48.0 | 47.4 |
| NE@LAC | +3.0 | +3.0 | +3.5 | +3.2 | -0.2 | -0.2 | — | -1.5 | 0.622 / 0.378 | 34.5 | 38.0 |
| SEA@SF | +1.5 | +2.0 | -3.2 | -0.9 | +2.4 | +2.9 | SF | -3.0 | 0.561 / 0.439 | 40.5 | 41.3 |
| WAS@ARI | +6.5 | +6.5 | +4.8 | +5.6 | +0.9 | +0.9 | ARI | 7.5 | 0.448 / 0.552 | 41.5 | 43.4 |
| LV@CLE | -6.0 | -5.5 | -5.2 | -5.6 | -0.4 | +0.1 | — | -4.5 | 0.47 / 0.53 | 39.0 | 42.6 |
| CAR@TB | -3.0 | -3.0 | -4.1 | -3.6 | +0.6 | +0.6 | TB | -3.0 | 0.484 / 0.516 | 43.5 | 45.5 |

Edge is home-positive model direction in points (positive = model likes the home side vs the market).

## What stands out
- **2.0+ edges (spread PLAY threshold in the synthesis prompt):** NO@CIN CIN (fair −12.6 vs −10, +2.6), SEA@SF **SF** (fair −0.9 vs +1.5, +2.4; +2.9 vs BKR +2), TEN@JAX JAX (fair −16.0 vs −14, +2.0). All three are model-only edges; the W3-10 2+ backtest was 24-16, not yet proven.
- **SEA@SF cuts two ways:** even with a −5 Purdy discount the model makes SF a small favorite, so the market SEA −1.5/−2 looks rich, while the SuperContest SEA +3 (SF −3) still sims 56% for SEA. Both reads hold at once; they are different numbers.
- **SuperContest (sim at the contest line):** NE +1.5 @ LAC 62%, CIN −10 58%, SEA +3 56%, IND +7 55%, ARI +7.5 55%, JAX −14.5 54%, ATL +7 53%, CLE −4.5 53%. NYJ −3.5 (from the Sunday SC intel) sims only 52%: the model likes MIA +5.5 at market.
- **ATL@MIN:** model leans ATL +7 (fair −5.9), against the SC intel note that MIN −7 is the best non-value pick. MIN is carrying −1.5 for Darrisaw/Addison/Rodgers OUT.
- **Totals: do not use the fair totals in QB-downgrade games.** NE@LAC (34.5 vs fair 38.0) and LV@CLE (39 vs 42.6) are artifacts: the totals model only passes 60% of a negative ADJ through and leans on season points. The synthesis rule already says fair total is not a reason (backtest 11-23).

## QB / injury adjustments (Claude judgment, pts vs season numbers)
- **SF -5.0** — Brock Purdy OUT (ankle); Mac Jones starts. Purdy +0.329 EPA/db on 304 db = SF season numbers almost entirely; Jones no 2026 snaps, vet-backup prior. Formula gives ~-8, capped at -5 (W10 used -6 for a Mahomes-out case). Mike Evans Q, Jordan Watkins OUT
- **NE -4.5** — Drake Maye OUT; Tommy DeVito starts (-0.353 on 37 db, w3/9/10; regressed -0.15 vs NE season +0.083 -> -4.9, capped -4). Romeo Doubs OUT, A.J. Brown + TreVeyon Henderson IR (-0.5). W11 was a bye, so none of this is in the season numbers
- **LV -2.5** — Fernando Mendoza (-0.092 on 85 db) vs LV season +0.108 built on Cousins W1-9. Formula -4.3; Mendoza started W10-11 so partly priced into season numbers -> -2.5. Bowers Q
- **SEA -1.5** — Sam Darnold expected back off the bye (-0.060 on 228 db) after Drew Lock (+0.303 on 98 db) carried W9-10: -1.0. OT Abraham Lucas + G Quenton Nelson OUT, DT Jarran Reed OUT: -0.5. Milroe scenario below
- **MIA -1.5** — Kyle McCord third start (-0.363 on 71 db; regressed -0.185) vs MIA season -0.123 -> -1.3; Achane IR
- **BAL -1.5** — Jacoby Brissett (2026 blended -0.03 on 411 db incl. ARI) vs BAL season +0.042 -> -1.5. Lamar/Huntley/Thompson IR; Madubuike OUT
- **ARI -1.5** — Josh Johnson second start (-0.113 on 34 db) vs ARI season -0.057 (Brissett) -> -0.9; Beck OUT, Minshew IR; Love, Benson, Wilson, Bourne IR (-0.6)
- **LAC -1.0** — Justin Herbert OUT (concussion); DJ Uiagalelei first NFL start, Lance IR. Herbert was -0.165 EPA/db this season, so the drop is small on paper (-0.8); -1.0 for a first start. Keaton Mitchell OUT, Henley OUT
- **MIN -0.5** — Kirk Cousins (2026 +0.13 incl. LV) vs MIN season -0.071 is +; he started W10-11 so +1.0 credit. LT Christian Darrisaw OUT, Jordan Addison OUT, CB Isaiah Rodgers OUT (-1.5)
- **ATL +0.5** — Michael Penix (-0.051) vs ATL season -0.149 dragged by Rush/Strand W1-2 -> +1.0 credit; Jahan Dotson + Zachariah Branch OUT, G Bergeron OUT (-0.5)
- **IND -0.5** — OT Jalen Travis OUT, CB Charvarius Ward OUT, Alec Pierce IR
- **HOU -0.5** — DE Danielle Hunter OUT, WR Kayshon Boutte OUT, G Keylan Rutledge OUT
- **JAX -0.5** — Travis Hunter OUT, RB Bhayshul Tuten OUT, Parker Washington OUT
- **WAS -0.3** — Terry McLaurin + Laremy Tunsil IR, CB Amik Robertson OUT (partly in season numbers)
- **TB -0.3** — S Antoine Winfield Jr. OUT

## Scenarios (alternate fair lines; main rows unchanged)
- NO@CIN: CIN — Tee Higgins OUT (Q) → fair -12.3 (edge +2.3)
- NE@LAC: LAC — Bigger first-start discount for Uiagalelei: -2.5 → fair +4.0 (edge -1.0)
- NE@LAC: NE — Smaller DeVito discount: -3 → fair +4.0 (edge -1.0)
- SEA@SF: SF — Smaller Purdy discount: -3.5 instead of -5 → fair -1.6 (edge +3.1)
- SEA@SF: SF — Bigger Purdy discount: -6.5 → fair -0.1 (edge +1.6)
- SEA@SF: SEA — Darnold inactive: Jalen Milroe (illness) or Lock status → fair -1.9 (edge +3.4)
- LV@CLE: LV — Brock Bowers OUT (Q) → fair -5.9 (edge -0.1)

## Caveats
- QB table is the biggest swing. SF −5 and NE −4.5 are capped formula values; check them against the Sunday inactives (SEA Darnold, NE/LAC QBs).
- DVOA is one week stale (thru W10). SRS and YPP include W11.
- No W12 podcast or Supabase expert/notes inputs (device VM cannot reach Supabase; the pull wrote an empty file that is now parked as `data/generated/master-intel/w12-pull.json.EMPTY-vm-no-supabase-20261128`).
