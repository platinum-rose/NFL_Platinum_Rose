# STATE — NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
Updated: Sat 2026-12-05 ~1:00 PM PT (Claude Team 2 / H2C2: SC five done; Sat intel sweep done; Pass 3 prompt issued; W13 articles page published). Reconcile live git first (`git log -3` only).

## Repo
- Branch `claude/w5-prop-cards-2026-10-11`. origin at 0de70c6f (Andy pushed 12/3 1:26 PM). Local ahead: 9dd9ad97 (Andy's CLAUDE.md/GAME_SYNTHESIS edits) + this session's TNF commit. **Andy: `git push origin claude/w5-prop-cards-2026-10-11` from Windows.**
- Device git: commit via temp index only (`GIT_INDEX_FILE`; `git read-tree HEAD` first; commit-tree + update-ref); never plain `git status`/`git diff`; move `.git/HEAD.lock` aside (rm not permitted).
- Supabase OK (verified 12/3 8:40 PM via re-authorized connector, Platinum Rose Media org): user_bankroll_bets 486 rows = ledger, all 13 W13 tickets synced (sync script reaches Supabase from the device); research_intel_notes current (80 new since 12:30 PM, last 8:33 PM). Earlier 'fetch failed' log lines were stale.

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

## NEXT (Claude Team 2 owns through MNF 12/7)
0. **Thu 12/3 9:30 PM readiness audit:** Friday gate RED 9 (was 12). Refreshed w13-pull.json, projected starters, alpha packet, BKR public gamelines (14 games). Remaining: L1 BKR SGP capture (Windows), Q3 FTN W13, E2 Grok threads, E6 podcasts (YT file pending review, Pass 2 Sat), E8 bookmark sync, E9 media queue, S1 queue (build last), M-news/M-qb (Fri). Report: reports/intel/gates/w13-final-gate-friday.md
1. **SC five DONE (pending Andy/Amanda + lock time):** MIA +16.5, JAX +3.5, CAR +6.5, ARI +4.5, PIT +2.5 (PIT replaces TB -7: Herbert full Fri, mkt TB -6). reports/bets/2026-w13-sc-five.md; fair re-run reports/intel/w13-model/fair-lines-w13-fri1205.json (DK 12/5 + Fri report ADJ); proposals w13-sc-1..5.
2. **Antigravity Pass 2 LANDED Thu 12/3 3:21 PM** (pre-TNF, no --final; 13 episodes, 112 picks; reports/intel/antigravity-w13-pass2-podcast-article-sweep.md; status pending_andy_review). Earlier "not landed" note was wrong. **Pass 3 (Saturday) prompt:** agents/dev/ANTIGRAVITY_W13_PASS3_PODCAST_SWEEP.md (Andy pastes; due Sat 6 PM PT). Fold Pass 2+3 into the Sunday card.
2b. **Sat intel sweep DONE (12:40-1:00 PM):** articles RSS +1 note; MI pull signals 94->141; AN expert picks 293 (data/research-intel/action-network-picks/); X bookmarks 22 current (all in vault; Gemini Vision 402); E8 cleared via data/intel/articles/2026-w13/bookmark-text-intelligence-digest.md; E9 queue built (3 image/link items pending). Digest: reports/intel/w13-sat-intel-sweep.md. **Purdy did not travel (Q personal); Burrow Q, CLE gusts to 36.** Sat gate RED: L1/L6 props, I1/I2/I3 refresh, Q3 FTN, E2 Grok paste, E6 Pass 2, E10, S1/S2, M-news/M-qb.
3. **Sunday card after Fri injury report:** fair-line re-run (reports/intel/w13-model), BKR refresh `NODE_USE_ENV_PROXY=1 node scripts/props/bkr-public-lines.mjs --league nfl --week 13 --gamelines` (12/3 3:48 PM file has KC +1/43), OddsPapi props (usage 12/3 ~12 of 250), per-game synthesis; JAX@CHI wind (Under 44.5 is on the live weekend parlay); KC LBs Bolton/Tranquill hit 11 T+A each (narrative held).
4. BKR logged-in prop capture needs Windows: `npm run props:bkr:launch` then `runbkrprops.cmd` (CDP 9222; device can't reach).
5. Backlog: fix rules.py R12-2 main-line check; podcast-ingest.log not written since 10/14 (Windows task?); schedule bkr-public-lines.mjs; roster_vet plain-name gap; paper W9/W10; publish-alejandro --week; register-oddspapi-cadence.ps1; Yahoo waivers.
Older context: STATE.md.bak-claude-20261203-tnf, handoffs/2026-12-03-1320-claude-h2c2-team2-briefing-w13-tnf-sc-sunday.md.
