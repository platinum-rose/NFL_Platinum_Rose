# START HERE: W16 intake done, fair lines v0 built (Wed 2026-12-23 12:55 PM PT, Claude Team 2)

Paste into a fresh chat: "Resume as Claude Team 2. Read handoffs/2026-12-23-1255-claude-w16-intake-fairlines-START-HERE.md in E:\dev\projects\NFL_Dashboard, then start at Next steps."

This covers the W16 card lane. The NCAAB/CFB hybrid OPEN cards lane has its own handoff: `2026-12-22-1735-claude-team2-hybrid-open-cards-START-HERE.md`.

## Guardrails
No wagers, contest entries, Supabase writes, paid calls, TheOddsAPI, publication or push without Andy's per-action OK. Never type passwords. Rules grade placed tickets only; proposals can be many. Sides are a PLAY only at 2+ pts vs BKR; model fair totals are not a reason; splits and expert spreads are context. Git: temp index, named files, never `git add -A`.

## Inputs, all current
| Input | File | As of |
|---|---|---|
| FTN Stats iQ (32 teams, thru W15 incl. MNF) | source-evidence/2026-12-23-ftn-stats-iq + review/...context-latest.json | 12/23 12:36 PM |
| PBP, snaps, charting (16/16 W15 games) | data/nflverse/2026/ | 12/22-23 |
| Dossiers (32, validation 0 errors) | data/generated/team-dossiers/2026-w16 | 12/23 |
| ESPN status | source-evidence/espn-status-w16.json | 12/23 12:36 PM |
| BKR lines + props (16 games; full props on the 4 early games) | generated/props/bookmaker-live-2026-12-23-week16.json, bookmaker-gamelines-... | 12/23 12:08 PM |
| DKP (16 games) | generated/props/draftkings-predictions-live-2026-12-23-week16.json | 12/23 12:32 PM |
| BEO (below the 500-row gate; rows usable) | generated/props/betonline-movement-2026-12-23-week16.json | 12/23 12:06 PM |
| Kalshi | generated/props/kalshi-props-2026-12-23-week16.json | 12/23 12:32 PM |
| Podcasts Pass 1 (60 picks, 49 leans, pending_andy_review) | data/podcasts/youtube-extracted-picks-2026-w16.json | 12/22 |
| Articles (218), primer trends + public splits | data/intel/articles/2026-w16, .../primer-feed/nfl-primer.json (games[].pub) | 12/22 |
| AN expert picks (25) | research-intel/action-network-picks/an-expert-picks-2026-week16.json | 12/22 6 PM |
| Weather | research-intel/review/2026-w16-weather-venue.json (scratch/w16/weather_w16_tue.py) | 12/22 6 PM: refresh Thu |
| Secondary matchups, rosters | data/secondary-matchups/latest.json, data/nfl-rosters/espn-full-rosters-latest.json | 12/22 |

## Fair lines v0: reports/intel/w16-model/fair_lines_w16.py -> fair-lines-w16-wed.json
Market = DK 12:37 PM (dk-lines-2026-12-23-1237.json). Edge vs BKR in points:
- **MIA +4 vs LAC: 2.4** (fair LAC -1.6). Willis is back at QB. Clears 2.
- **JAX -3.5 at DAL: 2.1** (fair JAX -5.6). Only if Lawrence plays (Q, concussion; practising Wed). With Ewers: 0.4 pts vs DK, no play.
- CLE +3 at BAL: 1.7. NYG@DET: DET 1.0. Nothing else reaches 1.
- Early games, no PLAY: HOU -7 0.7, GB +3 0.2, BUF -3 0.6, SEA -4 0.4 (SEA -3.5 at DK: 0.9).
- CIN@IND: Burrow Q (ribs); with Flacco fair is CIN -3.8.
- ADJ values are Claude judgment (reasons in the script). NEW this week: PIT Howard -2.0, ATL Daniel Jones -1.0, IND Richardson +1.0, PHI McKee -1.0, LV Mendoza -1.5, MIA Willis +0.5. LV was not adjusted in W14-15. Recheck after the Thu/Fri reports.
- LAR@SEA and LAC@MIA show 0.0 on the FTN term because FTN publishes EPA/play to 2 decimals (0.01 = about 0.5 pt).

