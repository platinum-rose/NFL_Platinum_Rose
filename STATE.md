# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Tue 2026-12-01 ~3:30 PM PT (Claude, W12 FULLY CLOSED; W13 analytics collected). Reconcile live git first (`git log -3` only).

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`; commits through this STATE are local until Andy pushes (device push blocked: Cowork allows clone/fetch only).
- Device: no plain `git status`/`git commit`; commit via temp index (GIT_INDEX_FILE). Device push = 403; Andy pushes. Stale locks moved aside: .git/stale-HEAD-lock-20261201, -20261201b (safe to delete).

## W12 — CLOSED
- Official +$376.82 (38 tickets); season official **-$679.96**. All-cash view 73 tickets, +$802.43. DKP $35 gap DROPPED (Andy 12/1).
- Supabase user_bankroll_bets synced 12/1 (Andy OK): 473 rows, 0 pending, profit sum $508.00 = ledger.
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
- [ ] Paper W12: 7 PENDING (paper_w12_holiday_v7_s2,s6-s10; paper_w12_thu_alejandro_6pick_atd_not_placed) -> grade from cached ESPN boxes.
- [ ] SuperContest W12 graded 4-0-1 (SEA +3 push 17-20; NE +1.5, NYJ -3.5, IND +7, MIN -7 won) -> record; standings need Andy's leaderboard paste (latest file is W11).
- [ ] Pools: duma 2 (simplysportsware) + CBS standings still "W11 final"; Yahoo W12 done. Need W12 captures (Andy/browser).
- [ ] Futures: portfolio ledger last updated 11/19; BetOnline 12/1 snapshot imported but backfill not run; no W12 futures review.
- [ ] Commit pending STATE edits. Leave HANDOFF.md/other sessions' files; Supabase writes via connector (device can't reach supabase.co/ESPN).
W13 ingest status:
- [x] Tuesday cadence, slate (confirmed), dossiers, PBP thru W12, matchup intel, availability (12/1 3:30 PM), starters (12/1 10 AM).
- [ ] ESPN full rosters 11/30 (>24h) -> roster vet --fetch needs ESPN; device shell can't reach ESPN, run on Andy's machine (or Chrome).
- [ ] Wednesday cadences (scheduled 12/2): podcasts/YouTube, articles + review (latest 11/28), X bookmarks, Action Network openers; wednesday-pm: availability, starters, Kalshi/Polymarket, alpha packet.
- [ ] W13 fair-line model: copy reports/intel/w12-model -> w13-model, rebuild QB/injury ADJ table (IND bye; CLE Watson, SF Purdy, NE Maye, LAC Herbert, MIN QB flags).
- [ ] Line/prop captures (Andy runs): BOL props/ladders, BKR, DKP; pick'em odds file for duma 2.
- [ ] Fantasy rosters re-sync (last 11/25) + bye holes.
Then: TNF KC@LAR card, W13 rules (max 3), pools, SC five, Sunday card. Backlog: paper W9/W10, half-sack grading, roster_vet plain-name gap, publish-alejandro --week, paper_wNN ~/scratch path.

## Where older context lives
- `STATE.md.bak-claude-20261201b`, `HANDOFF.md`, `docs/OPERATIONS_MAP.md`, `docs/CLAUDE_REFERENCE.md` (grep).
