# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Tue 2026-12-08 ~9:40 PM PT (Claude Team 2, lane 4p = pickem fixes only; lane 4 gate stopped it: 3b-Wed not done). NEXT = lane 3b-Wed (Wed after 3 PM), then lane 4 TNF MIN@NE steps 1-4 (step 5 DONE). New chats.

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Device git: G='git -c core.fsmonitor=false -c core.untrackedCache=false'; GIT_INDEX_FILE=/tmp/<idx>; $G read-tree HEAD; add ONLY named files; write-tree; commit-tree; verify 40-hex sha before writing .git/refs/heads/<branch>; push. Full add -A times out. ($HOME disk full: temp files in /tmp.)
- Python 3.12 = /tmp/py312b (OK 12/8 night). Recreate: `UV_CACHE_DIR=/tmp/uvcache2 UV_PYTHON_INSTALL_DIR=/tmp/uvpy2 uv venv -q --python 3.12 /tmp/py312b && VIRTUAL_ENV=/tmp/py312b uv pip install -q numpy beautifulsoup4 python-docx requests lxml`. Node = system node.
- Capture Chromes on Windows via Desktop Commander start_process (cmd /c "cd /d E:\dev\projects\NFL_Dashboard && runbkrprops.cmd > logs\x.log 2>&1"); 9222 BKR, 9223 BOL, 9224 DKP. Claude in Chrome connected 12/8 night; FTN signed in.

## Standing decisions
- Rules grade OFFICIAL placed tickets only; flags after placement. Max 2 OPEN slots per parlay. Single-book stacks; cross-game props at BEO. Podcasts = Antigravity $0 sweep only. One grader for settlement.
- SC report = v4 layout (locked 10/31). Master Intel = locked W11 layout.
- From W14 (reports/bets/season-recap/rules/rules-2026.json): R13-1 Platinum Rose straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash only.
## W13 — closed (reports/bets/2026-w13-closeout-draft.md). STILL OPEN: BKR #742945715 ($25, +229, 1 OPEN slot) — leg 1 DAL@SEA live U63 WON (DAL 10-SEA 36) but ledger still says PENDING (not updated; no logging this lane). paper_w13_open_a/_c. Alejandro owes Andy $116.82.

## W14 lanes 2-3 (12/8) — done
- Lane 2: slate, roster vet PASS, fair_lines_w14.py Tue v0 (reports/intel/w14-model/fair-lines-w14-tue1208.json; ADJ all CARRIED from W13), futures M2 + W14-HEDGE-FLAG (Kalshi GB playoffs NO, bonus exp ~12/14 6:30 PM PT).
- Lane 3: OddsPapi props 8,202 rows (61/200 Dec requests); BOL pregate lines betonline-live-2026-12-09-week14.pregate.raw.txt; BKR data/generated/props/bookmaker-gamelines-2026-12-08-week14.raw.txt (15 games, 6:19 PM; MIN -5 -102 / o39, ML -225/+194); pools PRELIM card reports/pickem/2026-w14-pickem.md (BOL only, see below).

## Lane 3b early run (Tue 12/8 6:36-6:55 PM) — results
- Cadence: no 2026-w14-* reports yet (last = 2026-w13-wednesday-pm.md). Antigravity W14 pass 1 NOT in (due Wed noon).
- SC W14 re-run 6:38 PM: 15 games, contest_line 0 on all -> parked as data/supercontest/week-14-lines.PLACEHOLDER-no-lines-yet-20261208-1840.json; latest.json restored = W13 (verified week 13).
- FTN GP 6:37 PM via in-page API (fetch('/api/v1/stats/categories/team-offense/tables/overview?pageSize=100'), field nfl.team_offense.games): SEA 11, ARI 13, all others 12 incl DAL -> MNF DAL@SEA not ingested. Stopped; nothing pulled. Empty dir source-evidence/2026-12-08-ftn-stats-iq/raw still there.
- Pickem fixes (a)+(b) DONE Tue 12/8 lane 4p: (b) scripts/lib/pickem.mjs buildGames = latest pre-kickoff row per (game, book) by Date, then book average; invalid stamp ranks oldest + one console.warn; stale-book guard staleHours=24 (null = off); games now carry book_names/stale_books. 3 new vitests (14/14 pass), eslint clean. (a) scripts/pickem/captures-to-odds.py writes real ISO captured_at (BOL = EVENT| header stamp of its block; BKR = first ISO stamp; else file mtime with a note). odds-2026-w14-bkr-bol-1208-1830.json patched (only the 15 BOL captured_at changed, now 02:09:10-02:09:58Z).
- Pools card re-run on the same 6:09/6:19 PM lines (all 15 games 2 books, as-of 02:19:19Z): simplysportsware + yahoo swap DEN/PHI (4<->5) and KC/BUF (2<->3), EV 84.8->85.09; cbs unchanged. Still PRELIM; re-run after fresh BKR+BOL captures (lane 4 / Sat). BOL-only backup: /tmp/plan-w14-prelim-bolonly.json (device tmp only).
- BKR #742945715 slot proposal (NOT filled): BKR DET -8.5 -108 (fair DET -12, 3.5 edge vs BKR, sim cover 0.60; S14 PLAY) -> ~$83 return. TNF MIN@NE has no edge on Tue v0 (fair NE +4.5 vs +5, total 39.1 vs 39; sim 50/50) -> fails S14/R13-3 unless Wed ADJ moves it. If DET becomes a Platinum Rose play, R13-1 = bet it straight first.

## Lane 3b-Wed — still open (do after Wed 3 PM)
- Read logs/cadence-reports/2026-w14-wednesday*.md; ingest Antigravity pass 1. SC re-run (accept nonzero only). FTN GP check (need DAL 13, SEA 12) -> 39-table pull -> one-shot localhost receiver (Andy clicks Allow) -> ftn-api-to-export.py -> normalize -> validate -> manifest -> FTN context --week 14.
- fair_lines_w14.py re-run with Wed practice ADJ (re-verify NE Maye/DeVito, MIA McCord, PIT Rodgers/Rudolph, ATL Penix, TEN/DET) + BKR/BOL market; recapture BOL if lines moved.

## Backlog
- pickem: Duma slots should be (17-N)..16 (card prints 1..N); W13 standings not captured.
- settle_from_mobile_state.py: skip tickets with an OPEN leg; mixed-funding profit writes 0.00. W13 crosscheck warn 6. OddsPapi rush/rec-yds mislabels; Supabase game_splits + user_picks(EXPERT) empty W13; locked-card-week-11.json missing; roster_vet plain-name gap.
Older context: scratch/STATE.md.bak-claude-20261208-lane3; git 000510f2.
