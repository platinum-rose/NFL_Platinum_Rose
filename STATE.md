# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEXT LANE: W14 CLOSEOUT part 2 (fresh chat): build W15 team dossiers once w15-slate.json exists -> team post-mortems -> then W15 card lanes.
Updated: Tue 2026-12-15 ~9:45 AM PT (Claude Team 2, W14 closeout chat). Branch claude/w5-prop-cards-2026-10-11; commits d2351145 + this one are LOCAL ONLY (push needs Andy's OK).
## NEEDS ANDY
- OK to push (2 commits ahead of origin 796f1e9f).
- OK to run sync-placed-wagers-to-bankroll.mjs (Supabase write) for the W14 settlement. Not run.
- w15-slate.json (operator-confirmed) is missing, so build-team-dossiers --week=15 stops. Draft it from the ESPN W15 scoreboard (same shape as w14-slate.json) for Andy to confirm?
- Accept up to 3 W15 rules (candidates R14-1..3 in reports/bets/2026-w14-postmortem.md section 6): rules.py propose/accept.
- Carried: delete scheduled task trig_01FKuqiwdik6evzGBjZ94Doy; SC standings capture; register-kalshi-cron.ps1; BETBIG; Drive archive of W14 Master Intel; rec-ledger D-numbers for W14.
## W14 DONE (settled 12/15)
- All 25 W14 tickets SETTLED (MNF 0-3 -$80; DKP 8-pick + 9-pick settled loss via settle_from_mobile_state.py --apply). Open tickets: 0.
- Ledger cash +$659.48 on $441.32 (3 won); Andy share +$669.48 on $431.32; official bankroll +$719.45 (20 counted), DKP exempt -$49.97. Without SNF SGP BEO 1023837232 (+900) the week is -240.52. Season cash (scorecard) +$336.09; official season -$286.82.
- AJ splits 25a/25b lost ($5 AJ each): AJ owed $116.82 pre-W14 -> $126.82 if handled like prior splits (Andy to confirm).
- Mobile Tracker HTML regenerated (public/live-tracker-mobile.html) but NOT republished.
## Post-mortem (done)
- Pipeline: postmortem.py --week 14 --fetch (crosscheck 0 blocking / 2 warn). Page reports/bets/season-recap/week14-post-mortem.html (recap text = AUTO DRAFT in cfg_w14.py/recaps_w14.py). Write-up: reports/bets/2026-w14-postmortem.md + project doc claude/w14-postmortem-2026-12-15.md.
- Key: AI paper 7 cashed of 55 cash proposals (W1 6-0, H4 6-0, MNF F 3-0, S1/S1b/S4 3-0, Wong); island ladders 0/6; placed ATD 21-29, first TD 0-3; S1/R12-1/R12-3 broken, profitable only via the one $925 ticket; R11-1 broken MNF ($80).
- postmortem.py fixed for Windows (relpath across drives); backup .bak-claude-20261215-windrive. py312b venv has no pandas/pip: use system python (3.14, pandas 3.0.6) for nflverse fetches.
## Dossiers (partial)
- Team dossiers = data/generated/team-dossiers/<tag>/ (build-team-dossiers.mjs, validate-team-dossiers.mjs, build-team-postmortems.mjs). No separate weekly player-dossier files exist (only docs/fantasy IDP preseason suite); player content lives in the team dossiers' availability section + data/generated/player-usage-history.
- Done 12/15: roster gate PASS (npm run roster:vet -- --fetch --week 15 --date 2026-12-15; info-only: Travis Hunter + Mukuamu not on ESPN roster, Desrosiers NYG vs LAC, Kilmer). nflverse pbp refreshed (all 15 W14 games). weekly_team_refresh.py --week 14 (system python): games.csv +15, team_stats +30 (weeks 1-14), power/analytics/coaching/regression snapshots + standings through W14.
- Left: w15-slate.json -> node scripts/build-team-dossiers.mjs --week=15 -> validate -> node scripts/build-team-postmortems.mjs --week=15. Team-profile/nflverse/roster data changes are uncommitted until then.
## Repo / env
- Commit with a temp index (main index has ~524 staged D + MM entries from other lanes; never touch): $env:GIT_INDEX_FILE=temp; read-tree HEAD; add named files; write-tree; commit-tree; update-ref. Works from Windows (Desktop Commander). E:\dev was not connected to device_bash this session.
- Python: %TEMP%\py312b\Scripts\python.exe (no pandas) or system python 3.14 (pandas). Node scripts in scratch/ must be .cjs and use ./ paths from repo root.
- Tracker publish: device_stage_files public/live-tracker-mobile.html -> publish_files index.html; slug bb25b564-71ba-426d-82bf-7ae16b1da5a2.
## Standing decisions
- Podcasts = Antigravity $0 sweep only. Legacy NCAA open spots do NOT count toward the NFL bankroll. Log tickets SOLO unless Andy names a split partner.
- R13-1 PR straight first; R13-3 cash legs AI-backed; S14 PLAY needs 2+ pt edge; R11-1 $60/game single-game cash; R12-1 max two 7+ leg cash tickets at $10.
## Backlog
- Alt-total legs show L in w14legs.json (stored WON); settle_from_mobile_state.py OPEN-leg skip; roster_vet NAME_RE false BLOCKs; BEO Props Builder locator; BKR new-site ATD capture; ai_record lacks targets/team-TD keys; ledger should carry ai proposal ids on placed tickets.