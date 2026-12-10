# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) FIXED 9:20 PM: Andy signed in to BKR on 9222; cron-bkr-scrape on native 9222 OK (15/15, 310 s); 9223 Chrome now closed; (2) Claude in Chrome extension NOT connected 12/9 eve (FTN pulled via 9223 CDP instead); (3) cadence-report procedure belongs to the other Claude team (no W14 reports written; toolbox.mjs does not write them); (4) Warmly U39.5 speaker attribution unconfirmed.
Updated: Wed 2026-12-09 ~10:15 PM PT (Claude Team 2, FTN W14 pull, pickem, BKR 9222 check, dossier + article refresh, DONE). NEXT = verify MIN starting QB + Addison, then Thu AM re-capture before TNF (Thu 12/10 5:15 PM PT). Notes: reports/intel/w14-lane4-tnf-20261209.md

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Desktop Commander on Windows (device_bash had no connected folder). Git: fresh GIT_INDEX_FILE in %TEMP%; read-tree HEAD; add ONLY named files; write-tree; commit-tree; update-ref <new> <old full sha>. NOT pushed.
- Python 3.12 = %TEMP%\py312b\Scripts\python.exe (exists 12/9). Recreate: UV_CACHE_DIR=%TEMP%\uvcache2 UV_PYTHON_INSTALL_DIR=%TEMP%\uvpy2 uv venv -q --python 3.12 %TEMP%\py312b, then uv pip install (numpy bs4 python-docx requests lxml) with VIRTUAL_ENV set.
- Captures: runbolprops.cmd (9223). BKR: node scripts/props/cron-bkr-scrape.mjs (9222, signed in 12/9 9:20 PM; 9:21 PM run 15/15). Lines 9:21 vs 6:10: TEN@DET/CHI@MIA/MIN@NE spreads same (MIN@NE o40 -107/u40 -108); NYG@SEA SEA -7.5; DEN@NYJ total 43. No S14 call changes. Check ports first: Invoke-RestMethod http://127.0.0.1:<port>/json/list.

## Standing decisions
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. Podcasts = Antigravity $0 sweep only. Brandon Anderson stays excluded (picks -> dropped).
- From W14: R13-1 Platinum Rose straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash only.
- W13 OPEN: BKR #742945715 ($25, +229, 1 OPEN slot); leg 1 DAL@SEA U63 WON but ledger still PENDING (no logging done). Alejandro owes Andy $116.82.

## W14 lane 4 (12/9) - done
- Cadence Wed report absent (Wed 9 AM task rc 0, Wed PM 3 PM task rc 1). SC dry-run: all 15 contest_line 0 -> nothing written.
- Captures 6:10 PM: BKR (9223) bookmaker-live-2026-12-09-week14.json + bookmaker-gamelines-2026-12-09-week14.raw.txt; BOL betonline-live-2026-12-10-week14.pregate.raw.txt (350 rows, midweek gate <500, master not overwritten).
- Roster vet (TNF card scratch/w14-tnf-min-ne-vet-card.md): BLOCK 2 = Jordan Addison ESPN injuredReserveOrOut vs availability "Active/improving thumb" (CONFLICT) + known Tyrique Stevenson seed. Cashman Q. w14-roster-vet.json now holds this TNF-scoped run.
- Availability 23:30Z: NE Maye OUT (fibula), DeVito Active/improving; MIN Isaiah Rodgers OUT, Myles Price OUT, Cashman Q (p 0.92), Van Ginkel IR. MIN starter NOT named (Wentz/Cousins/Murray Active).
- Fair lines fair-lines-w14-wed1814.json (MKT dk-lines-2026-12-08-1147, BKR 12/9 6:10 PM): MIN@NE fair NE +4.5/39.1 vs BKR +4.5/40 (-108/-108, o40 -103/u40 -113) -> edge 0.0, S14 FAIL; MIN ADJ +0.5 "Cousins" CARRIED/unverified.
- S14 vs live BKR: TEN@DET DET -9 -113 fair -11.8 edge 2.8 (was -8.5 Tue) = PLAY; CHI@MIA MIA +16 -109 fair +13.9 edge 2.1 = PLAY (new). All others < 2. Model output only, no proposal made.

