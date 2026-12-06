# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Sat 2026-12-05 ~4:55 PM PT (Claude Team 2 / H2C2: W13 Sunday+MNF card BUILT). Next = Andy places; Sun AM recapture BKR ATD/FTD + inactives; Tue post-mortem.

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`; origin 4366abed (Andy pushed Sat 3 PM). Local commit on top = W13 card (see git log -1). Push from Windows.
- Device git: temp index only (`GIT_INDEX_FILE`, `git read-tree HEAD`, commit-tree + update-ref); never plain `git status`/`git diff`; move `.git/HEAD.lock` aside.

## W13 Sunday + MNF card (Sat 12/5) — reports/bets/2026-w13-sunday-mnf-card.md
- Proposals w13-sun-* (9) in data/official-picks/ai-proposals/2026-w13.json: BKR A (JAX+3/ARI+4/CAR+7/PIT ML) $10->~$152; B (SF ML/DET ML/MIA+17/CAR+7/PIT ML) ~$133; C (DET@ATL U53.5/PHI@ARI O38/MIA@DEN O36/HOU ML) ~$130; singles MIA+17, JAX+3, CAR+7 ($20); SC-five BKR parlay $15; BEO P1 props (Chase U72.5 rec, Singletary U43.5, C.Rodriguez U47.5, Bijan O31.5 rec, Stevenson U13.5 car) ~$215; BEO ATD (Daniels/Odunze/Kraft) ~$336.
- QBs: Purdy rejoined SF Sat, reported starter; Burrow Q (ankle); Penix Q (back, DNP Fri). SC five holds incl PIT +2.5 (wind helps dog; BKR HOU -2).
- Live BKR #742743614 conflicts: model JAX@CHI Over vs U44.5 leg (weather backs Under); CIN ML = Burrow/rain risk (CLE +7 = partial hedge); SEA ML vs model DAL +7 (Mon middle option). Open slots: hold; if filled, PIT +2 / ARI +4.
- BKR "unknown" 652 rows = game specials (odds null). BKR Sunday ATD/FTD NOT POSTED yet (only DAL@SEA). Fair model excludes weather (over leans in JAX@CHI/CIN@CLE/WAS@TEN/HOU@PIT overstated).
- Sat gate RED 9 (reference): S1/S2 splits missing all 13 (context-only; AN primer refreshed), Q3 FTN 269h, E2 0, E6 transcripts=0, E9 3, E10 27/37. Roster map misses Tank Dell (HOU) and suffix names; Kaelon Black spelled "Keelan" in Pass 3.

## NEXT
1. Andy places from the card. Sun ~9 AM PT: BKR ATD/FTD recapture, inactives, Purdy/Burrow/Penix final; Hedge Watch before each window.
4. BKR logged-in prop capture needs Windows: `npm run props:bkr:launch` then `runbkrprops.cmd` (CDP 9222; device can't reach).
5. **Weekly props-ingestion hardening (Andy 12/5, priority after the Sunday card):** (a) parsers + tests for the W13 formats now only in player-props-manual-2026-w13.json (BettingPros "Name (TEAM) OVER x stat", ESPN "Name stat OVER x (price)", VSiN FTD "Team: Name +500, ...", VSiN "Bet: Name Over x stat (+price)", Sharp headline "Name Over x Stat" no price, PFF ATD "RB Name , Team" headings), regression test = the manual file; (b) schedule an-expert-picks-capture + build-player-props-intel (setup-research-intel-task.ps1 pattern; runanpicks.cmd is manual today); (c) REQUIRED gate row in final_gate_check.py: every prop/TD-titled article this week yields >=1 prop or is listed unparsed, AN feed captured <24h, props intel <24h.
5b. Backlog: fix rules.py R12-2 main-line check; podcast-ingest.log not written since 10/14 (Windows task?); schedule bkr-public-lines.mjs; roster_vet plain-name gap (roster map missing Jordan Addison MIN); W13 E9 3 pending image items; paper W9/W10; publish-alejandro --week; register-oddspapi-cadence.ps1; Yahoo waivers.
Older context: STATE.md.bak-claude-20261203-tnf, handoffs/2026-12-03-1320-claude-h2c2-team2-briefing-w13-tnf-sc-sunday.md.