## Podcast caveats
Holka HOU ML is a copied prediction-market trade in a sponsor video, not his bet. Simon Hunter TB -2.5 assumed Dalton (Daniel Jones starts). BUF@DEN Over 49 / 50.5 and GB +4.5 are gone numbers.

## Next steps
1. Andy: W16 SuperContest lines -> data/supercontest/week-16-lines.json (same shape as week-15); rerun the fair-line script, it adds SC edges.
2. Andy: OK for the game synthesis (Claude sessions, his account usage). Suggested: HOU@PHI, GB@CHI, BUF@DEN, LAR@SEA.
3. Andy: Grok W16 threads -> data/vault-seed/manual/grok-week16-threads (empty).
4. HOU@PHI + Christmas prop/stack proposals from the BKR, DKP and BEO captures. Thu: refresh status, weather, lines before 5:15 PM PT kickoff.
5. Thu 12/24 6:00 PM PT: Christmas pick'em recheck (scheduled). Entry of both BEO contests is not confirmed.
6. Antigravity Pass 2 prompt Thu/Fri for the Sat-Mon games.
7. Andy (admin PowerShell): re-point the Kalshi scheduled task python (see STATE 12/23 1:00 PM).

## Not committed (this lane)
scripts/props/cron-bkr-scrape.mjs (BKR_CDP_PORT), scripts/intel/refresh_nflverse_plays.py (new), scripts/intel/weekly_team_refresh.py, scripts/build-team-dossiers.mjs, reports/intel/w16-model/, reports/intel/article-archive-2026-w16.md, reports/intel/antigravity-w16-pass1-podcast-article-sweep.md, agents/dev/ANTIGRAVITY_W16_PASS1_PODCAST_SWEEP.md, this handoff, STATE.md. Other sessions' uncommitted: agents/research-intel-ingest.js, agents/twitter-bookmarks-agent.js.

## UPDATE Wed 12/23 1:05 PM PT (Claude Team 2, NCAAB/CFB + pools lane)
- **Pools W16:** market-only sheet in `reports/bets/2026-w16-pool-picks-proposal-2026-12-23.md` (DK via ESPN 12:55 PM; card `reports/pickem/2026-w16-pickem.md`, plan `data/pickem/plan-2026-w16.json`). Duma/Yahoo 1-16: HOU 16, CIN 15, MIN 14, NO 13, DET 12, LAC 11, JAX 10, SEA 9, SF 8, CHI 7, BUF 6, CAR 5, BAL 4, LV 3, TB 2, NYJ 1; CBS = all favorites. Not entered (Andy enters). Fold in the fair-line notes above before Sunday: Burrow Q (CIN 15 is at risk), Lawrence Q (JAX 10), MIA fair edge (LAC 11 is only 64.7%). Duma standings last captured W12, so the W13-16 Quattro position is unknown; capture W15 before any leverage. Yahoo option: NE at 1 (cost ~0.1).
- **New placed ticket 743594479** (BKR, $15, +6028, 2 open spots): Boise +4.5, Marquette/Butler U148, Idaho +23, Seton Hall +9, UTSA/AF U54.5. Logged in user-placed-wagers; charged to the **Futures budget** (Andy confirmed 12:35 PM) and listed in andy-portfolio-ledger `futures_hedge_stacks` (open tickets 743567420, 743594479). Grade its legs from finals tonight (Boise 12:30, AF 2:45, MU/Butler 3:00, Idaho + SHU 5:00 PT). Settlement guard: never a win while open spots are unfilled.
- 12/22 stacks: all six charged to Futures (-$61.29 so far); 743567420 alive on its 2 open spots.
