# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Wed 2026-12-02 ~5:35 PM PT (Claude: TNF card + article/Twitter review, s3/s4 added). Reconcile live git first (`git log -3` only).

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`; commits through this STATE are local until Andy pushes (device push blocked: Cowork allows clone/fetch only).
- Device: no plain `git status`/`git commit`; commit via temp index (GIT_INDEX_FILE). Device push = 403; Andy pushes. ALWAYS build the temp index with `git read-tree HEAD` first (a stale .git/index copy dropped 36 files on 12/2; fixed by re-commit 6f769dd5; .git/index now synced to HEAD). Commit = commit-tree + update-ref. Stale locks moved aside: .git/stale-HEAD-lock-20261201*, -20261202* (safe to delete). Leave HANDOFF.md/other sessions' files; Supabase writes via connector (device can't reach supabase.co/ESPN/Yahoo). Never run plain `git status`/`git diff` (times out, leaves index.lock).

## W12 — CLOSED
- Official +$376.82 (38 tickets); season official **-$679.96**. All-cash view 73 tickets, +$802.43. DKP $35 gap DROPPED (Andy 12/1). Supabase user_bankroll_bets synced 12/1 (Andy OK): 473 rows, 0 pending, profit sum $508.00 = ledger.
- Alejandro owes $14.98; W12 page copied to ../alejandro-tickets — **Andy: commit + push that repo**.
- Season-recap post-mortem complete: week12-post-mortem.html (cfg_w12/recaps_w12 AUTO DRAFT, edit before sharing), work/w12/scorecard_w12.md, rules_w12.md, crosscheck 0 blocking (8 adjudicated). Fixes: paper_w12.py writes to season-recap/ (was ~/scratch); gen_week.py tolerates 'mixed'-funded promo bucket.
- Rules broken W12: C3 17 tickets (-$164.83), S1 34 (-$127.53), S5 48 (+$77.14). **No W13 rules proposed yet** (max 3, Andy accepts).
- Matchup post-mortem: reports/analysis/week12-postmortem/w12-matchup-postmortem.md (grades, season ratings, W13 model-vs-DK board). nflverse PBP refreshed through W12 (16 games).
- BKR #731063264 REOPENED 12/1 6:50 PM (Andy's screen): 5/6 won, 1 open spot (must be a TOTAL), saved for an opposite-ML hedge; $20 wager, returns $383.42. Off bankroll. Ledger + public/ fixed (open_slot leg added); Supabase row corrected 12/1 7:05 PM (Andy OK): pending, 1 open slot.

## W13 prep (collected 12/1)
- Slate confirmed (data/generated/team-dossiers/w13-slate.json); byes BAL, IND, LV, NYJ. 32 dossiers + 14 matchups. No orphan legs.
- TNF **KC @ LAR Thu 5:15 PM PT** (DK open KC -2.5 / 43.5; model LAR by 1.1). BEO 30% Prop Shop TNF boost.
- Model vs market biggest gaps: JAX@CHI (model JAX by 3.2 vs CHI -3.5), MIA@DEN (DEN by 8.4 vs -14.5), CAR@MIN (MIN by 0.8 vs -6.5; MIN QB unknown to model).
- Availability flags from projected-starters (verify with roster vet): CLE Watson QB OUT (played W12), SF Purdy OUT, NE Maye OUT, LAC Herbert OUT, MIN Wentz/Brosmer OUT, ARI Minshew IR/Beck OUT.

## NEXT SESSION GOAL: finish W12 close-out + W13 ingest checklist BEFORE any TNF card (Andy 12/1)
W12 still open:
- [x] Paper W12 graded 12/1 (184906e5): holiday v9 slip #2 HIT 8/8 (+$995 paper); s6-s10 + Thu 6-pick ATD lost (Giants -6.5 x3, Pickens 67 yds x2, Love 17 cmp, Barkley/Kelce no TD). Live tracker HTML not regenerated.
- [x] SC W12 4-0-1 (4.5 pts) recorded in dashboard-ai-review-2026.json (official only; no AI five frozen W12; W11 entry still missing, as_of_week left 10).
- [x] SC standings W12 captured (standings-week-12-2026-12-02.md): Amanda Rose 30 total (T-33rd), qtr 12.5 (T-11th, leader Hackmann 16; quarter ends W13).
- [x] Pools W12 final (pools-2026.json + captures): duma 2 1131.5, 21st of 93 (W12 94, 64th of 93; Quattro W9-12 428, 30th, no prize; full 93-entry table); CBS 119 YTD, T-8th (6 tied), 5 back of greg barrows. Browser pane now signed in to all three sites.
- [x] Futures backfill by Andy 12/2: 45/46 persisted (09-03 = known dup). W12 futures review -> backlog.
W13 ingest status:
- [x] Tuesday cadence, slate (confirmed), dossiers, PBP thru W12, matchup intel, availability (12/1 3:30 PM), starters (12/1 10 AM).
- [x] ESPN rosters 12/2 11:11 AM via browser pane (diff vs 11/30: +45/-52; Watson IR, Nacua/Adams IR, Lock IR, Aiyuk WSH PS, Jennings off MIN, Tucker KC active). Depth -> data/nfl-rosters/espn-depth-2026-12-02.json; seeds rebuilt (secondary +11, receiver -4/+8); secondary-matchups rebuilt W13. Roster vet --strict PASS (0 blocking). Method: page fetches ESPN, diffs vs FNV hashes of old snapshot; reuse for refreshes.
- [x] Wednesday AM (9 AM; Gemini 402 + AssemblyAI negative -> no W13 podcast/bookmark picks until Andy tops up) + PM (3 PM: availability, starters, prediction markets refreshed; alpha packet needs Friday inputs, expected).
- [x] W13 fair-line model v2 (reports/intel/w13-model, summary md): DK-via-ESPN market 12/2 11:16 AM; FTN team EPA/play replaces DVOA (DVOA locked to FTN premium; Andy chose the swap 12/2; FTN_METRIC=dvoa keeps the old run). 2+ pt sides: JAX +3, MIA +16.5, TB -7, CAR +7 (ARI fell to 1.5). TNF KC@LAR fair LAR +2.6 (no edge). [ ] Re-run after wednesday-pm availability + BOL/BKR/SC W13 lines.
- [x] FTN Stats iQ captured 12/2 (thru W12, 39 tables) -> source-evidence/2026-12-02-ftn-stats-iq. Download CSV is locked for Andy's tier, so the pull goes through FTN's table API in Chrome (one JSON download) + scripts/ftn-api-to-export.py + normalize. Leftover API JSONs in Downloads can be deleted.
- [x] Line movement W13 (data/odds/line-movement/2026-w13.{md,json}): AN open, DK x2, BOL x3, **BKR Wed 3:18 PM (TNF only: KC -2 / 43; BKR board had no Sunday games)**. BKR gamelines file is auto-built by cron-bkr-scrape. [ ] DKP, BOL ladders, duma 2 pick'em odds, BKR full slate (re-run runbkrprops.cmd Thu/Fri).
- [x] W13 model RE-RUN 3:25 PM (summary md top section): market BOL 2:37 PM (bol-lines-2026-12-02-1437.json, priced; `MKT_FILE=` switches; DK run kept as fair-lines-w13-dk1115.json). SF -5 -> -3 (Purdy LIMITED), LAC -1.3 -> -0.8 (Herbert practicing), CHI/LAR scenarios dropped (Caleb FULL, Kyren no designation). Sides >=1.5: MIA +16.5 (3.5), JAX +3 (3.3), TB -6.5 (2.4), CAR +7 (2.3), ARI +4.5 (1.5). SF edge gone. **TNF KC@LAR fair LAR +2.6 vs +2.5 = no side edge; fair total 42.2 vs 43 (blend over .485).**
- [x] Fantasy bye pivots -> reports/fantasy/w13-bye-pivots-2026-12-02.md (Yahoo sync 12/2 3:15 AM is W13; device can't reach Yahoo). Holes: The League RB Henry (BAL bye, no bench RB) + Fannin/Deebo/Cashman DNP; Honey Badgers K Sanders + IDP Sherwood (NYJ bye), Waller DNP; RFI Deebo DNP. **Andy: make the waiver claims in Yahoo.**
- [x] TNF KC@LAR card -> reports/bets/2026-w13-tnf-card.md; logged ai_record w13-tnf-s1/s2 (2026-w13.json). PLAYs: Stafford U20.5 cmp BKR +109 $10; Stafford U31.5 att BOL +100 $10 (BEO 30% Prop Shop boost only if a single qualifies; fine print says SGP). + (5:30 PM, after article/Twitter review reports/intel/w13-tnf-article-twitter-review-2026-12-02.md) Parkinson U2.5 rec BKR +136 $10, Higbee U29.5 rec yds BKR -108 $10 (s3/s4); all 4 = low-LAR-pass script, $40. Passed VSiN Rams ML/Stafford O1.5 TD, Mumpfield O44.5. KC RG Trey Smith OUT. Gemini still 402 (bookmark pick extraction done by hand). LEANs: KC -2, Under 43, Walker O14.5 car. No core-four SGP passes S20. BOL Prop Shop ladders not captured (device can't drive Chrome; run runbolladders.cmd). Roster vet PASS but --fetch did not refresh (ESPN 12/2 11:11 AM). **Andy: recheck Thu final injury report/inactives (Kyren toe, Walker groin) before placing; enter placed tickets in user-placed-wagers.**
**NEXT SESSION (own session, approved 12/2): fair-line backtest (ridge weights + rest term) per docs/specs/fair-line-backtest-spec.md.** Then: W13 rules (max 3), pools, SC five, Sunday card. Backlog: W12 futures review, paper W9/W10, half-sack grading, roster_vet plain-name gap, publish-alejandro --week.
Older context: `STATE.md.bak-claude-20261201b`, `HANDOFF.md`, `docs/OPERATIONS_MAP.md`, `docs/CLAUDE_REFERENCE.md` (grep).
