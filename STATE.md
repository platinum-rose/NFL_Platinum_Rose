# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Tue 2026-12-08 ~8:00 AM PT (Claude Team 2, lane 1 W13 post-mortem: DONE). NEXT = lane 2 (W14 ingest), new chat Wed 12/9.

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Device git (proven 12/7): G='git -c core.fsmonitor=false -c core.untrackedCache=false'; GIT_INDEX_FILE=$HOME/<idx> (not a copy of .git/index); $G read-tree HEAD; add ONLY named changed files; write-tree; commit-tree; verify 40-hex sha before writing .git/refs/heads/<branch>; push. Full add -A times out.
- Python 3.12: /sessions disk ($HOME) was FULL 12/8 (uv venv failed: no space). Use /tmp instead: `UV_CACHE_DIR=/tmp/uvcache UV_PYTHON_INSTALL_DIR=/tmp/uvpy uv venv -q --python 3.12 /tmp/py312 && VIRTUAL_ENV=/tmp/py312 uv pip install -q beautifulsoup4 python-docx requests lxml`; run scripts with /tmp/py312/bin/python. Node = system node.

## Standing decisions
- Rules grade OFFICIAL placed tickets only; flags after placement. Max 2 OPEN slots per parlay. Single-book stacks; cross-game props at BEO. Podcasts = Antigravity $0 sweep only. One grader for settlement.
- SC report = v4 layout (locked 10/31). Master Intel = locked W11 layout.
- Active from W14 (rules/rules-2026.json): R13-1 Platinum Rose straight first (bet each PR play straight 1u before any parlay uses the game; no leg opposite a same-week PR play). R13-3 Andy-only legs ride paper (cash parlay legs must be AI-backed: AI record/PR/LEAN list). R11-1 AMENDED: max $60 cash per game per week on single-game tickets (singles, SGPs, same-game pick'em combos, live); multi-game parlays fall under S1/R12-1.

## W13 — closed
- Close-out FINAL: reports/bets/2026-w13-closeout-draft.md. Post-mortem page reports/bets/season-recap/week13-post-mortem.html (cfg_w13/recaps_w13 still AUTO DRAFT text); scorecard work/w13/scorecard_w13.md.
- Cash: 45 settled, 0 won, $612.98 staked, $14.63 back (SC RR), net -$598.35. All tickets (ledger): 47 settled, -$588.31. Bankroll.mjs week -$383.62, season -$1,063.58.
- Grades: Platinum Rose 3-1; official SC 3-2; AI SC 3-2; GTMH sides 6-7, totals 6-7. Paper 41 settled, 8 won, -$275.31.
- Alejandro W13 -$44.95 (9 splits incl. MNF #1022350347) -> he owes Andy $116.82.
- Ledger fix 12/8: BKR #742945715 had been auto-settled `win` +$57.31 at 12/7 23:30 PT although its slot is OPEN; reverted to PENDING (backup scratch/user-placed-wagers-2026.json.bak-claude-20261208-revert715). public/ copy already PENDING.
- STILL OPEN: BKR #742945715 (Under 63 WON + 1 OPEN slot, $25; fill with a TNF/W14 leg). Paper paper_w13_open_a / _open_c.

## W14 prep started in lane 1
- data/generated/team-dossiers/w14-slate.json DRAFTED from public/schedule.json (fetched 12/1, no odds) — operator_confirmed=false. 15 games, byes ARI, DAL; TNF MIN @ NE Thu 12/10 5:15 PM PT; MNF PIT @ JAX. Lane 2 refreshes kickoffs/odds and gets Andy's confirm.
- Antigravity W14 pass 1 (Tuesday) prompt: agents/dev/ANTIGRAVITY_W14_PASS1_PODCAST_SWEEP.md (due Wed 12/9 12:00 PM PT) -> report reports/intel/antigravity-w14-pass1-podcast-article-sweep.md. Pass 2 Thu/Fri (lane 5).

## NEXT = lane 2 (Wed 12/9): W14 ingest
ESPN rosters + `roster:vet --strict`, confirm w14-slate, Wednesday cadence, fair-line model (FTN EPA/play, HFA 1.5), futures W14 hedge flag (playoff odds engine M2), ingest Antigravity pass 1 output. Then lanes 3-7 per handoffs/2026-12-07-1400-team2-lean-sync-w14-START-HERE.md.

## Backlog
- settle_from_mobile_state.py: skip tickets with an OPEN leg (caused the #742945715 bad settle); mixed-funding profit writes 0.00 (FDP 01A2533F set by hand).
- Crosscheck W13 warn 6: paper leg statuses left PENDING on settled tickets (open_y/z SEA ML, Charbonnet promo stacks); rush_rec_yds stat key missing in recap grader; lib grader lacks "other" market.
- OddsPapi parser mislabels some rush/rec-yds rows; Supabase game_splits + user_picks(EXPERT) empty for W13; locked-card-week-11.json missing; props-ingestion hardening; roster_vet plain-name gap.
Older context: scratch/STATE.md.bak-claude-20261208-lane1.
