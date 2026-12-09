# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) sign Chrome 9222 back in to Bookmaker (still at login page) and Chrome to FTN; (2) BOL Chrome 9223 hangs CDP (WS connects, connectOverCDP times out) - close extra tabs or restart that Chrome; (3) FTN 39-table pull + receiver Allow click; (4) Warmly U39.5 speaker attribution unconfirmed (could be Erickson).
Updated: Wed 2026-12-09 ~4:15 PM PT (Claude Team 2, lane 4 TNF, unattended). NEXT = lane 4 again once BKR/BOL are reachable (TNF kicks Thu 12/10 5:15 PM PT). Notes: reports/intel/w14-lane4-tnf-20261209.md

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Desktop Commander on Windows (device_bash had no connected folder). Git: fresh GIT_INDEX_FILE in %TEMP%; read-tree HEAD; add ONLY named files; write-tree; commit-tree; update ref. NOT pushed.
- Python 3.12 = %TEMP%\py312b\Scripts\python.exe (exists 12/9). Recreate: UV_CACHE_DIR=%TEMP%\uvcache2 UV_PYTHON_INSTALL_DIR=%TEMP%\uvpy2 uv venv -q --python 3.12 %TEMP%\py312b, then uv pip install (numpy bs4 python-docx requests lxml) with VIRTUAL_ENV set.
- Captures: cmd /c "cd /d E:\dev\projects\NFL_Dashboard && runbkrprops.cmd > logs\x.log 2>&1" (9222 BKR, 9223 BOL via runbolprops.cmd, 9224 DKP). Check first: Invoke-RestMethod http://127.0.0.1:<port>/json/list.

## Standing decisions
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. Podcasts = Antigravity $0 sweep only. Brandon Anderson stays excluded (picks -> dropped).
- From W14: R13-1 Platinum Rose straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash only.
- W13 OPEN: BKR #742945715 ($25, +229, 1 OPEN slot); leg 1 DAL@SEA U63 WON but ledger still PENDING (no logging done). Alejandro owes Andy $116.82.

## W14 lane 4 (12/9 ~4 PM) - done / blocked
- Cadence Wed report still absent. SC dry-run: 15 games all contest_line 0 -> nothing written (latest.json = W13).
- Captures: BKR skipped (login page); BOL CDP timeout. No fresh market data this lane.
- Roster vet (TNF-scoped card scratch/w14-tnf-min-ne-vet-card.md): BLOCK 2 = Jordan Addison ESPN injuredReserveOrOut vs availability "Active/improving thumb" (CONFLICT - verify) + known Tyrique Stevenson seed. No wrong-team names. Cashman Q. NOTE: w14-roster-vet.json now holds this TNF-scoped run.
- Availability 23:30Z: NE Maye OUT (fibula), DeVito Active/improving; MIN Isaiah Rodgers OUT, Myles Price OUT, Cashman Q (p 0.92), Van Ginkel IR. MIN starter NOT named (Wentz/Cousins/Murray all Active). No Thu status yet.
- Fair lines: thu1210 re-run skipped (no fresh BKR raw; inputs unchanged). MIN@NE fair NE +4.5/39.1 vs BKR Tue +5/39 = edge 0.5 -> S14 FAIL, not a cash leg. MIN ADJ +0.5 "Cousins starts" is CARRIED from W13 and unverified.
- DET (#742945715 slot): fair -11.8 vs BKR Tue -8.5 = edge 3.3 (sim 0.593) = S14 PLAY on the Tue number; live BKR price unknown. If DET is a Platinum Rose play, R13-1 = straight first.
- FTN pull not started.

## Lane 3b-Wed (12/9) carry-over
- Antigravity pass 1+1b verified ($0); HELD Fezzik WAS +8.5 teaser (Daniels Q). fair-lines-w14-wed1209.json ADJ: ATL -1.0, DET -0.5, NE -4.5, PIT -1.0, MIA -1.5 (starter TBD), WAS -0.5, NO -2.5. Pickem odds-2026-w14-bkr-bol-1209-1411.json (re-run after fresh BKR, Sat).

## Next steps
1. When BKR is signed in: runbkrprops -> bkr-gamelines raw -> OUT_NAME=fair-lines-w14-thu1210.json fair_lines_w14.py; S14 MIN@NE + DET -8.5 vs live. Verify MIN starter + Addison status first.
2. FTN pull (Andy) -> receiver -> export/normalize/validate/manifest -> FTN context --week 14.

## Backlog
- roster_vet digest NAME_RE flags opponent-context names (Ward/Tate) -> false BLOCKs; Tyrique Stevenson seed entry; vet --card overwrites the full-slate w14-roster-vet.json (add an --out flag).
- pickem: Duma slots should be (17-N)..16; W13 standings not captured. settle_from_mobile_state.py OPEN-leg skip + mixed-funding 0.00. OddsPapi rush/rec mislabels; roster_vet plain-name gap.
Older context: git b658ee7a (lane 3b-Wed STATE).
