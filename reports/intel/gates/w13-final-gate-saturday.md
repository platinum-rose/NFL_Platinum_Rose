# Final Gate Check — 2026 Week 13 — Saturday run

Run Sat Dec 5, 4:57 PM PT · games to play: 13 · BKR capture date: 2026-12-05

## Verdict: **RED** — 4 required failure(s), 7 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **E2 Grok X-thread extraction (every week)** — 0 CSV in data/vault-seed/manual/grok-week13-threads  
  Fix: Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace.
- ❌ **E9 Twitter media queue (videos / images / threads) processed** — data/twitter/w13-media-extraction-queue.json: 1 Sunday-slate items still pending ({'image_or_chart': 1})  
  Fix: Process each item (video transcription, Grok threads, image capture) or mark it skipped with a reason.
- ❌ **E10 Preferred-expert final cards (coverage)** — roster status=confirmed; 29/37 experts with a Week 13 card found; missing: Ed Feng, Joe Holka, Marc Gartenberg; excused (no card published): Chad Millman, Even Money (hosts), Jason Radowitz, Joe Madden, Seth Woolcock  
  Fix: Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking.
- ❌ **S2 Props synthesis queue** — scratch/w13-game-synthesis-queue-props.json: 13 packets; missing={"SF@NYG": ["bookmaker player-prop board thin/missing (82 rows)", "betonline player-prop board thin/missing (80 rows)"], "DAL@SEA": ["betonline player-prop board thin/missing (92 rows)"]}  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 13 --pass props --date 2026-12-05 (rebuild LAST, after every input above).


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 14 games, 13 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w13: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ✅ PASS | status=PASS, roster age 4.2h, blocking=0 |  |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ✅ PASS | data/generated/props/bookmaker-live-2026-12-05-week13.json — 1.9h old (limit 8h); games=13 (need 13) |  |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-12-05-week13.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w13.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ✅ PASS | data/generated/master-intel/w13-pull.json — 4.3h old (limit 10h); pulled_at=2026-12-05T20:40:46.334Z, signals=141, expert=0 |  |
| L5 | Betting splits (Action Network, context only) | ADVISORY | ⚠️ WARN | 0 games, no capture time | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | REQUIRED | ✅ PASS | data/generated/props/betonline-live-2026-12-05-week13.json; rows=1976; age=2.5h | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ✅ PASS | data/generated/props/draftkings-predictions-feed-2026-12-05-week13.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ⚠️ WARN | data/prediction-markets/cross-market-coherence-latest.json — 25.9h old (limit 14h) | Friday/Saturday cadence. |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-13-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 1.5h old (limit 10h) |  |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026/projected-starters-2026-12-05.json — 3.0h old (limit 14h) |  |
| I3 | Weather / venue | REQUIRED | ✅ PASS | data/research-intel/review/2026-w13-weather-venue.json — 3.0h old (limit 24h) |  |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 99.1h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w13.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (0h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ✅ PASS | reports/intel/w13-model/fair-lines-w13.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w13.json: 157 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ❌ FAIL | 0 CSV in data/vault-seed/manual/grok-week13-threads | Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace. |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w13.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ⚠️ WARN | reports/intel/expert-narratives-2026-w13.md | Written during the stage run (step 6). |
| E5 | Article feed health | ADVISORY | ⚠️ WARN | Gemini API: {
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://ai.studio/projects to manage your project and billing. Learn more at https://ai.google.dev/gemini-api/docs/billing#prepay. ",
    "status": "RESOURCE_EXHAUSTED"
  }
}
; Gemini Audio Diarization: Gemini file upload (start) failed: {
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://ai.studio/projects to manage your project and billing. Learn more at https://ai.google.dev/gemini-api/docs/billing#prepay. ",
    "status": "RESOURCE_EXHAUSTED"
  }
}
 | Cover failed feeds by browser pulls. |
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ✅ PASS | transcripts processed=0; promoted episodes=0, picks=0; YouTube picks file=yes |  |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ✅ PASS | 141 article signals; sources={'Action Network': 29, 'VSiN': 45, 'ESPN NFL': 25, 'BettingPros': 25, 'Sharp Football': 3, 'Pro Football Talk': 14}; newest 2026-12-05T20:33:15.443786+00:00 (4.4h) |  |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ✅ PASS | local reviewed digest: data/intel/articles/2026-w13/bookmark-text-intelligence-digest.md (4.2h) |  |
| E9 | Twitter media queue (videos / images / threads) processed | REQUIRED | ❌ FAIL | data/twitter/w13-media-extraction-queue.json: 1 Sunday-slate items still pending ({'image_or_chart': 1}) | Process each item (video transcription, Grok threads, image capture) or mark it skipped with a reason. |
| E10 | Preferred-expert final cards (coverage) | REQUIRED | ❌ FAIL | roster status=confirmed; 29/37 experts with a Week 13 card found; missing: Ed Feng, Joe Holka, Marc Gartenberg; excused (no card published): Chad Millman, Even Money (hosts), Jason Radowitz, Joe Madden, Seth Woolcock | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ✅ PASS | scratch/w13-game-synthesis-queue-sides.json: 13 packets; missing=none |  |
| S2 | Props synthesis queue | REQUIRED | ❌ FAIL | scratch/w13-game-synthesis-queue-props.json: 13 packets; missing={"SF@NYG": ["bookmaker player-prop board thin/missing (82 rows)", "betonline player-prop board thin/missing (80 rows)"], "DAL@SEA": ["betonline player-prop board thin/missing (92 rows)"]} | python3 scripts/intel/build-game-synthesis-queue.py --week 13 --pass props --date 2026-12-05 (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ✅ PASS | Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives. — Claude Team 2 2026-12-05T16:58-08:00 |  |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ✅ PASS | Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources. — Claude Team 2 2026-12-05T16:58-08:00 |  |
| M-final_injury_reports_checked | final injury reports checked | REQUIRED | ✅ PASS | Friday's official designations (Out/Doubtful/Questionable) checked for every game — Claude Team 2 2026-12-05T20:42:48+00:00 |  |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w13-gate-manual.json when confirmed. |
| M-experts_no_card | experts no card | ADVISORY | ⚠️ WARN | Experts checked for a Week 13 card and none published. Each entry lists where we looked. | Set "done": true (+ "by", "at") in data/generated/master-intel/w13-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 13

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | pull:BettingPros, youtube |
| Ben Solak | pull:ESPN NFL |
| Brandon Anderson | pull:Action Network |
| Brandon Kravitz | an-expert-picks-2026-week13.json, youtube |
| Chris Welsh | youtube |
| Cody Brown | bookmark-text-intelligence-digest.md |
| Collin Wilson | an-expert-picks-2026-week13.json |
| Daniel Jeremiah & Bucky Brooks | pull:ESPN NFL |
| Doug Kezirian | an-expert-picks-2026-week13.json |
| Evan Abrams | 2026-w13-primer-intel.json, youtube |
| John Ewing | bookmark-text-intelligence-digest.md |
| Kendra Middleton | an-expert-picks-2026-week13.json, youtube |
| Lock & Cash | youtube |
| Matt Perrault | youtube |
| Mike Maher | pull:BettingPros |
| Pat Fitzmaurice | youtube |
| Rich Hribar | youtube |
| Ross Tucker | youtube |
| Sal Vetri | bookmark-text-intelligence-digest.md |
| Scott Bogman | youtube |
| Sean Koerner | an-expert-picks-2026-week13.json, pull:Action Network |
| Sharp or Square (hosts) | youtube |
| Simon Hunter | youtube |
| Steve Fezzik | youtube |
| Stuckey | an-expert-picks-2026-week13.json, pull:Action Network, youtube |
| The Prop Dealer | bookmark-text-intelligence-digest.md |
| The Prop Guru | bookmark-text-intelligence-digest.md |
| Warren Sharp | bookmark-text-intelligence-digest.md, pull:Sharp Football, youtube |
| Chad Millman | ❌ not found |
| Jason Radowitz | ❌ not found |
| Even Money (hosts) | ❌ not found |
| Seth Woolcock | ❌ not found |
| Joe Madden | ❌ not found |
| Ed Feng | ❌ not found |
| Joe Holka | ❌ not found |
| Marc Gartenberg | ❌ not found |

## Twitter media queue (Sunday-slate items)

| Kind | Author | Status | Tweet | Method |
|---|---|---|---|---|

## Preflight freshness table (`weekly-synthesis-preflight.mjs`)

```
Weekly synthesis preflight — 2026 Week 13 — 2026-12-06T00:57:19.150Z
WEEK_START=2026-12-01T04:00:00.000Z  WEEK_END=2026-12-08T04:00:00.000Z  (use in SQL kickoff/captured filters)
 ok   Player availability               1h  1251 events  [data/player-availability/latest.json]
 ok   Projected starters                3h    [data/projected-starters/2026/projected-starters-2026-12-05.json]
 ok   Roster map                        7h  836 players  [data/nfl-rosters/roster-map-latest.json]
 ok   ESPN rosters 2026 (full)          4h  2577 players, 32 teams  [data/nfl-rosters/espn-full-rosters-latest.json]
 ok   ROSTER VET (gate)                     ROSTER VET: PASS - 0 blocking issue(s); player legs resolved: card 0, digest 0; ESPN rosters 2026-12-05T20:43Z (4.2h old, 2577 players)  [python: python3]  -> details: data/generated/master-intel/w13-roster-vet.json
 ok   Secondary matchups               26h  week 13  [data/secondary-matchups/latest.json]
STALE Usage trends (season)           103h  through wk 12  [data/generated/player-usage-trends-2026.json]
 ok   ESPN box scores                       183 files (expect ~192)
 ok   Prediction markets               26h  4863 contracts  [data/prediction-markets/latest.json]
 ok   Cross-market coherence           26h    [data/prediction-markets/cross-market-coherence-latest.json]
 ok   SuperContest lines                3h  14 compared game(s)  [data/supercontest/live-market-comparison.json]
 ok   BKR current lines                 2h  captured 2026-12-05T22:56:44.802Z; ? games  [data/generated/props/bookmaker-live-2026-12-05-week13.json]
 ok   Alpha packet                     26h    [data/alpha/alpha-packet-2026.json]
STALE Expert dossiers                 864h    [data/expert-dossiers/steve-fezzik.json]
STALE Host citations                  864h    [data/generated/host-citations-latest.json]
 ok   Player-props intel                3h    [docs/player-props-intel/player-props-intel-latest.md]
STALE Promoted podcast intelligence      4h  0 promoted episode(s), 0 pick(s), 0 analysis note(s)  [data/generated/master-intel/w13-pull.json]
 ok   Team DVOA / power                99h    [data/generated/team-profiles/team-power-ratings-2026.json]
STALE Prop boards Week13                    0 board file(s)
 ok   Futures ledger                   73h    [data/futures-imports/andy-portfolio-ledger-2026.json]
 ok   BEO futures board (import)       67h    [data/futures-imports/betonline-2026-12-01.json]
STALE BKR futures board (import)     1410h    [data/futures-imports/bookmaker-2026-10-07.json]
STALE Promotions                      913h    [data/sportsbooks/promotions-2026.json]
STALE Gemini API billing (LLM)              FAILED (Prepayment credits depleted)

8 stale of 24. Supabase feeds (odds, injuries, intel notes, expert picks) are checked separately via SQL.
```
