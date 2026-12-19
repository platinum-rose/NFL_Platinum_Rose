# STATE — CFB bets lane 2026 (Claude Team 2) — updated 2026-12-18 ~18:15 PT (session wrap)
Separate from Bowl Mania (reports/cfb-bowls/STATE-bowl-mania-2026.md): never edit that card or STATE from here.
Repo branch claude/w5-prop-cards-2026-10-11 (shared). Commit named files with a temp index; never push. The real .git/index is stale vs HEAD (every lane commits through a temp index) — leave it alone.

## Settings
- 1u = $10, flat straight bets first. Sides + totals; **parlays back in play under NFL card rules (Andy 12/18 ~01:00 PT): R13-1 straights first, S1 max 4 cash legs, S14 no LEAN cash legs.** No props.
- Books: BKR, BEO, DK, Kalshi (DKP/FDP only if they list CFB). BKR/BEO/DK/Kalshi count against the official 2026 bankroll; DKP/FDP do not (CONFIRMED 12/17 18:24 PT).
- Rules ported: S14 (side PLAY = 2+ pt edge vs BKR), S22 (Under = wind 15+ km/h or named QB downgrade), C4 (no totals on shaky-QB game until final availability report), R11-1 ($60/game), S6 (experts/splits context only). Lane add: FPI and Massey on the play's side of the line (`gate`); `gate4` (adds SP+, Elo) reported alongside.

## Process
reports/cfb-bets/PROCESS-cfb-bets.md (monitor+weather -> CFBD -> Kalshi -> BKR/BEO text -> Massey -> fair lines (gate/gate4) -> best number -> availability (SBD diff + CFP JSON + watch list) -> experts -> gates -> proposals).

## Capture build — DONE 12/17-18 (Andy approved "all of it" 12/17 21:18 PT)
1. scripts/cfb-bets/cfb-book-prices.mjs (+ test, fixtures incl. a real BKR board pass): BKR board parser (parseBkrBoard) + generic text parser, best number across DK/CFBD books/Kalshi/BKR, S14 edge vs BKR. **First live BKR capture 12/18 18:14 PT** via scripts/cfb-bets/cfb-bkr-capture.cjs (CDP 9222, own tab; CFB board URL in data/cfb-bets/books/bkr-cfb-board-url.json); 3/3 Sat games + window-2 bowls on the page; parse checked by eye. BEO still blocked.
2. scripts/cfb-bets/lib/cfbd.mjs + cfbd-pull.mjs: CFBD (apinext) SP+, Elo, multi-book lines/openers, pace (est. plays), returning production; 7 calls/window. cfb-fair-lines.mjs takes --cfbd (gate4). Windows only. Key read from .env, trimmed (CRLF fix), never printed.
3. scripts/cfb-bets/cfb-availability.mjs + config/cfb-availability-watch.json: SBD tracker snapshot/diff (baseline 12/17 21:52, 239 entries) + CFP availability report via app.hdintelligence.com /api/get-publish-public (public JSON) + watch list verdicts; `--cfp --watch --until ... --every 5` for game-day finals. Windows (SBD); CFP JSON works anywhere.
4. scripts/cfb-bets/cfb-weather.mjs + config/cfb-venues.json: ESPN venue/indoor -> NWS hourly kickoff..+3h, WIND-FLAG >= 15 km/h. Hooked (non-fatal, --no-weather) at the end of scripts/pickem/cfb-bowl-line-monitor.mjs, so the scheduled 22:05/07:05 monitor runs are the night-before/morning checks. Windows only.
5. scripts/cfb-bets/cfb-kalshi.mjs: KXNCAAFGAME/SPREAD/TOTAL, ask prices, net-of-fee American -> reports/cfb-bets/kalshi-latest.md. All 6 FBS window games listed.
6. scripts/cfb-bets/cfb-expert-registry.mjs: Antigravity table -> data/cfb-bets/expert-picks-2026.json (124 rows from the 12/18 report), --grade from ESPN finals, reports/cfb-bets/expert-registry-latest.md. Context only (S6).
7. Parlays: confirmed (above); PROCESS step 6 has the rule.
Scratch/test leftovers (deletes are blocked in the VM shell): data/cfb-bets/_scratch/ — not committed; Andy can delete.

