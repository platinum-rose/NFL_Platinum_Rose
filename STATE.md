# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEXT LANE: W15 INTEL pass 4 (fresh chat, Wed 12/16 PM+ after practice reports): BKR W15 game lines (after Andy signs in to BKR Chrome 9222), SC week-15 sheet, re-verify ADJ vs Wed practice report, AN/article re-run + hand-extract props, fresh DK + rerun fair lines. Card waits for intel (Andy 12/15). TNF SF@LAC is Thu 12/17.
H2C2: full W14/W15 cross-team briefing for Claude Team 2 - handoffs/2026-12-15-1620-claude-h2c2-team2-briefing-w14w15.md.
Updated: Tue 2026-12-15 ~5:20 PM PT (Claude Team 2, W15 intel pass 3). Branch claude/w5-prop-cards-2026-10-11; origin = see git log -1.
SIDE LANE (Bowl Mania CFB pool): Claude Team 2 - handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md; live state reports/cfb-bowls/STATE-bowl-mania-2026.md.
## W15 INTEL (passes 1-3 Tue 12/15, Claude Team 2; detail in reports/intel/w15-model/NOTES.md)
- Pass 3 (~5:15 PM, logs scratch/w15-intel-pass3.log, w15-bkr-pass3*.log, w15-propsintel-pass3.log): AN 14 picks/0 props, articles 211 / 0 new, primer 146/51 - all unchanged vs pass 2. Manual props still 2 (Undery: Allen o249.5 pass yds + ATD); props intel total=2.
- DK re-pulled 01:16Z (dk-lines-2026-12-15-1716.json): zero moves; fair lines rerun = 0 diffs. Largest model edges: JAX +4.1 (Lawrence Q), SF -3.4 (fair -13.9 vs -10.5), DET +2.2, KC -1.8, LAR -1.6; totals CHI@BUF u3.4, BAL@PIT o2.4, DEN@LV o2.1.
- SF@LAC CORRECTED: no hidden news. SF opened -12.5/-13.5 and moved DOWN to -10.5 (sharp LAC per WagerTalk); total 46.5 -> 50.5; Herbert healthy. Model leans SF against the move.
- ESPN status 01:09Z: no QB change (Q Lawrence/Mahomes/Beck/DeVito, Maye OUT). ADJ unchanged; Wed/Thu practice-report re-verify still owed.
- BLOCKED: BKR W15 lines (BKR Chrome logged out -> needs Andy). SC week-15 sheet not posted (all lines 0). Antigravity podcast sweep (Andy).
- Re-run (Desktop Commander, repo root): node scripts\intel\an-expert-picks-capture.mjs; node scripts\intel\archive_week_articles.mjs --week 15 --max 80; python scripts\intel\classify_week_articles.py --week 15; python scripts\intel\primer_feed.py --week 15; node scripts\build-player-props-intel.js; BKR node scripts/props/cron-bkr-scrape.mjs; SC = curl.exe weekly_lines_table.php (device_bash can't reach it); DK = ESPN scoreboard via device_bash curl (map WSH->WAS); MKT_FILE=<dk json> python3 reports/intel/w15-model/fair_lines_w15.py; ESPN status python3 scripts/intel/fetch-espn-status.py --out data/research-intel/source-evidence/espn-status-w15-<stamp>.json.
- Supabase sync task NFL_Dashboard_Research_Intel_Sync (30 min). Gemini API never for article props (Andy 12/15).
## NEEDS ANDY
- NEW: sign in to the BKR Chrome window (port 9222) so the W15 game-line capture can run.
- Carried: delete scheduled task trig_01FKuqiwdik6evzGBjZ94Doy; SC standings capture (gate FAIL 4); register-kalshi-cron.ps1; BETBIG; Drive archive of W14 Master Intel; rec-ledger D-numbers for W14; 12/13 hourly runs republished the Tracker 3x despite "do not republish"; R11-2 still proposed since wk13; AJ owed $116.82 pre-W14 -> $126.82 if his $10 W14 split share is handled like prior splits (confirm).
## W14 / W15 prep DONE (12/15)
- W14: 25 tickets settled, 0 open; ledger cash +$659.48 on $441.32; Andy share +$669.48; official bankroll +$719.45 (20 counted); season cash +$336.09, official -$286.82. Mobile Tracker regenerated, NOT republished (last v1797295947-07d7).
- Post-mortem: reports/bets/2026-w14-postmortem.md + week14-post-mortem.html + project doc claude/w14-postmortem-2026-12-15.md. AI paper 7 of 55 cashed; island ladders 0/6; placed ATD 21-29, first TD 0-3.
- W15 rules ACCEPTED, effective wk15: R14-1 (DKP combos as proposed; added leg = separate paper ticket), R14-3 (MNF/island single-game cash inside R11-1 $60, checked before 3rd ticket). R14-2 declined. rules.py propose --week = post-mortem week (effective +1); accept --effective N to override.
- W15 dossiers 2026-w15 (32 + 16 matchups + post-mortems; validate 0/0); latest.json -> 2026-w15; roster gate PASS 12/15 (info-only: Travis Hunter + Mukuamu not on ESPN roster, Desrosiers, Kilmer).
- Dossier gotchas: validate-team-dossiers.mjs needs --tag=2026-wNN; availability needs source-evidence/espn-status-wNN.json (fetch-espn-status.py --out ...); vault-seed nflverse csvs gitignored.
## Repo / env
- Commit from Windows (Desktop Commander) with a temp index: $env:GIT_INDEX_FILE=temp; read-tree HEAD; add ONLY named files; write-tree; commit-tree; update-ref. Main index has ~524 staged D + MM from other lanes - never touch. Re-read HEAD right before committing.
- device_bash reaches E:\dev this session ($HOME/mnt/dev): use it to read logs/files. DC read_process_output returned nothing on long jobs - redirect to scratch\*.log and read via device_bash.
- Never commit data/research-intel/source-evidence (BetOnline session JWTs), scratch/, media, >1 MB files.
- Python: %TEMP%\py312b\Scripts\python.exe (no pandas) or system python 3.14 (pandas). postmortem.py patched for C:/E: relpath. scratch node scripts = .cjs.
- Captures on Windows: BEO npm run props:bol:launch + runbolprops.cmd (9223); BKR node scripts/props/cron-bkr-scrape.mjs (9222).
- Tracker: generate-live-tracker-mobile.mjs --week N -> device_stage_files public/live-tracker-mobile.html -> publish_files index.html; slug bb25b564-71ba-426d-82bf-7ae16b1da5a2.
## Standing decisions
- Podcasts = Antigravity $0 sweep only. Article props/picks = Claude hand-extract into player-props-manual-<season>-wNN.json, Antigravity paste-in prompt as fallback; never Gemini API (Andy 12/15). Brandon Anderson excluded. Legacy NCAA open spots + fills do NOT count toward the NFL bankroll (unused: 730888303, 730737412, 731062665, 731536472 x2 each; data/official-picks/legacy-open-spot-parlays.json).
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. R13-1 PR straight first; R13-3 cash legs AI-backed; S14 PLAY needs 2+ pt edge vs BKR (LEAN never a cash parlay leg); R11-1 $60/game single-game cash; R12-1 max two 7+ leg cash at $10. BKR props same-game only; multi-game prop stacks = BEO, <=2 legs/game.
- Arguments for/against legs = market/intel only, never Andy's own tickets. AJ-ticket legs may be reused. Log tickets SOLO unless Andy names a split partner.
## Backlog
- dkp-event-feed alt-total decode (alt-total legs show L in w14legs.json, stored WON); settle_from_mobile_state.py OPEN-leg skip; roster_vet NAME_RE false BLOCKs; vet --card overwrites w14-roster-vet.json (add --out); BKR new-site ATD/First-TD capture; BEO Props Builder locator; live tracker First-TD grading; ai_record lacks targets/team-TD keys; ledger should carry AI proposal ids on placed tickets. build-player-props-intel parses 0 props from most article formats (manual extraction carries it).
