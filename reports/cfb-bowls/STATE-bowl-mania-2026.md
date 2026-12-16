# STATE — CFB Bowl Mania 2026 (Claude Team 2) — rewritten 2026-12-15 (12/14 8 PM PT review)
HANDED OFF 12/15 ~16:10 PT to Claude Team 2: handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md (snapshot reports/handoff-snapshots/2026-12-15-h2c2-bowl-mania/). Results: #1 LOST (PVAMU 51, SC State 34; 0/38).

Entry: Andrew's 1st Entry · Confidence 1–47 · id 75add5f0-f46f-11f1-a17c-2bbbf58149aa · URL fantasy.espn.com/games/college-football-bowl-mania-2026/
Field: ~24-30 (group "RIP Super Spreadsheet"). Run cards with --field 27. 47 games, rolling locks, tiebreaker = CFP final total (48).

## CURRENT CARD = S4 — ENTERED ON ESPN by Andy 12/15 (whole card)
- Files: reports/cfb-bowls/bowl-mania-2026-card-s4.md (+ data/pickem/cfb-bowl-mania-2026-card-s4.json) = monitor re-run on 12/14 20:39 PT DK lines.
- Locked: #1 South Carolina State 38 (Andy confirmed). Today: #2 Tulsa 23, #3 North Texas 43.
- vs S3f: Tulsa 36->23; flips #21 Northwestern 3, #36 USC 5, #42 Memphis 25 (line-driven, NOT yet news-checked; lock 12/26+, check 12/20 & 12/25).
- Flyers kept: Baylor 1 (#37), Stanford 2 (#17), Louisiana 14 (#15), Clemson 11 (#29). Hedge bank --pts "45:44,46:4,47:24".
- Re-run: node scripts/pickem/cfb-bowl-card.mjs --espn data/pickem/odds/monitor/card-input-latest.json --captured "<YYYY-MM-DD HH:MM PT (ESPN API DK)>" --field 27 --force "37:Baylor,15:Louisiana,29:Clemson,17:Stanford" --pts "45:44,46:4,47:24" --tag sN
- Review: reports/cfb-bowls/review-20261215.md. Older: S3f + intel reports/cfb-bowls/bowl-mania-2026-intel-articles-20261211.md; plan/endgame: bowl-mania-2026-season-plan.md.

## LINE MONITOR — BROKEN since 12/12 09:00 (card step)
- Card re-run throws "no probability for game 1": started games are dropped when --captured is a valid ISO time. Scheduled runs write snapshots but no diff/report.
- Workaround each review: node scripts/pickem/cfb-bowl-line-monitor.mjs --card data/pickem/cfb-bowl-mania-2026-card-s4.json --no-card ; then the card re-run above with a NON-ISO --captured string (space, not T) and tag monitor; diff data/pickem/cfb-bowl-mania-2026-card-monitor.json vs s4 for games not yet locked.
- Fix TODO (Andy OK needed): keep started/finished games in cfb-bowl-card.mjs (or feed them via --locked).
- Card --card path is data/pickem/... (not reports/...). Crashed-run snapshots moved to data/pickem/odds/monitor/_aside-failed-runs-20261214/.

## Check-ins (scheduled, 8 PM PT, no ESPN edits)
- 12/17 (locks 12/18-19: Boca, Gasparilla, CFP R1 x4; check Indiana QB Hoover), 12/20, 12/25, 12/28, 12/31; endgame 1/2 8 AM, 1/14 9 AM, 1/15 9 AM.

## Open items
- Opt-outs (SBD tracker) each session; weather ~48h before outdoor locks; Miami (OH) QB before 12/22; tiebreaker when QF/SF totals post.
- Group history: reports/cfb-bowls/bowl-mania-group-review-2024-2025.md (winners keep differences few and LOW-points).

## Lane rules
No ESPN submissions (Andy enters picks) · no paid calls · no ledger/Supabase writes · free sources, log source + timestamp · commit named paths only · rewrite this file each session.
