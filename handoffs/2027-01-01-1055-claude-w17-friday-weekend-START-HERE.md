# START HERE: Week 17, Friday 1/1 into the weekend

Written Fri 2027-01-01 10:55 AM PT by Claude Team 2. Repo `E:\dev\projects\NFL_Dashboard`, branch `claude/w5-prop-cards-2026-10-11`. In this session device_bash mounts it at `$HOME/mnt/NFL_Dashboard`. This repo is PUBLIC: ticket numbers, stakes and balances are only in the local ledger, STATE.md and `scratch/handoff-private-20270101.md` (read that next).

## 1. Clock (PT)
- Fri 1:00 PM (Bookmaker lists 1:20): BYU vs Georgia, Peach Bowl.
- Fri 5:00 PM: Texas vs Wake Forest, Rose Bowl. No bet.
- Fri afternoon: final NFL injury reports for Sunday games.
- Sat 1:30 PM: WAS @ JAX. A Jaguars SuperContest pick must be in before this.
- Sat 5:00 PM: SuperContest card due; KC @ LAC kicks off.
- Sun 9:00 AM: Duma locks. Sun 10:00 AM: first Sunday kickoffs. Mon 5:15 PM: HOU @ GB.

## 2. Done
- Thursday is closed: CIN 37, BAL 30 (OT). Every ticket dated 12/31 is graded and settled. Do not log or settle any of them again.
- Live Tracker rebuilt. Alejandro's page published with the graded splits (Andy OK'd it).
- Cotton Bowl: Iowa +10.5 was a play but Andy did not place it. Notre Dame led 21-14 at the half. Leave it.
- As of 10:53 AM Andy had placed nothing on Friday.

## 3. Task A: BYU +17.5
- Still a yes at 1 unit. Lowest number worth taking: +17. Bookmaker +17.5 (-109) at 10:15 AM; another board showed +18 (-112).
- BYU is without RT Mulitalo and DE Schoonover (its sack leader). Edge trimmed from about 4 points to about 3 (judgment).
- Log it if Andy sends a slip. After the game, grade it.

## 4. Task B: SuperContest five (Andy and Amanda enter it)
Contest lines: `data/supercontest/week-17-lines.json`. Bookmaker lines Fri 10:17 AM in brackets.
- CLE -4.5 [-6.5] keep. KC -7.5 [-7.5] keep; WR Worthy is out. NYJ +4.5 [+4] keep. ARI +5.5 [+5] keep.
- DET +5.5 [+6] IN DOUBT: RB Gibbs missed Thursday (ankle, day-to-day). If he is out, switch to JAX -6.5 [-7]; WR Brian Thomas is out there. MIA +16.5 is the other alternate.
- Other news: McCaffrey expected to miss; CeeDee Lamb not expected to play.
- Fair lines: `reports/intel/w17-model/fair-lines-w17-wed.json` (Wednesday inputs; rerun with Friday's injuries before changing a pick).

## 5. Task C: playoff hedge with open slots
Andy wants a Bookmaker parlay with one or two open slots kept for playoff hedging of the futures portfolio.
- Draft legs, chosen as hedges and not for value: DET +5.5 or better, HOU +3.5. Not priced or placed.
- He already holds older tickets with open slots. Compare using those first (private file).
- **Bookmaker's quoted return already counts each open slot at -110.** Do not multiply the slot in again. Claude got this wrong once on 12/31.
- Results go to the Futures budget. Hedge legs are sides, never totals.

## 6. Pools
- Duma and Kenny orders were set on 12/30-12/31; the Kenny tiebreaker is in. CIN won as picked.
- Yahoo and CBS: switch GB to HOU on Monday only if SEA beats or ties CAR and Andy trails for the week. Andy rejected HOU and NE upsets otherwise.
- Bowl Mania: Georgia, Notre Dame and Texas are Friday's picks. Baylor lost.

## 7. Capture notes
- Bookmaker: the 9222 capture Chrome is on the login page, and `cfb-bkr-capture.cjs` hangs there. Game lines were read from Andy's own Chrome: `scratch/lines-0101/bkr-lines-2027-01-01-1017.json`. No Bookmaker props for the weekend yet.
- BetOnline: `cron-bol-scrape.mjs` keeps failing only its 500-row floor and saves a movement file. Its 1/1 NYG @ DAL spread and total are FIRST-HALF numbers.
- BetOnline Props Builder now opens on Specials, so the stock step misses it. Working click path: NFL, then Over/Under, then each visible stat header. Script: `scratch/beo-1231-1310/pb-all.mjs` (local). To do with Andy's OK: port it into `bol-propsbuilder-capture.mjs` and add Sacks and Tackles + Assists.
- ESPN's API returns 403 on the PC.

## 8. Rules
- Load the `live-bet-guard` skill before pricing any same-day or live bet. Write the plan before kickoff and stop when it is done.
- Andy lifted the caps for this holiday weekend only (12/31, 2:00 PM). Normal rules return Monday.
- No wagers, contest entries, Supabase writes, paid calls, publishing or pushes without Andy's OK each time. Never type passwords.
- Never commit the ledger, STATE.md, trackers, `scratch/` or files over 1 MB. Commit named files only.
- Podcast, article and X picks for Week 17 are still `pending_andy_review`.

## 9. Resume prompt
```text
You are Claude Team 2 on Andy's NFL_Dashboard repo (E:\dev\projects\NFL_Dashboard).
Read handoffs/2027-01-01-1055-claude-w17-friday-weekend-START-HERE.md, then scratch/handoff-private-20270101.md, then the last 15 lines of STATE.md.
First: check the BYU-Georgia score and whether I placed BYU +17.5. Then get Friday's final injury reports (Gibbs first), refresh the Bookmaker and BetOnline lines, and give me the final SuperContest five. After that, price the playoff-hedge parlay with open slots against the open-slot tickets I already hold.
Load the live-bet-guard skill before pricing any same-day or live bet. Proposals only, I place every bet.
```
