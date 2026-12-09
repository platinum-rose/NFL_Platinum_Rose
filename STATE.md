# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Tue 2026-12-08 ~12:10 PM PT (Claude Team 2, lane 2 W14 ingest: DONE except items waiting on Wed). NEXT = lane 3 (captures), new chat.

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Device git: G='git -c core.fsmonitor=false -c core.untrackedCache=false'; GIT_INDEX_FILE=/tmp/<idx>; $G read-tree HEAD; add ONLY named files; write-tree; commit-tree; verify 40-hex sha before writing .git/refs/heads/<branch>; push. Full add -A times out. ($HOME disk full: keep temp files in /tmp.)
- Python 3.12 = /tmp/py312b (12/8; /tmp/py312 is owned by nobody, read-only). Recreate: `UV_CACHE_DIR=/tmp/uvcache2 UV_PYTHON_INSTALL_DIR=/tmp/uvpy2 uv venv -q --python 3.12 /tmp/py312b && VIRTUAL_ENV=/tmp/py312b uv pip install -q numpy beautifulsoup4 python-docx requests lxml`. If /tmp/py312b is also unwritable, use a new name. Node = system node.

## Standing decisions
- Rules grade OFFICIAL placed tickets only; flags after placement. Max 2 OPEN slots per parlay. Single-book stacks; cross-game props at BEO. Podcasts = Antigravity $0 sweep only. One grader for settlement.
- SC report = v4 layout (locked 10/31). Master Intel = locked W11 layout.
- From W14 (rules/rules-2026.json): R13-1 Platinum Rose straight first; R13-3 Andy-only legs ride paper; R11-1 AMENDED max $60 cash per game per week on single-game tickets.

## W13 — closed (details: reports/bets/2026-w13-closeout-draft.md). STILL OPEN: BKR #742945715 ($25, 1 OPEN slot; fill with a TNF/W14 leg); paper_w13_open_a / _open_c. Alejandro owes Andy $116.82.

## W14 lane 2 (12/8) — done
- w14-slate.json REFRESHED from ESPN scoreboard (kickoffs + DK current via ESPN, 11:47 AM PT). 15 games, byes ARI/DAL. CONFIRMED by Andy 12/8 6:01 PM PT (operator_confirmed=true). Changes vs draft: KC@CIN now Sun 10:00 AM PT (draft said 1:25). open_* = DK first-posted (often summer lookahead), not this week's open. CHI@MIA MIA +16.5 (ML -2500/+1180): check MIA QB.
- Rosters: ESPN fetch 12/8 19:46Z (2,571 players) + roster:vet --strict PASS (0 blocking; info: Singletary NYG vs ESPN KC; 5 unverified depth names).
- Fair lines: reports/intel/w14-model/fair_lines_w14.py (TUESDAY v0) -> fair-lines-w14-tue1208.json. SRS/YPP thru W13; FTN EPA/play = 12/2 export (thru W12, STALE); HFA 1.5; market = DK via slate (dk-lines-2026-12-08-1147.json). ADJ = W13 QB/long-term set CARRIED (NE -4.5, NO -2.5, MIA -1.5, LAR -1.5, PIT -1, SEA -1, CLE -0.5, WAS -0.5, MIN +0.5, ATL +0.5); week-only injuries dropped. Biggest raw edges (pre-injury, not plays): DET +3.5 vs TEN, MIA +2.6 (suspect: QB), CAR +1.9, TB +1.6.
- Futures M2 re-run (40k sims, W14-18): m2/PLAYOFF-ODDS.md, playoff-odds-2026-12-08.json, W14-HEDGE-FLAG.md (flag only). 12/3 outputs in m2/archive-2026-12-03/. GB 29.0% (BUF@GB: 42.0 W / 19.9 L), SEA 43.7, LAR 37.3, CLE 55.9. Candidate A = Kalshi GB playoffs NO ~69c (fair 71%) if the bonus is unused (expires ~12/14 6:30 PM PT). FPI column = stale 12/3 snapshot.

## Waiting / not done in lane 2
- Wednesday cadence: Windows tasks Wed 9:00 AM (sweep/articles/bookmarks) + 3:00 PM (practice reports, starters, Kalshi/Polymarket, Alpha packet). Not run Tuesday (no practice reports yet). Lane 3 checks they ran.
- Antigravity W14 pass 1 (due Wed 12/9 12:00 PM PT) -> reports/intel/antigravity-w14-pass1-podcast-article-sweep.md: NOT IN as of 12/8. Ingest in lane 3.
- FTN Stats IQ export thru W13 not captured (latest dir 2026-12-02). Needed before the Wed PM / Fri fair-line re-run (ADJ from practice reports).

## NEXT = lane 3 (Wed/Thu, browser): BKR/BEO/OddsPapi refresh, SC W14 lines, pools card + picks; plus Antigravity pass 1 ingest, cadence check, FTN W13 export, fair-line Wed re-run.

## Backlog
- settle_from_mobile_state.py: skip tickets with an OPEN leg; mixed-funding profit writes 0.00.
- W13 crosscheck warn 6: paper leg statuses PENDING on settled tickets; rush_rec_yds key missing in recap grader; lib grader lacks "other" market.
- OddsPapi parser mislabels some rush/rec-yds rows; Supabase game_splits + user_picks(EXPERT) empty W13; locked-card-week-11.json missing; roster_vet plain-name gap.
Older context: scratch/STATE.md.bak-claude-20261208-lane2.
