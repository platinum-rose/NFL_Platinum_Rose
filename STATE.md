# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) review W14 card reports/bets/2026-w14-card.md (proposals only); (2) Antigravity E10 chase still open (Collin Wilson, Radowitz, Madden, Ewing, Ed Feng, Cody Brown); (3) push OK for the synthesis commit; (4) main git index has 524 staged deletions + 75 MM files NOT made by Team 2 - untouched, Andy to decide; (5) register-kalshi-cron.ps1 once; BETBIG open items.
Updated: Sat 2026-12-12 ~4:45 PM PT (Claude Team 2, W14 SAT SYNTHESIS + CARD lane CLOSED; next = SUN AM recapture + placement, fresh chat).
## W14 Saturday synthesis (12/12, done)
- MIA QB CLOSED: Willis NOT activated from IR by Sat 4 PM ET deadline -> Kyle McCord starts (RotoWire/PBP/Phinsider 12/12). Gate manual qb_status_confirmed = done (bak .bak-claude-20261212-mqb).
- Card reports/bets/2026-w14-card.md (BKR + BEO only, DKP exposure groups honored). Builders: scratch/w14_build_card.py (tickets + computed prices + self-check), w14_write_card.py, w14_sat_compact.py (per-game digest -> scratch/w14-synthesis-digest-sat.md), w14_prop_lookup.py / w14_pb_lookup.py (BEO/BKR/Props Builder lookups).
- PR plays (Wed FTN fair vs BKR 12/12, S14 >=2 pts): DET -9.5 (2.4; Gibbs Q risk), NYG +9 (2.0), LAC@LV O43.5 (2.0), BUF@GB U51 (2.6). LEAN single: KC@CIN U48.5 BEO -105 (rain HIGH, Caesars sharp U47.5).
- Tickets proposed ($160 total): 4 PR singles $20 BKR (+ optional E $20 BEO); Morning BKR $10 DET -9.5/SF ML/BUF ML +350; Afternoon BKR $10 NYG +9/O43.5/BUF ML +549 (dup BUF cap flagged); SC 5-team BKR $15 DET -9.5/MIA +15.5/TB +2/LV -3/CLE -3 +2488 (+$10 2-team RR); BEO 4-leg $5 Ayomanor o32.5 rec yds/Egbuka o45.5 rec yds/K. Walker o82.5 rush/Chase Brown u28.5 rush +1112; SNF BUF@GB BKR SGP ladder T1 $10 +990 / T2 $5 +2618 / T3 $5 +9640 (est., under script).
- SC contest five: DET -9.5, MIA +16.5, CAR -5.5 (contest only; NO@CAR DKP group), TB +2.5, LV -3; alt CLE -3.5. Middle: SC SEA -7 vs BKR -9. S14 flag: only DET is a PLAY at BKR numbers.
- Skipped: Dog RR, Master RR, Hybrid, afternoon BEO stack. Deferred: ATD 7e/8a/8b to Sun AM (BKR no ATD; BEO thin); MNF PIT@JAX ladder to MON chat.
- Conflicts left off: ATL +3 sharp x3 vs model CLE; CHI@MIA model over vs sharp under + wind; PIT@JAX model over vs 31 mm rain; IND@PHI O42.5 lean 1.8.
- Roster vet --card: PASS (9 player legs). Gate saturday rerun: RED 2 = E10, S2 (BEO thin ATL@CLE/CHI@MIA/PIT@JAX). M-qb cleared. Report reports/intel/gates/w14-final-gate-saturday.md.
## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Git: fresh GIT_INDEX_FILE (tmp); read-tree HEAD; add ONLY named files; write-tree; commit-tree; write ref. Re-read HEAD right before committing (Bowl Mania lane shares branch). Last push 12/12 ~12:15 PM PT through 8554a3bc. Main .git/index has 524 staged deletions + 75 MM not from Team 2: never commit them. 12/12 ~23:00Z another agent (author Andy Rose) committed+pushed 42da469f 'Cleanup: commit pending worktree work' (1418 A + 173 M, no deletions) and 59cd029c (swept Team 2's STATE.md); it left an empty .git/index.lock (23:07:51Z) that blocks main-index git ops until deleted (needs delete permission). Team 2 synthesis commit 83d0fddc on top, NOT pushed.
- Cleanup commit 42da469f (12/12, Andy OK): 1418 new + 173 modified text files <=1 MB. Excluded scratch/, media, archives/snapshots, .bak, logs, >1 MB, data/intake-drop, data/research-intel/source-evidence (BetOnline session JWTs: never commit). Main-index 'D' entries are index-only (files still on disk; ~490 identical to HEAD). Pushed through the W14 synthesis commit.
- Python 3.12 = %TEMP%\py312b\Scripts\python.exe (Windows); VM python3 works for roster_vet + final_gate_check. Captures: BKR npm run props:bkr:launch + node scripts/props/cron-bkr-scrape.mjs (9222); BEO npm run props:bol:launch + runbolprops.cmd --week N --date D (9223); DKP 9224.
## Standing decisions
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. Podcasts = Antigravity $0 sweep only. Brandon Anderson excluded.
- R13-1 PR straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash. BKR props = same-game only; multi-game prop stacks = BEO, <=2 legs/game.
- W13 OPEN: BKR #742945715 ($25, +229, 1 OPEN slot); ledger PENDING. Alejandro owes Andy $116.82.
## W14 betting state
- DKP PENDING (exposure): 8-pick $10->$712; 9-pick W2 $10->$554 (Cook TD SNF last leg); 6-pick X1 $10->$276; 6-pick H1 $9.99->$390. No DKP/FD wagers this weekend.
- Pools: plan-2026-w14.json (W14 picks NOT entered); Sat 10 PM re-check trigger trig_01Kr8wzCSzL3HRd7TdTZwbro. Antigravity HELD Fezzik WAS +8.5 teaser.
## Next steps
1. SUN AM (fresh chat): BEO re-capture (fuller boards; clears S2) + availability refresh; recheck Gibbs (DET -9.5 edge shrinks if OUT), Bowers, Jacobs; reprice card; build 7e ATD / 8a FTD from the new BEO board; roster_vet --strict again before placement talk. Cook TD hedge decision if 9/8-pick alive into SNF.
2. After Andy places: recommendation ledger (project doc claude/recommendation-ledger-2026.md), D-numbered divergences.
3. MON: MNF PIT@JAX ladder (weather vs model total). Mon/Tue: settle W14; sync-placed-wagers-to-bankroll.mjs NOT run (Supabase, needs OK). No push without Andy's OK.
## Backlog
- dkp-event-feed alt-total decode; roster_vet NAME_RE false BLOCKs (Ward/Tate); vet --card overwrites w14-roster-vet.json (add --out; bak .bak-claude-20261212-card); BKR new-site ATD markets not captured; BKR game-special 'unknown'; Props Builder has yardage only (no receptions); settle_from_mobile_state.py OPEN-leg skip; OddsPapi rush/rec mislabels.
