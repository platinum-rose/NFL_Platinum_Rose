# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) BETBIG open items - feed vs snapshot-diff; nav IA lane; remove the 1 saved angle (Saquon U1.5 rec) from betbig My Research if unwanted; (2) cadence-report procedure belongs to the other Claude team (no W14 reports written); (3) Warmly U39.5 speaker attribution unconfirmed.
Updated: Wed 2026-12-09 ~11:40 PM PT (Claude Team 2: BETBIG teardown DONE; price-movement builder v1 DONE, not yet wired into Master Intel). Betting NEXT unchanged: verify MIN starting QB + Addison, then Thu AM re-capture before TNF (Thu 12/10 5:15 PM PT). Notes: reports/intel/w14-lane4-tnf-20261209.md

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Git: fresh GIT_INDEX_FILE (tmp); read-tree HEAD; add ONLY named files; write-tree; commit-tree; write ref. PUSHED to origin 12/9 ~11:35 PM (tip = dossier backfill commit). Team dossiers w09-w11,w13,w14 committed (w12 never built); FTN capture dirs stay local (Andy).
- Python 3.12 = %TEMP%\py312b\Scripts\python.exe (Windows side); device_bash VM has python3 + node.
- Captures: runbolprops.cmd (9223). BKR: node scripts/props/cron-bkr-scrape.mjs (9222, signed in 12/9 9:20 PM; 15/15). Claude in Chrome connected 12/9 ~10:45 PM (betbig part 2). Mobile/phone-layout pass DROPPED (Andy 12/9 11:06 PM): betbig scope = content, method, desktop browser layout.

## BETBIG teardown (12/9 eve, parts 1+2) - done
- Report: reports/design/betbig-ai-teardown-2026-12-10.md ([P2] rows = gated findings: A9-A13, B12-B15; open questions at end).
- Their picks/raw notes: scratch/betbig-w14-picks-20261210.md + scratch/betbig-gated-20261210.md (UNTRACKED, never commit).
- P2 key findings: per-book drawer w/ alt ladder; research page = line vs log, "what would it take" vol/eff scenario, break-even, same-line shop, role deltas vs prior 5, opp position-group, injury feed; Intel = chat + 9-step parlay stepper; save = 1 click, client-side polling only.
- P2b (Andy OK'd): Cook a parlay run (DK, MIN@NE, props, 4 legs, ~+600) -> +639 slip, legs ranked mechanically (no AI review), used a -343 alt line, per-leg counterpoint + shared-script warning (new A14). Intel Raridon availability Q answered with dated source + non-confirmation caveat. Slip legs in scratch only; never a proposal.
- Their "opening" price is often one default across books (Raridon all -148, Saquon all +100) -> their pp movement is low-confidence; our A2 must use our own first-seen price per book.
- Raridon "conflict" settled: U2.5 rec and O21.5 rec yds are compatible (low catches, high YPT). FD main rec-yds line 22.5 -> 19.5; O21.5 best +102 Novig. Info for TNF lane only.
- Site lists MIN QB Kirk Cousins / PHI QB Joe Milton III / IND Anthony Richardson - site attribution only, NOT verified (roster rule).
- PRICE MOVEMENT (A2, Andy 12/9 11:24 PM): NEW scripts/odds/price_movement.py --week N -> data/odds/price-movement/2026-wNN.{json,md}. Same venue+market+side+line only; opener = our first captured price; line moves separate; KAL/Polymarket futures from team-market maps. Built W13+W14. NOT yet read by Master Intel (build.py only does AN-open -> BKR-now game lines + splits; props use newest capture only; scripts/odds/line_movement.py game-line table last run W13, unused by build). Gaps: Kalshi props capture stale since W10; Polymarket = futures only; DKP W14 = 1 run (12/9 capture raw only, no JSON); BEO W14 props JSON held by gate (game lines from raw only).

## Standing decisions
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. Podcasts = Antigravity $0 sweep only. Brandon Anderson stays excluded.
- From W14: R13-1 Platinum Rose straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash only.
- W13 OPEN: BKR #742945715 ($25, +229, 1 OPEN slot); leg 1 DAL@SEA U63 WON but ledger still PENDING. Alejandro owes Andy $116.82.

## W14 betting state (from lane 4 / FTN pull, 12/9)
- FTN 12-09 capture complete (39/39 tables, thru W13; dirs uncommitted). Dossiers --week=14 + article review (202 articles, 60 selections, 4 actual picks) refreshed 10:10 PM.
- Roster vet TNF BLOCK 2: Jordan Addison ESPN out vs availability Active (CONFLICT) + Tyrique Stevenson seed. NE Maye OUT, DeVito; MIN starter NOT named.
- Fair lines fair-lines-w14-wed-ftn14.json: MIN@NE -0.2 FAIL; TEN@DET fair -11.9 vs BKR -9 = PLAY; CHI@MIA 1.5 FAIL. Model only, no proposal.
- Pool standings thru W13: data/pickem/standings-2026-w13-summary.json (Kenny's 19/54 -45; Duma 23/93 -39; BUK BUK 126 vs 132, W14 picks not entered). Card Andy got 12/10 12:10 AM: all favorites, MIN 9/10; flip TB over BAL suggested. Sat 12/12 10 PM scheduled re-check (trig_01Kr8wzCSzL3HRd7TdTZwbro).
- Pickem plan-2026-w14.json + reports/pickem/2026-w14-pickem.md (15 favorites, 0 flips). Antigravity HELD Fezzik WAS +8.5 teaser (Daniels Q).
- CFB Bowl Mania 2026 lane (Claude Team 2): see reports/cfb-bowls/STATE-bowl-mania-2026.md

## Next steps
1. Betting lane: verify MIN starter + Addison; Thu AM re-capture BKR/BOL; re-run fair lines (OUT_NAME=fair-lines-w14-thu<hhmm>.json); pickem re-run if lines move; Raridon conflict settled (see BETBIG).
2. Price movement: Andy to OK wiring price-movement into Master Intel (game-line section + Props Lab rows + futures) and adding a capture cadence (Kalshi props, DKP JSON, BEO gate); then remaining A/B items (A9, A10, B2, B12, B13).

## Backlog
- roster_vet NAME_RE false BLOCKs (Ward/Tate); Stevenson seed; vet --card overwrites w14-roster-vet.json (add --out). cron-bkr-scrape CDP_PORT env.
- pickem Duma slots; W13 standings not captured. settle_from_mobile_state.py OPEN-leg skip + mixed-funding 0.00. OddsPapi rush/rec mislabels.
Older context: git edaed2e5 (lane 4 eve), b658ee7a (lane 3b-Wed STATE).
