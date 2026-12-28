# START HERE: Week 16 Sunday is closed, build the MNF cards (NYG @ DET)

Written Mon 2026-12-28 12:40 PM PT. Repo `E:\dev\projects\NFL_Dashboard` (device_bash `$HOME/mnt/dev/projects/NFL_Dashboard`), branch `claude/w5-prop-cards-2026-10-11`. This repo is PUBLIC: ticket numbers, stakes and balances are only in the local ledger and `scratch/handoff-private-20261228.md` (read that next).

## 1. Clock (PT)
- About 3:45 PM: inactives. Amon-Ra St. Brown (broken rib, questionable) is the one that matters.
- 5:15 PM: NYG @ DET, Ford Field (dome). ESPN 401873155.
- 10:30 PM: Monday toolbox runs by itself. Tue 12/29 10:00 AM: the Week 16 post-mortem runs by itself.

## 2. Done
- 15 of 16 Week 16 games graded. Do not log or settle any Sunday ticket again.
- 39 leftover legs on already-lost Week 16 tickets graded. The only pending orphan leg is Lions ML.
- `data/supercontest/locked-card-week-16.json`: NYJ, MIA, KC, JAX won; DET -5.5 tonight.
- Three trackers rebuilt locally. Alejandro's page is not published with Sunday's results.

## 3. Task A: MNF cards
Andy wants cards for tonight. Refresh first, then build.
1. Statuses: ESPN and Yahoo injury reports. Known out for Detroit: OTs Sewell (IR), Miller, Cochran, Manu. New York: CBs Adebo and Banks, WR Mooney, G Runyan. Recheck Pacheco and all questionables yourself; don't ask Andy.
2. Prices: `scratch/cap-1227a/run.ps1` shows the capture calls (jobs bkr, bol, dkp, kal). Bookmaker needs Andy signed in on port 9222. Never run DKP with `--event`. No paid calls (Firecrawl included).
3. Fair lines: `reports/intel/w16-model/fair_lines_w16.py` (Friday: DET -7.0, total 49.1). Add tonight's outs, save a fresh DK lines file, use `MKT_FILE`.
4. Existing write-ups are from Friday and stale: `reports/intel/games/2026-w16-game-NYG_at_DET-{sides,props}.md`. Lines have moved from DET -6 to about -6.5, total about 50.5.
5. For each card: book, legs with teams, stake, fair chance, lowest payout worth taking. Name the source behind each leg (exchange price, book line, or named expert). Say plainly when a number is an estimate.

**What Andy liked and didn't on Sunday:** he wants a mix of leg types, not the same star players every time; smaller overs and higher unders; no repeated legs across cards; legs backed by data or a named expert; about 20-1 to 30-1; 5 legs or fewer. Give team names so he can find players fast.

## 4. Task B: the open SuperContest ticket
It needs DET -5 tonight. A planned hedge on Giants +6.5 locks a profit whichever side covers. Amounts are in the private file. Recheck the price after the inactives.

## 5. Rules
- **Watch for tilt (Andy asked for this 12/27).** Load the `live-bet-guard` skill before pricing any live or same-day bet. Write the plan before kickoff: tickets to protect, hedge, limit price, stopping point.
- Hedges have no flat dollar cap but must pass the hedge test. Other cash on this one game: $60 total, pregame and live together (Bookmaker, BetOnline and Kalshi count). Report the DK Predictions total separately.
- Cash tickets 4 legs max; 5-6 legs only at DK Predictions; 7+ promo only. Two tickets per player per slate. A lean is not a cash parlay leg. DK Predictions: one defensive leg at most.
- Bookmaker props are same-game only. Keep its open spots for Weeks 17-18.
- No wagers, contest entries, Supabase writes, paid calls, publishing or pushes without Andy's OK each time. Never type passwords.
- Never commit the ledger, STATE.md, trackers, `scratch/` or files over 1 MB. Commit named files only.
- Live updates while the computer is offline: `https://www.espn.com/nfl/boxscore/_/gameId/401873155?view=<new tag>`.

## 6. After the game
1. Settle from the ESPN final. Working examples: `scratch/log-settle-snf-20261227.py` (log slips, grade) and `scratch/settle-snf-final-20261227.py`. Back up the ledger, run `python3 scripts/check-open-spot-settles.py` before and after.
2. Rebuild on Windows: `node scripts\generate-live-tracker.mjs --week 16`, `node scripts\generate-live-tracker-mobile.mjs`, `node scripts\generate-live-tracker.mjs --partner Alejandro --week 16`. Ask before publishing his page.
3. Add a STATE.md entry.

## 7. Open items
- `NFL_Public_Lines_Sync` fails for both books (exit 1). The last good Bookmaker public lines are from 12/22 11:45 AM. Log: `logs/public-lines.log`.
- Pick'em standings from Andy when final.
- Whether Alejandro has made any payments since mid-November.
- Whether to push the Bowl Mania commit (`0ac2f7e7`).

## 8. Resume prompt
```text
You are Claude Team 2 on Andy's NFL_Dashboard repo (E:\dev\projects\NFL_Dashboard).
Read handoffs/2026-12-28-1240-claude-w16-sunday-closed-mnf-cards-START-HERE.md, then scratch/handoff-private-20261228.md.
Task: build tonight's MNF cards for NYG @ DET (5:15 PM PT). Refresh injuries and prices first. Then recheck the planned hedge after the 3:45 PM inactives.
Load the live-bet-guard skill before pricing any live or same-day bet.
```
