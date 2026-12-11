# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) run register-kalshi-cron.ps1 once; (2) BETBIG open items: nav IA lane; remove the saved Saquon U1.5 rec angle if unwanted; Warmly U39.5 speaker attribution unconfirmed. Cadence reports = other Claude team.
Updated: Thu 2026-12-10 ~4:15 PM PT (Claude Team 2 TNF ISLAND STACKS lane: 3-tier MIN@NE ladder delivered to Andy ~4:10 PM; AI record 2026-w14.json ids w14-tnf-island-t1/t2/t3; notes reports/intel/w14-tnf-island-stacks-20261210.md). Gates: Cousins starts, Addison no designation (no leg), DeVito starts, Cashman Q. Andy placed 6 tickets (own builds, not T1-T3): BEO #1023118435 8-leg $2.55 to win $313.65 (placed ~5:20, confirm pregame/live + funding); BKR #743036757 9-team $15 @+8804 locked, 2 OPEN (TNF U41.5 first); BKR #743036021 8-team $20 @+5678 locked, 2 OPEN spots (TNF MIN -3 leg first; hedge candidate); BKR #743035812 Under 41 + MIN ML $30 @+151; BKR 5-leg SGP #743035144 $25 @+1972 -> $518; DKP 6-pick +20% boost $9.98 -> $505.60 (+4966), logged PENDING in user-placed-wagers (id bet_20261210_dkp_6pick_tnf_minne_...); live tracker rebuilt; sync-placed-wagers-to-bankroll.mjs NOT run (no-Supabase rule) -> run it after TNF. Earlier 12/10: futures promo deploy; Props Lab A9/A10 + GTMH/BEO TD fixes, pushed origin b2cfa9b6.

## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`. Git: fresh GIT_INDEX_FILE (tmp); read-tree HEAD; add ONLY named files; write-tree; commit-tree; write ref. Bowl Mania lane commits on the same branch: re-read HEAD right before committing. Last push 12/10 ~7:30 AM (origin b2cfa9b6; Bowl Mania f136cce1 + this STATE commit local only).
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
1. NEXT LANE (fresh chat, Thu night 12/10): W14 SUNDAY+MNF DKP STACKS before Andy flies to Wisconsin Fri AM (no DKP access there all weekend). DKP captures 12/10 16:20 PT cover all 14 remaining games but only game lines + ATD/first TD/2+TD; yardage/rec/tackle markets must be read as DKP page text (Claude in Chrome). Final injury reports come Fri: prefer players with no injury tag + confirmed QB; Q/limited players are the main void/loss risk.
   TNF tickets (6) logged PENDING: commits ff6385ad..40d133fb local, NOT pushed (Andy asked about hosted tracker; push needs his OK). BEO #1023118435: confirm pregame vs live + cash vs promo. sync-placed-wagers-to-bankroll.mjs NOT run (Supabase). BKR 9222 logged out.
2. W14 report build picks up A9/A10 automatically (site_extras); eyeball 3 rows after build_site.

## Backlog
- roster_vet NAME_RE false BLOCKs (Ward/Tate); vet --card overwrites w14-roster-vet.json (add --out). cron-bkr-scrape CDP_PORT env. pickem Duma slots; settle_from_mobile_state.py OPEN-leg skip. OddsPapi rush/rec mislabels.

