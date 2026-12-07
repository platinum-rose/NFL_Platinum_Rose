# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Mon 2026-12-07 ~1:25 PM PT (Claude Team 2 / H2C2, same chat continues after MNF). All W13 real + paper tickets settled except MNF ones; post-mortem pipeline pre-run (page builds); close-out draft updated. NEXT = after MNF: settle RR + 3 MNF paper stacks, rerun postmortem.py --fetch.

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

## W13 tickets (ledger data/official-picks/user-placed-wagers-2026.json; paper = paper-wagers-2026.json)
- Settled Mon 8:03 AM via `python3 scripts/settle_from_mobile_state.py --apply` (one grader; dry run = `node scripts/reconcile-settlement.mjs --week 13 --dry-run`). Ledger backup scratch/user-placed-wagers-2026.json.bak-claude-20261207-settle.
- W13 cash: 32 tickets $463.07; 31 settled ALL LOST -$448.07 (Andy -$408.12, Alejandro -$39.95). NE +9.5 free bet WON +$13.04. Promo DKP 4 TNF tickets $49.94 -> $0.
- ONLY PENDING: SC RR #742856607 ($15; DET+SF cashed $4.83; SEA+DET / SEA+SF ride on SEA -6.5 MNF). round_robin.combinations already set. After MNF: rerun the dry run, then --apply --only 742856607.
- Trackers regenerated + data wagers copied to public/ (Mon 8:05 AM). Alejandro tracker publish = Windows `npm run tracker:alejandro:publish` (not run from device).

## W13 close-out — draft reports/bets/2026-w13-closeout-draft.md (updated 1:25 PM)
- Cash (pipeline convention incl. DKP winnings-balance): 35 settled, 0 won, -$498.01; bankroll.mjs week -$328.25 (21 counted), season -$1,008.21.
- Paper ledger settled from tracker grades: 38 settled, 8 won, $480 -> $224.69; 5 pending (open_a, open_c, 3 MNF stacks). Paper SC 2-team RR regraded by pairs ($11.27 win).
- Platinum Rose 3-1. GTMH sides 6-6, totals 5-7 (DAL@SEA pending). Official SC five 2-2 + SEA -6.5; AI five 3-2.
- Alejandro: W13 -$39.95 -> he owes Andy $111.82 (W9 ledger $10 vs statement $15 gap noted). No statement issued.
- R11-1: HOU@PIT $73.01, KC@LAR $112.17 over $60; as written all 14 games over. Andy decides wording. Rules check: S1/R12-1/R12-2/R12-3 all broken (details in draft).
- Post-mortem pre-run: espn_week, crosscheck (5 blocks = MNF legs only), build, paper.py, rules, scorecard, gen_cfg (cfg_w13/recaps_w13 AUTO DRAFT), page built. Fixed ai-proposals/2026-w13.json (23 legs missing dir/player).

## NEXT
1. After MNF: `node scripts/reconcile-settlement.mjs --week 13 --dry-run`, then `python3 scripts/settle_from_mobile_state.py --apply --only 742856607`; settle the 3 MNF paper stacks the same way as today; regenerate trackers; copy wagers to public/; Alejandro publish (Windows).
2. `$HOME/py312/bin/python reports/bets/season-recap/scripts/postmortem.py --week 13 --fetch` (page refreshes); fill DAL@SEA grades in the draft; Andy picks up to 3 R13 rules + R11-1 wording.
3. Backlog: Supabase game_splits + user_picks(EXPERT) empty for W13; locked-card-week-11.json missing; props-ingestion hardening; roster_vet plain-name gap.
Older context: scratch/STATE.md.bak-claude-20261207-0830.
