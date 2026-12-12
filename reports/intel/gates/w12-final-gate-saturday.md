# Final Gate Check — 2026 Week 12 — Saturday run

Run Sat Nov 28, 1:57 PM PT · games to play: 0 · BKR capture date: 2026-11-24

## Verdict: **RED** — 19 required failure(s), 7 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **A1 Week slate** — data/generated/team-dossiers/w12-slate.json missing/empty  
  Fix: Build + confirm the slate early in the week (Tue).
- ❌ **A2 Team dossiers** — data/generated/team-dossiers/2026-w12: 0 team files  
  Fix: Build team dossiers for the week.
- ❌ **A3 Roster gate (ESPN 2026, strict)** — status=BLOCK, roster age 0.0h, blocking=2  
  Fix: python3 scripts/nfl-rosters/roster_vet.py --week 12 --date <date> --fetch --strict; fix names in source files.
- ❌ **L1 Bookmaker capture (SGP props + game lines)** — data/generated/props\bookmaker-live-2026-11-24-week12.json — 87.8h old (limit 8h); games=16 (need 0)  
  Fix: Recapture BKR via Claude in Chrome (runbook §2), parse with bookmaker-sgp-dump-parse.mjs.
- ❌ **L4 Master Intel pull (signals, expert picks, articles, splits)** — missing: data/generated/master-intel/w12-pull.json  
  Fix: NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 12
- ❌ **I1 Player availability / injury report** — data/player-availability/latest.json — 22.5h old (limit 10h)  
  Fix: node scripts/build-player-availability.js (cadence).
- ❌ **I3 Weather / venue** — missing: data/research-intel/review/2026-w12-weather-venue.json  
  Fix: Refresh forecasts (built-in browser workaround).
- ❌ **E1 YouTube / podcast picks (Gemini, cleaned)** — missing: data/podcasts/youtube-extracted-picks-2026-w12.json  
  Fix: Sweep → Gemini extraction (Andy terminal) → clean to the picks file (runbook §4).
- ❌ **E2 Grok X-thread extraction (every week)** — 0 CSV in data/vault-seed/manual/grok-week12-threads  
  Fix: Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace.
- ❌ **E6 Podcast intel (audio transcripts + promoted picks)** — transcripts processed=0; promoted episodes=None, picks=None; YouTube picks file=no  
  Fix: Run the podcast transcript pipeline / promotion; YouTube picks (E1) count toward this.
- ❌ **E7 Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...)** — 0 article signals  
  Fix: Refresh article ingest, then NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 12
- ❌ **E8 Twitter/X bookmark intel (text)** — 0 bookmark signals  
  Fix: node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest.
- ❌ **E9 Twitter media queue (videos / images / threads)** — missing: data/twitter/w12-media-extraction-queue.json  
  Fix: Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet.
- ❌ **E10 Preferred-expert final cards (coverage)** — roster status=confirmed; 0/37 experts with a Week 12 card found; missing: Warren Sharp, Sean Koerner, Stuckey, Doug Kezirian, Brandon Anderson, Collin Wilson, Evan Abrams, Chad Millman, Simon Hunter, Matt Perrault, Andrew Erickson, Mike Maher, Jason Radowitz, Steve Fezzik, Sharp or Square (hosts), Even Money (hosts), Ross Tucker, Rich Hribar, Ben Solak, Scott Bogman, Kendra Middleton, Chris Welsh, Seth Woolcock, Brandon Kravitz, Pat Fitzmaurice, Joe Madden, Daniel Jeremiah & Bucky Brooks, Adam Burke, John Ewing, Ed Feng, Sal Vetri, Cody Brown, Joe Holka, Lock & Cash, The Prop Dealer, The Prop Guru, Marc Gartenberg  
  Fix: Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking.
