# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEXT LANE: W15 INTEL CAPTURE pass 2 (fresh chat, Wed 12/16+): re-run capture as prop articles + AN expert picks land (Wed-Sat), hand-extract article props, then fair lines (reports/intel/w15-model) -> card. Card waits for intel (Andy 12/15).
H2C2: full W14/W15 cross-team briefing for Claude Team 2 - handoffs/2026-12-15-1620-claude-h2c2-team2-briefing-w14w15.md (written 12/15 ~4:20 PM PT; replaces 12/3 w13 briefing).
Updated: Tue 2026-12-15 ~4:10 PM PT (Claude Team 2, W15 intel capture pass 1). Branch claude/w5-prop-cards-2026-10-11; origin = see git log -1.
SIDE LANE (Bowl Mania CFB pool): handed to Claude Team 2 12/15 - briefing handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md; live state reports/cfb-bowls/STATE-bowl-mania-2026.md.
## W15 INTEL (pass 1 = Tuesday baseline, done 12/15 ~3:45-4:05 PM)
- Already in before pass 1: BEO + DKP props 12/15 ~1 PM, espn-status-w15, w15-roster-vet 8:38 AM, W15 dossiers, W15 rules.
- AN expert-picks feed: 16/16 games, 14 picks (all sides/totals, 0 props) -> data/research-intel/action-network-picks/an-expert-picks-2026-week15.json.
- Articles: archive_week_articles --week 15 -> 208 indexed / 205 saved (3 unfetchable); classified preview 50 / news 49 / recap 74 / general 31 / out 4. Index reports/intel/article-archive-2026-w15.md + data/intel/articles/2026-w15/index.json (full text local-only, gitignored).
- Primer (Abrams): data/intel/extracted/2026-w15-primer-intel.json (145 trends, 51 systems, 16 games; gitignored, local only).
- Article props: parser found 0; manual data/research-intel/review/player-props-manual-2026-w15.json = 2 (Undery AN: Allen o249.5 pass yds + ATD, no price). Output docs/player-props-intel/player-props-intel-latest.* now W15. Most W15 prop articles not published yet (Tuesday).
- Supabase research_intel_notes: scheduled task NFL_Dashboard_Research_Intel_Sync every 30 min, healthy (3:33 PM run +4 notes).
- Gaps: ESPN "Early bets for Week 15" archived body shows W14 MNF lines (re-run archive with --refetch); gemini-article-picks.mjs NOT used (Andy 12/15: no Gemini API calls for this); Antigravity podcast sweep = Andy.
- Re-run (Desktop Commander, repo root): node scripts\intel\an-expert-picks-capture.mjs; node scripts\intel\archive_week_articles.mjs --week 15 --max 80; python scripts\intel\classify_week_articles.py --week 15; python scripts\intel\primer_feed.py --week 15; node scripts\build-player-props-intel.js; hand-extract new props into the manual file and re-run the builder.
## NEEDS ANDY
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
