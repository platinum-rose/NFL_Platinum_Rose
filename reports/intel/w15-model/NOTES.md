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
- JAX@HOU edge is mostly market-vs-model on Lawrence (listed Q); verify after the Wed/Thu reports. SF@LAC: CORRECTED pass 3 - 'LAC favored at open' was a mislabeled feed; SF (12-1) opened -12.5/-13.5 at LAC (2-11) and the line FELL to -10.5 (WagerTalk: sharp money on LAC), total 46.5 -> 50.5. Herbert healthy. The SF edge is a genuine model-vs-market disagreement against a move, not hidden news.
- S14 PLAY needs a 2+ pt edge vs BKR; BKR W15 game lines are not captured yet, so nothing here qualifies yet.
- ADJ lines tagged NEW (BAL, NYG, PHI, ARI, DET) are first-pass Claude judgment; re-verify after the Wed/Thu practice reports.

## Pass 3 (Claude Team 2, Tue 12/15 ~5:15 PM PT; Andy chose to run it Tuesday instead of Wed PM)
- AN 16/16 games, 14 picks, 0 props (unchanged). Articles 211 indexed, 0 new saved; classify/primer unchanged (146 trends / 51 systems). No new W15 prop articles -> manual file still 2 props; build-player-props-intel rerun: total_props=2.
- DK market re-pulled 01:16Z (dk-lines-2026-12-15-1716.json, ESPN WSH->WAS mapped): zero line/total/juice moves vs 1657. Fair lines rerun on it: 0 field diffs (fair-lines-w15-tue1215.json meta now points at 1716).
- ESPN status re-pulled 01:09Z (source-evidence/espn-status-w15-tue1710.json, not committed): no QB status change. Q: Lawrence, Mahomes, Beck, DeVito; Maye OUT; Herbert not listed. ADJ unchanged. Wednesday practice reports not out yet -> ADJ re-verify still owed Wed/Thu.
- BKR W15 game lines NOT captured: BKR Chrome (9222) is logged out (diag data/generated/props/diagnostics/bkr-board-timeout-2026-12-16T01-11-50-847Z). Andy must sign in, then rerun.
- SC week-15 sheet NOT posted: weekly_lines_table.php shows all 16 games at line 0 (raw in scratch/sc-w15-raw.html). TNF = SF@LAC Thu; SEA@PHI and CHI@BUF Sat.
- W15 MARKET CAPTURES Tue 12/15 ~5:45-6:05 PM PT (Claude Team 2): BKR still logged out (9222 tab = be.bookmaker.eu/front/login) -> no bookmaker-gamelines-*-week15, edge_vs_bkr empty. DK re-pulled (dk-lines-2026-12-15-1750.json; ML/juice drift only, NYJ@ARI spread juice -114/-105 -> -110/-110; zero line/total moves). fair-lines-w15-tue-bkr.json = same edges as pass 3 (JAX +4.1, SF -3.4, DET +2.2; nothing else >= 2). Re-run once BKR captured; the script picks up bookmaker-gamelines-*-week15.raw.txt automatically.
- PASS 4a Tue 12/15 ~6:28-6:35 PM PT (Claude Team 2; Andy chose non-BKR parts tonight, ESPN/BKR/pick'em/price-movement deferred to Wed after practice reports). AN 14 picks/0 props (unchanged). Articles 217 indexed, 6 new saved (Shough shoulder "mum on return"; Lamar thumb est. return Dec 27; Goedert Q shoulder LIMITED Tue walkthrough; Swift (knee) FULL; PFT Shedeur; AN power rankings) -> 0 new props, manual file still 2; props intel total_props=2. SC weekly_lines_table.php still all 16 at line 0 (scratch/sc-w15-tue-p4.html). DK re-pull dk-lines-2026-12-15-1831.json (ML/juice only: MIA@GB ML, IND@TEN total juice, JAX@HOU ML). Fair lines fair-lines-w15-tue-p4.json (MKT 1831, BKR raw 12-15 6:15 PM): 0 edge changes. S14 2+ vs BKR unchanged: JAX +3.5 (4.1), SF -10.5 (3.4), DET +4.5 (2.2); near LAR -3.5 (1.6), KC -11 (1.3). Totals: CHI@BUF u3.4, BAL@PIT o2.4, DEN@LV o2.1.
- FTN W15 capture Tue 12/15 ~7:30 PM PT (Claude Team 2, CDP in the 9223 Chrome; Claude in Chrome not connected): 39/39 tables via FTN table API + page=N paging (rush-defense 551 > pageSize 500) -> source-evidence/2026-12-15-ftn-stats-iq-preMNF/ (manifest status partial_missing_MNF). FTN has NOT ingested MNF PIT@JAX (JAX/PIT GP 12, others 13). Folder deliberately misses the *-ftn-stats-iq glob, so fair lines/consumers still use 12-09 (thru W13); context built to review/ftn-stats-iq-weekly-synthesis-context-w15-preMNF.json (latest NOT overwritten). Sensitivity fair-lines-w15-tue-ftn-preMNF.json (scratch/fair_lines_w15_ftnpre.py): max shift 0.7 pts; S14 vs BKR JAX 4.4 (was 4.1), SF 3.3, DET 2.1; totals unchanged. Recapture after MNF lands (check JAX/PIT GP 13), save as 2026-12-1X-ftn-stats-iq, rebuild latest --week 15, rerun fair lines.
