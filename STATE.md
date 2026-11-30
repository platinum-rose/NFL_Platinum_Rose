# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Sun 2026-11-29 ~8:35 PM PT (Claude, W12 Sunday fully settled). Handoff: handoffs/2026-11-29-1120-claude-w12-sunday-model-synthesis-tickets-START-HERE.md Reconcile live git first.

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`; HEAD d73f1943 pushed (DKP-as-cash bankroll rule). Device push blocked: Andy pushes. Commit named paths only; device `git commit` times out on this mount, so Andy commits from his terminal.
- Another session's ~10 files are still staged (HANDOFF.md, pick'em JSONs, paper-wagers) — leave them.

## Decisions this session
- Bankroll (Andy 11-27 3:57 PM PT): DKP winnings used up → DKP counts as cash vs official bankroll until further notice (`DKP_CASH_FROM` in scripts/lib/bankroll.mjs; earlier DKP, Pick6, FDP stay exempt). DKP starting balance $0.15 (book-balances-manual-2026.csv, 11-28). Open W12 M1 alt 8-pick stays exempt.
- SuperContest W12: no picks entered yet (holiday games missed). Sheet saved `data/supercontest/week-12-lines.json`. Leans: `reports/intel/2026-w12-sunday-supercontest-intel.md` — NE +1.5, SEA +3, NYJ −3.5, then ARI +7.5 / IND +7 / CLE −4.5 (BKR −5.5) for slot 5; MIN −7 best no-value. Andy picks Sunday after inactives (check Darnold); then write locked-card-week-12.json.

## Inputs status (Sat 6:30 PM)
- Lines/props FRESH: BOL 2:15 PM (1440 rows); BKR 5:13 PM PASS (2212 rows; NE@LAC + CAR@TB lines only, no props); DKP feed 5:18-5:27 PM 10/11 PASS — WAS@ARI FAIL (54 rows, no ATD) → rerun Sun AM.
- Injuries `data/player-availability/latest.json` 3:30 PM Sat. QBs: NE DeVito, LAC Uiagalelei (Herbert OUT), SF Mac Jones (Purdy OUT), MIA McCord, ARI Josh Johnson, BAL Brissett, SEA Darnold expected back.
- Articles review 6:00 PM Sat (541 since 11-24; 40 unresolved pick-oriented; 41 suspected ingest caps).
- Matchup splits `reports/bets/2026-w12-matchup-splits.md` (11-24); nflverse PBP thru 11-24.
- BUILT 10:45 PM: `reports/intel/w12-model/` (fair_lines_w12.py, fair-lines-w12.json, w12-fair-lines-summary.md, bol-lines-2026-11-28-2010.json). Market = BOL 8:10 PM; BKR 5:13 PM had all 11 main lines (cross-check column). 2+ edges: CIN, SF (vs SEA −1.5), JAX. SC sims: NE +1.5 62%, CIN −10 58%, SEA +3 56%. FTN 11-24 export has BLANK DVOA → used 11-20.
- BUILT: `scratch/w12-game-synthesis-queue-sides.json` (11 packets). Slate `data/generated/team-dossiers/w12-slate.json` drafted by Claude, operator_confirmed=false (Andy to confirm). roster_vet = BLOCK (3 mismatch, 4 unverified).
- PULL: `data/generated/master-intel/w12-pull.json` rebuilt via Supabase MCP connector (read-only; 232 signals, 771 notes, 16 splits, 0 expert, 0 podcasts; Gemini feeds billing_depleted). Queue rebuilt; only missing input = AN primer (+ weather file; no network). Pre-pull queue kept as .bak-claude-20261128-prepull.
- MISSING: W12 podcasts (nothing staged since 11-21). CLV sync still needs Andy OK (TheOddsAPI credits).
- DONE (Sun ~1:20 AM PT): 11/11 sides syntheses COMPLETE (RUNLOG 11 lines). Roll-up `reports/intel/2026-w12-sides-synthesis-rollup.md`. PLAYs: CIN −10, SF +2, LV@CLE U38.5. SC: NE +1.5, SEA +3, CIN −10 PLAY; IND +7, ARI +7.5 LEAN. Model fixes owed: IND QB = Anthony Richardson (first start; no QB ADJ), JAX Travis Hunter row possibly stale 2025.

## W12 Sunday SETTLED (8:35 PM PT, ESPN finals via desktop browser)
- All Sun tickets graded from finals (scratch/w12_settle_from_box.py + scratch/w12-box-{10am,10am-b,1pm,snf}.json; full re-grade check scratch/w12_regrade_all.py). Only open W12 item: legacy BKR #731063264 (LV +6 fill WON; $200.84 locked; 1 open spot, must be a TOTAL). Today's open parlay #742587754 died on CLE ML.
- Holiday weekend W12: official bankroll +$312.02; off-bankroll -$275.39; all-in +$36.63. Jeanty: Pick6 7-pick lost on last leg; Kalshi + Polymarket NO hedges +$87.76 (Polymarket treated as cash; "to win" read as total payout, confirm).
- SuperContest W12 card (Andy): SEA +3 / NE +1.5 / NYJ -3.5 / IND +7 / MIN -7 = 4-0-1 (SEA push). Written: data/supercontest/locked-card-week-12.json.
- DKP RULE (Andy 11-29 8:56 PM PT): withdrew his $100 DKP deposit -> DKP back on winnings footing; DKP tickets placed at/after DKP_CASH_UNTIL (scripts/lib/bankroll.mjs) are OFF the bankroll again. Cash window = 11/27 3:57 PM to 11/29 8:56 PM. DKP balance after withdrawal ~$159.40 (estimate; confirm). Season bankroll thru W12: -$744.76.
- Fixes today: INT legs were logged market=pass_int (tracker showed 0) -> normalized to pass_interceptions + tracker regex patched (3 branches); 'zonovan knight'->'bam knight' alias in both trackers; rushing-attempt legs use market rushing_attempts/target carries.
- MNF CAR@TB: no positions.

## NEXT SESSION GOAL
0. Before building any card, read `reports/bets/2026-wNN-orphan-legs.md` (pending legs on busted tickets; Andy rule 11-29). Auto: `toolbox --cadence orphans`, task NFL_Dashboard_Toolbox_Orphans Fri + Sat 21:30 (registered 11-29 12:28 PM).
1. Log afternoon/SNF slips as Andy sends them; settle finished tickets from finals.
2. Props pass + Master Intel / SuperContest Intel reports (if still useful for SNF/MNF).
3. Model fixes (IND Richardson, JAX Hunter row); confirm w12-slate.
- Backlog: paper W9/W10/W12 grading; season-recap half-sack grading; roster_vet plain-name gap.

## Where older context lives
- `STATE.md.bak-claude-20261128` (prior state), `HANDOFF.md`, `handoffs/`, `docs/OPERATIONS_MAP.md`, `docs/CLAUDE_REFERENCE.md` (grep).
