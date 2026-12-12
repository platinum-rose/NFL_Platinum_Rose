# Handoff 2026-11-09 7:45 AM PT: Week 9 Sunday settled (ledger + Supabase), MNF BUF @ MIN next

Repo `E:\dev\projects\NFL_Dashboard` (device_bash: `$HOME/mnt/dev/projects/NFL_Dashboard`), branch `claude/w5-prop-cards-2026-10-11`, HEAD c1f7caa (11/04). Large uncommitted working tree (archive drafts, alpha packet, ledger, etc.); no commits or pushes this session.
Previous: `handoffs/2026-11-06-0830-week9-tnf-graded-friday-sc-five.md`.

## Done this session
- **Sunday cadence report** (scheduled run): both 08:30/11:45 runs exit 0; `logs/cadence-reports/2026-w09-sunday.md`.
- **15 Week 9 tickets settled** after SNF (CHI 27, TB 24), graded leg by leg from ESPN box scores (`data/fantasy/boxscores/espn-4018730{38..50}.json`; 050 re-fetched final).
  - Ledger: status SETTLED, result, settled_payout_usd, profit_usd, graded_at 2026-11-09T05:00Z, leg status WON/LOST + actual_stat. Backup `user-placed-wagers-2026.json.bak-claude-20261109-w09-sunday`.
  - Wins: BKR 741560188 SNF SGP6 +201.60, DKP 4-pick island +73.36, FDP Day 4 qualifier +1.18, FDP Day 5 qualifier +0.81.
  - Losses: DKP 6-pick (Alejandro split) -9.99, BOL 4-leg TD -10, two FDP promo 5-legs 0 cash, BKR SC 5-team -25 (NYJ +9.5 lost; open spot never filled, Andy: ignore), DKP 8-pick -9.99, FDP SGP6 (Alejandro split) -10, DKP 2-pick x2 -9.86 each (51 pts > U48.5), BOL 8-leg -10.39 (Swift no TD, Trotter 8 tkl), BOL 6-leg -10.
  - **Net +$171.86** ticket level (Alejandro halves on the 2 cash splits not netted out).
  - Supabase `user_bankroll_bets` (project aambmuzfcojxqvbzhngp): 15 rows upserted via `normalizeWagerForBankroll` output (13 were missing, 2 FDP qualifiers updated pending -> won). Device shell can't reach Supabase (fetch failed); used the Supabase MCP connector.
- **Prop scrapers:** Bookmaker/BetOnline/DKP tasks share `scripts/props/prop-scrape-schedule.ps1` (Sun 08/12/15/16/21:00; BOL +10, DKP +20 min; StartWhenAvailable). Andy ran Stop-ScheduledTask on all three Sunday night; tasks are still ENABLED, next run Mon 10:00/10:10/10:20. Offered Disable-ScheduledTask if he wants a pause.

## Open / next
1. **MNF BUF @ MIN** (5:15 PM PT): Monday Yahoo starters (Josh Allen CC Bowl; Cashman The League; RFI bench Mason/Addison/Kincaid). Log/settle any MNF tickets Andy places.
2. **Tuesday 11/10:** Week 9 postmortem (AI-record grades, SC AI five: ARI +12.5, WAS +5.5, HOU -4.5, MIN +3.5, TB +6.5), Tuesday cadence incl. new futures step 9 (first automatic run 10:00).
3. Alejandro split accounting for Week 9 if Andy wants it.
4. Cleanup: `logs/.tmp-claude-w09-settle-upsert.mjs` (dead upsert attempt; delete not permitted from bridge).
5. Commit batch (scoped, Andy's call): ledger, `data/fantasy/boxscores/espn-401873050.json`, this handoff, plus items listed in the 11/06 handoff.

Rules carried forward: no TheOddsAPI calls or sportsbook actions without Andy; back up the ledger before edits; git only `git -c core.fsmonitor=false` read-only unless asked.
