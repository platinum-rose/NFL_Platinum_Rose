# W14 lane 3b-Wed post-check (Claude Team 2, Wed 2026-12-09 3:31-3:40 PM PT, unattended)
No proposals; nothing placed, logged or settled; no Supabase writes; no paid synthesis.

## 1. Antigravity W14 pass 1 + 1b
- Digest data/podcasts/youtube-extracted-picks-2026-w14.json: picks 66, leans 31, dropped 7, context 18 (status pending_andy_review).
- verify_staging_quotes.py on all 10 W14 episodes: 94/94 quotes OK, 0 MISS; 20 of 91 staged picks have price words nearby.
- Digest quotes vs captions (+-90 s of timestamp_url): picks 66/66 OK, leans 31/31 OK. The report's "82" = 66 picks + 16 context; leans were not in it and are now verified.
- Spot-checks:
  1. "Ryan Warmly" MIN@NE Under 39.5 (80xTxe9tEzk @305s): quote OK, price null (correct). SPEAKER UNCONFIRMED: 4:00-5:24 is one host turn with no name cue and captions are not diarized; could be Andrew Erickson. "Warmly" spelling = ASR of the intro "I'm Ryan Warmly joined by Andrew Erickson".
  2. DeVito O179.5 -114: NOT in the digest JSON; only in report lines 227/232 (Zachary Cohen VSiN, OptaAI 190.2). Article-sourced price, not a podcast pick.
  3. BettingPros (both hosts) CHI -16.5 @1437s: quote OK, price null.
  4. Jensen Lewis KC -2.5 @578s: quote OK, price null.
  5. Gil Alexander LV -3 -120 @5182s: price spoken ("minus three minus 120"), OK.
- Pass 1b (SlEDxD6eNos): Brandon Anderson's 7 futures picks in dropped (season-wide exclusion; kept). Checked: Anderson Trent Williams POY @1115s, Anderson Josh Allen MVP @1497s (staged quotes OK), Kravitz Purdy MVP lean @1540s (digest quote OK). The 1b report's line "per Andy's 12/9 decision, all picks extracted" is Antigravity's wording; routing still matches the 11/13 exclusion.
- Roster vet --strict (96 game rows from picks+leans, ESPN 2026-12-09 23:34Z): BLOCK 3 = 2 false positives (Cam Ward, Carnell Tate named as Titans in HOU@WAS / TEN@DET rationale; their teams are right) + 1 pre-existing seed issue (Tyrique Stevenson, seed secondary-roles-2026.json). No player is on the wrong team.
- Spend: $0.00 in both reports.
- HELD: Fezzik WAS +8.5 teaser leg (assumes Daniels; Daniels Q ankle, limited Wed).

## 2. Cadence / SuperContest
- logs/cadence-reports/2026-w14-wednesday*.md: not present as of ~3:40 PM.
- SC dry-run 3:45 PM: 15 games, contest_line 0 on all 15 -> nothing written; latest.json still W13.

## 3. FTN
- GP check PASS (in-page API, sorted by games): ARI 13, DAL 13, every other team 12 (SEA 12). MNF ingested.
- Chrome FTN session is now SIGNED OUT (authentication_required, 5-row preview). The 39-table pull needs Andy: sign in, then the receiver Allow click. Not started.

## 4. Fair lines Wed (reports/intel/w14-model/fair-lines-w14-wed1209.json)
- ADJ changes vs Tue v0: ATL +0.5 -> -1.0 (Dalton confirmed starter; Penix IR back). DET new -0.5 (Gibbs Q ankle, no Wed walkthrough). NE -4.5 verified (Maye OUT, DeVito full). PIT -1.0 verified (Rudolph active; Aaron Rodgers on no 2026 roster). MIA -1.5 kept (McCord/Willis split reps, starter TBD). WAS -0.5 kept (Daniels limited). NO -2.5 kept (Shough Q, DNP, p_play 0.06). CHI: Williams off the injury report. LAR: Stafford no new news. TEN: Ward active.
- Script fixes: OUT_NAME env for the output file; skip FTN dirs without CSVs (the empty 12-08 dir). FTN = 2026-12-02 EPA. Market file = Tue DK (dk-lines-2026-12-08-1147.json).
- Captures: BKR redirected to login -> SKIPPED (needs Andy). BOL 9223 CDP timeout -> used the existing BOL pregate capture from 2:11 PM Wed (betonline-live-2026-12-09-week14.pregate.raw.txt). BKR edges still use the Tue 6:19 PM BKR raw.

## 5. Report
- TNF MIN@NE: fair NE +4.5, total 39.1. BKR (Tue) NE +5 / o39 -> edge 0.5 pt: FAILS S14 (needs 2+). BOL Wed MIN -4.5 / NE +4.5, total 39.5 -> edge 0. No side or total edge.
- DET -8.5 (BKR #742945715 slot): fair DET -11.8 (Tue -12.0), edge 3.3 vs BKR -8.5, sim cover 0.593 -> still S14 PLAY. Market moved: BOL DET -9.5 -110 at 2:11 PM (edge 2.3, still >=2). Current BKR price unknown (login).
- Pickem rebuilt on BKR(Tue)+BOL(Wed 2:11 PM) odds (odds-2026-w14-bkr-bol-1209-1411.json): simplysportsware and yahoo EV 85.09 -> 85.12; moves LV 7->5, PHI 4->3, KC 3->4, DEN 5->6, HOU 6->7. cbs unchanged.
