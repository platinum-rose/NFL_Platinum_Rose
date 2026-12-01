# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Tue 2026-12-01 ~2:45 PM PT (Claude, W13 prep base done). Reconcile live git first (`git log -3` only).

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`; 7f19eff7 (W12 closed) pushed by Andy 12/1. This session's commit is local until Andy pushes.
- Device: no plain `git status`/`git commit`; commit via temp index (GIT_INDEX_FILE). Device push = 403; Andy pushes.
- Leave HANDOFF.md + other session's staged files; commit named paths only. Not mine, left unstaged: rules-2026.json, w10games.json, player-usage files.

## W12 (closed 11/30) — key numbers
- W12 official +$376.82; off-bankroll +$91.83. **Season official bankroll thru W12: -$679.96.**
- Alejandro owes $14.98 (3 MNF splits lost). His page rebuilt with `--week 12` (publish script has no --week, so 12/1 publish was W13 mode) and copied to ../alejandro-tickets/index.html — **Andy: commit + push that repo** (the device can't).
- W12 grader cross-check: 0 blocking (8 adjudicated in crosscheck-adjudications.json; no money changed — ESPN "Bam Knight" = Zonovan Knight, NO-market and half-sack grader bugs, KC@BUF TD legs from box 401873082). Ledger still stores those 4 KC@BUF legs as PENDING (tickets settled).
- Post-mortem stops after cross-check: paper_wNN.py writes ~/scratch, and w10-w12 legs/paper JSONs are missing from season-recap/ (= paper-grading backlog).

## W13 prep done (12/1)
- Tuesday cadence 10 AM: odds/usage/starters OK. Byes BAL, IND, LV, NYJ — fantasy bye holes in its report (logs/cadence-reports/2026-w13-tuesday.md); rosters last synced 11/25.
- No W13 orphan legs (reports/bets/2026-w13-orphan-legs.md is empty).
- data/generated/team-dossiers/w13-slate.json confirmed by Andy 12/1; team refresh --week 12 rebuilt profiles + 32 W13 dossiers / 14 matchups (WAS ESPN status >36h warning).
- TNF: **KC @ LAR Thu 12/3 5:15 PM PT** (open LAR +2.5 / 43.5). BEO 30% Prop Shop TNF boost applies (Prop Shop "Same Game Parlay" slips).

## Open / needs Andy
- Open: legacy BKR #731063264 (1 spot, must be a TOTAL), saved for an opposite-ML hedge.
- Supabase user_bankroll_bets synced 12/1 2:30 PM (Andy OK): 473 rows, 0 pending, profit sum $508.00 = ledger. Device shell can't resolve supabase.co, so the script only wrote public/; rows went up via the Supabase connector (execute_sql upsert, same row mapping).
- Confirm: Polymarket "to win" = total payout; DKP $35 gap (needs DKP Predictions history 11/27-11/29).
- BEO promo fine print: is the "Future/Prop" slip eligible?

## NEXT SESSION GOAL
1. TNF KC@LAR card: injuries + live lines, roster vet (--week 13 --fetch --strict), BEO 30% Prop Shop SGP, log proposals with ai_record.py.
2. Then pools (duma 2), SuperContest five, Sunday card.
- Model fixes: IND Richardson ADJ (IND on bye W13), stale JAX Hunter row, w12-slate operator flag.
- Backlog: paper W9/W10/W12 grading (fix paper script output path); season-recap half-sack grading; roster_vet plain-name gap; publish-alejandro-tracker.mjs --week passthrough.

## Where older context lives
- `STATE.md.bak-claude-20261201`, `HANDOFF.md`, `docs/OPERATIONS_MAP.md`, `docs/CLAUDE_REFERENCE.md` (grep).
