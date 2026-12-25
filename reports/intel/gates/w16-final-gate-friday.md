# Final Gate Check — 2026 Week 16 — Friday run

Run Fri Dec 25, 1:16 AM PT · games to play: 15 · BKR capture date: 2026-12-24

## Verdict: **RED** — 10 required failure(s), 9 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **A3 Roster gate (ESPN 2026, strict)** — status=None, roster age Noneh, blocking=0  
  Fix: python3 scripts/nfl-rosters/roster_vet.py --week 16 --date <date> --fetch --strict; fix names in source files.
- ❌ **L4 Master Intel pull (signals, expert picks, articles, splits)** — data/generated/master-intel/w16-pull.json — 32.7h old (limit 30h); pulled_at=2026-12-24T00:37:38.655Z, signals=91, expert=0  
  Fix: NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 16
- ❌ **I2 Projected starters** — data/projected-starters/2026/projected-starters-2026-12-23.json — 34.3h old (limit 30h)  
  Fix: Refresh projected starters (cadence).
- ❌ **E2 Grok X-thread extraction (every week)** — 0 CSV in data/vault-seed/manual/grok-week16-threads  
  Fix: Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace.
- ❌ **E7 Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...)** — 91 article signals; sources={'Action Network': 51, 'VSiN': 17, 'ESPN NFL': 16, 'Sharp Football': 2, 'BettingPros': 5}; newest 2026-12-24T00:33:16.640008+00:00 (32.7h)  
  Fix: Refresh article ingest, then NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 16
- ❌ **E8 Twitter/X bookmark intel (text)** — 0 bookmark signals  
  Fix: node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest.
- ❌ **E9 Twitter media queue (videos / images / threads)** — missing: data/twitter/w16-media-extraction-queue.json  
  Fix: Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet.
