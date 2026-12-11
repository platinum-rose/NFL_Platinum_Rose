# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) run register-kalshi-cron.ps1 once; (2) BETBIG open items: nav IA lane; remove the saved Saquon U1.5 rec angle if unwanted; Warmly U39.5 speaker attribution unconfirmed. Cadence reports = other Claude team.
Updated: Thu 2026-12-10 ~8:50 PM PT (Claude Team 2 W14 SUNDAY+MNF DKP STACKS lane). Andy placed DKP 8-pick $10 -> $712 (+7020) PENDING (id bet_20261210_dkp_8pick_w14sun_...; McCaffrey leg DNP Thu = watch Fri report); tracker rebuilt; commit ad4f42ea. Proposals in ai-proposals/2026-w14.json: w14-sun-dkp-a..i (single-game), s1-s5 (cross-game 6-leg), r1-r4 (independent legs: short rec, volume rec, totals). Notes reports/intel/w14-sun-mnf-dkp-stacks-20261210.md. Claude in Chrome NOT connected all lane: DKP yardage/rec lines never read (BEO/BKR proxies). Weather: ATL@CLE wind/rain, CHI@MIA storms. .git/index.lock pre-existing (not ours).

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
1. NEXT LANE FIRST = DATA CAPTURE before any more W14 stack building (Andy 12/10 8:45 PM): pbp/snaps/player_stats thru W13 (local pbp stops at W12; github nflverse release reachable from VM, HTTP 200), FTN refresh, injury/QB recheck, weather, DKP prop markets via Claude in Chrome (never read this lane), BEO/BKR rec/yardage for KC@CIN, CHI@MIA, NO@CAR (missing in 12/10-11 captures), refresh commands in docs/MASTER_INTEL_REPORT_RUNBOOK.md s5. Then re-score proposals s1-s5/r1-r4 and log only confirmed DKP order screens (CRLF, indent 2, ensure_ascii False, append; tracker: node scripts/generate-live-tracker-mobile.mjs --week 14). No push without Andy's OK.
2. Fri: final injury reports after placement (McCaffrey, Gibbs, Hubbard, Burrow, Daniels). TNF tickets: settle; sync-placed-wagers-to-bankroll.mjs still NOT run (Supabase).
3. W14 report build picks up A9/A10 automatically (site_extras); eyeball 3 rows after build_site.

## Backlog
- roster_vet NAME_RE false BLOCKs (Ward/Tate); vet --card overwrites w14-roster-vet.json (add --out). cron-bkr-scrape CDP_PORT env. pickem Duma slots; settle_from_mobile_state.py OPEN-leg skip. OddsPapi rush/rec mislabels.

