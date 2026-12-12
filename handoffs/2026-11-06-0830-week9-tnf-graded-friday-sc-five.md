# Handoff 2026-11-06 8:30 AM PT: TNF graded, Friday notes, SC AI five (waiting on Friday cadence)

Repo `E:\dev\projects\NFL_Dashboard`, branch `claude/w5-prop-cards-2026-10-11`, origin c1f7caa. No wagers, commits or pushes. Supabase: 3 TNF rows settled (Andy OK).
Previous: `handoffs/2026-11-05-1950-week9-sunday-intel-START-HERE.md`.

## TNF JAX 33, BAL 10 (box cached `data/fantasy/boxscores/espn-401873037.json`)
- FDP N1 LOSS (Henry ATD x; Lawrence 242 ok; Strange 2 rec ok). N2a WIN +$11.69 bonus profit (Tuten TD, Lawrence 1 TD, JAX ML, Henry 57).
  N2b LOSS (Rodriguez 19 rush yds x; Rodriguez TD ok; Henry ATD x; Strange ok). Q5 (SF+SEA) still open.
- Unplaced AI: `w09-tnf-c1-beo` 3-0 (Fagnano 60 yds, 2 INT; BAL 10); `w09-tnf-candidates-wed` 4-0 (Roquan 8, Oluokun 7).
- **Settled (Andy OK, 7:40 AM):** local ledger already showed N1/N2a/N2b SETTLED at 15:27Z (graded on Windows; verified leg by leg, no edit).
  Supabase `user_bankroll_bets`: the 3 rows updated pending -> lost / won +11.69 / lost via the repo's own `normalizeWagerForBankroll` (only those 3 ids). AI-record grades come from Tuesday's postmortem.

## Friday notes (`reports/bets/2026-w09-slate-qb-notes.md`, backup `.bak-claude-20261106-0800`)
CLE: Watson DNP Wed+Thu, Shedeur Sanders on track (C4 shaky-QB until designations). Irving DNP = rest. Nabers knee DNP, says he's good.
G. Wilson long-shot. **A.J. Brown is NE** (fixed), highly unlikely. Deebo (SF) likely out. ARI: Minshew starts. Wirfs new DNP.
Slate packet regenerated 7:27 AM (`--skip-game JAX@BAL`; backup `.bak-claude-20261106-0800`). Re-run after the cadence.

## SuperContest
Sheet re-fetched 11/06 AM: 15/15 match `week-09-lines.json` (public table; Westgate PDF still Andy's call).
AI five: **ARI +12.5, WAS +5.5, HOU -4.5, MIN +3.5, TB +6.5** (alt PHI +3.5): `reports/bets/2026-w09-sc-ai-five.md`, logged `w09-sc-ai-five`.

## Futures (12:00 PM)
- No Week 9 BEO futures snapshot: last capture 10/30 20:21; BetOnline pulled futures during W9 TNF.
- **Tuesday cadence step 9 added** (`scripts/toolbox.mjs`, backup `.bak-claude-20261106-futures`): `runFuturesSnapshot()` runs
  `scripts/props/cron-bol-futures-scrape.mjs` (launches `.chrome-bol` on 9223 itself); success = a new `betonline-futures-*.json`;
  if the shared BOL lock is busy (scraper exits 0, writes nothing) it retries once after 3 min, else fails the step.
  Standalone: `node scripts/toolbox.mjs --cadence futures`. Doc: `docs/NFL_WEEKLY_CARD_PROCESS.md` item 8b. Syntax-checked; not run live.
  First automatic run: scheduled task NFL_Dashboard_Toolbox_Tuesday, Tue 11/10 10:00.

## Next
1. Andy: `node scripts/toolbox.mjs --cadence friday` then `node scripts/sync-live-market-lines.mjs`.
2. Claude: summarize `logs/cadence-reports/2026-w09-friday.md`, re-run packet, revisit SC five, draft Sunday card proposals (log each with ai_record.py).

## Commit batch additions (scoped)
reports/bets/2026-w09-slate-qb-notes.md reports/bets/2026-w09-slate-prep-packet.md reports/bets/2026-w09-sc-ai-five.md
data/official-picks/ai-proposals/2026-w09.json data/fantasy/boxscores/espn-401873037.json (if tracked)
reports/bets/season-recap/work/w9/w09-sc-ai-five.json scripts/toolbox.mjs docs/NFL_WEEKLY_CARD_PROCESS.md handoffs/2026-11-06-0830-week9-tnf-graded-friday-sc-five.md
