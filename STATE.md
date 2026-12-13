# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEEDS ANDY: (1) Sun AM fresh chat: new round of player prop stacks (BEO re-capture first); (2) ticket-load chat: load the 6 placed tickets below + any AM tickets into data/official-picks/user-placed-wagers-2026.json, rebuild/republish Mobile Live Tracker, recommendation ledger D-numbers; (3) Alejandro reply pending on 25-1 stacks; (4) SC standings capture (gate FAIL 4); (5) main git index: 524 staged D + 75 MM not from Team 2 - untouched; register-kalshi-cron.ps1; BETBIG.
Updated: Sun 2026-12-13 ~1:45 AM PT (Claude Team 2 close: Master Intel Sat rebuild + Sat-night placements; committed + pushed with Andy's OK).
## W14 late news / Master Intel
- DET activated Pacheco + Sewell IR -> leans Gibbs OUT (Q); check inactives ~8:30 AM PT. BUF Rousseau OUT; Jacobs Q exp. play; Willis OUT (McCord); Bowers Q exp. play. NYG QB = J.J. McCarthy (Dart season-ending IR; card's 'Dart' label stale).
- Master Intel Sat rebuild 5:56 PM PT: dist/nfl_week14_master_packet/Platinum_Rose_NFL_Week14_Intel.html (locked layout PASS, roster PASS) + PDF (container Playwright). pull.mjs -> ALWAYS rerun pull_backfill_from_packets.py (Supabase 0 W14 EXPERT/splits) + verify_expert_rows. SC gate FAIL 4 = standings. Drive archive not done.
- SC official five (Andy+Amanda 12/12 eve): SEA -7, LV -3, CLE -3.5, CAR -5.5, TB +2.5 (AI suggested TB as 5th).
## PLACED Sat night (not yet in ledger; Alejandro split unknown - ask)
- BKR #743122343 5-leg +1350 $40->$580.08: DET -9 -114 / SF ML -240 / NYG +10 -120 / LAC@LV O41.5 -137 / BUF@GB O49 -139 (D: merged Morning+Afternoon; SNF cap BUF ML->O49 by choice, side-neutral at the game w/ Amanda). Hedge: if 4 alive Sun night fill OPEN slot (BKR #743036757 or W13 #742945715) w/ SNF Under.
- BKR #743122719 4-team 6pt teaser +235 $30->$100.50: GB +8.5 / CIN +8.5 / NYJ +8.5 / TB +8 (AI w14-wong-t1 was TB +8/IND +8.5).
- BKR #743123180 3-team ML +2151 $14.93->$336.10: NYG +355 / TB +117 / GB +128 (dog RR slot skipped; GB last -> BUF ML is the natural hedge).
- BEO #1023732404 First TD 3-leg $8.87->$1,197.45: Bijan / Croskey-Merritt / K. Walker (card 8a).
- BEO #1023735267 ATD 8-leg +11700 $5->$590: card 7e 7 legs (drifted vs capture) + McCaffrey (AI w14-atd8-card).
- BEO #1023737789 6-leg PROFIT BOOST USED $15->$945: Ja'Marr Chase ATD / McCaffrey ATD / Bucky ATD / Odunze ATD / Ayomanor o32.5 / CAR -5.5 (from AI w14-beo-boost-hybrid-unused).
- NOT placed (as of 1:45 AM): card PR singles (status unknown - confirm), BEO 4-leg (Ayomanor/Chase Brown overlap), SNF SGP T1-T3, Alejandro stacks w14-aj-beo-25a/25b, KC@CIN U48.5 lean.
## Prop-stack inputs for Sun AM
- BEO captures: data/generated/props/betonline-live-2026-12-13-week14.json (06:01Z; same 1170 rows as 12/12) - THIN (no ATD for TEN@DET, TB@BAL, LAC@LV, BUF@GB, PIT@JAX; no yardage for most early games) -> re-capture Sun AM (npm run props:bol:launch + runbolprops.cmd --week 14 --date 2026-12-13) and use Props Builder. ATD prices drifted shorter on RB1s overnight; WR/TE held.
- Andy: arguments against legs = market/intel only, never his own tickets. Boost math: ~5%/leg margin compounds; short legs (-190..-250) add margin for little payout; BEO haircuts same-game correlated pairs (Caleb 2+ TD + Odunze TD).
- AI record data/official-picks/ai-proposals/2026-w14.json: 50 proposals (w14-wong-*, w14-dog-ml-rr*, w14-aj-beo-*, w14-atd6-fair, w14-atd8-card, w14-beo-boost-*).
## Mobile Live Tracker (live-updating since 12/12)
- Link https://claude.ai/artifact/Q7NBq3G5MLgzVzraUPsuiy (slug bb25b564-71ba-426d-82bf-7ae16b1da5a2; mcp capability: Firecrawl firecrawl_scrape). scripts/generate-live-tracker-mobile.mjs appends a live layer (--no-live omits): page re-grades open legs from ESPN CDN box scores (cdn.espn.com/core/nfl/boxscore?xhr=1&gameId=, ~220 KB) via the viewer's Firecrawl connector; auto every 4.5 min while visible + Live refresh button; 450 reads/day cap (free plan 1,000/mo, Andy OK'd for W14); finals cached per device; First-TD/team-TD legs keep baked grade; KPIs/hedge alerts not live. Harness scratch/live_harness.mjs (82/82 settled W13 legs agree).
- Load flow: add placed tickets to data/official-picks/user-placed-wagers-2026.json (scripts/add-placed-wager.mjs) -> Windows: node scripts\generate-live-tracker-mobile.mjs --week 14 -> device_stage_files public/live-tracker-mobile.html -> publish_files as index.html to the slug above (base_version from get_artifact). Andy declined device-bound Sunday check-ins.
## Repo / env
- Branch `claude/w5-prop-cards-2026-10-11`; pushed 12/12 ~5:45 PM PT (Andy OK). Commit with a temp index under /tmp (VM /sessions disk is FULL): GIT_INDEX_FILE=/tmp/idx; read-tree HEAD; add ONLY named files; write-tree; commit-tree; write ref. Re-read HEAD right before committing (other lanes share the branch).
- Cleanup commit 42da469f (12/12, Andy OK): 1418 new + 173 modified text files <=1 MB. Excluded scratch/, media, archives/snapshots, .bak, logs, >1 MB, data/intake-drop, data/research-intel/source-evidence (BetOnline session JWTs: never commit). Main-index 'D' entries are index-only (files still on disk; ~490 identical to HEAD).
- Long builds run on WINDOWS (Desktop Commander, cmd): Python 3.12 = %TEMP%\py312b\Scripts\python.exe (now has tzdata + python-docx; install more with uv pip install --python <that exe>); master-intel build.py ~65-100 s there. VM python3 (3.10) OK for roster_vet + final_gate_check; VM 3.12 at /tmp/v312. Captures: BKR node scripts/props/cron-bkr-scrape.mjs (Windows, 9222; ~1 game/min; retry once if a page loads empty); BEO npm run props:bol:launch + runbolprops.cmd --week N --date D (9223).
## Standing decisions
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. Podcasts = Antigravity $0 sweep only. Brandon Anderson excluded.
- R13-1 PR straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR, a LEAN is never a cash parlay leg; R11-1 max $60/game single-game cash. BKR props = same-game only; multi-game prop stacks = BEO, <=2 legs/game.
- W13 OPEN: BKR #742945715 ($25, +229, 1 OPEN slot); ledger PENDING. Alejandro owes Andy $116.82.
## W14 betting state
- DKP PENDING (exposure): 8-pick $10->$712; 9-pick W2 $10->$554 (Cook TD SNF last leg); 6-pick X1 $10->$276; 6-pick H1 $9.99->$390. No DKP/FD wagers this weekend. Open BKR #743036757 (1 won, 6 pending, 2 OPEN).
- Pools: Sat 12/12 10 PM re-check DONE -> reports/pickem/2026-w14-pickem-sat.md (BLEND 70/30; Kenny's/Duma: LV up to 7/8, HOU 6/7, BUF 4/5, PHI 3/4, DEN->NYJ flip 2/3, TB flip kept; BUK BUK no change; TB1 PIT 16-JAX 23, BUF 26-GB 23; fair_lines_w14.py DET ADJ -1.0 uncommitted). Antigravity HELD Fezzik WAS +8.5 teaser.
## Next steps
1. Sun AM chat: BEO re-capture -> prop stacks (one leg/game, <=2/game, single book) -> ai_record add -> Andy places.
2. Ticket-load chat (can be same morning, separate chat): load all placed tickets -> generate-live-tracker-mobile --week 14 -> republish slug bb25b564 -> ledger D-numbers.
3. Sun night: size SNF hedges (5-leg O49 cap via OPEN slot; ML 3-team/teaser GB legs via BUF ML). Mon/Tue: settle W14 (dry run first); Supabase sync needs OK.
## Backlog
- dkp-event-feed alt-total decode; roster_vet NAME_RE false BLOCKs (Ward/Tate); vet --card overwrites w14-roster-vet.json (add --out); BKR new-site ATD/First-TD markets not captured; BKR game-special 'unknown'; Props Builder yardage only; settle_from_mobile_state.py OPEN-leg skip; OddsPapi rush/rec mislabels; live tracker: add scoringPlays source for First-TD live grading.

