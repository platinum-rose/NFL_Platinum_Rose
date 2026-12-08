# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Mon 2026-12-07 ~9:05 PM PT (Claude Team 2 / H2C2). W13 fully settled incl. MNF (SEA 36-10 DAL); only BKR open-spot #742945715 stays open. Chat closed; NEXT = lane 1.

## Repo
- Branch `claude/w5-prop-cards-2026-10-11` (see git log for the last pushed sha). Device git (proven 12/7): G='git -c core.fsmonitor=false -c core.untrackedCache=false'; GIT_INDEX_FILE=$HOME/<idx> (NOT /tmp, NOT a copy of .git/index: it lacks 124 tracked files); $G read-tree HEAD; add ONLY changed files (find -newermt @<HEAD ct>, prune .chrome-bkr/scratch, drop check-ignore hits); write-tree; commit-tree; verify 40-hex sha BEFORE echo-ing it into .git/refs/heads/<branch>; push. Full add -A times out.
- Device python3 = 3.10; repo build/check scripts need 3.12: use `$HOME/py312/bin/python` (uv venv: bs4, python-docx, requests, lxml). $HOME is per session: if missing, `uv venv --python 3.12 $HOME/py312 && VIRTUAL_ENV=$HOME/py312 uv pip install beautifulsoup4 python-docx requests lxml`. Node scripts run with system node.

## Standing decisions
- Rules R11-1/R12-x grade OFFICIAL placed tickets only; flags after placement. Max 2 OPEN slots per parlay. Single-book stacks; cross-game props at BEO. Podcasts = Antigravity $0 sweep only.
- SC report = v4 layout (locked 10/31). Master Intel = locked W11 layout.

## W13 reports (Sat 12/5) — dist/nfl_week13_master_packet/ ; gates PASS (roster vet, layout lock, SC)
- Rebuild order: scripts/master-intel/pull_backfill_from_packets.py -> verify_expert_rows.py -> expert_narratives_from_picks.py -> synth_to_report_inputs.py (--sc DET,JAX,SF,PIT,MIA --sc-alt NO,CAR) -> build.py --week 13 --date 2026-12-05 -> check_layout_lock.py / check_sc_report.py. Confirm "site: wrote 29 pages".
- Lead summary = reports/intel/w13-week-summary.md. Platinum Rose = 4 Unders (JAX@CHI 43.5, CIN@CLE 40.5, GB@NO 44, HOU@PIT 36.5); all spreads LEAN. Prop stacks: reports/bets/2026-w13-prop-stacks.md.
- Fixed 12/5: projection sign bug (unprefixed fair lines) in synth_to_report_inputs.py; build_site week-summary injection + #sc-exp link guard.

## W13 settlement (done)
- Ledger data/official-picks/user-placed-wagers-2026.json (backups scratch/*.bak-claude-20261207-*). Graded with `python3 scripts/settle_from_mobile_state.py --apply` after the reconcile dry run. W13 all tickets: 47 settled, net -$588.31.
- MNF DAL@SEA (Andy built 11 live/pregame tickets 3-5:45 PM, $127.97 cash): all lost except BKR #742945715. SC RR #742856607 returned $14.63 on $15 (DET+SF, SEA+DET, SEA+SF).
- STILL OPEN: BKR #742945715 = live DAL@SEA Under 63 (WON) + 1 OPEN slot ($25, shows OPEN on trackers; fill with a TNF/W14 leg; never auto-settles while the slot is open). #742945761 (DAL +4 live + open slot) LOST.
- FDP 01A2533F: mixed funding ($3 cash + $2 Predicts Bonus); profit set to -3.00 by hand (settle script writes 0.00 on mixed tickets: backlog).
- Paper: 41 W13 paper tickets settled; paper_w13_open_a / _open_c still open (open slots).
- Trackers (mobile, desktop, Alejandro local) regenerated; public/ wagers copied. Andy: run `npm run tracker:alejandro:publish` on Windows.
- Alejandro W13: -$44.95 (9 splits incl. MNF #1022350347) -> he owes Andy $116.82 (from PR-2026-W10-AL +$3.06; W9 ledger $10 vs statement $15 gap noted).
- R11-1: DAL@SEA $127.97 cash (way over $60); HOU@PIT $73.01, KC@LAR $112.17. S1/R12-1 hits on the 6-/8-/9-leg BEO tickets.

## W13 close-out draft: reports/bets/2026-w13-closeout-draft.md (pre-MNF numbers; lane 1 finalizes)
- Pre-run of postmortem.py done (page builds); cfg_w13/recaps_w13 AUTO DRAFT regenerate. Fixed ai-proposals/2026-w13.json (23 legs).
- Platinum Rose 3-1. Official SC five 3-2 (SEA -6.5 covered). AI five 3-2. GTMH: DAL +7 lost, DAL@SEA U51.5 won (46) -> sides 6-7, totals 6-7.

## NEXT = lane 1 (handoffs/2026-12-07-1400-team2-lean-sync-w14-START-HERE.md), new chat Tue 12/8
1. `$HOME/py312/bin/python reports/bets/season-recap/scripts/postmortem.py --week 13 --fetch` (recreate $HOME/py312 if missing; restore the 13 W13 box-score files with `git show HEAD:` if --fetch rewrites them), scorecard, finalize the close-out draft with MNF; Andy picks up to 3 R13 rules + R11-1 wording. Antigravity sweep #1 prompt (Tue).
2. Backlog: settle_from_mobile_state.py mixed-funding profit; OddsPapi parser mislabels some rush/rec-yds rows (DK/CZR/BOL Javonte 11.5, Charbonnet 16.5); Supabase game_splits + user_picks(EXPERT) empty for W13; locked-card-week-11.json missing; props-ingestion hardening; roster_vet plain-name gap.
Older context: scratch/STATE.md.bak-claude-20261207-2100.
