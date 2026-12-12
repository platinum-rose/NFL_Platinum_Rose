# Final Gate Check — 2026 Week 13 — Friday run

Run Thu Dec 3, 9:14 PM PT · games to play: 13 · BKR capture date: 2026-12-03

## Verdict: **RED** — 9 required failure(s), 11 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **L1 Bookmaker capture (SGP props + game lines)** — data/generated/props/bookmaker-live-2026-12-03-week13.json — 5.2h old (limit 30h); games=1 (need 13)  
  Fix: Capture is missing games.
- ❌ **Q3 FTN Stats IQ weekly context** — data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (226h)  
  Fix: FTN refresh (weekly only).
- ❌ **E2 Grok X-thread extraction (every week)** — 0 CSV in data/vault-seed/manual/grok-week13-threads  
  Fix: Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace.
- ❌ **E6 Podcast intel (audio transcripts + promoted picks)** — transcripts processed=0; promoted episodes=0, picks=0; YouTube picks file=yes  
  Fix: Run the podcast transcript pipeline / promotion; YouTube picks (E1) count toward this.
- ❌ **E8 Twitter/X bookmark intel (text)** — 0 bookmark signals  
  Fix: node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest.
- ❌ **E9 Twitter media queue (videos / images / threads)** — missing: data/twitter/w13-media-extraction-queue.json  
  Fix: Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet.
- ❌ **S1 Sides synthesis queue** — missing: scratch/w13-game-synthesis-queue-sides.json  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 13 --pass sides --date 2026-12-03 (rebuild LAST, after every input above).
- ❌ **M-news_flags_resolved news flags resolved** — Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w13-gate-manual.json when confirmed.
- ❌ **M-qb_status_confirmed qb status confirmed** — Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w13-gate-manual.json when confirmed.


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 14 games, 13 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w13: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ✅ PASS | status=PASS, roster age 0.2h, blocking=0 |  |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ❌ FAIL | data/generated/props/bookmaker-live-2026-12-03-week13.json — 5.2h old (limit 30h); games=1 (need 13) | Capture is missing games. |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-12-03-week13.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w13.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ✅ PASS | data/generated/master-intel/w13-pull.json — 0.0h old (limit 30h); pulled_at=2026-12-04T05:14:05.009Z, signals=94, expert=0 |  |
| L5 | Betting splits (Action Network, context only) | ADVISORY | ⚠️ WARN | 0 games, no capture time | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | ADVISORY | ⚠️ WARN | none; rows=0; age=Noneh | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ⚠️ WARN | data/generated/props/dk-predictions-2026-10-17-titans-at-colts.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ✅ PASS | data/prediction-markets/cross-market-coherence-latest.json — 30.2h old (limit 36h) |  |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-13-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 5.7h old (limit 24h) |  |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026/projected-starters-2026-12-04.json — 0.0h old (limit 30h) |  |
| I3 | Weather / venue | ADVISORY | ❌ FAIL | missing: data/research-intel/review/2026-w13-weather-venue.json | Refresh forecasts (built-in browser workaround). |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 55.4h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w13.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ❌ FAIL | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (226h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ✅ PASS | reports/intel/w13-model/fair-lines-w13.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w13.json: 112 picks |  |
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
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ❌ FAIL | transcripts processed=0; promoted episodes=0, picks=0; YouTube picks file=yes | Run the podcast transcript pipeline / promotion; YouTube picks (E1) count toward this. |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ✅ PASS | 94 article signals; sources={'Action Network': 24, 'VSiN': 26, 'Pro Football Talk': 14, 'ESPN NFL': 16, 'BettingPros': 14}; newest 2026-12-04T01:03:15.253648+00:00 (4.2h) |  |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ❌ FAIL | 0 bookmark signals | node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull, or save a fresh reviewed local bookmark digest. |
| E9 | Twitter media queue (videos / images / threads) | REQUIRED | ❌ FAIL | missing: data/twitter/w13-media-extraction-queue.json | Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet. |
| E10 | Preferred-expert final cards (coverage) | ADVISORY | ⚠️ WARN | roster status=confirmed; 17/37 experts with a Week 13 card found; missing: Warren Sharp, Doug Kezirian, Collin Wilson, Chad Millman, Jason Radowitz, Even Money (hosts), Rich Hribar, Ben Solak, Scott Bogman, Chris Welsh, Seth Woolcock, Joe Madden, John Ewing, Ed Feng, Sal Vetri, Cody Brown, Joe Holka, The Prop Dealer, The Prop Guru, Marc Gartenberg | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ❌ FAIL | missing: scratch/w13-game-synthesis-queue-sides.json | python3 scripts/intel/build-game-synthesis-queue.py --week 13 --pass sides --date 2026-12-03 (rebuild LAST, after every input above). |
| S2 | Props synthesis queue | ADVISORY | ⚠️ WARN | missing: scratch/w13-game-synthesis-queue-props.json | python3 scripts/intel/build-game-synthesis-queue.py --week 13 --pass props --date 2026-12-03 (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ❌ FAIL | Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives. | Set "done": true (+ "by", "at") in data/generated/master-intel/w13-gate-manual.json when confirmed. |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ❌ FAIL | Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources. | Set "done": true (+ "by", "at") in data/generated/master-intel/w13-gate-manual.json when confirmed. |
| M-final_injury_reports_checked | final injury reports checked | ADVISORY | ⚠️ WARN | Friday's official designations (Out/Doubtful/Questionable) checked for every game | Set "done": true (+ "by", "at") in data/generated/master-intel/w13-gate-manual.json when confirmed. |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w13-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 13

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | pull:BettingPros, youtube |
| Brandon Anderson | pull:Action Network |
| Brandon Kravitz | youtube |
| Daniel Jeremiah & Bucky Brooks | pull:ESPN NFL |
| Evan Abrams | youtube |
| Kendra Middleton | youtube |
| Lock & Cash | youtube |
| Matt Perrault | youtube |
| Mike Maher | pull:BettingPros |
| Pat Fitzmaurice | youtube |
| Ross Tucker | youtube |
| Sean Koerner | pull:Action Network |
| Sharp or Square (hosts) | youtube |
| Simon Hunter | youtube |
| Steve Fezzik | youtube |
| Stuckey | pull:Action Network, youtube |
| Warren Sharp | ❌ not found |
| Doug Kezirian | ❌ not found |
| Collin Wilson | ❌ not found |
| Chad Millman | ❌ not found |
| Jason Radowitz | ❌ not found |
| Even Money (hosts) | ❌ not found |
| Rich Hribar | ❌ not found |
| Ben Solak | ❌ not found |
| Scott Bogman | ❌ not found |
| Chris Welsh | ❌ not found |
| Seth Woolcock | ❌ not found |
| Joe Madden | ❌ not found |
| John Ewing | ❌ not found |
| Ed Feng | ❌ not found |
| Sal Vetri | ❌ not found |
| Cody Brown | ❌ not found |
| Joe Holka | ❌ not found |
| The Prop Dealer | ❌ not found |
| The Prop Guru | ❌ not found |
| Marc Gartenberg | ❌ not found |
