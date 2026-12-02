# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Tue 2026-12-01 ~3:30 PM PT (Claude, W12 FULLY CLOSED; W13 analytics collected). Reconcile live git first (`git log -3` only).

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`; commits through this STATE are local until Andy pushes (device push blocked: Cowork allows clone/fetch only).
- Device: no plain `git status`/`git commit`; commit via temp index (GIT_INDEX_FILE). Device push = 403; Andy pushes. Stale locks moved aside: .git/stale-HEAD-lock-20261201, -20261201b (safe to delete).
- Leave HANDOFF.md + other session's staged files; commit named paths only. Not mine, left unstaged: rules-2026.json, w10games.json, player-usage files.
- Device shell can't resolve supabase.co (or ESPN live). Supabase writes go through the Supabase connector (execute_sql).

## W12 — CLOSED
- Official +$376.82 (38 tickets); season official **-$679.96**. All-cash view 73 tickets, +$802.43. DKP $35 gap DROPPED (Andy 12/1).
- Supabase user_bankroll_bets synced 12/1 (Andy OK): 473 rows, 0 pending, profit sum $508.00 = ledger.
- Polymarket "Payout" = cost + profit; ledger stores profit (resolved).
- Alejandro owes $14.98; W12 page copied to ../alejandro-tickets — **Andy: commit + push that repo**.
- Season-recap post-mortem complete: week12-post-mortem.html (cfg_w12/recaps_w12 AUTO DRAFT, edit before sharing), work/w12/scorecard_w12.md, rules_w12.md, crosscheck 0 blocking (8 adjudicated). Fixes: paper_w12.py writes to season-recap/ (was ~/scratch); gen_week.py tolerates 'mixed'-funded promo bucket.
- Rules broken W12: C3 17 tickets (-$164.83), S1 34 (-$127.53), S5 48 (+$77.14). **No W13 rules proposed yet** (max 3, Andy accepts).
- Matchup post-mortem: reports/analysis/week12-postmortem/w12-matchup-postmortem.md (grades, season ratings, W13 model-vs-DK board). nflverse PBP refreshed through W12 (16 games).
- BKR #731063264 REOPENED 12/1 6:50 PM (Andy's screen): 5/6 won, 1 open spot (must be a TOTAL), saved for an opposite-ML hedge; $20 wager, returns $383.42. Off bankroll. Ledger + public/ fixed (open_slot leg added); **Supabase row still says won (+$363.42) — needs Andy OK to correct**.

## W13 prep (collected 12/1)
- Slate confirmed (data/generated/team-dossiers/w13-slate.json); byes BAL, IND, LV, NYJ. 32 dossiers + 14 matchups. No orphan legs.
- TNF **KC @ LAR Thu 5:15 PM PT** (DK open KC -2.5 / 43.5; model LAR by 1.1). BEO 30% Prop Shop TNF boost.
- Model vs market biggest gaps: JAX@CHI (model JAX by 3.2 vs CHI -3.5), MIA@DEN (DEN by 8.4 vs -14.5), CAR@MIN (MIN by 0.8 vs -6.5; MIN QB unknown to model).
- Availability flags from projected-starters (verify with roster vet): CLE Watson QB OUT (played W12), SF Purdy OUT, NE Maye OUT, LAC Herbert OUT, MIN Wentz/Brosmer OUT, ARI Minshew IR/Beck OUT.
- Fantasy bye holes in logs/cadence-reports/2026-w13-tuesday.md (rosters synced 11/25).

## NEXT SESSION GOAL
1. TNF KC@LAR card: injuries + live lines, roster vet (--week 13 --fetch --strict; run where ESPN is reachable), BEO 30% Prop Shop SGP, log proposals with ai_record.py.
2. Propose up to 3 W13 rules from the W12 scorecard (C3/S1/S5 breaks) for Andy to accept.
3. Then pools (duma 2), SuperContest five, Sunday card.
- Model fixes: IND Richardson ADJ (IND bye), stale JAX Hunter row, w12-slate operator flag.
- Backlog: paper W9/W10 grading; season-recap half-sack grading; roster_vet plain-name gap; publish-alejandro-tracker.mjs --week passthrough; paper_wNN template still writes ~/scratch for future weeks.

## Where older context lives
- `STATE.md.bak-claude-20261201b`, `HANDOFF.md`, `docs/OPERATIONS_MAP.md`, `docs/CLAUDE_REFERENCE.md` (grep).