## Window 1: 12/18-12/19 — reports/cfb-bets/2026-12-18-19-cfb-proposals.md (see "12/19 DECISION UPDATE" 12/17 ~22:10 PT)
- PLAY: Boca Raton UNDER 69.5 (1u; 69+; wind gate; NWS hourly 21:54 = NE 24 km/h at kick; re-check ~7 AM PT Fri).
- TTU@MIA (CFB-2): Castellanos cleared by Lubbock TRO Thu night (AP/ESPN); CFP Update 1 (pre-ruling) still says Questionable. DK moved MIA -8.5 -> -7 / total 61.5 -> 63.5, so "TTU +8.5 or better" is gone (Kalshi +7.5) -> side = LEAN unless BKR shows +8.5. Under 61.5 branch effectively off. Total: no bet proposed (QB-in Over lean vs 16 km/h wind at the S22 line); final call at the ~3:00 PM PT Sat final report.
- Iowa-Tenn: IOWA +4 LEAN stays; **Over 36.5 lean withdrawn -> no total lean** (unanimous expert Under + slowest pace; Brandon out but MacIntyre is QB1, so no S22 gate).
- Boise-Texas: BOISE +18.5 / OVER 51.5 LEANs unchanged (gate4 edge 2.7 Boise but Massey on Texas's side).
- Other LEANs unchanged: FAU +1.5 · CIN +16.5 / U54.5 · BYU +1.5 / U43.5. No parlay this window (only one PLAY).
- Ledger: CFB-1/2/3 logged 12/17 in claude/recommendation-ledger-2026.md + repo mirror. **Not updated for the Iowa-Tenn Over withdrawal or the TTU line move — needs Andy's OK (no ledger writes without it this session).**
- Placed: NONE reported yet.

## Fri 12/18 updates (through 18:15 PT)
- 07:20 refresh: Boca DK total fell to 68.5 (below the 69 floor) -> Boca Under = PLAY only at BKR 69+ or Kalshi U69.5 (52c, -116 net); else LEAN. Wind still 24 km/h NE. Other leans re-priced: CIN +15.5 (Kalshi +16.5 52c), BYU total 44.5, BOISE +17.5.
- Antigravity closeout (12/18) = same report already ingested 12/17 21:21 PT (registry re-ingest: 0 new rows). Window-2 news (#10-#16) not yet used -> next proposals build.
- Andy's own BKR tickets (logged by Team 2 in data/official-picks/user-placed-wagers-2026.json; not lane proposals):
  - 742945715 open spot FILLED live 5:40 PM: Indiana +10.5 (-137), BYU 14-0 end 1Q; now +198, $25 to return $74.59; Under 63 leg already WON. Middle = BYU by 1-10.
  - 743353593 ($13.50, 10 legs + 1 open spot): BYU ML, Iowa +4.5, Texas Tech +9.5, Boise +19.5 + 5 NFL legs.
  - 743357437 ($20, 9 legs): BYU +2, IND@BYU o41.5, Iowa +5 + NFL/NCAAB legs.
  - IND@BYU live 18:05 PT: BYU 21-7, 9:34 2Q.
- Saturday check-in (send_later, fires 3:05 PM PT 12/19 into the 12/17-18 build chat): resolve CFB-2 at the final CFP report. Note Andy already holds TTU +9.5 inside 743353593.

## Sat 12/19 3:10 PM PT — CFB-2 resolved
- Final CFP report: Castellanos available. PLAY 1u TTU +9.5 (Kalshi 52c, -116) or +8.5+ anywhere; total no bet (wind 14 km/h, under gate). BKR 9222 Chrome was closed (no BKR read). Not logged to the ledger (needs Andy's OK).

## Open items
- Andy: say what he places (then update CFB-n status); OK to note the CFB-3 Iowa Over withdrawal in the ledger?
- Sat ~3:00 PM PT: run `node scripts/cfb-bets/cfb-availability.mjs --cfp` (or --watch from ~2:30) and resolve CFB-2 against BKR/DK/Kalshi.
- BKR 18:14 PT (S14 vs BKR): TTU +8 = 2-rating edge 2.26 but FPI (MIA -8.5) sits on Miami's side of -8 -> LEAN (still needs +8.5); Iowa +4 edge 0.09; Boise line moved to +18 -> model now Texas side by 0.39. BEO: no route (blocked in built-in browser).
- Optional (needs Andy's OK): Windows scheduled task for the CFP watch on game days; podcast sweep schedule.
- NEXT CHAT (handoff claude/handoff-2026-12-18-1815-cfb-angles-rip-START-HERE.md): (1) angles for Sat 12/19 games (Iowa-Tenn 9:00, Boise-Texas 12:30, TTU-Miami 4:30 PT; FCS SDak@SDSU, SFA@Montana St); (2) RIP Bowl Mania contestant-pick capture (ESPN gambit API, no sign-in, locked games only) -> position vs field; (3) grade 12/18 finals + registry --grade; (4) window 2 (12/20-12/23) proposals.
