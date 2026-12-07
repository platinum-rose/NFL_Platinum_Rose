# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Mon 2026-12-07 ~7:35 AM PT (Claude Team 2 / H2C2). W13 reports built + all W13 Sunday tickets logged/reconciled; committed + pushed (see git log). NEXT = settle SNF + MNF, W13 close-out.

## Repo
- Branch `claude/w5-prop-cards-2026-10-11` (pushed 18791047, Mon 7:40 AM). Device git (proven 12/7): G='git -c core.fsmonitor=false -c core.untrackedCache=false'; GIT_INDEX_FILE=$HOME/<idx> (NOT /tmp, NOT a copy of .git/index: it lacks 124 tracked files); $G read-tree HEAD; add ONLY changed files (find -newermt @<HEAD ct>, prune .chrome-bkr/scratch, drop check-ignore hits); write-tree; commit-tree; verify 40-hex sha BEFORE echo-ing it into .git/refs/heads/<branch>; push. Full add -A times out.
- Device python3 = 3.10; repo build/check scripts need 3.12: use `$HOME/py312/bin/python` (uv venv: bs4, python-docx, requests, lxml). Node scripts run with system node.

## Standing decisions
- Rules R11-1/R12-x grade OFFICIAL placed tickets only; flags after placement. Max 2 OPEN slots per parlay. Single-book stacks; cross-game props at BEO. Podcasts = Antigravity $0 sweep only.
- SC report = v4 layout (locked 10/31). Master Intel = locked W11 layout.

## W13 reports (Sat 12/5) — dist/nfl_week13_master_packet/ ; gates PASS (roster vet, layout lock, SC)
- Rebuild order: scripts/master-intel/pull_backfill_from_packets.py -> verify_expert_rows.py -> expert_narratives_from_picks.py -> synth_to_report_inputs.py (--sc DET,JAX,SF,PIT,MIA --sc-alt NO,CAR) -> build.py --week 13 --date 2026-12-05 -> check_layout_lock.py / check_sc_report.py. Confirm "site: wrote 29 pages".
- Lead summary = reports/intel/w13-week-summary.md. Platinum Rose = 4 Unders (JAX@CHI 43.5, CIN@CLE 40.5, GB@NO 44, HOU@PIT 36.5); all spreads LEAN. Prop stacks: reports/bets/2026-w13-prop-stacks.md.
- Fixed 12/5: projection sign bug (unprefixed fair lines) in synth_to_report_inputs.py; build_site week-summary injection + #sc-exp link guard.

## W13 tickets (ledger data/official-picks/user-placed-wagers-2026.json; paper = paper-wagers-2026.json, 24 W13 AI proposals)
- Official SC five (locked-card-week-13.json): JAX +3.5, DET -5.5, SF -6.5, SEA -6.5, CAR +6.5. AI five: DET -5.5, JAX +3.5, SF -6.5, PIT +2.5, MIA +16.5.
- All books reconciled vs Andy's slips Sun AM. Settled so far: 13 losses (6 BKR, 4 BEO, 3 DKP splits). NE +9.5 BEO free bet #1021185807 WON ($13.04) — not yet settled in ledger.
- Still PENDING at session end (grade from final box scores): SNF HOU@PIT — BKR SGP #742914478 (PIT +3/O34, $40), DKP 6-pick +20% boost ($9.99->$485.20), DKP 6-pick B ($14.98->$609), BEO #1022178805 7-leg ($8.04->$458.28); afternoon DKP 75826242 (Alejandro split), 75927006, 75968969, BKR #742857115 9-leg, #742896973 SGP+, BEO #1022105852 (tracker showed these burnt Sun ~4:50 PM — settle); MNF DAL@SEA — SC RR #742856607 (DET+SF cashed $4.83; SEA/CAR pairs).
- Alejandro splits W13: DKP 75697753, 75725999, 75748840, 75826242; BEO #1021965803, #1022048455. Rolling balance (no per-ticket settlement).
- R11-1 flag: HOU@PIT single-game cash $73.01 (> $60) for the Tue review.
- Trackers: mobile `node scripts/generate-live-tracker-mobile.mjs`; desktop `node scripts/generate-live-tracker.mjs` (public/live-tracker-sunday.html, reload after each new ticket); Alejandro `npm run tracker:alejandro:publish` (Windows). Copy data wagers -> public/user-placed-wagers-2026.json after edits.

## NEXT
1. Settle SNF tickets + the 6 burnt afternoon tickets + NE free bet win from final box scores; MNF DAL@SEA (RR) Tue AM; republish both trackers.
2. W13 close-out: end-of-week betting analysis (BETTING_LESSONS_LEARNED), grade Platinum Rose/GTMH/AI SC five + paper proposals, Alejandro balance, R11-1 review.
3. Backlog: Supabase game_splits + user_picks(EXPERT) empty for W13 (backfilled from packets); locked-card-week-11.json missing; tracker RR needs round_robin.combinations on new RR tickets; props-ingestion hardening; roster_vet plain-name gap.
Older context: scratch/STATE.md.bak-claude-20261207-0730.
