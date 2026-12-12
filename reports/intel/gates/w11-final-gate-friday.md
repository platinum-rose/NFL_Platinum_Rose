# Final Gate Check — 2026 Week 11 — Friday run

Run Fri Nov 20, 6:56 PM PT · games to play: 12 · BKR capture date: 2026-11-19

## Verdict: **PROVISIONAL** — 0 required failure(s), 12 advisory warning(s)

Friday provisional build authorized: unresolved QB/news items are listed below and must be rechecked before Sunday kickoff.


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 13 games, 12 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w11: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ✅ PASS | status=PASS, roster age 21.4h, blocking=0 |  |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ✅ PASS | data/generated/props\bookmaker-live-2026-11-19-week11.json — 29.9h old (limit 30h); games=13 (need 12) |  |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-11-19-week11.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w11.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ✅ PASS | data/generated/master-intel/w11-pull.json — 21.2h old (limit 30h); pulled_at=2026-11-20T05:44:24.062Z, signals=114, expert=16 |  |
| L5 | Betting splits (Action Network, context only) | ADVISORY | ⚠️ WARN | 13 games, newest capture 2026-11-18T02:45:11.518+00:00 (72.2h; limit 30h) | Re-pull AN splits (Claude in Chrome, api v2 scoreboard bookIds=15) into the pull json. |
| L6 | BetOnline player props (prop stacks, props pass) | ADVISORY | ⚠️ WARN | none; rows=0; age=Noneh | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ✅ PASS | data/generated/props\draftkings-predictions-feed-2026-11-19-week11.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ✅ PASS | data/prediction-markets/cross-market-coherence-latest.json — 3.9h old (limit 36h) |  |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-11-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 3.4h old (limit 24h) |  |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026\projected-starters-2026-11-20.json — 3.9h old (limit 30h) |  |
| I3 | Weather / venue | ADVISORY | ❌ FAIL | missing: data/research-intel/review/2026-w11-weather-venue.json | Refresh forecasts (built-in browser workaround). |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 80.8h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w11.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (4h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ✅ PASS | reports/intel/w11-model/fair-lines-w11.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w11.json: 38 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ✅ PASS | 1 CSV in data/vault-seed/manual/grok-week11-threads (latest grok-twitter-picks-2026-11-20.csv) |  |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w11.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ⚠️ WARN | reports/intel/expert-narratives-2026-w11.md | Written during the stage run (step 6). |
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
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ✅ PASS | transcripts processed=3; promoted episodes=0, picks=0; YouTube picks file=yes |  |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ✅ PASS | 114 article signals; sources={'ESPN NFL': 23, 'BettingPros': 9, 'Sharp Football': 1, 'VSiN': 37, 'Action Network': 28, 'Pro Football Talk': 13, 'Walter Football': 3}; newest 2026-11-20T01:33:13.774927+00:00 (25.4h) |  |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ✅ PASS | local reviewed digest: data/intel/articles/2026-w11/bookmark-text-intelligence-digest.md (15.7h) |  |
| E9 | Twitter media queue (videos / images / threads) processed | ADVISORY | ⚠️ WARN | data/twitter/w11-media-extraction-queue.json: 2 Sunday-slate items still pending ({'image_or_chart': 1, 'linked_article': 1}) | Process each item (video transcription, Grok threads, image capture) or mark it skipped with a reason. |
| E10 | Preferred-expert final cards (coverage) | ADVISORY | ⚠️ WARN | roster status=confirmed; 16/37 experts with a Week 11 card found; missing: Doug Kezirian, Collin Wilson, Jason Radowitz, Sharp or Square (hosts), Rich Hribar, Ben Solak, Scott Bogman, Kendra Middleton, Chris Welsh, Seth Woolcock, Brandon Kravitz, Joe Madden, Daniel Jeremiah & Bucky Brooks, John Ewing, Ed Feng, Cody Brown, Joe Holka, Lock & Cash, The Prop Dealer, The Prop Guru, Marc Gartenberg | Find each missing expert's card (article / podcast / YouTube / X) and ingest it, or list them under "experts_no_card": {"names": [...], "note": ...} in the gate-manual file after checking. |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ✅ PASS | scratch/w11-game-synthesis-queue-sides.json: 12 packets; missing=none |  |
| S2 | Props synthesis queue | ADVISORY | ✅ PASS | scratch/w11-game-synthesis-queue-props.json: 12 packets; missing={"MIA@BUF": ["bookmaker player-prop board thin/missing (48 rows)", "betonline player-prop board thin/missing (0 rows)"], "NO@CHI": ["betonline player-prop board thin/missing (0 rows)"], "TEN@DAL": ["bookmaker player-prop board thin/missing (48 rows)", "betonline player-prop board thin/missing (0 row |  |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ⚠️ WARN | Trades, QB changes, pulled markets and late news checked. RotoWire/Rotoworld are acceptable when current and source-attributed; record the sources and reflect material changes in packets/narratives. — Friday provisional release authorized; must recheck before kickoff. | Recheck the named issue against current sources before Sunday kickoff. |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ⚠️ WARN | Every starting QB checked against team/league reports or current, source-attributed RotoWire/Rotoworld. Do not clear on projection, rumor, conflicting reports or "trending" language; record sources. — Friday provisional release authorized; must recheck before kickoff. | Recheck the named issue against current sources before Sunday kickoff. |
| M-final_injury_reports_checked | final injury reports checked | ADVISORY | ⚠️ WARN | Friday's official designations (Out/Doubtful/Questionable) checked for every game | Set "done": true (+ "by", "at") in data/generated/master-intel/w11-gate-manual.json when confirmed. |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w11-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 11

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | pull:BettingPros |
| Brandon Anderson | pull:Action Network |
| Chad Millman | youtube |
| Evan Abrams | 2026-w11-primer-intel.json |
| Even Money (hosts) | pull:expert, youtube |
| Matt Perrault | youtube |
| Mike Maher | pull:BettingPros |
| Pat Fitzmaurice | youtube |
| Ross Tucker | pull:expert, youtube |
| Sal Vetri | grok |
| Sean Koerner | pull:Action Network |
| Simon Hunter | youtube |
| Steve Fezzik | pull:expert, youtube |
| Stuckey | pull:Action Network |
| Warren Sharp | pull:Sharp Football |
| Doug Kezirian | ❌ not found |
| Collin Wilson | ❌ not found |
| Jason Radowitz | ❌ not found |
| Sharp or Square (hosts) | ❌ not found |
| Rich Hribar | ❌ not found |
| Ben Solak | ❌ not found |
| Scott Bogman | ❌ not found |
| Kendra Middleton | ❌ not found |
| Chris Welsh | ❌ not found |
| Seth Woolcock | ❌ not found |
| Brandon Kravitz | ❌ not found |
| Joe Madden | ❌ not found |
| Daniel Jeremiah & Bucky Brooks | ❌ not found |
| John Ewing | ❌ not found |
| Ed Feng | ❌ not found |
| Cody Brown | ❌ not found |
| Joe Holka | ❌ not found |
| Lock & Cash | ❌ not found |
| The Prop Dealer | ❌ not found |
| The Prop Guru | ❌ not found |
| Marc Gartenberg | ❌ not found |

## Twitter media queue (Sunday-slate items)

| Kind | Author | Status | Tweet | Method |
|---|---|---|---|---|
