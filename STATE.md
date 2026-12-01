# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Mon 2026-11-30 ~8:35 PM PT (Claude, W12 CLOSED incl. MNF). Reconcile live git first (`git log -3` only).

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`; HEAD 7a459a46 pushed (W12 Sunday settled). This session's commit is local until Andy pushes.
- Device: no plain `git status`/`git commit` (mount times out, leaves index.lock); commit via temp index (GIT_INDEX_FILE). Device push = 403; Andy pushes.
- Another session's staged files (HANDOFF.md, pick'em JSONs, paper-wagers) — leave them. Commit named paths only.

## W12 CLOSED (MNF CAR 38-20 TB, ESPN 401873094, graded 8:30 PM PT)
- MNF: 11 tickets. Official +$64.80 (BKR #742642683 o42.5/CAR+3.5 WON +94.80; BEO #1020331294 lost on McLaughlin 0/2 FG; BEO #1020363290 + Andy halves of splits #1020361156/#1020365060 lost on Young 0 INT). Off-bankroll +$325.50 (DKP 6-pick #1 WON $302.60; DKP 3-pick WON $72.40; FDP, DKP 6-pick #2, DKP 4-pick, Alejandro DKP 8-pick lost).
- W12 official bankroll +$376.82; off-bankroll +$91.83; all-in +$468.65. **Season official bankroll thru W12: -$679.96.**
- Alejandro: 3 MNF splits all lost (DKP 8-pick $9.96 lost on McLaughlin 7+ pts; BEO #1020361156, #1020365060). He owes $14.98 for tonight. Alejandro tracker rebuilt + copied to ../alejandro-tickets; Andy runs `node scripts/publish-alejandro-tracker.mjs` (or push that repo).
- Pick6 W12 7-pick regraded: 6/7 flex payout $41.72 (+$31.72) + $11.95 Pick6 reward (book-transactions-2026.csv).
- Open: legacy BKR #731063264 (LV +6 won, $200.84 locked, 1 open spot, must be a TOTAL) — Andy is SAVING it for a later opposite-ML hedge (like 11/29).
- DKP balance $178.07 (Andy, 11/30 12:39 PM) before MNF; implied pre-credit $124.40 vs Claude est $159.40 = $35 gap UNRESOLVED (needs DKP Predictions transaction history 11/27-11/29; WinLoss CSV was empty).
- DKP is off the official bankroll for tickets placed after DKP_CASH_UNTIL (11/29 8:56 PM PT).

## Learned this session
- BEO Prop Shop leave-one-out read: 4-leg Hubbard TD/Bucky TD/McMillan 5+/Egbuka 4+ priced +700 vs +950 naive; Egbuka in-ticket ~-191. BEO 'Future/Prop' slips (#1020363290 +8400) priced ABOVE naive on anti-correlated legs.
- BEO MNF promo: 50% Prop Shop profit boost tonight; 30% on every MNF/TNF Prop Shop wager rest of season (check fine print; 'Future/Prop' slip eligibility unknown).
- Roster vet card parser misses '| CAR@TB | Name Over x |' rows (plain-name gap) — verify names directly in espn-full-rosters-latest.json.
- Chrome extension blocks myaccount.draftkings.com; ESPN box scores via Chrome get_page_text work.

## NEXT SESSION GOAL
1. W13 prep: lines/injuries, pools (duma 2), SuperContest, TNF. Read reports/bets/2026-w13-orphan-legs.md before any card.
2. Needs Andy OK: Supabase sync (`node scripts/sync-placed-wagers-to-bankroll.mjs`) — ledger + public/ copy + trackers are local-only since 11/30.
3. Confirm: Polymarket "to win" = total payout; DKP $35 gap.
4. Model fixes: IND Richardson ADJ, stale JAX Hunter row; confirm w12-slate operator flag.
- Backlog: paper W9/W10/W12 grading; season-recap half-sack grading; roster_vet plain-name gap.

## Where older context lives
- `STATE.md.bak-claude-20261130` (prior), `HANDOFF.md`, `handoffs/`, `docs/OPERATIONS_MAP.md`, `docs/CLAUDE_REFERENCE.md` (grep).
