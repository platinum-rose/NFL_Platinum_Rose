# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Sat 2026-12-05 ~8:35 PM PT (Claude Team 2 / H2C2: W13 Sun+MNF card REFRESHED with 8 PM BKR/BEO + Grok W13). Next = Andy places; Sun AM recapture BKR ATD/FTD + inactives; Tue post-mortem.

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`; origin 4366abed (Andy pushed Sat 3 PM). Local commit on top = W13 card (see git log -1). Push from Windows.
- Device git: temp index only (`GIT_INDEX_FILE`, `git read-tree HEAD`, commit-tree + update-ref); never plain `git status`/`git diff`; move `.git/HEAD.lock` aside.

## Standing decisions (12/3)
- Rules (R11-1, R12-1..3) grade OFFICIAL placed tickets only; proposals are a wide menu, conflicts flagged after placement. Podcasts = Antigravity $0 sweep only.
- **Max 2 OPEN slots per parlay (Andy rule, never changes).** BKR prices each open slot at -110 (verified: slip +4673 matched).
- **Single-book stacks:** every parlay/stack proposal uses one book (top of docs/NFL_WEEKLY_CARD_PROCESS.md).
- Aaron Donald IS active on LAR (ESPN roster 12/2, 65-76% snaps W9-12, played TNF). Earlier "Donald retired" notes were wrong.

## W13 TNF KC 17-10 LAR — CLOSED (ESPN 401873096, graded by hand script ~/grade_tnf_w13.py logic)
- Official: 7 tickets. 6 SETTLED LOSS (-$92.21 stake; Andy share -$87.21: BKR 742736977 LAR+2.5/U44.5 $39.80, BKR 742750667 live O41.5/KC+3 $20, BEO 1021225024 AJ split $10, 1021241126 $7.41, 1021239826 $5, 1021228995 $10). **BKR 742743614 weekend 10-leg ALIVE** (KC +3 WON; CIN/GB/TB ML + JAX@CHI U44.5 Sun 10 AM, MIA +18 1:05, BUF ML 1:25, SEA ML MNF; 2 OPEN slots; $20 -> $1,515.40).
- Off-bankroll: DKP 5 tickets (-$59.90; AJ split 73630365 incl.), FDP TD-bonus combo (-$10; bonus terms not captured). Alejandro owes $9.98 (W13) + $14.98 (W12).
- What killed tickets: Stafford 0 INT, Mahomes sacked 0 (KC allowed 0 sacks with 2 OL out), Kelce 3-14 no TD, Kyren 4 car/no TD, Parkinson 4 rec, Higbee 33 yds. Our script read right (Stafford 14/22, 126 yds; Corum 19-107; Walker 20 car, TD).
- Paper W13 (paper-wagers-2026.json, 19 imaginary): settled 11 = -$50.33 (s1 U20.5 cmp W, s2 U31.5 att W, s9 KC +1 W; s3/s4/s6/s7 + BEO v1-v4 L). Weekend paper parlays A/B/C/2/3/X/Y/Z still alive (TNF legs won).
- Rules flags (for Tue post-mortem): R11-1 KC@LAR official $112.21 vs $60 cap; R12-1 7+ leg tickets 3 (BKR $20, DKP 7-pick $19.99, BEO 8-leg); R12-3 Stafford/Downs/Walker 5 tickets, Mumpfield/Kyren 4, Kelce/Young 3; S1 leg counts. **rules.py R12-2 false positives:** checker compares to lowest line on Andy's own tickets, not the book main line (fix).
- Model: KC side PLAY (s9) won; BKR moved KC -1.5 -> KC +1 on Thu. Card: reports/bets/2026-w13-tnf-card.md (all deltas, inactives, LB narrative). AI record: data/official-picks/ai-proposals/2026-w13.json (22 proposals).

## W13 Sunday + MNF card (Sat 12/5) — reports/bets/2026-w13-sunday-mnf-card.md
- Proposals w13-sun-* (13) in data/official-picks/ai-proposals/2026-w13.json (8:30 PM repriced; bak scratch/2026-w13-proposals.bak-20261205-2030.json): BKR A ~$152 / B ~$131 (SF ML -363) / C ~$130; singles MIA+17, JAX+3, CAR+7; SC $15 ~$389; BEO P1 ~$216 (Chase U71.5 -110); BEO ATD ~$336; NEW from Grok: BEO G1 coach props (Perine O38.5/Roush O20.5/QJ O18.5/Coleman O11.5/Raridon O2.5) ~$339; BEO G2 Bijan+Cook ATD ~$24 (+CMC Sun AM if posted); BKR SNF SGP Holka (Marks/Dell/Metcalf/Stroud) <=~$142; BKR MNF JSN ATD -209 single.
- QBs: Purdy rejoined SF Sat, reported starter; Burrow Q (ankle); Penix Q (back, DNP Fri). SC five holds incl PIT +2.5 (wind helps dog; BKR HOU -2).
- Live BKR #742743614 conflicts: model JAX@CHI Over vs U44.5 leg (weather backs Under); CIN ML = Burrow/rain risk (CLE +7 = partial hedge); SEA ML vs model DAL +7 (Mon middle option). Open slots: hold; if filled, PIT +2 / ARI +4.
- BKR "unknown" 652 rows = game specials (odds null). BKR Sunday ATD/FTD NOT POSTED yet (only DAL@SEA). Fair model excludes weather (over leans in JAX@CHI/CIN@CLE/WAS@TEN/HOU@PIT overstated).
- Sat gate 8:30 PM: RED 1 = S2 only (BEO per-game boards SF@NYG 84 / DAL@SEA 98 rows, no ATD; full props only in BEO Props Builder). Fixed build-game-synthesis-queue.py board(): BEO cron files are UTC-dated (12-06 for 8:16 PM PT) -> take newest of --date/--date+1. BKR 8:05 PM moves vs 2:56 card: SF@NYG NYG +6.5->+7.5, 46->47, SF ML -336->-363 (SF edge gone); GB@NO NO +5.5->+6, 43.5->44; rest unchanged. BKR Sunday ATD/FTD still unposted. Grok W13 23 picks roster-gated (all pass; Tank Dell = known map gap) and folded in (card table; Montgomery O/U split = Coin Flip).

## NEXT
1. Andy places from the card. Sun ~9 AM PT: BKR ATD/FTD recapture, inactives, Purdy/Burrow/Penix final; Hedge Watch before each window.
4. BKR logged-in prop capture needs Windows: `npm run props:bkr:launch` then `runbkrprops.cmd` (CDP 9222; device can't reach).
5. **Weekly props-ingestion hardening (Andy 12/5, priority after the Sunday card):** (a) parsers + tests for the W13 formats now only in player-props-manual-2026-w13.json (BettingPros "Name (TEAM) OVER x stat", ESPN "Name stat OVER x (price)", VSiN FTD "Team: Name +500, ...", VSiN "Bet: Name Over x stat (+price)", Sharp headline "Name Over x Stat" no price, PFF ATD "RB Name , Team" headings), regression test = the manual file; (b) schedule an-expert-picks-capture + build-player-props-intel (setup-research-intel-task.ps1 pattern; runanpicks.cmd is manual today); (c) REQUIRED gate row in final_gate_check.py: every prop/TD-titled article this week yields >=1 prop or is listed unparsed, AN feed captured <24h, props intel <24h.
5b. Backlog: fix rules.py R12-2 main-line check; podcast-ingest.log not written since 10/14 (Windows task?); schedule bkr-public-lines.mjs; roster_vet plain-name gap (roster map missing Jordan Addison MIN); W13 E9 3 pending image items; paper W9/W10; publish-alejandro --week; register-oddspapi-cadence.ps1; Yahoo waivers.
Older context: STATE.md.bak-claude-20261203-tnf, handoffs/2026-12-03-1320-claude-h2c2-team2-briefing-w13-tnf-sc-sunday.md.
