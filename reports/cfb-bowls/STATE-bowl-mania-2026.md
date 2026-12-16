# STATE — CFB Bowl Mania 2026 (Claude Team 2) — rewritten 2026-12-15 17:20 PT
Taken over 12/15 from handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md (snapshot reports/handoff-snapshots/2026-12-15-h2c2-bowl-mania/).

Entry: Andrew's 1st Entry · Confidence 1–47 · id 75add5f0-f46f-11f1-a17c-2bbbf58149aa · fantasy.espn.com/games/college-football-bowl-mania-2026/
Group: "RIP Super Spreadsheet 2026" id 890119e5-b05a-414c-aa76-a0d96b60bf79, private, 33 entries (ESPN public entry API 12/15 17:25 PT; Andy rank 3 of group at 0 pts). ESPN entry name shows "Fat Lazy Andy". Field is 33, not 27.
Tiebreaker = CFP final total, currently 48; EDITABLE until Mon 1/25 4:30 PM PT (Andy 12/15). Set it at the 1/14-1/15 reviews.

## RESULTS (source: ESPN public scoreboard API; time = when read)
| # | Bowl | Pick | Pts | Result | Earned | Read |
|---|---|---|---|---|---|---|
| 1 | Celebration | South Carolina State | 38 | LOST (PVAMU 51-34) | 0 | 12/14 review |
| 2 | Salute to Veterans | Tulsa | 25 | in progress: Tulsa 21-20, Q4 13:29 | — | 12/15 17:11 PT |
| 3 | Frisco Classic | North Texas | 43 | kicks 6:00 PM PT 12/15 | — | — |
Running total: 0 of 38 decided. FBS finals: .../college-football/scoreboard?seasontype=3&week=1&groups=80&limit=200

## CURRENT CARD = S4e (S4 as entered; verified on ESPN 12/15 17:40 PT)
- Card of record: data/pickem/cfb-bowl-mania-2026-card-s4e.json (= S4 with #2 Tulsa 25, #42 Memphis 23). S4 files (12/14 20:39 PT DK lines) are the basis.
- Flyers: Baylor 1 (#37), Stanford 2 (#17), Louisiana 14 (#15), Clemson 11 (#29). Hedge bank --pts "45:44,46:4,47:24".
- VERIFIED 12/15 17:40 PT (ESPN entry API, signed in, read-only): ESPN = S4 on all 47 except #2 Tulsa 25 / #42 Memphis 23 (swapped; Tulsa was locked). Tiebreaker 48. Earlier the entry was ESPN "Betting Favorites" autofill; Andy fixed it 12/15 17:25-17:40 (log: reports/cfb-bowls/espn-vs-s4-20261215.md).
- Line-driven S4 switches NOT yet news-checked (lock 12/26+): #21 Northwestern 3, #36 USC 5, #42 Memphis 23.
- Re-run: node scripts/pickem/cfb-bowl-card.mjs --espn data/pickem/odds/monitor/card-input-latest.json --captured "<ts>" --field 27 --force "37:Baylor,15:Louisiana,29:Clemson,17:Stanford" --pts "45:44,46:4,47:24" --locked data/pickem/odds/monitor/locked-latest.json --tag sN

## LINE MONITOR — FIXED 12/15 (Andy OK'd)
- cfb-bowl-card.mjs keeps started games (row stamped at kickoff); --locked now works (was silently ignored: lib uppercased keys).
- Monitor writes data/pickem/odds/monitor/locked-latest.json (started games at card-of-record pick/pts) and passes --locked; default --card = S4e.
- Just run: node scripts/pickem/cfb-bowl-line-monitor.mjs  (in the cloud/VM shell prefix NODE_USE_ENV_PROXY=1). Windows schedule unchanged.
- Run 12/15 17:11 PT: 1 pivot, #42 Memphis 25 -> 35 (Memphis 45% open -> 70% now). Other moves ±1 pt. Report: reports/cfb-bowls/line-monitor-latest.md.

## CHECK-INS — scheduled tasks KEPT (Andy 12/15); they do the reviews, Team 2 does not duplicate
- 12/17 8 PM (locks 12/18-19: Boca, Gasparilla, CFP R1 x4; Indiana QB Hoover), 12/20, 12/25, 12/28, 12/31; 1/2 8 AM, 1/14 9 AM, 1/15 9 AM.
- Their prompts predate S4/the fix: follow THIS file (S4, full --force/--pts, monitor now runs without the workaround).

## Open items
- Tally #2/#3 finals here. Record the 2026 group id when Andy gives it.
- Antigravity podcast sweep NOT run; prompt refreshed for S4: docs/antigravity/cfb-bowl-podcast-sweep-prompt-2026-12-11.md (Andy to kick off).
- #42 Memphis pivot + #21/#36 news checks by 12/25. Opt-outs (SBD tracker), weather ~48h before outdoor locks, Miami (OH) QB before 12/22.

## Lane rules
No ESPN submissions (Andy enters picks) · no paid calls · no ledger/Supabase writes · free sources, log source + timestamp · commit named paths only (temp index) · rewrite this file each session.
