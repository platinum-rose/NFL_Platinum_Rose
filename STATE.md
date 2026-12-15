# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEXT LANE: W15 INTEL CAPTURE (fresh chat). Andy 12/15: nothing for the W15 card gets built until weekly intel is captured; then fair lines (reports/intel/w15-model) -> card. W15 rules done (R14-1, R14-3).
Updated: Tue 2026-12-15 ~3:30 PM PT (Claude Team 2, W15 rules). Branch claude/w5-prop-cards-2026-10-11; origin = see git log -1 (W15 rules commit). W15 inputs so far: BEO + DKP props 12/15 ~1 PM, espn-status-w15, w15-roster-vet 8:38 AM.
## NEEDS ANDY
- Push + Supabase bankroll sync: DONE 12/15 (Andy OK).
- W15 dossier push: DONE 12/15 (b2a23202). STATE.md edit after that push is uncommitted (rides with the next commit).
- W15 rules DONE 12/15: R14-1 (DKP combos as proposed; added leg = separate paper ticket) + R14-3 (MNF/island single-game cash inside R11-1 $60, checked before 3rd ticket) ACCEPTED, effective wk15. R14-2 declined. Note: rules.py propose --week = post-mortem week (effective +1); use accept --effective N to override. R11-2 still proposed since wk13.
- Carried: delete scheduled task trig_01FKuqiwdik6evzGBjZ94Doy; SC standings capture (gate FAIL 4); register-kalshi-cron.ps1; BETBIG; Drive archive of W14 Master Intel; rec-ledger D-numbers for W14; 12/13 hourly runs republished the Tracker 3x despite "do not republish".
## W14 DONE (settled 12/15)
- 25 tickets SETTLED, 0 open (MNF 0-3 -$80; DKP 8-pick + 9-pick settled loss via settle_from_mobile_state.py --apply). ALL SOLO except AJ 50/50 splits BEO 1023822311 (25a) + 1023823427 (25b), both lost.
- Ledger cash +$659.48 on $441.32 (3 won); Andy share +$669.48 on $431.32; official bankroll +$719.45 (20 counted); DKP exempt -$49.97. Ex SNF SGP BEO 1023837232 (+900) = -240.52. Season cash (scorecard) +$336.09; official season -$286.82.
- AJ owed $116.82 pre-W14 -> $126.82 if his $10 W14 split share is handled like prior splits (Andy to confirm).
- Mobile Tracker HTML regenerated (all settled; burnt hidden) but NOT republished; last publish v1797295947-07d7.
## Post-mortem (done)
- postmortem.py --week 14 --fetch (crosscheck 0 blocking / 2 warn). Page reports/bets/season-recap/week14-post-mortem.html (recap = AUTO DRAFT in cfg_w14.py/recaps_w14.py). Write-up reports/bets/2026-w14-postmortem.md + project doc claude/w14-postmortem-2026-12-15.md.
- Key: AI paper 7 cashed of 55 cash proposals (W1 6-0, H4 6-0, MNF F 3-0, S1/S1b/S4 3-0, Wong); island ladders 0/6; placed ATD 21-29, first TD 0-3; S1/R12-1/R12-3 broken, profitable only via the $925 ticket; R11-1 broken MNF ($80).
## Dossiers (done 12/15)
- Team dossiers = data/generated/team-dossiers/<tag>/ (build-team-dossiers.mjs, validate-team-dossiers.mjs, build-team-postmortems.mjs; Tuesday cadence step 10 = scripts/intel/weekly_team_refresh.py). No separate weekly player-dossier files (only docs/fantasy IDP preseason suite); player content = team dossiers' availability section + data/generated/player-usage-history.
- Done 12/15: roster gate PASS (npm run roster:vet -- --fetch --week 15 --date 2026-12-15; info-only: Travis Hunter + Mukuamu not on ESPN roster, Desrosiers NYG vs LAC, Kilmer). nflverse pbp has all 15 W14 games. weekly_team_refresh.py --week 14 (system python): games.csv +15, team_stats +30 (wks 1-14), power/analytics/coaching/regression snapshots + standings through W14.
- W15 DONE: w15-slate.json (Andy-confirmed) -> build-team-dossiers --week=15 (32 dossiers, 16 matchups) -> validate 0/0 -> build-team-postmortems --week=15 (32 + league summary). latest.json -> 2026-w15. Committed with team-profile W14 snapshots + power ratings.
- Gotchas: validate-team-dossiers.mjs ignores --week (needs --tag=2026-wNN; defaults to w06). Availability section needs source-evidence/espn-status-wNN.json: python scripts/intel/fetch-espn-status.py --out data/research-intel/source-evidence/espn-status-wNN.json (default --out is w05), else 7 availability keys x 32 teams fail. vault-seed nflverse games.csv/team_stats.csv are gitignored (team_stats 1.07 MB) - local only.
## Repo / env
- Commit from Windows (Desktop Commander) with a temp index: $env:GIT_INDEX_FILE=temp; read-tree HEAD; add ONLY named files; write-tree; commit-tree; update-ref. Main index has ~524 staged D + MM from other lanes - never touch. Re-read HEAD right before committing. E:\dev was not connected to device_bash this session.
- Never commit data/research-intel/source-evidence (BetOnline session JWTs), scratch/, media, >1 MB files.
- Python: %TEMP%\py312b\Scripts\python.exe (no pandas, no pip) or system python 3.14 (pandas 3.0.6) for nflverse. postmortem.py patched for C:/E: relpath (backup .bak-claude-20261215-windrive). scratch node scripts = .cjs, ./ paths.
- Captures on Windows: BEO npm run props:bol:launch + runbolprops.cmd (9223); BKR node scripts/props/cron-bkr-scrape.mjs (9222).
- Tracker: generate-live-tracker-mobile.mjs --week N -> device_stage_files public/live-tracker-mobile.html -> publish_files index.html; slug bb25b564-71ba-426d-82bf-7ae16b1da5a2.
## Standing decisions
- Podcasts = Antigravity $0 sweep only. Brandon Anderson excluded. Legacy NCAA open spots + fills do NOT count toward the NFL bankroll (unused: 730888303, 730737412, 731062665, 731536472 x2 each; data/official-picks/legacy-open-spot-parlays.json).
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. R13-1 PR straight first; R13-3 cash legs AI-backed; S14 PLAY needs 2+ pt edge vs BKR (LEAN never a cash parlay leg); R11-1 $60/game single-game cash; R12-1 max two 7+ leg cash at $10. BKR props same-game only; multi-game prop stacks = BEO, <=2 legs/game.
- Arguments for/against legs = market/intel only, never Andy's own tickets. AJ-ticket legs may be reused. Log tickets SOLO unless Andy names a split partner.
## Backlog
- dkp-event-feed alt-total decode (alt-total legs show L in w14legs.json, stored WON); settle_from_mobile_state.py OPEN-leg skip; roster_vet NAME_RE false BLOCKs; vet --card overwrites w14-roster-vet.json (add --out); BKR new-site ATD/First-TD capture; BEO Props Builder locator; live tracker First-TD grading; ai_record lacks targets/team-TD keys; ledger should carry AI proposal ids on placed tickets.
