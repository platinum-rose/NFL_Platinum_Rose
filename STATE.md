# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) run register-kalshi-cron.ps1 once; (2) BETBIG open items: nav IA lane; remove the saved Saquon U1.5 rec angle if unwanted; Warmly U39.5 speaker attribution unconfirmed. Cadence reports = other Claude team.
Updated: Thu 2026-12-10 ~9:50 PM PT (Claude Team 2 W14 DATA CAPTURE + RE-SCORE lane). Andy flies Fri AM, no DKP access all weekend. DKP 8-pick $10 -> $712 still PENDING (McCaffrey practiced Thu = fine). nflverse pbp/snaps thru W13; runbook s5 refresh done; injuries/weather checked; leg screens built (scripts/props/leg_screen.py -> reports/intel/w14-leg-screen-20261210.md). Proposals: S1-S5 superseded; new T1 (+3975), T2 (+3166), T3 (+4772), one leg per game, 1 PM/4 PM ET windows only (Andy 9:14 PM: no SNF/MNF this batch); then Andy built a DKP 7-pick (T1 alt lines + Cook ATD SNF); DKP feed captured 9:47 PM; U1-U4 = his 7-pick with Hall -> Diggs 30+ yds / M. Taylor 2+ rec / J. Williams 4+ rec / all three (all 7+ legs = promo-only); R1-R4 kept with notes. Details: reports/intel/w14-sun-mnf-dkp-stacks-20261210.md (12/10 9:45 PM section). Claude in Chrome disconnected and the built-in browser blocks DKP: DKP prices come from the feed Andy runs on Windows (npm run props:dkp:cron -- --week 14; CDP 9224). PLACED 12/11 7:25 AM: DKP 9-pick = W2 ($10 -> $554, 1.7%; Cook TD Yes is the SNF last leg - hedge options: Cook No TD if offered, else Cook rush-yds under / BUF team total under) logged PENDING, mobile tracker rebuilt (7f4d22c1). Follow-ups X1 (~$275) / X2 (~$252), 6 legs cash-legal, logged as proposals. DeVonta Smith QUESTIONABLE. VM /sessions disk 100% full (use /tmp).
## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Git: fresh GIT_INDEX_FILE (tmp); read-tree HEAD; add ONLY named files; write-tree; commit-tree; write ref. Bowl Mania lane commits on the same branch: re-read HEAD right before committing. Last push 12/10 ~7:30 AM (origin b2cfa9b6; everything since, incl. Bowl Mania 5c9144ed and W14 capture lane 03abea58, LOCAL ONLY).
- Python 3.12 = %TEMP%\py312b\Scripts\python.exe (Windows); VM: /tmp/v312/bin/python (uv). Site sandbox: /tmp/sbx (symlink farm, hot data files copied locally; build_site W13 ~90s, under the 180s call cap; background jobs die with the call).
- Captures: runbolprops.cmd (9223). BKR: node scripts/props/cron-bkr-scrape.mjs (9222). Claude in Chrome connected 12/9. Mobile layout pass DROPPED (Andy 12/9).

## Props Lab A9/A10 (12/10, done)
- scripts/master-intel/prop_scenarios.py (new), called from site_extras.props_lab; logged in docs/specs/MASTER_INTEL_LAYOUT_LOCK.md (Changes, 12/10 second entry).
- A9 line: last 5 logged games before the report week (nflverse player_stats_weekly) volume x efficiency vs line, efficiency needed at that volume, volume needed at that efficiency, FTN season target/carry share (newest local FTN dir <= build date). Team from logs only; ambiguous names show nothing.
- A10 line: same selection + same line at BKR/BEO/DKP/Kalshi from price_books (latest captures), best marked (DKP before fees = not ranked), break-even at best, win per $100 best vs worst. TD rows = anytime TD only.
- Bug fixed: price_books indexed BEO anytime-TD "No" rows as Yes; W13 TD headline prices were wrong on 4 rows (Gibbs +300 -> -400, Irving, Coleman, Cook). Live reports since W12 likely affected.
- GTMH fix: from W13 synth_to_report_inputs wrote display labels into gtmh-props `market` -> 56/61 GTMH rows sat in Game & Team as "other". Source now writes codes (as W11/W12); label parser fixed (rush attempts -> carries, rec yds); site_extras maps labels too; W13 gtmh file corrected (Jacobs/Barkley pass attempts -> carries per source). GTMH picks now merge into matching expert rows.
- W13 sandbox after both: 72 rows (all 65 GTMH picks on rows with their own line), 43 A9, 69 A10, 33 movement lines, lock PASS. Backups: *.bak-claude-20261210-a9a10 / -gtmhcodes / -labels.

