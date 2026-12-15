# STATE - NFL_Dashboard (single current-state file; rewrite, don't append; max 40 lines)
NEXT LANE: W14 CLOSEOUT (fresh chat, Tue 12/15): settle W14 -> post-mortem on the weekend cards -> update team + player dossiers from W14 performance.
Updated: Tue 2026-12-15 ~8:30 AM PT (Claude Team 2 close of the Sun/Mon W14 chat). HEAD 796f1e9f = origin. UNCOMMITTED (Andy has not OK'd yet): ledger + STATE changes below.
## NEEDS ANDY
- OK to commit + push: data/official-picks/user-placed-wagers-2026.json (4 new tickets + 2 ownership fixes), STATE.md, data/official-picks/ai-proposals/2026-w14.json (64 proposals), public/live-tracker-mobile.html.
- OK to delete scheduled task "W14 Sunday ticket status (hourly)" trig_01FKuqiwdik6evzGBjZ94Doy (auto mode blocked delete + disable; it fires only on 12/13, prompt date-guarded).
- Carried over: SC standings capture (gate FAIL 4); main git index has ~524 staged D + 75 MM not from Team 2 (index-only, untouched); register-kalshi-cron.ps1; BETBIG; Drive archive of W14 Master Intel not done; recommendation ledger D-numbers for W14.
- 12/13 hourly-status runs republished the Mobile Tracker 3x despite "do not republish" in their prompt - check why if the pattern is reused.
## W14 ledger state (data/official-picks/user-placed-wagers-2026.json; tracker grading, NOT settled)
- 25 W14 tickets. ALL SOLO except AJ 50/50 splits BEO #1023822311 (25a) + #1023823427 (25b) (both lost). Andy corrected: SNF SGP BEO #1023837232 = SOLO (CASHED $925); SC-mirror BKR #743163146 = SOLO (not Amanda).
- Cashed (tracker): BEO #1023837232 $25->$925; BKR teaser #743122719 $30->$100.50; BKR TNF #743035812 $30->$75.30. Andy net thru SNF +$749.48 on $351.32 (unofficial).
- One-leg misses: BEO #1023924667 SNF SGP (one of the two INT legs), BEO #1023836026 (Jeanty ATD), DKP 9-pick (Charbonnet 70+), DKP 6-pick (Jeanty ATD), DKP H1 (IND@PHI O42.5), BKR #743036757 (CMC ATD; 2 OPEN unfilled).
- MNF PIT@JAX (3 SOLO, loaded 12/14): BKR SGP #743218185 $20->$949.40 (Bernard 3+ rec/Metcalf 4+ rec/Cameron 3+ rec/Tuten ATD/Metcalf ATD/Lawrence 202+); BKR SGP #743220112 $20->$1,181.80 (Rudolph 16+ cmp/Warren o2.5 rec/Strange 3+ rec/Lawrence ATD/Warren ATD/Tuten 39+ rush); BKR SGP #743220270 $40->$136.80 (PIT +6.5/U37.5). R11-1 flag: $80 single-game cash vs $60 cap. Last seen JAX 20-9 4Q 12:39 (Cameron 3+, Tuten TD, Tuten 39+ won) - final NOT graded; run the generator.
- Placed_at times for Sat/Sun/Mon tickets are approximate (needs_confirmation notes on each).
## Closeout steps (fresh chat)
1. Windows: node scripts\generate-live-tracker-mobile.mjs --week 14 (grades MNF) -> settle W14 (dry run first; settle_from_mobile_state.py skips OPEN legs - backlog) -> sync-placed-wagers-to-bankroll.mjs ONLY with Andy's OK (Supabase write).
2. Post-mortem: AI record data/official-picks/ai-proposals/2026-w14.json (64: card, Wong teasers, dog RR, AJ stacks, ATD 6/8, boost hybrids, w14-sunam-s1..s6, w14-sc-parlay-open-fill, w14-snf-beo-a/b/c, w14-mnf-prop-candidates) vs Andy-placed vs unplaced; prior format = claude/w06-postmortem-*.md project docs. AI-backed vs Andy-only vs unplaced AI.
3. Dossiers: locate team/player dossier files first (grep docs/OPERATIONS_MAP.md / CLAUDE_REFERENCE.md); roster gate (npm run roster:vet --fetch) before writing player facts.
## W14 notes for the post-mortem
- Sun AM: early games locked before the 10 AM capture; BEO Props Builder capture failed (Over/Under locator timeout) 12/13 x2; BEO capture ERR_CONNECTION_CLOSED 12/14 x2; BKR scraper only showed W15 board 12/14.
- SNF market moved Over all day (51->51.5) vs card fair 48.4 Under thesis. MNF: rain + total 40.5->37 (card had deferred MNF).
- Legacy BKR NCAA open spots unused: 730888303 (2), 730737412 (2), 731063264 (1, LV fill won), 731062665 (2), 731536472 (2) - data/official-picks/legacy-open-spot-parlays.json.
## Repo / env
- Branch claude/w5-prop-cards-2026-10-11. Commit with a temp index under /tmp (VM disk full): GIT_INDEX_FILE=/tmp/idx; read-tree HEAD; add ONLY named files; write-tree; commit-tree; update-ref; then del .git\HEAD.lock from Windows (VM can't delete). Push from Windows (Desktop Commander, cmd).
- Long builds/captures on WINDOWS: Python 3.12 = %TEMP%\py312b\Scripts\python.exe; BEO npm run props:bol:launch + runbolprops.cmd (9223); BKR node scripts/props/cron-bkr-scrape.mjs (9222).
- Never commit data/research-intel/source-evidence (BetOnline session JWTs), scratch/, media, >1 MB files. Re-read HEAD right before committing (other lanes share the branch).
- Tracker load flow: ledger -> Windows node scripts\generate-live-tracker-mobile.mjs --week N (reads ledger directly; live layer re-grades via the viewer's Firecrawl, 450 reads/day cap) -> device_stage_files public/live-tracker-mobile.html -> publish_files index.html (base_version from get_artifact).
- Mobile Live Tracker slug bb25b564-71ba-426d-82bf-7ae16b1da5a2 (https://claude.ai/artifact/Q7NBq3G5MLgzVzraUPsuiy); last publish v1797295947-07d7.
## Standing decisions
- Podcasts = Antigravity $0 sweep only. Brandon Anderson excluded. Legacy NCAA open spots + fills do NOT count toward the NFL bankroll.
- Rules grade OFFICIAL placed tickets only. Max 2 OPEN slots per parlay. R13-1 PR straight first; R13-3 cash parlay legs AI-backed; S14 spread PLAY needs 2+ pt fair edge vs BKR (LEAN never a cash parlay leg); R11-1 max $60/game single-game cash. BKR props same-game only; multi-game prop stacks = BEO, <=2 legs/game.
- Arguments for/against legs = market/intel only, never Andy's own tickets. AJ-ticket legs may be reused. Alejandro owes Andy $116.82 (pre-W14).
- DKP: no DKP/FD wagers this weekend besides the 4 pre-placed DKP tickets (all burnt).
## Backlog
- dkp-event-feed alt-total decode; roster_vet NAME_RE false BLOCKs; vet --card overwrites w14-roster-vet.json (add --out); BKR new-site ATD/First-TD not captured; BEO Props Builder locator; settle_from_mobile_state.py OPEN-leg skip; live tracker First-TD live grading; ai_record lacks 'targets' and team-TD keys.
