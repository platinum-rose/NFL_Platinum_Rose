# H2C2: W15 Saturday close-out → fantasy-matchup "hedge" stacks (fresh session)

Written Sat 2026-12-19 ~2:15 PM PT by Claude Team 2 (the session that ran the W15 Saturday checks, reprice, failover pack, ledger and tracker fixes, and Saturday placements). For: the next Claude Team 2 session (no memory of this one). Repo: Windows `E:\dev\projects\NFL_Dashboard`. Run device_bash commands from `cd $HOME/mnt/dev/projects/NFL_Dashboard; export TMPDIR=$PWD/scratch/tmp`. Use Desktop Commander `start_process` (PowerShell) for node, .venv, git, Yahoo, Open-Meteo and the book Chromes.

## 0. Next task (Andy's ask, 2:11 PM PT)
Build **"hedge" stacks around Andy's fantasy opponents** for this weekend's games: for each of his 5 Yahoo leagues, find this week's opponent's starters still to play (Sat CHI@BUF 5:20 PM PT, Sun slate, SNF DET@MIN, MNF NE@KC). Then propose prop legs that pay when those opponents' players produce, so a fantasy loss is cushioned by a ticket win. Proposals only; Andy places.

**Do this first:**
1. Refresh rosters and matchups. `data/fantasy/yahoo-live-rosters.json` was last synced **12/16 11:15** (stale: Wednesday waivers and lineup changes aren't in it). On Windows run `node scripts/sync-yahoo-fantasy.mjs`. Yahoo is reachable from Windows only, not from device_bash or the cloud. The file has `leagues[]` (5) plus `unifiedBench`. Explore each league object for the matchup/opponent roster keys; they aren't `name`/`matchup.opponent`.
2. Leagues: The League, The Honey Badgers, Rose Bowl XIX, CC Bowl XV CHAMPIONS LEAGUE, RFI XIX. Andy's team: "Fat Lazy Americans" ("Fat Lazy AmAndicans" in RFI).
3. Statuses: SEA@PHI (Sat 2:00 PM PT) is already in progress or final. Only hedge games not yet started. Get player status from data or a live search, never from memory. Inactives come out about 90 minutes before each kickoff.
4. Prices:
   - BetOnline (`data/generated/props/betonline-live-2026-12-19-week15.json`, 12:43 PM) has cross-game player props.
   - Bookmaker (`bookmaker-live-2026-12-19-week15.json`, 1:12 AM, signed-in capture) only allows same-game props.
   - DK Predictions (`draftkings-predictions-live-2026-12-19-*.json`) has only ATD, first TD, 2+ TD and game lines in today's capture. Other DKP props are "X+" lines (no Unders); check them in the app.
   - Recapture with `node scripts/props/cron-bol-scrape.mjs` / `cron-dkp-scrape.mjs`. Bookmaker needs Andy signed in at **be.bookmaker.eu** in the port-9222 Chrome; it keeps logging out.

**Hedge rules to apply:**
- **Player cap:** max 2 tickets per slate on one player. Already at or over the cap for Saturday: JSN (3), Charbonnet (2), Milton (2), Cook (2), DeVonta Smith (2). So no Cook legs on Saturday hedges.
- **Leg counts:** cash tickets max 4 legs; 5-6 legs only on DKP; 7+ promo only.
- **Books:** single book per ticket. Bookmaker props are same-game only. Cross-game prop stacks go to BetOnline, max 2 legs per game.
- **DKP specifics:** max 1 DEF leg per DKP ticket. DKP boosts only apply to games played that day.
- **Bankroll:** DKP is off the official bankroll unless Andy says otherwise (he did for one ticket today).
- **Framing:** fantasy hedges are proposals, not Platinum Rose plays. Rules grade placed tickets only; flag conflicts once he places.

## 1. What this session did (Sat 12/19, all PT)
- **00:20 Saturday checks:** Charbonnet Q, later confirmed **active**; Swift no designation; Milton PHI starter. Wind refresh CHI@BUF 19.0 (later 17.2 at 1 PM; Under gate holds). BAL@PIT 13.7 (below the 15 km/h gate), so that Under became LEAN.
- **Reprice:** new scratch modules `scratch/w15build/w15_reprice.py` (game lines; prefers the signed-in BKR capture over the public board) and `w15_reprice_props.py` (BKR/BEO props; applies ≤2-pt single-line moves, tagged better/WORSE). `w15_sat.py` reads all prices from the capture. Card `reports/bets/2026-w15-card.md` regenerated. **Platinum Rose 6:**

  | Play | Price |
  |---|---|
  | JAX +4 | -106 |
  | SEA -11 | -113 |
  | CHI@BUF Under 56 | -109 |
  | MIA@GB Under 42.5 | -113 |
  | CIN@CAR Under 56 | -116 |
  | NE@KC Under 37 | -104 |

  BAL@PIT Under is LEAN (wind). CHI@BUF side is PASS at -3.5.
- **00:45 Scheduled-task failover pack** for the other Claude team: `docs/scheduled-tasks/CLAUDE_SCHEDULED_TASKS_FAILOVER.md` (+ project doc `claude/scheduled-tasks-failover-2026-12-19-START-HERE.md`). It holds 8 recurring tasks plus 1 one-shot, verbatim prompts, guarded failover prompts (+30 min, did-the-primary-run check), and XML exports of 33 Windows tasks.
- **12:45 Ledger and Live Tracker** (Andy approved):
  - 742945715 (W13 open-spot parlay; Indiana +10.5 fill) graded **WIN $74.59**.
  - BYU ML, BYU +2, Over 41.5 and LSU ML legs graded WON on 743353593 / 743357437.
  - `scripts/generate-live-tracker.mjs` now shows unsettled tickets from any week plus tickets graded in the last 48 h. Legacy open-spot parlays stay under the Futures tab (Andy's layout choice).
- **Saturday placements logged** (Andy's slips; all on the tracker):
  1. BEO **1025495104**: SEA@PHI 8-leg SGP, $10 to win $280. Official cash. The Elliott PAT leg needs a manual grade.
  2. DKP 8-pick Sat (Milton 15+ cmp, JSN ATD, JSN 6+ rec, Lemon 3+, Odunze 4+, Cook ATD, Burden ATD, Milton INT): $10, pays $553.60 (+20% boost). Off bankroll.
  3. DKP 8-pick SEA@PHI (Wilson 9+ att, Barner ATD, Darnold 2+ TD, Charbonnet ATD, Darnold 190+, Kupp 2+ rec, Charbonnet 50+ rush, D. Smith 5+ rec): $10, pays $806.90 (+30% boost). Off bankroll.
  4. DKP 2-pick (SEA -9.5 + Over 39.5): $29.88, pays $83. **Counts against the official bankroll** (Andy: other books unavailable).
- **Still live (BKR):** 743319332, 743308668, 743308713 (2 open spots each), 743353593 (1 open spot; Iowa +4.5 and TTU +9.5 legs), 743357437 (Iowa +5 leg), 731063264 (W12 legacy fill, 1 open spot).

## 2. Open items (not done)
1. **Grade SEA@PHI, CHI@BUF, TTU@Miami, Boise@Texas, Iowa@Tennessee legs** after the finals (ESPN API from Windows: `site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=YYYYMMDD`). Grade the PAT leg on BEO 1025495104 from the box score. Get Andy's OK before ledger writes beyond recording his slips and grading from finals he asked about.
2. **BEO defensive props capture is broken:** the Props Builder UI changed and the API now needs per-request signed headers (403 `invalid_security_headers` on replay). The provider still lists Tackles/Sacks/Interceptions under "Defense". The fix is to drive the troya-frame Defense tab in-app (probes in `scratch/ledgercheck/beo-*.mjs`).
3. **Saturday delta build tonight** for Sunday/Monday (runbook `agents/dev/WEEKLY_INTEL_REPORT_RUN_PROMPT.md`, Saturday stage; briefing `handoffs/2026-12-18-2000-...md` §4). BAL@PIT back to PLAY if Sunday wind ≥15 km/h.
4. **Needs Andy:**
   - Weekend longshot (proposed BEO 8-leg / DKP version) not yet placed.
   - R12-1 / 7+ leg exceptions.
   - W15 SuperContest five.
   - NE QB Monday (DeVito Q).
   - Git push. Unpushed commits on `claude/w5-prop-cards-2026-10-11`: 1f20b13c, b8831c4e, 003d5927, 817a54af, fb4fba28 + this handoff commit.
   - The ledger is >1 MB, so it isn't committed (as usual). Backups are `.bak-claude-20261219-*`.

## 3. Guardrails (binding)
- No wagers, account actions, Supabase writes, paid model calls, TheOddsAPI, publication or push without Andy's per-action OK.
- Edit the placed-wager ledger only to record what Andy reports. Auto mode blocks other edits; ask.
- Never state a player's team or status from memory.
- Back up before editing (`.bak-claude-YYYYMMDD-tag`).
- Git: temp index, named files only, never `git add -A`; the main index holds another session's staged deletions.

## 4. Resume prompt
```text
You are Claude Team 2 on Andy's NFL_Dashboard repo (Windows E:\dev\projects\NFL_Dashboard), picking up after the W15 Saturday session. No memory of prior sessions.
Read first: handoffs/2026-12-19-1415-claude-h2c2-fantasy-hedge-stacks-START-HERE.md (§0 is the task), then STATE.md last entries.
Task: build fantasy "hedge" stacks: for each of Andy's 5 Yahoo leagues, find this week's opponent's starters in games not yet started (Sat CHI@BUF, Sunday, SNF, MNF) and propose prop tickets that pay when those players produce.
First: refresh rosters/matchups on Windows (node scripts/sync-yahoo-fantasy.mjs; Desktop Commander start_process, cwd E:\dev\projects\NFL_Dashboard), then explore data/fantasy/yahoo-live-rosters.json for each league's opponent roster.
Apply the hedge rules in §0 (player caps incl. today's capped players, leg limits, single book, BEO cross-game props, DKP X+ lines/boost-by-day, 1 DEF leg per DKP). Statuses from data/live search only. Proposals only; Andy places; log only slips he pastes.
```