- ❌ **S1 Sides synthesis queue** — missing: scratch/w12-game-synthesis-queue-sides.json  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 12 --pass sides --date 2026-11-24 (rebuild LAST, after every input above).
- ❌ **S2 Props synthesis queue** — missing: scratch/w12-game-synthesis-queue-props.json  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 12 --pass props --date 2026-11-24 (rebuild LAST, after every input above).
- ❌ **M-news_flags_resolved news flags resolved** — Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w12-gate-manual.json when confirmed.
- ❌ **M-qb_status_confirmed qb status confirmed** — Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w12-gate-manual.json when confirmed.
- ❌ **M-final_injury_reports_checked final injury reports checked** — Friday's official designations (Out/Doubtful/Questionable) checked for every game  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w12-gate-manual.json when confirmed.


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate | REQUIRED | ❌ FAIL | data/generated/team-dossiers/w12-slate.json missing/empty | Build + confirm the slate early in the week (Tue). |
| A2 | Team dossiers | REQUIRED | ❌ FAIL | data/generated/team-dossiers/2026-w12: 0 team files | Build team dossiers for the week. |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ❌ FAIL | status=BLOCK, roster age 0.0h, blocking=2 | python3 scripts/nfl-rosters/roster_vet.py --week 12 --date <date> --fetch --strict; fix names in source files. |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ❌ FAIL | data/generated/props\bookmaker-live-2026-11-24-week12.json — 87.8h old (limit 8h); games=16 (need 0) | Recapture BKR via Claude in Chrome (runbook §2), parse with bookmaker-sgp-dump-parse.mjs. |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-11-24-week12.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w12.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ❌ FAIL | missing: data/generated/master-intel/w12-pull.json | NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 12 |
| L5 | Betting splits (Action Network, context only) | ADVISORY | ⚠️ WARN | 0 games, no capture time | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | REQUIRED | ✅ PASS | data/generated/props\betonline-live-2026-11-28-week12.json; rows=1440; age=3.7h | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ⚠️ WARN | data/generated/props\draftkings-predictions-feed-2026-11-25-week12.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ⚠️ WARN | data/prediction-markets/cross-market-coherence-latest.json — 22.9h old (limit 14h) | Friday/Saturday cadence. |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-12-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ❌ FAIL | data/player-availability/latest.json — 22.5h old (limit 10h) | node scripts/build-player-availability.js (cadence). |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026\projected-starters-2026-11-28.json — 2.5h old (limit 14h) |  |
| I3 | Weather / venue | REQUIRED | ❌ FAIL | missing: data/research-intel/review/2026-w12-weather-venue.json | Refresh forecasts (built-in browser workaround). |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 2.3h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w12.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (98h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ⚠️ WARN | reports/intel/w12-model/fair-lines-w12.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ❌ FAIL | missing: data/podcasts/youtube-extracted-picks-2026-w12.json | Sweep → Gemini extraction (Andy terminal) → clean to the picks file (runbook §4). |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ❌ FAIL | 0 CSV in data/vault-seed/manual/grok-week12-threads | Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace. |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w12.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ⚠️ WARN | reports/intel/expert-narratives-2026-w12.md | Written during the stage run (step 6). |
| E5 | Article feed health | ADVISORY | ✅ PASS | all feeds available | Cover failed feeds by browser pulls. |
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ❌ FAIL | transcripts processed=0; promoted episodes=None, picks=None; YouTube picks file=no | Run the podcast transcript pipeline / promotion; YouTube picks (E1) count toward this. |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ❌ FAIL | 0 article signals | Refresh article ingest, then NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 12 |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ❌ FAIL | 0 bookmark signals | node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest. |
| E9 | Twitter media queue (videos / images / threads) | REQUIRED | ❌ FAIL | missing: data/twitter/w12-media-extraction-queue.json | Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet. |
| E10 | Preferred-expert final cards (coverage) | REQUIRED | ❌ FAIL | roster status=confirmed; 0/37 experts with a Week 12 card found; missing: Warren Sharp, Sean Koerner, Stuckey, Doug Kezirian, Brandon Anderson, Collin Wilson, Evan Abrams, Chad Millman, Simon Hunter, Matt Perrault, Andrew Erickson, Mike Maher, Jason Radowitz, Steve Fezzik, Sharp or Square (hosts), Even Money (hosts), Ross Tucker, Rich Hribar, Ben Solak, Scott Bogman, Kendra Middleton, Chris Welsh, Seth Woolcock, Brandon Kravitz, Pat Fitzmaurice, Joe Madden, Daniel Jeremiah & Bucky Brooks, Adam Burke, John Ewing, Ed Feng, Sal Vetri, Cody Brown, Joe Holka, Lock & Cash, The Prop Dealer, The Prop Guru, Marc Gartenberg | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ❌ FAIL | missing: scratch/w12-game-synthesis-queue-sides.json | python3 scripts/intel/build-game-synthesis-queue.py --week 12 --pass sides --date 2026-11-24 (rebuild LAST, after every input above). |
| S2 | Props synthesis queue | REQUIRED | ❌ FAIL | missing: scratch/w12-game-synthesis-queue-props.json | python3 scripts/intel/build-game-synthesis-queue.py --week 12 --pass props --date 2026-11-24 (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ❌ FAIL | Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives. | Set "done": true (+ "by", "at") in data/generated/master-intel/w12-gate-manual.json when confirmed. |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ❌ FAIL | Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources. | Set "done": true (+ "by", "at") in data/generated/master-intel/w12-gate-manual.json when confirmed. |
| M-final_injury_reports_checked | final injury reports checked | REQUIRED | ❌ FAIL | Friday's official designations (Out/Doubtful/Questionable) checked for every game | Set "done": true (+ "by", "at") in data/generated/master-intel/w12-gate-manual.json when confirmed. |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w12-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 12

| Expert | Card found in |
|---|---|
| Warren Sharp | ❌ not found |
| Sean Koerner | ❌ not found |
| Stuckey | ❌ not found |
| Doug Kezirian | ❌ not found |
| Brandon Anderson | ❌ not found |
| Collin Wilson | ❌ not found |
| Evan Abrams | ❌ not found |
| Chad Millman | ❌ not found |
| Simon Hunter | ❌ not found |
| Matt Perrault | ❌ not found |
| Andrew Erickson | ❌ not found |
| Mike Maher | ❌ not found |
| Jason Radowitz | ❌ not found |
| Steve Fezzik | ❌ not found |
| Sharp or Square (hosts) | ❌ not found |
| Even Money (hosts) | ❌ not found |
| Ross Tucker | ❌ not found |
| Rich Hribar | ❌ not found |
| Ben Solak | ❌ not found |
| Scott Bogman | ❌ not found |
| Kendra Middleton | ❌ not found |
| Chris Welsh | ❌ not found |
| Seth Woolcock | ❌ not found |
| Brandon Kravitz | ❌ not found |
| Pat Fitzmaurice | ❌ not found |
| Joe Madden | ❌ not found |
| Daniel Jeremiah & Bucky Brooks | ❌ not found |
| Adam Burke | ❌ not found |
| John Ewing | ❌ not found |
| Ed Feng | ❌ not found |
| Sal Vetri | ❌ not found |
| Cody Brown | ❌ not found |
| Joe Holka | ❌ not found |
| Lock & Cash | ❌ not found |
| The Prop Dealer | ❌ not found |
| The Prop Guru | ❌ not found |
| Marc Gartenberg | ❌ not found |
