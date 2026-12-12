# Final Gate Check — 2026 Week 9 — Friday run

Run Fri Nov 6, 8:10 PM PT · games to play: 14 · BKR capture date: None

## Verdict: **RED** — 9 required failure(s), 9 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **L1 Bookmaker capture (SGP props + game lines)** — missing: (no file)  
  Fix: Recapture BKR via Claude in Chrome (runbook §2), parse with bookmaker-sgp-dump-parse.mjs.
- ❌ **L2 BKR game-lines file for the synthesis queue** — (no BKR capture)  
  Fix: Write bookmaker-gamelines-<date>-week<N>.raw.txt from the capture (format: "AWY@HOM AWY +x odds | HOM -x odds | oT | uT | ML ...").
- ❌ **L5 Betting splits (Action Network)** — 0 games, no capture time  
  Fix: Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json.
- ❌ **E2 Grok X-thread extraction (every week)** — 0 CSV in data/vault-seed/manual/grok-week09-threads  
  Fix: Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace.
- ❌ **E6 Podcast intel (audio transcripts + promoted picks)** — transcripts processed=0; promoted episodes=0, picks=0; YouTube picks file=yes  
  Fix: Run the podcast transcript pipeline / promotion; YouTube picks (E1) count toward this.
- ❌ **E7 Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...)** — 0 article signals  
  Fix: Refresh article ingest, then NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 9
- ❌ **E8 Twitter/X bookmark intel (text)** — 0 bookmark signals  
  Fix: node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull.
- ❌ **E9 Twitter media queue (videos / images / threads)** — missing: data/twitter/w09-media-extraction-queue.json  
  Fix: Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet.
