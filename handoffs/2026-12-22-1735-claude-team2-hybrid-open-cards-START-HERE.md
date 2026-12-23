# START HERE: 12/22 hybrid OPEN cards (NCAAB + CFB + NFL open spots), handoff Tue 2026-12-22 5:35 PM PT (Claude Team 2, NCAA S142)

Paste into a fresh chat: "Resume as Claude Team 2. Read handoffs/2026-12-22-1735-claude-team2-hybrid-open-cards-START-HERE.md in E:\dev\projects\NFL_Dashboard, then grade tonight's legs (task 1)."

## Guardrails (unchanged)
Proposals only; Andy places every ticket. Ledger edits only to record Andy's slips and grade from finals (back up first: `.bak-claude-YYYYMMDD-tag`). Run `python scripts/check-open-spot-settles.py` before and after every settlement pass (it caught 2 bad settles today). NFL_Dashboard main index holds ~1,210 staged deletions from another session: commit only with a temp index (`GIT_INDEX_FILE`) and named files; the ledger (>1 MB) and scratch/ are never committed. Bookmaker signed-in session expires every few hours (Chrome 9222, only Andy signs in); the public page lines.bookmaker.eu works signed out but returned 0 games at 5:00 PM.

## Open tickets from today (all BKR, all logged PENDING in data/official-picks/user-placed-wagers-2026.json; Andy counts them as futures-hedge exceptions to R12-1)
| Ticket | Stake / to win | Legs still pending at 5:32 PM | Open spots |
|---|---|---|---|
| 743565428 (rebuild) | $10 / $790.65 (+7906) | Prov/Nova U146, Samford/Chatt O148.5, UCSD/SJSU O149, Canisius/DePaul U141.5, Creighton +5, ASU +11, **Air Force ML (Wed 12/23 2:30 PM)** | 1 |
| 743567420 (evening) | $10 / $705.27 (+7053) | USF ML, Miami (OH) ML, SJU/PSU U149.5, Drake ML, Stanford ML, Washington ML, Evansville +11 | 2 |
| 743571079 (late) | $10 / $1,432.95 (+14329) | Lehigh/Auburn U150.5, SMU ML, Washington ML, Southern Utah +16, UCD/Seattle U143.5, Pacific ML, Alabama St +24 (9 PM) | 2 |
Settled today: 743551804 LOST -$10 (Stony Brook ML, Brown 78-71 OT); 743552182 LOST -$6.29 (Wyoming ML, LMU 71-67). Card 1 was scrapped (BKR "Limit For This Game is '0'" on every combination).
Independence Bowl swing: Washington ML on 743567420 + 743571079, ASU +11 on 743565428 -> UW by 1-10 wins all three.
Older open BKR tickets verified 12/22 against Andy's screen: 743517835, 743497830, 743308668 (reopened from a bad settle), legacy 731536472 / 731063264 / 731062665 / 730888303 / 730737412 (reopened; legacy file now 1 open spot).

## Tasks
1. Tonight after ~9:30 PM PT (Alabama St @ Hawai'i tips 9:00 PM): grade every leg above from ESPN finals (`node scratch/live-and-orphans.cjs` lists live status of all pending legs + orphans; ESPN ids are on each leg's game_id). Settle a ticket LOST on any lost leg; never settle a win while an open spot is unfilled.
2. Wed 12/23 2:30 PM PT: Air Force ML (Armed Forces Bowl) on 743565428. Massey had UTSA 31-28; market AF -10 on UTSA's coaching exit (Traylor to Baylor) + portal losses; AF QB Szarka out.
3. Open spots (5 across today's tickets + older ones): Andy fills them with NFL futures-hedge sides in W17-W18 (no totals). BKR live = main lines only.
4. Orphaned legs from the lost tickets: none left that aren't already on a live ticket (South Florida ML, Washington ML) or decided.

## Files and tools (this session)
- NCAA_Dashboard (git-ignored scratch, data/ncaam/paper/parlays/): `price_slate.mjs` (DK via ESPN + ratings v1), `build_tickets.mjs` (S141 rules; `--fill N` for thin slates), `grade_tickets.mjs`, `dump_1222.mjs`, `bkr_compare_1222.mjs` (WANT=regex), `open_cards_2026-12-22.md` (every card, re-check, placement log). Paper parlays S141-0219-A/B/C and S142-1220-A/B all lost (0-5).
- NFL_Dashboard: `reports/cfb-bets/2026-12-22-cfb-proposals.md` (bowl PLAYs were the three Unders; Puerto Rico Under won 28-9), `data/cfb-bets/massey-20261222.json`, `fair-20261222.json`, `cfbd-20261222.json`, `books/bkr-20261222-0947pt.txt`; scratch: `verify-bkr-open-20261222.cjs`, `live-and-orphans.cjs`, `log-bkr-*.py`.
- G-Unit 12/22 tab read live via the Google Sheets connector (read-only); his daily copy job did not run 12/21-12/22.
- Expert sources used 12/22 evening: Action Network (best bets + Planovsky), VSiN (Adam Burke: Penn -5, SJU/PSU Under 147.5, Evansville +11); BettingPros had no NCAAB picks article.

## UPDATE 6:50 PM PT (session wrapped)
- **New ticket 743575106** (BKR, logged PENDING): $25 / $634.95 (+2540): UNLV ML -687, Wash St -4 -134, CSUN -4 -148, Pacific/Sac St U147.5 -129, WMU/USC U150 -123 (all 7 PM), **Air Force ML -355 (Wed 2:30 PM)**, 1 open spot. Air Force ML is now on 743565428 AND 743575106.
- 6:20 PM grades applied: 743565428 Nova U146, Chatt O148.5, SJSU O149 WON; 743567420 USF ML, Miami (OH) ML, SJU/PSU U149.5, Drake ML WON.
- **Wed 12/23 CFB** (reports/cfb-bets/2026-12-23-cfb-proposals.md): only PLAY = **UTSA/Air Force Under 54.5** (wind 32 km/h, QB losses both sides; Massey 59 opposes). LEAN UTSA +10 (middles Andy's two Air Force ML legs: AF by 1-9 wins both). Jax St QB Creel opted out (pass side); Oregon St starting QB Atkinson to portal (ORST -1.5 lean at most); New Mexico without HC Jason Eck (UNM +3.5 lean). Re-check Fort Worth wind at the 07:05 run.
- **Wed 12/23 NCAAB ingest** (slate_2026-12-23.json, DK as of 6:45 PM; G-Unit 12/23 tab read live). Model AND G-Unit same side: Wagner -2.5 (G -5.5, model 7.4) + NJIT/Wagner Under 131.5 (G 125.5, model 124.3) 10 AM; Ohio -5.5 at RMU (G -8, model 8.9) + Under 147.5 (G 144, model 142.3) 11 AM; Boise +3.5 vs New Mexico (G UNM -2, model pick) 12:30 PM; Marquette/Butler Under 146.5 (G 144, model 142.1) 3 PM; Seton Hall +8.5 vs St. John's (G -6.5, model 5.9) 5 PM; Idaho +21.5 at ASU (G -18.5, model 16.6) 5 PM; milder: UConn -15.5 (G -16.5, model 17.7), SE Louisiana +17.5 (G -16.5, model 15.1). Disagree: Santa Clara/Oregon St, Marquette side, most totals not listed.
- Next session: re-price 12/23 in the morning (`node data/ncaam/paper/parlays/price_slate.mjs 2026-12-23`), pull Action Network / VSiN 12/23 picks, refresh BKR (Andy signs in), then build cards (earliest tip 10:00 AM PT; Armed Forces 2:30 PM).
