# STATE — CFB Bowl Mania 2026 (Claude Team 2) — rewritten 2026-12-18 19:40 PT (scheduled review, ran ~23h late)
Entry: Andrew's 1st Entry · Confidence 1–47 · id 75add5f0-f46f-11f1-a17c-2bbbf58149aa · fantasy.espn.com/games/college-football-bowl-mania-2026/
Group: "RIP Super Spreadsheet 2026" id 890119e5-b05a-414c-aa76-a0d96b60bf79, private, field 33 (not 27).
Tiebreaker = CFP final total, currently 48; editable until Mon 1/25 4:30 PM PT. Set at 1/14-1/15 reviews.

## RESULTS (ESPN public scoreboard API; time read)
| # | Bowl | Pick | Pts | Result | Earned | Read |
|---|---|---|---|---|---|---|
| 1 | Celebration | South Carolina State | 38 | LOST | 0 | 12/14 |
| 2 | Salute to Veterans | Tulsa | 25 | WON 29-23 | 25 | 12/15 21:51 |
| 3 | Frisco Classic | North Texas | 43 | WON 44-35 | 43 | 12/15 21:51 |
| 4 | Boca Raton | UConn | 13 | WON 42-17 | 13 | 12/18 19:22 |
| 5 | Gasparilla | Alabama | 41 | WON 37-27 | 41 | 12/18 19:22 |
| 6 | CFP R1 Indiana@BYU | BYU | 6 | in progress BYU 28-20 3Q | ? | 12/18 19:22 |
Running total: 122 of 160 decided (5-1). FBS finals: .../college-football/scoreboard?seasontype=3&week=1&groups=80&limit=200

## CURRENT CARD = S4f (proposed 12/18; Andy to enter on ESPN)
- data/pickem/cfb-bowl-mania-2026-card-s4f.json = S4e + #7 Tennessee 26 (was 32) / #35 UCLA 32 (was 26; placeholder, EV-neutral).
- NOT yet confirmed on ESPN. Next run: verify, or treat S4e as entered if Andy didn't change it (#7 locks 12/19 9:00 AM PT).
- Flyers: Baylor 1 (#37), Stanford 2 (#17), Louisiana 14 (#15), Clemson 11 (#29). Hedge bank --pts "45:44,46:4,47:24".
- Review: reports/cfb-bowls/review-20261218.md. Castellanos (TTU QB) cleared by TRO, NCAA stay denied 12/18. Weather OK for all 12/19 games.
- Re-run: node scripts/pickem/cfb-bowl-card.mjs --espn data/pickem/odds/monitor/card-input-latest.json --captured "<ts>" --field 33 --force "37:Baylor,15:Louisiana,29:Clemson,17:Stanford" --pts "45:44,46:4,47:24" --locked data/pickem/odds/monitor/locked-latest.json --tag sN

## LINE MONITOR
- node scripts/pickem/cfb-bowl-line-monitor.mjs (NODE_USE_ENV_PROXY=1 in the VM shell). Default --card is still S4e: pass --card data/pickem/cfb-bowl-mania-2026-card-s4f.json.
- Run 12/18 19:20 PT: 12 pivots, mostly for 12/21+ games. Give these to the 12/20 review: #42 Memphis 23->36, #14 Washington 30->34, #41 Oklahoma 27->16, #13 GSU 37->42, #43 NDSU 40->37, #23 UNC 34->31, #22 JMU 22->27, #15 Louisiana 14->19 (flyer), #21 Northwestern 3->8, #30 Oregon 20->17; UCLA #35 placeholder 32.
- #12 Puerto Rico favorite flipped from Miami (OH) to Delaware (57%); check before 12/22.

## CHECK-INS (scheduled tasks)
- 12/20, 12/25, 12/28, 12/31; 1/2 8 AM, 1/14 9 AM, 1/15 9 AM. Follow THIS file.

## Open items
- Tally #6 and the 12/19 CFP games (#7-9) at the 12/20 review.
- Antigravity podcast sweep NOT run (docs/antigravity/cfb-bowl-podcast-sweep-prompt-2026-12-11.md; Andy to kick off).
- News-check #21/#36/#42 by 12/25; Miami (OH) QB / Delaware flip before 12/22; opt-outs via SBD tracker; weather ~48h before outdoor locks.

## Lane rules
No ESPN submissions (Andy enters picks) · no paid calls · no ledger/Supabase writes · free sources, log source + timestamp · commit named paths only (temp index) · rewrite this file each session.
