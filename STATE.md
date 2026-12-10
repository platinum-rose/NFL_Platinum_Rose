# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) BETBIG teardown open questions (account for gated pages? un-maximize Chrome for mobile pass? feed vs snapshot-diff? nav IA lane?) - see report end; (2) cadence-report procedure belongs to the other Claude team (no W14 reports written); (3) Warmly U39.5 speaker attribution unconfirmed.
Updated: Wed 2026-12-09 ~10:50 PM PT (Claude Team 2, lane BETBIG TEARDOWN, DONE). Betting NEXT unchanged: verify MIN starting QB + Addison, then Thu AM re-capture before TNF (Thu 12/10 5:15 PM PT). Notes: reports/intel/w14-lane4-tnf-20261209.md

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Git: fresh GIT_INDEX_FILE (tmp); read-tree HEAD; add ONLY named files; write-tree; commit-tree; write ref. NOT pushed.
- Python 3.12 = %TEMP%\py312b\Scripts\python.exe (Windows side); device_bash VM has python3 + node.
- Captures: runbolprops.cmd (9223). BKR: node scripts/props/cron-bkr-scrape.mjs (9222, signed in 12/9 9:20 PM; 15/15). Claude in Chrome extension WAS connected 12/9 ~10:30 PM (teardown lane).

## BETBIG teardown (12/9 eve) - done
- Report: reports/design/betbig-ai-teardown-2026-12-10.md (exec summary, A methods ranked, W14 cross-check, B UI patterns ranked w/ NFL/NCAA targets, do-not-copy, open questions).
- Their W14 picks: scratch/betbig-w14-picks-20261210.md (UNTRACKED, never commit). Cross-check script scratch/_tmp_betbig_xcheck.py (ignored).
- Key findings: ranking = same-line pp movement x books + 3-game opportunity model + coverage; per-pick thesis/2 evidence lines/"key risk"; no track record. Conflict: Raridon U2.5 rec (betbig) vs AN Raridon O21.5 rec yds (our article review) - flag for TNF lane. Saquon U1.5 rec BKR -230 vs best -147 (line-shopping case).
- Top adoptions: A1 multi-book same-line price table, A2 same-line pp movement from BKR/BOL snapshot diffs, A3 mandatory key-risk line; B2 prop shortlist cards, B3 numbered weekly tiles, B4 price-anchored watchlist (extend FuturesWatchList), B1 4-tab nav IA.
- Not seen (account wall): player breakdowns, alt lines, Intel chat, parlay builder. Mobile capture failed (window maximized).

## Standing decisions
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. Podcasts = Antigravity $0 sweep only. Brandon Anderson stays excluded.
- From W14: R13-1 Platinum Rose straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash only.
- W13 OPEN: BKR #742945715 ($25, +229, 1 OPEN slot); leg 1 DAL@SEA U63 WON but ledger still PENDING. Alejandro owes Andy $116.82.

## W14 betting state (from lane 4 / FTN pull, 12/9)
- FTN 12-09 capture complete (39/39 tables, thru W13; dirs uncommitted). Dossiers --week=14 + article review (202 articles, 60 selections, 4 actual picks) refreshed 10:10 PM.
- Roster vet TNF BLOCK 2: Jordan Addison ESPN out vs availability Active (CONFLICT) + Tyrique Stevenson seed. NE Maye OUT, DeVito; MIN starter NOT named.
- Fair lines fair-lines-w14-wed-ftn14.json: MIN@NE -0.2 FAIL; TEN@DET fair -11.9 vs BKR -9 = PLAY; CHI@MIA 1.5 FAIL. Model only, no proposal.
- Pickem plan-2026-w14.json + reports/pickem/2026-w14-pickem.md (15 favorites, 0 flips). Antigravity HELD Fezzik WAS +8.5 teaser (Daniels Q).

## Next steps
1. Betting lane: verify MIN starter + Addison; Thu AM re-capture BKR/BOL; re-run fair lines (OUT_NAME=fair-lines-w14-thu<hhmm>.json); pickem re-run if lines move; check Raridon conflict.
2. Design lane (needs Andy answers): pick A/B items to spec; optional gated-page follow-up with Andy's account.

## Backlog
- roster_vet NAME_RE false BLOCKs (Ward/Tate); Stevenson seed; vet --card overwrites w14-roster-vet.json (add --out). cron-bkr-scrape CDP_PORT env.
- pickem Duma slots; W13 standings not captured. settle_from_mobile_state.py OPEN-leg skip + mixed-funding 0.00. OddsPapi rush/rec mislabels.
Older context: git edaed2e5 (lane 4 eve), b658ee7a (lane 3b-Wed STATE).