- ❌ **S1 Sides synthesis queue** — scratch/w16-game-synthesis-queue-sides.json: 16 packets; missing=none; STALE vs newer inputs: bookmaker-live-2026-12-24-week16.json  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 16 --pass sides --date 2026-12-24 (rebuild LAST, after every input above).
- ❌ **M-news_flags_resolved news flags resolved** — Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w16-gate-manual.json when confirmed.
- ❌ **M-qb_status_confirmed qb status confirmed** — Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w16-gate-manual.json when confirmed.


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 16 games, 15 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w16: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ❌ FAIL | status=None, roster age Noneh, blocking=0 | python3 scripts/nfl-rosters/roster_vet.py --week 16 --date <date> --fetch --strict; fix names in source files. |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ✅ PASS | data/generated/props/bookmaker-live-2026-12-24-week16.json — 3.8h old (limit 30h); games=15 (need 15) |  |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-12-24-week16.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w16.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ❌ FAIL | data/generated/master-intel/w16-pull.json — 32.7h old (limit 30h); pulled_at=2026-12-24T00:37:38.655Z, signals=91, expert=0 | NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 16 |
| L5 | Betting splits (Action Network, context only) | ADVISORY | ⚠️ WARN | 0 games, no capture time | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | ADVISORY | ✅ PASS | data/generated/props/betonline-live-2026-12-25-week16.json; rows=924; age=4.3h | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ✅ PASS | data/generated/props/draftkings-predictions-live-2026-12-24-week16.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ✅ PASS | data/prediction-markets/cross-market-coherence-latest.json — 34.3h old (limit 36h) |  |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-16-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 9.8h old (limit 24h) |  |
| I2 | Projected starters | REQUIRED | ❌ FAIL | data/projected-starters/2026/projected-starters-2026-12-23.json — 34.3h old (limit 30h) | Refresh projected starters (cadence). |
| I3 | Weather / venue | ADVISORY | ✅ PASS | data/research-intel/review/2026-w16-weather-venue.json — 12.3h old (limit 48h) |  |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 55.4h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w16.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (37h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ⚠️ WARN | reports/intel/w16-model/fair-lines-w16.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w16.json: 72 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ❌ FAIL | 0 CSV in data/vault-seed/manual/grok-week16-threads | Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace. |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w16.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ⚠️ WARN | reports/intel/expert-narratives-2026-w16.md | Written during the stage run (step 6). |
| E5 | Article feed health | ADVISORY | ⚠️ WARN | Gemini Audio Diarization: Gemini file upload (start) failed: {
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also move you to a higher tier with higher rate limits. See your progress at https://aistudio.google.com/billing. For billing questions, contact Cloud Billing support. Learn more at https://aistudio.google.com/docs/billing#prepay. ",
    "status": "RESOURCE_EXHAU; Gemini API: {
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also move you to a higher tier with higher rate limits. See your progress at https://aistudio.google.com/billing. For billing questions, contact Cloud Billing support. Learn more at https://aistudio.google.com/docs/billing#prepay. ",
    "status": "RESOURCE_EXHAUSTED"
  }
}
 | Cover failed feeds by browser pulls. |
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ✅ PASS | transcripts processed=0; promoted episodes=0, picks=0; YouTube picks file=yes |  |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ❌ FAIL | 91 article signals; sources={'Action Network': 51, 'VSiN': 17, 'ESPN NFL': 16, 'Sharp Football': 2, 'BettingPros': 5}; newest 2026-12-24T00:33:16.640008+00:00 (32.7h) | Refresh article ingest, then NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 16 |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ❌ FAIL | 0 bookmark signals | node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest. |
| E9 | Twitter media queue (videos / images / threads) | REQUIRED | ❌ FAIL | missing: data/twitter/w16-media-extraction-queue.json | Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet. |
| E10 | Preferred-expert final cards (coverage) | ADVISORY | ⚠️ WARN | roster status=confirmed; 20/37 experts with a Week 16 card found; missing: Matt Perrault, Mike Maher, Jason Radowitz, Rich Hribar, Kendra Middleton, Chris Welsh, Seth Woolcock, Pat Fitzmaurice, Joe Madden, Daniel Jeremiah & Bucky Brooks, John Ewing, Ed Feng, Sal Vetri, Cody Brown, The Prop Dealer, The Prop Guru, Marc Gartenberg | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ❌ FAIL | scratch/w16-game-synthesis-queue-sides.json: 16 packets; missing=none; STALE vs newer inputs: bookmaker-live-2026-12-24-week16.json | python3 scripts/intel/build-game-synthesis-queue.py --week 16 --pass sides --date 2026-12-24 (rebuild LAST, after every input above). |
| S2 | Props synthesis queue | ADVISORY | ⚠️ WARN | scratch/w16-game-synthesis-queue-props.json: 16 packets; missing={"CIN@IND": ["betonline player-prop board thin/missing (38 rows)"], "WAS@MIN": ["betonline player-prop board thin/missing (34 rows)"], "TB@ATL": ["betonline player-prop board thin/missing (36 rows)"], "LAC@MIA": ["betonline player-prop board thin/missing (24 rows)"], "ARI@NO": ["betonline player-pro; STALE vs newer inputs: bookmaker-live-2026-12-24-week16.json | python3 scripts/intel/build-game-synthesis-queue.py --week 16 --pass props --date 2026-12-24 (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ❌ FAIL | Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives. | Set "done": true (+ "by", "at") in data/generated/master-intel/w16-gate-manual.json when confirmed. |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ❌ FAIL | Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources. | Set "done": true (+ "by", "at") in data/generated/master-intel/w16-gate-manual.json when confirmed. |
| M-final_injury_reports_checked | final injury reports checked | ADVISORY | ⚠️ WARN | Friday's official designations (Out/Doubtful/Questionable) checked for every game | Set "done": true (+ "by", "at") in data/generated/master-intel/w16-gate-manual.json when confirmed. |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w16-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 16

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | youtube |
| Ben Solak | pull:ESPN NFL |
| Brandon Anderson | an-expert-picks-2026-week16.json |
| Brandon Kravitz | an-expert-picks-2026-week16.json |
| Chad Millman | youtube |
| Collin Wilson | an-expert-picks-2026-week16.json |
| Doug Kezirian | an-expert-picks-2026-week16.json, pull:Action Network |
| Evan Abrams | 2026-w16-primer-intel.json, pull:Action Network |
| Even Money (hosts) | youtube |
| Joe Holka | youtube |
| Lock & Cash | youtube |
| Ross Tucker | youtube |
| Scott Bogman | youtube |
| Sean Koerner | an-expert-picks-2026-week16.json |
| Sharp or Square (hosts) | youtube |
| Simon Hunter | youtube |
| Steve Fezzik | youtube |
| Stuckey | an-expert-picks-2026-week16.json, pull:Action Network |
| Warren Sharp | pull:Sharp Football |
| Matt Perrault | ❌ not found |
| Mike Maher | ❌ not found |
| Jason Radowitz | ❌ not found |
| Rich Hribar | ❌ not found |
| Kendra Middleton | ❌ not found |
| Chris Welsh | ❌ not found |
| Seth Woolcock | ❌ not found |
| Pat Fitzmaurice | ❌ not found |
| Joe Madden | ❌ not found |
| Daniel Jeremiah & Bucky Brooks | ❌ not found |
| John Ewing | ❌ not found |
| Ed Feng | ❌ not found |
| Sal Vetri | ❌ not found |
| Cody Brown | ❌ not found |
| The Prop Dealer | ❌ not found |
| The Prop Guru | ❌ not found |
| Marc Gartenberg | ❌ not found |