## BETBIG teardown (12/9 eve) - reference
- Report: reports/design/betbig-ai-teardown-2026-12-10.md ([P2] rows A9-A14, B12-B15). Scratch notes untracked, never commit. A2 price movement wired 12/10 (price_moves.py). Next design items: B12/B13, A11-A14.

## Standing decisions
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. Podcasts = Antigravity $0 sweep only. Brandon Anderson excluded.
- From W14: R13-1 Platinum Rose straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash only.
- W13 OPEN: BKR #742945715 ($25, +229, 1 OPEN slot); leg 1 DAL@SEA U63 WON but ledger still PENDING. Alejandro owes Andy $116.82.

## W14 betting state (lane 4 / FTN pull, 12/9)
- FTN 12-09 capture (39/39, thru W13; dirs local). Roster vet TNF BLOCK 2: Addison ESPN out vs Active (CONFLICT) + Stevenson seed. NE Maye OUT, DeVito; MIN starter = Cousins (12/10 reporting); Addison BLOCK resolved (no designation, full Tue/Wed).
- Fair lines fair-lines-w14-wed-ftn14.json: TEN@DET fair -11.9 vs BKR -9 = PLAY; MIN@NE, CHI@MIA FAIL. Model only. Captures W14: BKR 2, BEO 3, DKP 2, KAL 1 runs.
- Pools: standings thru W13 data/pickem/standings-2026-w13-summary.json (Kenny's -45, Duma -39, BUK BUK 126 vs 132; W14 picks NOT entered); plan-2026-w14.json (15 favorites). Card Andy got 12/10 12:10 AM: all favorites, MIN 9/10, flip TB over BAL suggested. Sat 12/12 10 PM re-check (trig_01Kr8wzCSzL3HRd7TdTZwbro). Antigravity HELD Fezzik WAS +8.5 teaser. CFB Bowl Mania: reports/cfb-bowls/STATE-bowl-mania-2026.md
- Futures (12/10): ALL promo funding deployed (8 entries, rem 0). BEO promo pot $49.45 -> 1023085078 (SF-KC $35 @+900, SF-BUF $14.45 @+750); Bills free-bet $17.39 -> 1023086560 (SF-KC +900); all bankroll-exempt. Kalshi bonus spent 11/26-11/29 on wagers-ledger bets logged as cash (ASK Andy: mark $25 of them promo? needs sync -> Supabase). Book $621.73 ($453.27 cash / $168.46 promo); SF-KC $52.39 @+900 net -98 (+71 bankroll view); SF-JAX/CIN/DEN still $0. m5/DEPLOY-2026-12-10.md. BOL futures re-scrape needs Andy (CDP 9223 unreachable from VM).

## Next steps
1. If Andy places T1-T3 (or variants) on DKP: log ONLY his pasted order screens to user-placed-wagers-2026.json (CRLF, indent 2, ensure_ascii False, append; DKP 8-pick format; bankroll_exempt per 11/29 cutoff), then node scripts/generate-live-tracker-mobile.mjs --week 14. DKP prices for T-legs unverified (DKP lines may differ from BEO; re-check each line on the order screen). No push without Andy's OK.
2. Fri: final injury reports - Gibbs (DNP Wed+Thu; Pacheco in line), Willis activation (else McCord), Burrow (FP Thu), Hubbard, first PIT/JAX report. BKR rec/yds for KC@CIN, CHI@MIA, NO@CAR still uncaptured (CDP 9222 from Windows). TNF tickets: settle; sync-placed-wagers-to-bankroll.mjs still NOT run (Supabase).
3. W14 report build picks up A9/A10 automatically (site_extras); eyeball 3 rows after build_site.

## Backlog
- dkp-event-feed-capture: game_total alt ladder rows decode with main-line prices (W14 feed). - roster_vet NAME_RE false BLOCKs (Ward/Tate); vet --card overwrites w14-roster-vet.json (add --out). cron-bkr-scrape CDP_PORT env. pickem Duma slots; settle_from_mobile_state.py OPEN-leg skip. OddsPapi rush/rec mislabels.

