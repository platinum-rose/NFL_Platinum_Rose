# Final Gate Check — 2026 Week 15 — Friday run

Run Fri Dec 18, 3:37 PM PT · games to play: 15 · BKR capture date: 2026-12-17

## Verdict: **RED** — 5 required failure(s), 11 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **A3 Roster gate (ESPN 2026, strict)** — status=BLOCK, roster age 0.0h, blocking=1  
  Fix: python3 scripts/nfl-rosters/roster_vet.py --week 15 --date <date> --fetch --strict; fix names in source files.
- ❌ **E2 Grok X-thread extraction (every week)** — 0 CSV in data/vault-seed/manual/grok-week15-threads  
  Fix: Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace.
- ❌ **S1 Sides synthesis queue** — missing: scratch/w15-game-synthesis-queue-sides.json  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 15 --pass sides --date 2026-12-17 (rebuild LAST, after every input above).
- ❌ **M-news_flags_resolved news flags resolved** — Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w15-gate-manual.json when confirmed.
- ❌ **M-qb_status_confirmed qb status confirmed** — Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources.  
  Fix: Set "done": true (+ "by", "at") in data/generated/master-intel/w15-gate-manual.json when confirmed.


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 16 games, 15 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w15: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ❌ FAIL | status=BLOCK, roster age 0.0h, blocking=1 | python3 scripts/nfl-rosters/roster_vet.py --week 15 --date <date> --fetch --strict; fix names in source files. |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ✅ PASS | data/generated/props\bookmaker-live-2026-12-17-week15.json — 29.4h old (limit 30h); games=16 (need 15) |  |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-12-17-week15.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w15.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ✅ PASS | data/generated/master-intel/w15-pull.json — 0.0h old (limit 30h); pulled_at=2026-12-18T23:35:45.903Z, signals=149, expert=0 |  |
| L5 | Betting splits (Action Network, context only) | ADVISORY | ⚠️ WARN | 16 games, newest capture 2026-12-17T05:19:33.029+00:00 (42.3h; limit 30h) | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | ADVISORY | ✅ PASS | data/generated/props\betonline-live-2026-12-18-week15.json; rows=676; age=2.4h | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ✅ PASS | data/generated/props\draftkings-predictions-live-2026-12-18-week15.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ✅ PASS | data/prediction-markets/cross-market-coherence-latest.json — 0.6h old (limit 36h) |  |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-15-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 0.1h old (limit 24h) |  |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026\projected-starters-2026-12-18.json — 0.6h old (limit 30h) |  |
| I3 | Weather / venue | ADVISORY | ❌ FAIL | missing: data/research-intel/review/2026-w15-weather-venue.json | Refresh forecasts (built-in browser workaround). |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 77.4h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w15.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (29h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ⚠️ WARN | reports/intel/w15-model/fair-lines-w15.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w15.json: 72 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ❌ FAIL | 0 CSV in data/vault-seed/manual/grok-week15-threads | Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace. |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w15.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ⚠️ WARN | reports/intel/expert-narratives-2026-w15.md | Written during the stage run (step 6). |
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
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ✅ PASS | 149 article signals; sources={'BettingPros': 23, 'Action Network': 25, 'ESPN NFL': 27, 'Sharp Football': 2, 'VSiN': 53, 'Pro Football Talk': 16, 'Walter Football': 3}; newest 2026-12-18T23:33:20.894486+00:00 (0.1h) |  |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ✅ PASS | local reviewed digest: data/intel/articles/2026-w15/bookmark-text-intelligence-digest.md (0.0h) |  |
| E9 | Twitter media queue (videos / images / threads) processed | ADVISORY | ⚠️ WARN | data/twitter/w15-media-extraction-queue.json: 1 Sunday-slate items still pending ({'video': 1}) | Process each item (video transcription, Grok threads, image capture) or mark it skipped with a reason. |
| E10 | Preferred-expert final cards (coverage) | ADVISORY | ⚠️ WARN | roster status=confirmed; 25/37 experts with a Week 15 card found; missing: Collin Wilson, Jason Radowitz, Even Money (hosts), Scott Bogman, Kendra Middleton, Chris Welsh, Joe Madden, John Ewing, Ed Feng, Joe Holka, Lock & Cash, Marc Gartenberg | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ❌ FAIL | missing: scratch/w15-game-synthesis-queue-sides.json | python3 scripts/intel/build-game-synthesis-queue.py --week 15 --pass sides --date 2026-12-17 (rebuild LAST, after every input above). |
| S2 | Props synthesis queue | ADVISORY | ⚠️ WARN | missing: scratch/w15-game-synthesis-queue-props.json | python3 scripts/intel/build-game-synthesis-queue.py --week 15 --pass props --date 2026-12-17 (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ❌ FAIL | Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives. | Set "done": true (+ "by", "at") in data/generated/master-intel/w15-gate-manual.json when confirmed. |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ❌ FAIL | Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources. | Set "done": true (+ "by", "at") in data/generated/master-intel/w15-gate-manual.json when confirmed. |
| M-final_injury_reports_checked | final injury reports checked | ADVISORY | ⚠️ WARN | Friday's official designations (Out/Doubtful/Questionable) checked for every game | Set "done": true (+ "by", "at") in data/generated/master-intel/w15-gate-manual.json when confirmed. |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w15-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 15

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | pull:BettingPros, youtube |
| Ben Solak | pull:ESPN NFL |
| Brandon Anderson | pull:Action Network |
| Brandon Kravitz | an-expert-picks-2026-week15.json |
| Chad Millman | youtube |
| Cody Brown | bookmark-text-intelligence-digest.md |
| Daniel Jeremiah & Bucky Brooks | pull:ESPN NFL |
| Doug Kezirian | an-expert-picks-2026-week15.json |
| Evan Abrams | 2026-w15-primer-intel.json, pull:Action Network |
| Matt Perrault | youtube |
| Mike Maher | pull:BettingPros |
| Pat Fitzmaurice | youtube |
| Rich Hribar | bookmark-text-intelligence-digest.md |
| Ross Tucker | youtube |
| Sal Vetri | bookmark-text-intelligence-digest.md |
| Sean Koerner | an-expert-picks-2026-week15.json, pull:Action Network, youtube |
| Seth Woolcock | youtube |
| Sharp or Square (hosts) | youtube |
| Simon Hunter | youtube |
| Steve Fezzik | youtube |
| Stuckey | an-expert-picks-2026-week15.json |
| The Prop Dealer | bookmark-text-intelligence-digest.md |
| The Prop Guru | bookmark-text-intelligence-digest.md |
| Warren Sharp | bookmark-text-intelligence-digest.md, pull:Sharp Football |
| Collin Wilson | ❌ not found |
| Jason Radowitz | ❌ not found |
| Even Money (hosts) | ❌ not found |
| Scott Bogman | ❌ not found |
| Kendra Middleton | ❌ not found |
| Chris Welsh | ❌ not found |
| Joe Madden | ❌ not found |
| John Ewing | ❌ not found |
| Ed Feng | ❌ not found |
| Joe Holka | ❌ not found |
| Lock & Cash | ❌ not found |
| Marc Gartenberg | ❌ not found |

## Twitter media queue (Sunday-slate items)

| Kind | Author | Status | Tweet | Method |
|---|---|---|---|---|

## Preflight freshness table (`weekly-synthesis-preflight.mjs`)

```
Weekly synthesis preflight â€” 2026 Week 15 â€” 2026-12-18T23:37:18.980Z
WEEK_START=2026-12-15T04:00:00.000Z  WEEK_END=2026-12-22T04:00:00.000Z  (use in SQL kickoff/captured filters)
 ok   Player availability               0h  1226 events  [data/player-availability/latest.json]
 ok   Projected starters                1h    [data/projected-starters/2026/projected-starters-2026-12-18.json]
 ok   Roster map                        1h  832 players  [data/nfl-rosters/roster-map-latest.json]
 ok   ESPN rosters 2026 (full)          0h  2600 players, 32 teams  [data/nfl-rosters/espn-full-rosters-latest.json]
 ok   ROSTER VET (gate)                     ROSTER VET: PASS - 0 blocking issue(s); player legs resolved: card 0, digest 0; ESPN rosters 2026-12-18T23:34Z (0.0h old, 2600 players)  [python: python3]  -> details: data/generated/master-intel/w15-roster-vet.json
 ok   Secondary matchups                1h  week 15  [data/secondary-matchups/latest.json]
STALE Usage trends (season)            78h  through wk 14  [data/generated/player-usage-trends-2026.json]
 ok   ESPN box scores                       212 files (expect ~224)
 ok   Prediction markets                1h  4672 contracts  [data/prediction-markets/latest.json]
 ok   Cross-market coherence            1h    [data/prediction-markets/cross-market-coherence-latest.json]
 ok   SuperContest lines                4h  16 compared game(s)  [data/supercontest/live-market-comparison.json]
 ok   BKR current lines                29h  captured 2026-12-17T18:11:14.011Z; ? games  [data/generated/props/bookmaker-live-2026-12-17-week15.json]
 ok   Alpha packet                      1h    [data/alpha/alpha-packet-2026.json]
STALE Expert dossiers                1175h    [data/expert-dossiers/steve-fezzik.json]
STALE Host citations                 1175h    [data/generated/host-citations-latest.json]
 ok   Player-props intel                0h    [docs/player-props-intel/player-props-intel-latest.md]
STALE Promoted podcast intelligence      0h  0 promoted episode(s), 0 pick(s), 0 analysis note(s)  [data/generated/master-intel/w15-pull.json]
 ok   Team DVOA / power                77h    [data/generated/team-profiles/team-power-ratings-2026.json]
STALE Prop boards Week15                    0 board file(s)
STALE Futures ledger                  216h    [data/futures-imports/andy-portfolio-ledger-2026.json]
 ok   BEO futures board (import)       77h    [data/futures-imports/betonline-2026-12-15.json]
STALE BKR futures board (import)     1721h    [data/futures-imports/bookmaker-2026-10-07.json]
STALE Promotions                     1224h    [data/sportsbooks/promotions-2026.json]
STALE Gemini API billing (LLM)              FAILED (Prepayment credits depleted)

9 stale of 24. Supabase feeds (odds, injuries, intel notes, expert picks) are checked separately via SQL.
```
