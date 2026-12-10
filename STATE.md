# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) Bookmaker login lives in the 9223 Chrome; the 9222 Chrome (relaunched by cron-bkr-scrape) is logged OUT, so scheduled NFL_Bookmaker_SGP_Sync keeps failing - sign in on 9222 or keep using a 9223 copy; (2) FTN sign-in + 39-table pull + receiver Allow click; (3) cadence-report procedure belongs to the other Claude team (no W14 reports written; toolbox.mjs does not write them); (4) Warmly U39.5 speaker attribution unconfirmed.
Updated: Wed 2026-12-09 ~6:20 PM PT (Claude Team 2, lane 4 TNF). NEXT = verify MIN starting QB + Addison, then Thu AM re-capture before TNF (Thu 12/10 5:15 PM PT). Notes: reports/intel/w14-lane4-tnf-20261209.md

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Desktop Commander on Windows (device_bash had no connected folder). Git: fresh GIT_INDEX_FILE in %TEMP%; read-tree HEAD; add ONLY named files; write-tree; commit-tree; update-ref <new> <old full sha>. NOT pushed.
- Python 3.12 = %TEMP%\py312b\Scripts\python.exe (exists 12/9). Recreate: UV_CACHE_DIR=%TEMP%\uvcache2 UV_PYTHON_INSTALL_DIR=%TEMP%\uvpy2 uv venv -q --python 3.12 %TEMP%\py312b, then uv pip install (numpy bs4 python-docx requests lxml) with VIRTUAL_ENV set.
- Captures: runbolprops.cmd (9223). BKR on 9223: copy scripts/props/cron-bkr-scrape.mjs with 9222->9223 to a temp .mjs in scripts/props, run, delete (done 12/9 6:12 PM, 103 s, 15/15 games). Check ports first: Invoke-RestMethod http://127.0.0.1:<port>/json/list.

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
- FTN: newest capture data/research-intel/source-evidence/2026-12-02-ftn-stats-iq = stats THROUGH W12 (prep W13); 2026-12-08 dir empty; no W13 stats anywhere. Andy 12/9 6:29 PM: pull FTN now (fresh chat, browser lane).

## Lane 3b-Wed (12/9) carry-over
- Antigravity pass 1+1b verified ($0); HELD Fezzik WAS +8.5 teaser (Daniels Q). Wed ADJ: ATL -1.0, DET -0.5, NE -4.5, PIT -1.0, MIA -1.5 (starter TBD), WAS -0.5, NO -2.5. Pickem odds-2026-w14-bkr-bol-1209-1411.json (re-run on a fresh BKR capture).

## Next steps
1. Verify MIN starter + Addison; Thu AM re-capture BKR/BOL; re-run fair lines (OUT_NAME=fair-lines-w14-thu<hhmm>.json); pickem re-run on the 12/9 BKR capture if wanted.
2. FTN pull (Andy) -> receiver -> export/normalize/validate/manifest -> FTN context --week 14.

## Backlog
- roster_vet NAME_RE opponent-context false BLOCKs (Ward/Tate); Tyrique Stevenson seed; vet --card overwrites full-slate w14-roster-vet.json (add --out). cron-bkr-scrape port hardcoded 9222 (add a CDP_PORT env).
- pickem: Duma slots (17-N)..16; W13 standings not captured. settle_from_mobile_state.py OPEN-leg skip + mixed-funding 0.00. OddsPapi rush/rec mislabels; roster_vet plain-name gap.
Older context: git b658ee7a (lane 3b-Wed STATE), 51578542 (lane 4 4 PM).
