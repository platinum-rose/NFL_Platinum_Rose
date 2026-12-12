# Final Gate Check — 2026 Week 10 — Friday run

Run Fri Nov 13, 10:07 PM PT · games to play: 13 · BKR capture date: 2026-11-13

## Verdict: **GREEN** — 0 required failure(s), 9 advisory warning(s)

All REQUIRED gates pass → start `agents/dev/WEEKLY_INTEL_REPORT_RUN_PROMPT.md` with STAGE=friday.


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 14 games, 13 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w10: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ✅ PASS | status=PASS, roster age 2.2h, blocking=0 |  |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ✅ PASS | data/generated/props\bookmaker-live-2026-11-13-week10.json — 2.5h old (limit 30h); games=13 (need 13) |  |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-11-13-week10.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w10.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ✅ PASS | data/generated/master-intel/w10-pull.json — 0.4h old (limit 30h); pulled_at=2026-11-14T04:24:00.068Z, signals=192, expert=74 |  |
| L5 | Betting splits (Action Network) | REQUIRED | ✅ PASS | 14 games, newest capture 2026-11-14T05:41:54.647Z (0.4h; limit 30h) |  |
| L6 | BetOnline player props (prop stacks, props pass) | ADVISORY | ⚠️ WARN | none; rows=0; age=Noneh | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ⚠️ WARN | data/generated/props\dk-predictions-2026-10-17-titans-at-colts.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ✅ PASS | data/prediction-markets/cross-market-coherence-latest.json — 7.1h old (limit 36h) |  |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-10-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 6.6h old (limit 24h) |  |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026\projected-starters-2026-11-13.json — 7.1h old (limit 30h) |  |
| I3 | Weather / venue | ADVISORY | ❌ FAIL | missing: data/research-intel/review/2026-w10-weather-venue.json | Refresh forecasts (built-in browser workaround). |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 2.0h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w10.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (7h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ✅ PASS | reports/intel/w10-model/fair-lines-w10.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w10.json: 72 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ✅ PASS | 1 CSV in data/vault-seed/manual/grok-week10-threads (latest grok-twitter-picks-2026-11-13.csv) |  |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w10.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ⚠️ WARN | reports/intel/expert-narratives-2026-w10.md | Written during the stage run (step 6). |
| E5 | Article feed health | ADVISORY | ⚠️ WARN | Gemini Audio Diarization: Gemini file upload (start) failed: {
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://ai.studio/projects to manage your project and billing. Learn more at https://ai.google.dev/gemini-api/docs/billing#prepay. ",
    "status": "RESOURCE_EXHAUSTED"
  }
}
 | Cover failed feeds by browser pulls. |
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ✅ PASS | transcripts processed=22; promoted episodes=0, picks=0; YouTube picks file=yes |  |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ✅ PASS | 140 article signals; sources={'VSiN': 46, 'ESPN NFL': 30, 'Sharp Football': 2, 'Action Network': 33, 'Pro Football Talk': 14, 'BettingPros': 12, 'Walter Football': 3}; newest 2026-11-14T01:03:18.951263+00:00 (5.1h) |  |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ✅ PASS | 52 bookmark signals; newest 2026-11-14T03:57:52.660464+00:00 (2.2h) |  |
| E9 | Twitter media queue (videos / images / threads) processed | ADVISORY | ✅ PASS | data/twitter/w10-media-extraction-queue.json: 0 Sunday-slate items still pending ({}) |  |
| E10 | Preferred-expert final cards (coverage) | ADVISORY | ⚠️ WARN | roster status=confirmed; 24/37 experts with a Week 10 card found; missing: Stuckey, Doug Kezirian, Collin Wilson, Matt Perrault, Mike Maher, Scott Bogman, Kendra Middleton, Seth Woolcock, Pat Fitzmaurice, Joe Madden, Ed Feng, Joe Holka, Marc Gartenberg | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ✅ PASS | scratch/w10-game-synthesis-queue-sides.json: 13 packets; missing=none |  |
| S2 | Props synthesis queue | ADVISORY | ✅ PASS | scratch/w10-game-synthesis-queue-props.json: 13 packets; missing={"NE@DET": ["betonline player-prop board thin/missing (0 rows)"], "KC@ATL": ["bookmaker player-prop board thin/missing (16 rows)", "betonline player-prop board thin/missing (0 rows)"], "HOU@CLE": ["betonline player-prop board thin/missing (0 rows)"], "MIN@GB": ["betonline player-prop board thin/miss |  |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ✅ PASS | Trades, QB changes, pulled markets, late news checked by live search and reflected in packets/narratives — Andy (confirmed in chat; evidence compiled by Claude via live search) 2026-11-13T20:37:00-08:00 |  |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ✅ PASS | Every starting QB confirmed (team sites / insiders) — Andy (confirmed in chat; evidence compiled by Claude via live search) 2026-11-13T20:37:00-08:00 |  |
| M-final_injury_reports_checked | final injury reports checked | ADVISORY | ⚠️ WARN | Friday's official designations (Out/Doubtful/Questionable) checked for every game | Set "done": true (+ "by", "at") in data/generated/master-intel/w10-gate-manual.json when confirmed. |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w10-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 10

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | pull:BettingPros, youtube |
| Ben Solak | pull:ESPN NFL |
| Brandon Anderson | pull:Action Network |
| Brandon Kravitz | youtube |
| Chad Millman | youtube |
| Chris Welsh | youtube |
| Cody Brown | pull:Twitter/X Bookmarks (Personal) |
| Daniel Jeremiah & Bucky Brooks | pull:expert |
| Evan Abrams | 2026-w10-primer-intel.json |
| Even Money (hosts) | pull:expert |
| Jason Radowitz | pull:BettingPros |
| John Ewing | grok, pull:Twitter/X Bookmarks (Personal) |
| Lock & Cash | twitter-video-picks-2026-w10.json |
| Rich Hribar | youtube |
| Ross Tucker | youtube |
| Sal Vetri | pull:Twitter/X Bookmarks (Personal) |
| Sean Koerner | pull:Action Network |
| Sharp or Square (hosts) | pull:expert, youtube |
| Simon Hunter | youtube |
| Steve Fezzik | pull:expert, youtube |
| The Prop Dealer | pull:Twitter/X Bookmarks (Personal), pull:Twitter/X Bookmarks (Personal) (linked article) |
| The Prop Guru | pull:Twitter/X Bookmarks (Personal) |
| Warren Sharp | pull:Sharp Football, pull:expert, youtube |
| Stuckey | ❌ not found |
| Doug Kezirian | ❌ not found |
| Collin Wilson | ❌ not found |
| Matt Perrault | ❌ not found |
| Mike Maher | ❌ not found |
| Scott Bogman | ❌ not found |
| Kendra Middleton | ❌ not found |
| Seth Woolcock | ❌ not found |
| Pat Fitzmaurice | ❌ not found |
| Joe Madden | ❌ not found |
| Ed Feng | ❌ not found |
| Joe Holka | ❌ not found |
| Marc Gartenberg | ❌ not found |

## Twitter media queue (Sunday-slate items)

| Kind | Author | Status | Tweet | Method |
|---|---|---|---|---|

## Preflight freshness table (`weekly-synthesis-preflight.mjs`)

```
Weekly synthesis preflight — 2026 Week 10 — 2026-11-14T06:07:45.257Z
WEEK_START=2026-11-10T04:00:00.000Z  WEEK_END=2026-11-17T04:00:00.000Z  (use in SQL kickoff/captured filters)
 ok   Player availability               7h  1194 events  [data/player-availability/latest.json]
 ok   Projected starters                7h    [data/projected-starters/2026/projected-starters-2026-11-13.json]
 ok   Roster map                        7h  842 players  [data/nfl-rosters/roster-map-latest.json]
 ok   ESPN rosters 2026 (full)          2h  2559 players, 32 teams  [data/nfl-rosters/espn-full-rosters-latest.json]
 ok   ROSTER VET (gate)                     ROSTER VET: PASS - 0 blocking issue(s); player legs resolved: card 0, digest 0; ESPN rosters 2026-11-14T03:44Z (2.4h old, 2559 players)  [python: C:\Users\andre\AppData\Local\Python\pythoncore-3.14-64\python.exe]  -> details: data/generated/master-intel/w10-roster-vet.json
 ok   Secondary matchups                2h  week 10  [data/secondary-matchups/latest.json]
STALE Usage trends (season)            84h  through wk 9  [data/generated/player-usage-trends-2026.json]
 ok   ESPN box scores                       140 files (expect ~144)
 ok   Prediction markets                7h  5296 contracts  [data/prediction-markets/latest.json]
 ok   Cross-market coherence            7h    [data/prediction-markets/cross-market-coherence-latest.json]
 ok   SuperContest lines                8h  14 compared game(s)  [data/supercontest/live-market-comparison.json]
 ok   BKR current lines                 2h  captured 2026-11-14T03:36:03.444Z; ? games  [data/generated/props/bookmaker-live-2026-11-13-week10.json]
 ok   Alpha packet                      7h    [data/alpha/alpha-packet-2026.json]
STALE Expert dossiers                 341h    [data/expert-dossiers/steve-fezzik.json]
STALE Host citations                  341h    [data/generated/host-citations-latest.json]
 ok   Player-props intel                7h    [docs/player-props-intel/player-props-intel-latest.md]
STALE Promoted podcast intelligence      2h  0 promoted episode(s), 0 pick(s), 0 analysis note(s)  [data/generated/master-intel/w10-pull.json]
 ok   Team DVOA / power                 2h    [data/generated/team-profiles/team-power-ratings-2026.json]
STALE Prop boards Week10                    0 board file(s)
STALE Futures ledger                  558h    [data/futures-imports/andy-portfolio-ledger-2026.json]
 ok   BEO futures board (import)       35h    [data/futures-imports/betonline-2026-11-12.json]
STALE BKR futures board (import)      888h    [data/futures-imports/bookmaker-2026-10-07.json]
STALE Promotions                      390h    [data/sportsbooks/promotions-2026.json]
STALE Gemini API billing (LLM)              FAILED (fetch failed)

9 stale of 24. Supabase feeds (odds, injuries, intel notes, expert picks) are checked separately via SQL.
```
