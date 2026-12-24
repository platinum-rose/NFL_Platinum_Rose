# START HERE: Bowl Mania review + 12/23 tickets wrap (Wed 2026-12-23 5:55 PM PT, Claude Team 2)

Repo E:\dev\projects\NFL_Dashboard, branch claude/w5-prop-cards-2026-10-11. W16 NFL card lane has its own handoff: `2026-12-23-1255-claude-w16-intake-fairlines-START-HERE.md`.

## Guardrails
No wagers, contest entries, Supabase writes, paid calls or push without Andy's per-action OK. Andy enters every Bowl Mania pick himself. Git: temp index + named files only, never `git add -A`; never commit the placed-wager ledger, scratch/, or files over 1 MB.
**The main index holds ~1,200 staged deletions from another session, including the Bowl Mania card files (data/pickem/cfb-bowl-mania-2026-card-s3*.json, s4*.json, adjustments, history/bowl-mania-202x-group-picks.json). The files are still on disk. Do not commit those deletions.**

## TASK: Bowl Mania (ESPN College Football Bowl Mania 2026, confidence format)
- Group "RIP Super Spreadsheet 2026", id 890119e5-b05a-414c-aa76-a0d96b60bf79 (33 entries). Our entry 75add5f0-f46f-11f1-a17c-2bbbf58149aa ("Andrew's 1st Entry"). Challenge slug college-football-bowl-mania-2026.
- State: `reports/cfb-bowls/STATE-bowl-mania-2026.md` (last 12/18), current card `data/pickem/cfb-bowl-mania-2026-card-s4f.json` (12/18), monitor `reports/cfb-bowls/bowl-mania-2026-card-monitor.md` (12/23 5:05 PM, from `scripts/pickem/cfb-bowl-line-monitor.mjs`).
- Still to build (from the 12/18 handoff, TASK 2): `scripts/pickem/rip-field-capture.mjs` -> data/pickem/rip-field/ + reports/cfb-bowls/rip-field-latest.md. gambit-api (Windows node, no sign-in): GET .../challenges/college-football-bowl-mania-2026/groups/<groupId>?view=chui_default_group (entries, scores); GET .../entries/<entryId> (picks for LOCKED games only, confidenceScore, outcomesPicked, propositionId); map ids via GET .../challenges/college-football-bowl-mania-2026. Standings, points remaining, field split per locked game vs ours, leverage spots.
- Next lock windows: 12/24 (New Mexico 11:30 AM, Hawaii 4:00 PM PT), then 12/26, 12/28, 12/29-1/2. Propose (not apply) changes for unlocked games where the market moved or opt-out news changed since s4f, and leverage where the field is lopsided.
- Inputs for 12/24 bowls: `reports/cfb-bets/2026-12-24-cfb-proposals.md` (LEAN Tulane +1.5/+2: FPI+Massey Tulane, SP+/Elo Wyoming, Wyoming QB Tyler Hughes back; Hawaii pass, LEAN Under on trade winds). BKR full bowl board read 12/23 4:50 PM: `scratch/bkr-read-1223.txt`.

## 12/23 tickets (wrap)
| Ticket | Budget | Status 5:52 PM |
|---|---|---|
| 743594479 ($15, +6028, open2) | Futures | LOST (Boise +4.5, 73-61). Orphans: AF U54.5 WON, MU/Butler U148 LOST, Idaho +23, SHU +9 pending |
| 743600037 ($10, +11392, open2) | Futures | LOST (MU/Butler U147, 157). AF U54 WON. Orphans pending: Frisco U46, SHU +9, Idaho +23, SELA/Dayton U143.5 (123 with 0:59 left) |
| 743606661 ($30, +450) | Season bankroll | PENDING: Idaho +23.5, SHU +9.5 (SJU led 35-23 late 1st half), Frisco U47 |
| 743607497 ($20, +697) | Season bankroll (defaulted; no open spots) | PENDING: Poinsettia U73.5 live, New Mexico +3.5, Idaho/ASU U149.5 live, SELA/Dayton O139.5 live (likely LOST: 123 with 0:59 left) |
Futures `futures_hedge_stacks`: total charged -86.29; open 743567420 only (7/7 locked won, 2 open spots).
Grade 743606661 and 743607497 from finals (and the orphans above). A send_later at 8:15 AM 12/24 fires in the old session with the same grading + 12/24 refresh tasks; whichever session runs first should do it.

## W16 pools (done, not entered)
`reports/bets/2026-w16-pool-picks-proposal-2026-12-23.md`. Tiebreakers given to Andy: fewest = PHI, most = DET (CIN if Burrow practices fully Thu); TB1 NYG@DET 22-28, JAX@DAL 29-25 (26-25 if Ewers starts). Recheck Lawrence/Burrow Sat night before the Sun 10 AM tiebreak deadline.