## FTN W14 pull (12/9 ~6:55 PM) - done
- data/research-intel/source-evidence/2026-12-09-ftn-stats-iq: 39/39 tables, GP max 13 everywhere (12/2 = 12), headers identical to 12/2 manifest; manifest prep_week 14 / thru W13, status complete. Capture dirs stay UNCOMMITTED (12/2, 11/24 never committed).
- Route: CDP Runtime.evaluate in the FTN tab of the 9223 Chrome (%TEMP%\ftn-cdp-eval.mjs + ftn-pull-all.js; API pageSize=500). No receiver needed. FTN added locked nfl.receiving.target_dvoa (blank) -> dropped in a scratch copy for export.
- FTN context --week 14: 39 tables, 4983 rows, 0 unmapped. 10:10 PM refresh: team dossiers --week=14 (32, FTN thru W13, availability 12/9 23:30Z; impact_digest source stuck at 10/22 = broken/retired) + article review --since 12/8 08Z (202 articles thru 8:47 PM 12/9, 60 selections, 4 actual picks, 273 market leads).
- Pickem re-run (8 PM, offline): odds-2026-w14-bkr-bol-1209-1810.json (BKR 12/9 6:10 PM + BOL 6:08 PM, 15/15) -> plan-2026-w14.json + reports/pickem/2026-w14-pickem.md. Same 15 sides all pools (all favorites, 0 flips, 0 leans); SSW/Yahoo conf swaps only: CAR 11/SF 10, KC 5/LV 4, BUF 3/PHI 2. SSW EV 85.12->84.95.
- Fair lines fair-lines-w14-wed-ftn14.json (FTN EPA/PLY 12-09, MKT dk-lines-2026-12-08-1147, BKR 12/9 6:10 PM raw): MIN@NE fair NE +4.7/39.1 vs BKR +4.5/40 -> -0.2 FAIL; TEN@DET fair -11.9 vs BKR -9 -> 2.9 PLAY; CHI@MIA fair +14.5 vs BKR +16 -> 1.5 now FAIL (was 2.1). No other game >= 2. Model only, no proposal.

## Lane 3b-Wed (12/9) carry-over
- Antigravity pass 1+1b verified ($0); HELD Fezzik WAS +8.5 teaser (Daniels Q). Wed ADJ: ATL -1.0, DET -0.5, NE -4.5, PIT -1.0, MIA -1.5 (starter TBD), WAS -0.5, NO -2.5. Pickem SUPERSEDED by 12/9 7:30 PM re-run below.

## Next steps (Andy offsite: MIN QB/Addison verify + cron-bkr CDP_PORT / roster_vet --out fixes need no input)
1. Verify MIN starter + Addison; Thu AM re-capture BKR/BOL; re-run fair lines (OUT_NAME=fair-lines-w14-thu<hhmm>.json); pickem re-run again after Thu capture if lines move.
2. Thu re-runs use the 12-09 FTN automatically (script picks latest capture dir).

## Backlog
- roster_vet NAME_RE opponent-context false BLOCKs (Ward/Tate); Tyrique Stevenson seed; vet --card overwrites full-slate w14-roster-vet.json (add --out). cron-bkr-scrape port hardcoded 9222 (add a CDP_PORT env).
- pickem: Duma slots (17-N)..16; W13 standings not captured. settle_from_mobile_state.py OPEN-leg skip + mixed-funding 0.00. OddsPapi rush/rec mislabels; roster_vet plain-name gap.
Older context: git edaed2e5 (lane 4 eve), b658ee7a (lane 3b-Wed STATE).
