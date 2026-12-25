# Final Gate Check — 2026 Week 15 — Saturday run

Run Sat Dec 19, 6:56 PM PT · games to play: 13 · BKR capture date: 2026-12-19

## Verdict: **RED** — 8 required failure(s), 6 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **L1 Bookmaker capture (SGP props + game lines)** — data/generated/props\bookmaker-live-2026-12-19-week15.json — 17.7h old (limit 8h); games=15 (need 13)  
  Fix: Recapture BKR via Claude in Chrome (runbook §2), parse with bookmaker-sgp-dump-parse.mjs.
- ❌ **L4 Master Intel pull (signals, expert picks, articles, splits)** — data/generated/master-intel/w15-pull.json — 27.3h old (limit 10h); pulled_at=2026-12-18T23:35:45.903Z, signals=149, expert=0  
  Fix: NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 15
- ❌ **I2 Projected starters** — data/projected-starters/2026\projected-starters-2026-12-18.json — 27.9h old (limit 14h)  
  Fix: Refresh projected starters (cadence).
- ❌ **E7 Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...)** — 149 article signals; sources={'BettingPros': 23, 'Action Network': 25, 'ESPN NFL': 27, 'Sharp Football': 2, 'VSiN': 53, 'Pro Football Talk': 16, 'Walter Football': 3}; newest 2026-12-18T23:33:20.894486+00:00 (27.4h)  
  Fix: Refresh article ingest, then NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 15
- ❌ **E8 Twitter/X bookmark intel (text)** — 0 bookmark signals  
  Fix: node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest.
- ❌ **E9 Twitter media queue (videos / images / threads) processed** — data/twitter/w15-media-extraction-queue.json: 1 Sunday-slate items still pending ({'video': 1})  
  Fix: Process each item (video transcription, Grok threads, image capture) or mark it skipped with a reason.
