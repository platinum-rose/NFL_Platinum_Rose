# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Tue 2026-12-08 ~6:25 PM PT (Claude Team 2, lane 3 W14 captures, Tue-night part). NEXT = lane 3b (Wed) then lane 4 (TNF MIN@NE), new chats.

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Device git: G='git -c core.fsmonitor=false -c core.untrackedCache=false'; GIT_INDEX_FILE=/tmp/<idx>; $G read-tree HEAD; add ONLY named files; write-tree; commit-tree; verify 40-hex sha before writing .git/refs/heads/<branch>; push. Full add -A times out. ($HOME disk full: keep temp files in /tmp.)
- Python 3.12 = /tmp/py312b (12/8; /tmp/py312 is owned by nobody, read-only). Recreate: `UV_CACHE_DIR=/tmp/uvcache2 UV_PYTHON_INSTALL_DIR=/tmp/uvpy2 uv venv -q --python 3.12 /tmp/py312b && VIRTUAL_ENV=/tmp/py312b uv pip install -q numpy beautifulsoup4 python-docx requests lxml`. If /tmp/py312b is also unwritable, use a new name. Node = system node.
- Capture Chromes run on Windows; drive them from Desktop Commander start_process (cmd /c "cd /d E:\dev\projects\NFL_Dashboard && runbkrprops.cmd > logs\x.log 2>&1"). 12/8: 9222 BKR UP, 9223 BOL UP, 9224 DKP down. Claude in Chrome extension NOT connected 12/8.

## Standing decisions
- Rules grade OFFICIAL placed tickets only; flags after placement. Max 2 OPEN slots per parlay. Single-book stacks; cross-game props at BEO. Podcasts = Antigravity $0 sweep only. One grader for settlement.
- SC report = v4 layout (locked 10/31). Master Intel = locked W11 layout.
- From W14 (rules/rules-2026.json): R13-1 Platinum Rose straight first; R13-3 Andy-only legs ride paper; R11-1 AMENDED max $60 cash per game per week on single-game tickets.
## W13 — closed (details: reports/bets/2026-w13-closeout-draft.md). STILL OPEN: BKR #742945715 ($25, 1 OPEN slot; fill with a TNF/W14 leg); paper_w13_open_a / _open_c. Alejandro owes Andy $116.82.

## W14 lane 2 (12/8) — done (details in git e5180fe3 STATE): slate confirmed; roster vet PASS; fair_lines_w14.py TUESDAY v0; futures M2 + W14-HEDGE-FLAG (Kalshi GB playoffs NO candidate, bonus exp ~12/14 6:30 PM PT).

## W14 lane 3 (Tue 12/8 night) — done
- OddsPapi: oddspapi-props-2026-12-08-1808-week14.json/.md, 8,202 rows (DK/BOV; BOL 2 rows midweek). 61/200 requests used in Dec.
- BOL runbolprops: gate FAIL 146 rows (normal midweek); game lines kept in betonline-live-2026-12-09-week14.pregate.raw.txt. Balance captured.
- BKR runbkrprops: OK on rerun 6:20 PM after Andy signed in: bookmaker-live-2026-12-08-week14.json + bookmaker-gamelines-2026-12-08-week14.raw.txt (15 games). MIN@NE BKR MIN -5 -102 / o39, ML -225/+194.
- SC W14: sheet posted but every contest_line = 0 (lines not set yet). Ingest output parked as data/supercontest/week-14-lines.PLACEHOLDER-no-lines-yet-20261208.json; latest.json restored to W13. Re-run `node agents/supercontest-lines-ingest.js` once lines show (Wed); verify nonzero lines.
- Pools: data/pickem/odds/odds-2026-w14-bkr-bol-1208-1830.json (BKR+BOL ML, 30 rows; card header still says bol-pregate, win% unchanged -> check pickem-card book averaging) -> reports/pickem/2026-w14-pickem.md + plan-2026-w14.json. PRELIM, market only (all favorites, 0 leans). Card prints 15..1 for the Duma; Duma real slots = card +1 (16..2; lib assignSlots ignores the (17-N)..16 rule -> backlog). Standings shown are W12; W13 not captured. No picks entered.

## Lane 3b (Wed 12/9) — open
- Cadence: Wed 9 AM + 3 PM Toolbox runs -> logs/cadence-reports/2026-w14-wednesday*.md (last runs were W13, 12/2). Antigravity pass 1 (due Wed noon) -> reports/intel/antigravity-w14-pass1-podcast-article-sweep.md: NOT IN at 6 PM Tue.
- FTN Stats IQ thru W13: Andy signed in 12/8; 39 tables / 4,988 rows pulled in-page (team GP 12 for most; SEA 11, ARI 13 -> validate vs schedule) but NOT saved: blob download silently failed, local POST + clipboard hit Chrome permission prompts. Empty dir source-evidence/2026-12-08-ftn-stats-iq/raw. Re-pull in lane 3b (needs Andy to allow the prompt). Method: page-context fetch of /api/v1/stats/categories/<cat>/tables/<sub>?season=2026&seasonType=REG (qualified=true for player tables) -> bundle -> scripts/ftn-api-to-export.py -> normalize -> validate (runbook docs/CODEX_FTN_STATS_IQ_CAPTURE_RUNBOOK.md); prior good = source-evidence/2026-12-02-ftn-stats-iq.
- SC W14 lines; fair_lines_w14.py re-run with Wed practice-report ADJ + BOL/BKR market.
- BKR #742945715 open slot: propose a leg only after BKR lines are in; fill only with Andy's OK.

## Backlog
- settle_from_mobile_state.py: skip tickets with an OPEN leg; mixed-funding profit writes 0.00.
- W13 crosscheck warn 6: paper leg statuses PENDING on settled tickets; rush_rec_yds key missing in recap grader; lib grader lacks "other" market.
- OddsPapi parser mislabels some rush/rec-yds rows; Supabase game_splits + user_picks(EXPERT) empty W13; locked-card-week-11.json missing; roster_vet plain-name gap.
- pickem lib: Duma slot scale should be (17-N)..16 (pools-2026.json scoring note); card uses 1..N.
Older context: scratch/STATE.md.bak-claude-20261208-lane3.
