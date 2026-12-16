# W15 model - Tuesday v0 (Claude Team 2, Tue 12/15 ~5 PM PT, intel pass 2)
Run: `MKT_FILE=dk-lines-2026-12-15-1657.json python3 reports/intel/w15-model/fair_lines_w15.py` (repo root) -> fair-lines-w15-tue1215.json.
Market = DK via ESPN scoreboard (device curl 4:57 PM PT). No BKR W15 game lines and no SC week-15 sheet yet, so edge_vs_bkr / SC fields are empty.
SRS/YPP W1-14; FTN EPA/play from 2026-12-09-ftn-stats-iq; ADJ from nflverse PBP thru W14 + espn-status-w15 (12/15 20:46Z). Experts carry zero weight.

| game | mkt (home) | fair | edge | model side | total / fair |
|---|---|---|---|---|---|
| JAX@HOU | -3.5 | +0.6 | -4.1 | JAX | 42.5 / 43.9 (Lawrence Q: OUT scenario fair -1.9) |
| SF@LAC | +10.5 | +13.9 | -3.4 | SF | 50.5 / 48.8 |
| DET@MIN | -4.5 | -2.3 | -2.2 | DET | 45.5 / 44.1 |
| NE@KC | -10.5 | -12.3 | +1.8 | KC | 38.5 / 39.3 (Mahomes Q: OUT scenario fair -9.3) |
| DAL@LAR | -3.5 | -5.1 | +1.6 | LAR | 51.5 / 50.5 |
| CLE@NYG | -3.0 | -1.8 | -1.2 | CLE | 41.5 / 42.0 |
| NO@TB | -6.5 | -7.5 | +1.0 | TB | 42.5 / 44.1 |
| CHI@BUF | -2.5 | -3.4 | +0.9 | BUF | 56.5 / 53.1 (total -3.4) |
| BAL@PIT | -2.5 | -3.3 | +0.8 | PIT | 38.5 / 40.9 (total +2.4) |
| others | | | <=0.7 | | DEN@LV total +2.1 |

Caveats before any card:
- JAX@HOU and SF@LAC edges are mostly market-vs-model on QB/injury news the model doesn't see yet (Lawrence listed Q; SF@LAC went from LAC favored at open to SF -10.5 with Herbert not on the ESPN report). Verify news first; don't treat these as edges until then.
- S14 PLAY needs a 2+ pt edge vs BKR; BKR W15 game lines are not captured yet, so nothing here qualifies yet.
- ADJ lines tagged NEW (BAL, NYG, PHI, ARI, DET) are first-pass Claude judgment; re-verify after the Wed/Thu practice reports.
