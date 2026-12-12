# Final Gate Check — 2026 Week 9 — Saturday run

Run Sat Nov 7, 6:48 PM PT · games to play: 14 · BKR capture date: 2026-11-07

## Verdict: **RED** — 1 required failure(s), 6 advisory warning(s)

Do NOT start the synthesis/report run. Fix the ❌ REQUIRED rows below (top first), then re-run this check.

### Blocking items

- ❌ **S2 Props synthesis queue** — scratch/w09-game-synthesis-queue-props.json: 14 packets; missing={"NYG@PHI": ["betonline player-prop board thin/missing (38 rows)"], "DET@MIA": ["betonline player-prop board thin/missing (94 rows)"], "NYJ@KC": ["betonline player-prop board thin/missing (38 rows)"], "CLE@NO": ["betonline player-prop board thin/missing (84 rows)"], "LAR@WAS": ["betonline player-pro  
  Fix: python3 scripts/intel/build-game-synthesis-queue.py --week 9 --pass props --date 2026-11-07 (rebuild LAST, after every input above).


## Analysis layer

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| A1 | Week slate confirmed | REQUIRED | ✅ PASS | 15 games, 14 still to play; operator_confirmed=True |  |
| A2 | Team dossiers | REQUIRED | ✅ PASS | data/generated/team-dossiers/2026-w09: 35 team files |  |
| A3 | Roster gate (ESPN 2026, strict) | REQUIRED | ✅ PASS | status=PASS, roster age 23.1h, blocking=0 |  |

## Lines & markets

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| L1 | Bookmaker capture (SGP props + game lines) | REQUIRED | ✅ PASS | data/generated/props/bookmaker-live-2026-11-07-week9.json — 5.7h old (limit 8h); games=14 (need 14) |  |
| L2 | BKR game-lines file for the synthesis queue | REQUIRED | ✅ PASS | data/generated/props/bookmaker-gamelines-2026-11-07-week9.raw.txt |  |
| L3 | Action Network openers (line-move baseline) | REQUIRED | ✅ PASS | data/odds/actionnetwork-openers-2026-w09.json |  |
| L4 | Master Intel pull (signals, expert picks, articles, splits) | REQUIRED | ✅ PASS | data/generated/master-intel/w09-pull.json — 5.4h old (limit 10h); pulled_at=2026-11-07T21:24:36.152Z, signals=218, expert=23 |  |
| L5 | Betting splits (Action Network) | REQUIRED | ✅ PASS | 15 games, newest capture 2026-11-07T20:51:51+00:00 (6.0h; limit 8h) |  |
| L6 | BetOnline player props (prop stacks, props pass) | REQUIRED | ✅ PASS | data/generated/props/betonline-live-2026-11-08-week9.json; rows=1190; age=0.1h | npm run props:bol:cron (BEO posts Sunday props ~Sat afternoon). |
| L7 | DraftKings Predictions props | ADVISORY | ⚠️ WARN | data/generated/props/dk-predictions-2026-10-17-titans-at-colts.json | npm run props:dkp:launch (log in) → npm run props:dkp:cron → npm run props:dkp:defense |
| L8 | Prediction markets + coherence | ADVISORY | ⚠️ WARN | data/prediction-markets/cross-market-coherence-latest.json — 24.8h old (limit 14h) | Friday/Saturday cadence. |
| L9 | SuperContest contest lines | REQUIRED | ✅ PASS | data/supercontest/week-09-lines.json |  |

## Rosters & injuries

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| I1 | Player availability / injury report | REQUIRED | ✅ PASS | data/player-availability/latest.json — 3.3h old (limit 10h) |  |
| I2 | Projected starters | REQUIRED | ✅ PASS | data/projected-starters/2026/projected-starters-2026-11-08.json — 0.3h old (limit 14h) |  |
| I3 | Weather / venue | REQUIRED | ✅ PASS | data/research-intel/review/2026-w09-weather-venue.json — 0.3h old (limit 24h) |  |

## Analytics

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| Q1 | Team power ratings / SRS (fair lines) | REQUIRED | ✅ PASS | data/generated/team-profiles/team-power-ratings-2026.json — 22.8h old (limit 192h) |  |
| Q2 | Secondary matchup vulnerability | REQUIRED | ✅ PASS | data/secondary-matchups/secondary-matchup-vulnerability-2026-w09.json |  |
| Q3 | FTN Stats IQ weekly context | REQUIRED | ✅ PASS | data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (25h) | FTN refresh (weekly only). |
| Q4 | Fair-line model + simulator inputs | ADVISORY | ✅ PASS | reports/intel/w09-model/fair-lines-w09.json | Re-run fair_lines.py on current lines (stage run does this). |

## Expert & media intel

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| E1 | YouTube / podcast picks (Gemini, cleaned) | REQUIRED | ✅ PASS | data/podcasts/youtube-extracted-picks-2026-w09.json: 85 picks |  |
| E2 | Grok X-thread extraction (every week) | REQUIRED | ✅ PASS | 1 CSV in data/vault-seed/manual/grok-week09-threads (latest grok-twitter-picks-2026-11-07.csv) |  |
| E3 | BettingPros article intel | ADVISORY | ⚠️ WARN | reports/intel/bettingpros-articles-2026-w09.md | Read the week's BettingPros NFL articles (Claude in Chrome). |
| E4 | Per-expert narrative summaries | ADVISORY | ✅ PASS | reports/intel/expert-narratives-2026-w09.md | Written during the stage run (step 6). |
| E5 | Article feed health | ADVISORY | ⚠️ WARN | Gemini Audio Diarization: Gemini file upload (start) failed: {
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://ai.studio/projects to manage your project and billing. Learn more at https://ai.google.dev/gemini-api/docs/billing#prepay. ",
    "status": "RESOURCE_EXHAUSTED"
  }
}
 | Cover failed feeds by browser pulls. |
| E6 | Podcast intel (audio transcripts + promoted picks) | REQUIRED | ✅ PASS | transcripts processed=11; promoted episodes=0, picks=0; YouTube picks file=yes |  |
| E7 | Article intel (VSiN, ESPN, Action Network, BettingPros, PFT, Walter...) | REQUIRED | ✅ PASS | 166 article signals; sources={'BettingPros': 50, 'Action Network': 23, 'ESPN NFL': 29, 'VSiN': 47, 'Sharp Football': 2, 'Pro Football Talk': 15}; newest 2026-11-07T20:33:17.412182+00:00 (6.3h) |  |
| E8 | Twitter/X bookmark intel (text) | REQUIRED | ✅ PASS | 52 bookmark signals; newest 2026-11-07T21:24:34.310975+00:00 (5.4h) |  |
| E9 | Twitter media queue (videos / images / threads) processed | REQUIRED | ✅ PASS | data/twitter/w09-media-extraction-queue.json: 0 Sunday-slate items still pending ({}) |  |
| E10 | Preferred-expert final cards (coverage) | REQUIRED | ✅ PASS | roster status=confirmed; 37/37 experts with a Week 9 card found; missing: none |  |

## Synthesis queues

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| S1 | Sides synthesis queue | REQUIRED | ✅ PASS | scratch/w09-game-synthesis-queue-sides.json: 14 packets; missing=none |  |
| S2 | Props synthesis queue | REQUIRED | ❌ FAIL | scratch/w09-game-synthesis-queue-props.json: 14 packets; missing={"NYG@PHI": ["betonline player-prop board thin/missing (38 rows)"], "DET@MIA": ["betonline player-prop board thin/missing (94 rows)"], "NYJ@KC": ["betonline player-prop board thin/missing (38 rows)"], "CLE@NO": ["betonline player-prop board thin/missing (84 rows)"], "LAR@WAS": ["betonline player-pro | python3 scripts/intel/build-game-synthesis-queue.py --week 9 --pass props --date 2026-11-07 (rebuild LAST, after every input above). |

## Manual confirmations

| # | Check | Level | Status | Detail | Fix |
|---|---|---|---|---|---|
| M-news_flags_resolved | news flags resolved | REQUIRED | ✅ PASS | Trades, QB changes, pulled markets, late news checked by live search and reflected in packets/narratives — CLE Sanders starts; SEA Lock (Darnold OUT); ARI Minshew; MIN Wentz; Friday OUT list in packet notes — Claude (web-checked) 2026-11-06 20:30 PT |  |
| M-qb_status_confirmed | qb status confirmed | REQUIRED | ✅ PASS | Every starting QB confirmed (team sites / insiders); corrected Sat 11/07 18:45 PT: PHI starts Joe Milton III (McKee benched Wed) — Claude (web-checked) 2026-11-07 18:45 PT |  |
| M-final_injury_reports_checked | final injury reports checked | REQUIRED | ✅ PASS | Friday's official designations (Out/Doubtful/Questionable) checked for every game — Claude (availability file + web-checked QB news) 2026-11-07 18:50 PT |  |
| M-supercontest_report_reviewed | supercontest report reviewed | ADVISORY | ⚠️ WARN | Andy has the Friday SC Intel report (the official five is NOT a prerequisite for either report) | Set "done": true (+ "by", "at") in data/generated/master-intel/w09-gate-manual.json when confirmed. |
| M-experts_no_card | experts no card | ADVISORY | ⚠️ WARN | Checked Sat 11/07 ~6:50 PM PT: Grok X search of each account + web search; no Week 9 card found (John Ewing posted only a trend/public-money note). Action Network PRO pages need Andy login and were not checked. Cody Brown and The Prop Guru cards found and recorded in data/intel/extracted/2026-w09-chrome-article-picks.json. | Set "done": true (+ "by", "at") in data/generated/master-intel/w09-gate-manual.json when confirmed. |

## Preferred-expert cards — Week 9

| Expert | Card found in |
|---|---|
| Adam Burke | pull:VSiN |
| Andrew Erickson | expert-narratives-2026-w09.md, pull:BettingPros, youtube |
| Ben Solak | pull:ESPN NFL |
| Brandon Anderson | expert-narratives-2026-w09.md, pull:Action Network, youtube |
| Brandon Kravitz | expert-narratives-2026-w09.md, youtube |
| Chad Millman | expert-narratives-2026-w09.md, youtube |
| Chris Welsh | 2026-w09-chrome-article-picks.json |
| Cody Brown | 2026-w09-chrome-article-picks.json |
| Collin Wilson | 2026-w09-chrome-article-picks.json |
| Daniel Jeremiah & Bucky Brooks | 2026-w09-chrome-article-picks.json |
| Doug Kezirian | 2026-w09-chrome-article-picks.json |
| Ed Feng | 2026-w09-chrome-article-picks.json |
| Evan Abrams | 2026-w09-chrome-article-picks.json, 2026-w09-primer-intel.json |
| Even Money (hosts) | expert-narratives-2026-w09.md, pull:expert |
| Jason Radowitz | pull:BettingPros |
| Joe Holka | 2026-w09-chrome-article-picks.json |
| Joe Madden | 2026-w09-chrome-article-picks.json |
| John Ewing | 2026-w09-chrome-article-picks.json |
| Kendra Middleton | expert-narratives-2026-w09.md, youtube |
| Lock & Cash | expert-narratives-2026-w09.md, grok, pull:Twitter/X Bookmarks (Antigravity video), pull:Twitter/X Bookmarks (Grok thread capture), pull:Twitter/X Bookmarks (Personal) |
| Marc Gartenberg | pull:Twitter/X Bookmarks (Personal) |
| Matt Perrault | expert-narratives-2026-w09.md, youtube |
| Mike Maher | 2026-w09-chrome-article-picks.json |
| Pat Fitzmaurice | expert-narratives-2026-w09.md, youtube |
| Rich Hribar | expert-narratives-2026-w09.md, youtube |
| Ross Tucker | expert-narratives-2026-w09.md, youtube |
| Sal Vetri | expert-narratives-2026-w09.md, grok, pull:Twitter/X Bookmarks (Personal) |
| Scott Bogman | expert-narratives-2026-w09.md, youtube |
| Sean Koerner | pull:Action Network |
| Seth Woolcock | 2026-w09-chrome-article-picks.json |
| Sharp or Square (hosts) | expert-narratives-2026-w09.md, youtube |
| Simon Hunter | expert-narratives-2026-w09.md, youtube |
| Steve Fezzik | expert-narratives-2026-w09.md, youtube |
| Stuckey | pull:Action Network |
| The Prop Dealer | pull:Twitter/X Bookmarks (Personal), pull:Twitter/X Bookmarks (Personal) (linked article) |
| The Prop Guru | 2026-w09-chrome-article-picks.json |
| Warren Sharp | expert-narratives-2026-w09.md, pull:Sharp Football, pull:Twitter/X Bookmarks (Antigravity video), youtube |

## Twitter media queue (Sunday-slate items)

| Kind | Author | Status | Tweet | Method |
|---|---|---|---|---|
| video | VSiNLive | done | https://x.com/VSiNLive/status/2117387616706314244 | Antigravity video pass |
| linked_youtube | SharpFootball | done | https://x.com/SharpFootball/status/2117385076467990540 | Antigravity YouTube pass |
| video | lockandcash | done | https://x.com/lockandcash/status/2117711684538118632 | Grok thread extraction (reads the tweet video + linked podcast) -> CSV |
| image_or_chart | salbets_ | done | https://x.com/salbets_/status/2117979949340479574 | Grok thread extraction (thread + image) -> CSV -> load-external-intel- |
| image_or_chart | RotoWireNFL | done | https://x.com/RotoWireNFL/status/2117434548048773177 | Grok thread extraction (tweet + image) -> CSV -> load-external-intel-p |
| thread_text | CoversJLo | done | https://x.com/CoversJLo/status/2117314535422091606 | Grok thread extraction (thread) -> CSV -> load-external-intel-picks.mj |
| image_or_chart | Fantasy4Casts | done | https://x.com/Fantasy4Casts/status/2117789265866166386 | Grok thread extraction (tweet + image) -> CSV -> load-external-intel-p |
| thread_text | johnewing | done | https://x.com/johnewing/status/2117783894070317421 | Grok thread extraction (tweet) -> CSV -> load-external-intel-picks.mjs |
| thread_text | walterfootball | done | https://x.com/walterfootball/status/2117702321073438886 | Grok thread extraction (tweet) -> CSV -> load-external-intel-picks.mjs |
