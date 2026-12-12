# Final Gate Check — 2026 Week 14 — Saturday run

Run Sat Dec 12, 10:43 AM PT · games to play: 14 · BKR capture date: 2026-12-12

## Verdict: **RED** — 6 required failure(s), 7 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **E2 Grok X-thread extraction (every week)** — 0 CSV in data/vault-seed/manual/grok-week14-threads  
  Fix: Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace.
- ❌ **E8 Twitter/X bookmark intel (text)** — 0 bookmark signals  
  Fix: node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest.
- ❌ **E9 Twitter media queue (videos / images / threads)** — missing: data/twitter/w14-media-extraction-queue.json  
  Fix: Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet.
- ❌ **E10 Preferred-expert final cards (coverage)** — roster status=confirmed; 20/37 experts with a Week 14 card found; missing: Doug Kezirian, Collin Wilson, Jason Radowitz, Rich Hribar, Scott Bogman, Kendra Middleton, Chris Welsh, Seth Woolcock, Brandon Kravitz, Joe Madden, John Ewing, Ed Feng, Sal Vetri, Cody Brown, The Prop Dealer, The Prop Guru, Marc Gartenberg  
  Fix: Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking.
- ❌ **S2 Props synthesis queue** — scratch/w14-game-synthesis-queue-props.json: 14 packets; missing={"ATL@CLE": ["betonline player-prop board thin/missing (26 rows)"], "TEN@DET": ["betonline player-prop board thin/missing (36 rows)"], "CHI@MIA": ["betonline player-prop board thin/missing (26 rows)"], "DEN@NYJ": ["betonline player-prop board thin/missing (38 rows)"], "IND@PHI": ["betonline player-p  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 14 --pass props --date 2026-12-12 (rebuild LAST, after every input above).
- ❌ **M-qb_status_confirmed qb status confirmed** — Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w14-gate-manual.json when confirmed.


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 15 games, 14 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w14: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ✅ PASS | status=PASS, roster age 0.4h, blocking=0 |  |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ✅ PASS | data/generated/props/bookmaker-live-2026-12-12-week14.json — 0.2h old (limit 8h); games=14 (need 14) |  |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-12-12-week14.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w14.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ✅ PASS | data/generated/master-intel/w14-pull.json — 0.0h old (limit 10h); pulled_at=2026-12-12T18:21:39.225Z, signals=146, expert=30 |  |
| L5 | Betting splits (Action Network, context only) | ADVISORY | ⚠️ WARN | 14 games, newest capture 2026-12-06T04:29:56Z (158.2h; limit 8h) | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | REQUIRED | ✅ PASS | data/generated/props/betonline-live-2026-12-12-week14.json; rows=816; age=0.0h | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ⚠️ WARN | data/generated/props/draftkings-predictions-feed-2026-12-10-week14.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ✅ PASS | data/prediction-markets/cross-market-coherence-latest.json — 1.6h old (limit 14h) |  |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-14-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 1.6h old (limit 10h) |  |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026/projected-starters-2026-12-12.json — 1.6h old (limit 14h) |  |
| I3 | Weather / venue | REQUIRED | ✅ PASS | data/research-intel/review/2026-w14-weather-venue.json — 0.3h old (limit 24h) |  |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 96.5h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w14.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (64h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ⚠️ WARN | reports/intel/w14-model/fair-lines-w14.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w14.json: 66 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ❌ FAIL | 0 CSV in data/vault-seed/manual/grok-week14-threads | Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace. |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w14.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ⚠️ WARN | reports/intel/expert-narratives-2026-w14.md | Written during the stage run (step 6). |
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
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ✅ PASS | 146 article signals; sources={'ESPN NFL': 25, 'VSiN': 52, 'BettingPros': 21, 'Action Network': 29, 'Sharp Football': 1, 'Pro Football Talk': 15, 'Walter Football': 3}; newest 2026-12-12T17:09:12.387345+00:00 (1.6h) |  |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ❌ FAIL | 0 bookmark signals | node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest. |
| E9 | Twitter media queue (videos / images / threads) | REQUIRED | ❌ FAIL | missing: data/twitter/w14-media-extraction-queue.json | Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet. |
| E10 | Preferred-expert final cards (coverage) | REQUIRED | ❌ FAIL | roster status=confirmed; 20/37 experts with a Week 14 card found; missing: Doug Kezirian, Collin Wilson, Jason Radowitz, Rich Hribar, Scott Bogman, Kendra Middleton, Chris Welsh, Seth Woolcock, Brandon Kravitz, Joe Madden, John Ewing, Ed Feng, Sal Vetri, Cody Brown, The Prop Dealer, The Prop Guru, Marc Gartenberg | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ✅ PASS | scratch/w14-game-synthesis-queue-sides.json: 14 packets; missing=none |  |
| S2 | Props synthesis queue | REQUIRED | ❌ FAIL | scratch/w14-game-synthesis-queue-props.json: 14 packets; missing={"ATL@CLE": ["betonline player-prop board thin/missing (26 rows)"], "TEN@DET": ["betonline player-prop board thin/missing (36 rows)"], "CHI@MIA": ["betonline player-prop board thin/missing (26 rows)"], "DEN@NYJ": ["betonline player-prop board thin/missing (38 rows)"], "IND@PHI": ["betonline player-p | python3 scripts/intel/build-game-synthesis-queue.py --week 14 --pass props --date 2026-12-12 (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ✅ PASS | Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives. — Claude Team 2 |  |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ❌ FAIL | Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources. | Set "done": true (+ "by", "at") in data/generated/master-intel/w14-gate-manual.json when confirmed. |
| M-final_injury_reports_checked | final injury reports checked | REQUIRED | ✅ PASS | Friday's official designations (Out/Doubtful/Questionable) checked for every game — Claude Team 2 |  |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w14-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 14

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | pull:BettingPros, pull:expert, youtube |
| Ben Solak | pull:ESPN NFL |
| Brandon Anderson | pull:Action Network, pull:expert |
| Chad Millman | youtube |
| Daniel Jeremiah & Bucky Brooks | pull:ESPN NFL |
| Evan Abrams | 2026-w14-primer-intel.json, pull:Action Network |
| Even Money (hosts) | youtube |
| Joe Holka | youtube |
| Lock & Cash | youtube |
| Matt Perrault | youtube |
| Mike Maher | pull:BettingPros |
| Pat Fitzmaurice | youtube |
| Ross Tucker | youtube |
| Sean Koerner | pull:Action Network |
| Sharp or Square (hosts) | youtube |
| Simon Hunter | youtube |
| Steve Fezzik | youtube |
| Stuckey | pull:Action Network |
| Warren Sharp | pull:Sharp Football |
| Doug Kezirian | ❌ not found |
| Collin Wilson | ❌ not found |
| Jason Radowitz | ❌ not found |
| Rich Hribar | ❌ not found |
| Scott Bogman | ❌ not found |
| Kendra Middleton | ❌ not found |
| Chris Welsh | ❌ not found |
| Seth Woolcock | ❌ not found |
| Brandon Kravitz | ❌ not found |
| Joe Madden | ❌ not found |
| John Ewing | ❌ not found |
| Ed Feng | ❌ not found |
| Sal Vetri | ❌ not found |
| Cody Brown | ❌ not found |
| The Prop Dealer | ❌ not found |
| The Prop Guru | ❌ not found |
| Marc Gartenberg | ❌ not found |

## Preflight freshness table (`weekly-synthesis-preflight.mjs`)

```
Weekly synthesis preflight — 2026 Week 14 — 2026-12-12T18:43:37.969Z
WEEK_START=2026-12-08T04:00:00.000Z  WEEK_END=2026-12-15T04:00:00.000Z  (use in SQL kickoff/captured filters)
 ok   Player availability               2h  558 events  [data/player-availability/latest.json]
 ok   Projected starters                2h    [data/projected-starters/2026/projected-starters-2026-12-12.json]
 ok   Roster map                        2h  843 players  [data/nfl-rosters/roster-map-latest.json]
 ok   ESPN rosters 2026 (full)          0h  2594 players, 32 teams  [data/nfl-rosters/espn-full-rosters-latest.json]
 ok   ROSTER VET (gate)                     ROSTER VET: PASS - 0 blocking issue(s); player legs resolved: card 0, digest 0; ESPN rosters 2026-12-12T18:18Z (0.4h old, 2594 players)  [python: python3]  -> details: data/generated/master-intel/w14-roster-vet.json
 ok   Secondary matchups                0h  week 14  [data/secondary-matchups/latest.json]
STALE Usage trends (season)            97h  through wk 13  [data/generated/player-usage-trends-2026.json]
 ok   ESPN box scores                       197 files (expect ~208)
 ok   Prediction markets                2h  2662 contracts  [data/prediction-markets/latest.json]
 ok   Cross-market coherence            2h    [data/prediction-markets/cross-market-coherence-latest.json]
STALE SuperContest lines              135h  14 compared game(s)  [data/supercontest/live-market-comparison.json]
 ok   BKR current lines                 0h  captured 2026-12-12T18:26:02.698Z; ? games  [data/generated/props/bookmaker-live-2026-12-12-week14.json]
 ok   Alpha packet                      2h    [data/alpha/alpha-packet-2026.json]
STALE Expert dossiers                1026h    [data/expert-dossiers/steve-fezzik.json]
STALE Host citations                 1026h    [data/generated/host-citations-latest.json]
 ok   Player-props intel                1h    [docs/player-props-intel/player-props-intel-latest.md]
STALE Promoted podcast intelligence      0h  0 promoted episode(s), 0 pick(s), 0 analysis note(s)  [data/generated/master-intel/w14-pull.json]
 ok   Team DVOA / power                97h    [data/generated/team-profiles/team-power-ratings-2026.json]
STALE Prop boards Week14                    0 board file(s)
 ok   Futures ledger                   67h    [data/futures-imports/andy-portfolio-ledger-2026.json]
 ok   BEO futures board (import)       97h    [data/futures-imports/betonline-2026-12-08.json]
STALE BKR futures board (import)     1572h    [data/futures-imports/bookmaker-2026-10-07.json]
STALE Promotions                     1075h    [data/sportsbooks/promotions-2026.json]
STALE Gemini API billing (LLM)              FAILED (Prepayment credits depleted)

9 stale of 24. Supabase feeds (odds, injuries, intel notes, expert picks) are checked separately via SQL.
```