- ❌ **S1 Sides synthesis queue** — missing: scratch/w09-game-synthesis-queue-sides.json  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 9 --pass sides --date <bkr date> (rebuild LAST, after every input above).


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 15 games, 14 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w09: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ✅ PASS | status=PASS, roster age 0.5h, blocking=0 |  |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ❌ FAIL | missing: (no file) | Recapture BKR via Claude in Chrome (runbook §2), parse with bookmaker-sgp-dump-parse.mjs. |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ❌ FAIL | (no BKR capture) | Write bookmaker-gamelines-<date>-week<N>.raw.txt from the capture (format: "AWY@HOM AWY +x odds / HOM -x odds / oT / uT / ML ..."). |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w09.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ✅ PASS | data/generated/master-intel/w09-pull.json — 0.1h old (limit 30h); pulled_at=2026-11-07T04:04:39.828Z, signals=0, expert=0 |  |
| L5 | Betting splits (Action Network) | REQUIRED | ❌ FAIL | 0 games, no capture time | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | ADVISORY | ⚠️ WARN | none; rows=0; age=Noneh | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ⚠️ WARN | data/generated/props/dk-predictions-2026-10-17-titans-at-colts.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ✅ PASS | data/prediction-markets/cross-market-coherence-latest.json — 2.1h old (limit 36h) |  |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-09-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 2.2h old (limit 24h) |  |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026/projected-starters-2026-11-07.json — 2.2h old (limit 30h) |  |
| I3 | Weather / venue | ADVISORY | ❌ FAIL | missing: data/research-intel/review/2026-w09-weather-venue.json | Refresh forecasts (built-in browser workaround). |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 0.1h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w09.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (2h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ✅ PASS | reports/intel/w09-model/fair-lines-w09.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w09.json: 85 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ❌ FAIL | 0 CSV in data/vault-seed/manual/grok-week09-threads | Paste data/research-intel/grok-thread-prompt-latest.md into Grok → save CSV there → node scripts/load-external-intel-picks.mjs --dry-run, then --replace. |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w09.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ⚠️ WARN | reports/intel/expert-narratives-2026-w09.md | Written during the stage run (step 6). |
| E5 | Article feed health | ADVISORY | ✅ PASS | all feeds available | Cover failed feeds by browser pulls. |
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ❌ FAIL | transcripts processed=0; promoted episodes=0, picks=0; YouTube picks file=yes | Run the podcast transcript pipeline / promotion; YouTube picks (E1) count toward this. |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ❌ FAIL | 0 article signals | Refresh article ingest, then NODE_USE_ENV_PROXY=1 node scripts/master-intel/pull.mjs --week 9 |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ❌ FAIL | 0 bookmark signals | node scripts/twitter-bookmarks-cron.js (bookmark sync), then re-pull. |
| E9 | Twitter media queue (videos / images / threads) | REQUIRED | ❌ FAIL | missing: data/twitter/w09-media-extraction-queue.json | Build the week queue from data/research-intel/twitter-video-queue.json + the Grok thread packet. |
| E10 | Preferred-expert final cards (coverage) | ADVISORY | ⚠️ WARN | roster status=confirmed; 14/37 experts with a Week 9 card found; missing: Sean Koerner, Stuckey, Doug Kezirian, Collin Wilson, Evan Abrams, Mike Maher, Jason Radowitz, Even Money (hosts), Ben Solak, Chris Welsh, Seth Woolcock, Joe Madden, Daniel Jeremiah & Bucky Brooks, Adam Burke, John Ewing, Ed Feng, Sal Vetri, Cody Brown, Joe Holka, Lock & Cash, The Prop Dealer, The Prop Guru, Marc Gartenberg | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ❌ FAIL | missing: scratch/w09-game-synthesis-queue-sides.json | python3 scripts/intel/build-game-synthesis-queue.py --week 9 --pass sides --date <bkr date> (rebuild LAST, after every input above). |
| S2 | Props synthesis queue | ADVISORY | ⚠️ WARN | missing: scratch/w09-game-synthesis-queue-props.json | python3 scripts/intel/build-game-synthesis-queue.py --week 9 --pass props --date <bkr date> (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ✅ PASS | Trades, QB changes, pulled markets, late news checked by live search and reflected in packets/narratives — CLE Sanders starts; SEA Lock (Darnold OUT); ARI Minshew; MIN Wentz; Friday OUT list in packet notes — Claude (web-checked) 2026-11-06 20:30 PT |  |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ✅ PASS | Every starting QB confirmed (team sites / insiders) — Claude (web-checked) 2026-11-06 20:30 PT |  |
| M-final_injury_reports_checked | final injury reports checked | ADVISORY | ⚠️ WARN | Friday's official designations (Out/Doubtful/Questionable) checked for every game | Set "done": true (+ "by", "at") in data/generated/master-intel/w09-gate-manual.json when confirmed. |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w09-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 9

| Expert | Card found in |
|---|---|
| Andrew Erickson | youtube |
| Brandon Anderson | youtube |
| Brandon Kravitz | youtube |
| Chad Millman | youtube |
| Kendra Middleton | youtube |
| Matt Perrault | youtube |
| Pat Fitzmaurice | youtube |
| Rich Hribar | youtube |
| Ross Tucker | youtube |
| Scott Bogman | youtube |
| Sharp or Square (hosts) | youtube |
| Simon Hunter | youtube |
| Steve Fezzik | youtube |
| Warren Sharp | youtube |
| Sean Koerner | ❌ not found |
| Stuckey | ❌ not found |
| Doug Kezirian | ❌ not found |
| Collin Wilson | ❌ not found |
| Evan Abrams | ❌ not found |
| Mike Maher | ❌ not found |
| Jason Radowitz | ❌ not found |
| Even Money (hosts) | ❌ not found |
| Ben Solak | ❌ not found |
| Chris Welsh | ❌ not found |
| Seth Woolcock | ❌ not found |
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

## Preflight freshness table (`weekly-synthesis-preflight.mjs`)

```
Weekly synthesis preflight — 2026 Week 9 — 2026-11-07T04:10:54.913Z
WEEK_START=2026-11-03T04:00:00.000Z  WEEK_END=2026-11-10T04:00:00.000Z  (use in SQL kickoff/captured filters)
 ok   Player availability               2h  1170 events  [data/player-availability/latest.json]
 ok   Projected starters                2h    [data/projected-starters/2026/projected-starters-2026-11-07.json]
 ok   Roster map                       13h  842 players  [data/nfl-rosters/roster-map-latest.json]
 ok   ESPN rosters 2026 (full)          1h  2566 players, 32 teams  [data/nfl-rosters/espn-full-rosters-latest.json]
 ok   ROSTER VET (gate)                     ROSTER VET: PASS - 0 blocking issue(s); player legs resolved: card 0, digest 0; ESPN rosters 2026-11-07T03:39Z (0.5h old, 2566 players)  [python: python3]  -> details: data/generated/master-intel/w09-roster-vet.json
 ok   Secondary matchups                0h  week 9  [data/secondary-matchups/latest.json]
STALE Usage trends (season)            82h  through wk 8  [data/generated/player-usage-trends-2026.json]
 ok   ESPN box scores                       125 files (expect ~128)
 ok   Prediction markets                2h  5518 contracts  [data/prediction-markets/latest.json]
 ok   Cross-market coherence            2h    [data/prediction-markets/cross-market-coherence-latest.json]
 ok   SuperContest lines                7h  15 compared game(s)  [data/supercontest/live-market-comparison.json]
STALE BKR current lines            missing  ? games  [data/generated/props/bookmaker-live-week-current-missing]
 ok   Alpha packet                      2h    [data/alpha/alpha-packet-2026.json]
STALE Expert dossiers                 171h    [data/expert-dossiers/steve-fezzik.json]
STALE Host citations                  171h    [data/generated/host-citations-latest.json]
 ok   Player-props intel                2h    [docs/player-props-intel/player-props-intel-latest.md]
STALE Promoted podcast intelligence      0h  0 promoted episode(s), 0 pick(s), 0 analysis note(s)  [data/generated/master-intel/w09-pull.json]
 ok   Team DVOA / power                 0h    [data/generated/team-profiles/team-power-ratings-2026.json]
STALE Prop boards Week9                     0 board file(s)
STALE Futures ledger                  388h    [data/futures-imports/andy-portfolio-ledger-2026.json]
STALE BEO futures board (import)      169h    [data/futures-imports/betonline-2026-10-30.json]
STALE BKR futures board (import)      718h    [data/futures-imports/bookmaker-2026-10-07.json]
STALE Promotions                      220h    [data/sportsbooks/promotions-2026.json]
STALE Gemini API billing (LLM)              FAILED (fetch failed)

11 stale of 24. Supabase feeds (odds, injuries, intel notes, expert picks) are checked separately via SQL.
```