- ❌ **S1 Sides synthesis queue** — scratch/w15-game-synthesis-queue-sides.json: 15 packets; missing=none; STALE vs newer inputs: bookmaker-live-2026-12-19-week15.json  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 15 --pass sides --date 2026-12-19 (rebuild LAST, after every input above).
- ❌ **S2 Props synthesis queue** — scratch/w15-game-synthesis-queue-props.json: 15 packets; missing={"MIA@GB": ["betonline player-prop board thin/missing (22 rows)"], "IND@TEN": ["betonline player-prop board thin/missing (22 rows)"], "CLE@NYG": ["betonline player-prop board thin/missing (22 rows)"], "BAL@PIT": ["betonline player-prop board thin/missing (22 rows)"], "NO@TB": ["betonline player-prop; STALE vs newer inputs: bookmaker-live-2026-12-19-week15.json  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 15 --pass props --date 2026-12-19 (rebuild LAST, after every input above).


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 16 games, 13 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w15: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ✅ PASS | status=PASS, roster age 4.2h, blocking=0 |  |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ❌ FAIL | data/generated/props\bookmaker-live-2026-12-19-week15.json — 17.7h old (limit 8h); games=15 (need 13) | Recapture BKR via Claude in Chrome (runbook §2), parse with bookmaker-sgp-dump-parse.mjs. |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-12-19-week15.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w15.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ❌ FAIL | data/generated/master-intel/w15-pull.json — 27.3h old (limit 10h); pulled_at=2026-12-18T23:35:45.903Z, signals=149, expert=0 | NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 15 |
| L5 | Betting splits (Action Network, context only) | ADVISORY | ⚠️ WARN | 16 games, newest capture 2026-12-17T05:19:33.029+00:00 (69.6h; limit 8h) | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | REQUIRED | ✅ PASS | data/generated/props\betonline-live-2026-12-19-week15.json; rows=1068; age=4.7h | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ⚠️ WARN | data/generated/props\draftkings-predictions-live-2026-12-19-week15.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ⚠️ WARN | data/prediction-markets/cross-market-coherence-latest.json — 27.9h old (limit 14h) | Friday/Saturday cadence. |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-15-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 3.4h old (limit 10h) |  |
| I2 | Projected starters | REQUIRED | ❌ FAIL | data/projected-starters/2026\projected-starters-2026-12-18.json — 27.9h old (limit 14h) | Refresh projected starters (cadence). |
| I3 | Weather / venue | REQUIRED | ✅ PASS | data/research-intel/review/2026-w15-weather-venue.json — 6.2h old (limit 24h) |  |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 104.8h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w15.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (57h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ✅ PASS | reports/intel/w15-model/fair-lines-w15.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w15.json: 98 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ✅ PASS | 1 CSV in data/vault-seed/manual/grok-week15-threads (latest grok-twitter-picks-2026-12-18.csv) |  |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w15.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ✅ PASS | reports/intel/expert-narratives-2026-w15.md | Written during the stage run (step 6). |
| E5 | Article feed health | ADVISORY | ⚠️ WARN | Gemini API: {
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also move you to a higher tier with higher rate limits. See your progress at https://aistudio.google.com/billing. For billing questions, contact Cloud Billing support. Learn more at https://aistudio.google.com/docs/billing#prepay. ",
    "status": "RESOURCE_EXHAUSTED"
  }
}
; Gemini Audio Diarization: Gemini file upload (start) failed: {
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also move you to a higher tier with higher rate limits. See your progress at https://aistudio.google.com/billing. For billing questions, contact Cloud Billing support. Learn more at https://aistudio.google.com/docs/billing#prepay. ",
    "status": "RESOURCE_EXHAU | Cover failed feeds by browser pulls. |
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ✅ PASS | transcripts processed=0; promoted episodes=0, picks=0; YouTube picks file=yes |  |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ❌ FAIL | 149 article signals; sources={'BettingPros': 23, 'Action Network': 25, 'ESPN NFL': 27, 'Sharp Football': 2, 'VSiN': 53, 'Pro Football Talk': 16, 'Walter Football': 3}; newest 2026-12-18T23:33:20.894486+00:00 (27.4h) | Refresh article ingest, then NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 15 |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ❌ FAIL | 0 bookmark signals | node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest. |
| E9 | Twitter media queue (videos / images / threads) processed | REQUIRED | ❌ FAIL | data/twitter/w15-media-extraction-queue.json: 1 Sunday-slate items still pending ({'video': 1}) | Process each item (video transcription, Grok threads, image capture) or mark it skipped with a reason. |
| E10 | Preferred-expert final cards (coverage) | REQUIRED | ✅ PASS | roster status=confirmed; 37/37 experts with a Week 15 card found; missing: none |  |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ❌ FAIL | scratch/w15-game-synthesis-queue-sides.json: 15 packets; missing=none; STALE vs newer inputs: bookmaker-live-2026-12-19-week15.json | python3 scripts/intel/build-game-synthesis-queue.py --week 15 --pass sides --date 2026-12-19 (rebuild LAST, after every input above). |
| S2 | Props synthesis queue | REQUIRED | ❌ FAIL | scratch/w15-game-synthesis-queue-props.json: 15 packets; missing={"MIA@GB": ["betonline player-prop board thin/missing (22 rows)"], "IND@TEN": ["betonline player-prop board thin/missing (22 rows)"], "CLE@NYG": ["betonline player-prop board thin/missing (22 rows)"], "BAL@PIT": ["betonline player-prop board thin/missing (22 rows)"], "NO@TB": ["betonline player-prop; STALE vs newer inputs: bookmaker-live-2026-12-19-week15.json | python3 scripts/intel/build-game-synthesis-queue.py --week 15 --pass props --date 2026-12-19 (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ✅ PASS | Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives. — Claude Team 2 |  |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ✅ PASS | Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources. — Claude Team 2 |  |
| M-final_injury_reports_checked | final injury reports checked | REQUIRED | ✅ PASS | Friday's official designations (Out/Doubtful/Questionable) checked for every game — Claude Team 2 |  |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w15-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 15

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | expert-narratives-2026-w15.md, pull:BettingPros, youtube |
| Ben Solak | pull:ESPN NFL |
| Brandon Anderson | pull:Action Network |
| Brandon Kravitz | an-expert-picks-2026-week15.json, expert-narratives-2026-w15.md, youtube |
| Chad Millman | expert-narratives-2026-w15.md, youtube |
| Chris Welsh | expert-narratives-2026-w15.md, youtube |
| Cody Brown | bookmark-text-intelligence-digest.md |
| Collin Wilson | expert-narratives-2026-w15.md |
| Daniel Jeremiah & Bucky Brooks | pull:ESPN NFL |
| Doug Kezirian | an-expert-picks-2026-week15.json |
| Ed Feng | expert-narratives-2026-w15.md |
| Evan Abrams | 2026-w15-primer-intel.json, expert-narratives-2026-w15.md, pull:Action Network |
| Even Money (hosts) | expert-narratives-2026-w15.md |
| Jason Radowitz | expert-narratives-2026-w15.md |
| Joe Holka | expert-narratives-2026-w15.md |
| Joe Madden | expert-narratives-2026-w15.md |
| John Ewing | expert-narratives-2026-w15.md |
| Kendra Middleton | expert-narratives-2026-w15.md, youtube |
| Lock & Cash | expert-narratives-2026-w15.md |
| Marc Gartenberg | expert-narratives-2026-w15.md |
| Matt Perrault | expert-narratives-2026-w15.md, youtube |
| Mike Maher | pull:BettingPros |
| Pat Fitzmaurice | expert-narratives-2026-w15.md, youtube |
| Rich Hribar | bookmark-text-intelligence-digest.md |
| Ross Tucker | expert-narratives-2026-w15.md, youtube |
| Sal Vetri | bookmark-text-intelligence-digest.md |
| Scott Bogman | expert-narratives-2026-w15.md |
| Sean Koerner | an-expert-picks-2026-week15.json, pull:Action Network, youtube |
| Seth Woolcock | expert-narratives-2026-w15.md, youtube |
| Sharp or Square (hosts) | expert-narratives-2026-w15.md, youtube |
| Simon Hunter | expert-narratives-2026-w15.md, youtube |
| Steve Fezzik | expert-narratives-2026-w15.md, youtube |
| Stuckey | an-expert-picks-2026-week15.json |
| The Prop Dealer | bookmark-text-intelligence-digest.md |
| The Prop Guru | bookmark-text-intelligence-digest.md, grok |
| Warren Sharp | bookmark-text-intelligence-digest.md, expert-narratives-2026-w15.md, pull:Sharp Football |

## Twitter media queue (Sunday-slate items)

| Kind | Author | Status | Tweet | Method |
|---|---|---|---|---|
