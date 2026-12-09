# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) sign Chrome back in to FTN (it shows authentication_required) and to Bookmaker (9222 capture hit the login page); (2) FTN 39-table pull + receiver Allow click; (3) the Warmly U39.5 speaker attribution is unconfirmed (could be Erickson); (4) BOL Chrome 9223 refused CDP (timeout).
Updated: Wed 2026-12-09 ~3:40 PM PT (Claude Team 2, lane 3b-Wed, unattended). NEXT = lane 4 TNF MIN@NE steps 1-4 (pickem step 5 DONE). Full notes: reports/intel/w14-lane3b-wed-postcheck-20261209.md

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. This lane ran via Desktop Commander on Windows (device_bash had no connected folder; folder approval not requested while Andy was away). Git: fresh GIT_INDEX_FILE in %TEMP%; read-tree HEAD; add ONLY named files; write-tree; commit-tree; update ref. NOT pushed.
- Python 3.12 (Windows) = %TEMP%\py312b\Scripts\python.exe (uv venv, built 12/9 3:33 PM; numpy bs4 python-docx requests lxml). Recreate with: UV_CACHE_DIR=%TEMP%\uvcache2 UV_PYTHON_INSTALL_DIR=%TEMP%\uvpy2 uv venv -q --python 3.12 %TEMP%\py312b, then uv pip install with VIRTUAL_ENV set. The VM /tmp/py312b recipe still applies on device_bash.
- Captures: cmd /c "cd /d E:\dev\projects\NFL_Dashboard && runbkrprops.cmd > logs\x.log 2>&1" (9222 BKR, 9223 BOL, 9224 DKP).

## Standing decisions
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. Podcasts = Antigravity $0 sweep only. Brandon Anderson stays excluded (picks -> dropped).
- From W14: R13-1 Platinum Rose straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash only.
- W13 OPEN: BKR #742945715 ($25, +229, 1 OPEN slot); leg 1 DAL@SEA U63 WON but ledger still PENDING (no logging done). Alejandro owes Andy $116.82.

## W14 lane 3b-Wed (12/9) - done
- Antigravity pass 1+1b: 94/94 staged quotes OK; digest picks 66/66 and leans 31/31 caption-verified; $0 spend; roster vet strict = 2 false positives (Ward/Tate named as Titans) + old seed issue (Tyrique Stevenson). DeVito O179.5 -114 is an article line (Cohen/VSiN), not in the JSON. HELD Fezzik WAS +8.5 teaser (Daniels Q, limited Wed).
- Cadence W14 Wed report: not out at 3:39 PM. SC dry-run 3:45 PM all 15 contest_line 0 -> nothing written (latest.json = W13).
- FTN GP PASS (ARI 13, DAL 13, others 12 incl SEA). Pull NOT started.
- fair_lines_w14.py Wed -> fair-lines-w14-wed1209.json. ADJ: ATL -1.0 (Dalton starts, Penix IR), DET -0.5 (Gibbs Q); NE/PIT verified; MIA starter TBD (McCord/Willis). Script: OUT_NAME env + skip empty FTN dirs.
- TNF MIN@NE: fair NE +4.5 / 39.1; BKR(Tue) +5/39 edge 0.5; BOL Wed +4.5/39.5 edge 0 -> no S14 play, not a cash leg.
- DET: fair -11.8; vs BKR(Tue) -8.5 edge 3.3 (sim 0.593) = S14 PLAY; BOL Wed -9.5 (edge 2.3). BKR live price unknown. If DET is a Platinum Rose play, R13-1 says bet it straight first.
- Pickem: odds-2026-w14-bkr-bol-1209-1411.json (BKR Tue + BOL Wed 2:11 PM); ssw+yahoo EV 85.12; LV 7->5, PHI 4->3, KC 3->4, DEN 5->6, HOU 6->7; cbs same. Re-run after a fresh BKR capture (Sat).

## Lane 4 (TNF, steps 1-4) - next
- Fresh BKR+BOL capture (needs BKR sign-in), roster vet TNF, Thu practice/inactives for NE/MIN, fair line re-run; S14 test on MIN@NE; DET -8.5 slot check vs live BKR. Then FTN pull if Andy has signed in.

## Backlog
- roster_vet digest NAME_RE flags opponent-context names (Ward/Tate) -> false BLOCKs; Tyrique Stevenson seed entry.
- pickem: Duma slots should be (17-N)..16; W13 standings not captured. settle_from_mobile_state.py OPEN-leg skip + mixed-funding 0.00. OddsPapi rush/rec mislabels; roster_vet plain-name gap.
Older context: scratch/STATE.md.bak-claude-20261208-lane3; git 000510f2.
