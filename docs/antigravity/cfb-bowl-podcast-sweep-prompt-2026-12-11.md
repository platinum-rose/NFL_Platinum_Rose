# Antigravity prompt — CFB bowl podcast + article sweep (Bowl Mania 2026)

```text
Resume in E:\dev\projects\NFL_Dashboard.

Read first:
- docs/antigravity/CANONICAL_EXTRACTION_PIPELINE.md
- reports/cfb-bowls/STATE-bowl-mania-2026.md (current card, game numbers 1-47, lock times)
- reports/cfb-bowls/bowl-mania-2026-intel-articles-20261211.md (what is already known)
- data/podcasts/m6-diarized-all/manifest.json (do not reprocess episodes already in it)

Goal:
$0 sweep of college football bowl/CFP betting podcasts and articles published since Sun 12/6/2026 (Selection Sunday), to find
intel for ESPN Bowl Mania 2026 (47 games: 40 bowls + 7 CFP rows). This is a CFB lane: keep it separate from the NFL
recommendation datasets.

Sources, in priority order:
1. Big Bets On Campus (Action Network; Stuckey, Collin Wilson, Brett McMurphy, Michael Calabrese, Josh "Duck" Nunn):
   every episode since 12/6/2026 — bowl previews, CFP previews, opt-out/portal talk, "bowl confidence" or pick'em segments.
   Feeds: Acast (shows.acast.com/big-bets-on-campus), Omny/iHeart, Apple Podcasts id1579379256, and the Big Bets On Campus
   YouTube channel (episodes often post there first).
2. Other free CFB betting podcasts with bowl episodes since 12/6: The College Football Experience (SGPN, Colby Dant),
   Sports Gambling Podcast bowl episodes, VSiN college football shows, Action Network YouTube bowl/CFP lives.
3. Articles: Action Network bowl/CFP picks and the 2026 Bowl News Tracker (Stuckey); BettingPros NCAAF articles
   (https://www.bettingpros.com/articles/sports/ncaaf/ — none on bowls as of 12/11 07:30 PT; pick up any posted since).

Processing:
- Transcribe locally with the existing free pipeline (Parakeet/M6 diarization). No paid transcription or paid model/API calls;
  if anything paid would be needed, report the exact need and stop for approval.
- For each source write scratch/{source_slug}_master_100percent_exhaustive.md with provenance (show, episode title, publish
  date, URL, timestamp of each segment, speaker).

Required output:
- reports/cfb-bowls/antigravity-cfb-intel-<YYYYMMDD>.md: one table keyed to Bowl Mania game numbers 1-47 (use the STATE file's
  numbering/matchups): game #, bowl, side discussed, classification (explicit pick / lean / fade / pass / prop-or-total only /
  market_context / injury-opt-out-portal-coaching news), speaker, source + timestamp, and a one-line paraphrase.
  Put NEWS items (opt-outs, portal entries, QB status, coaching changes, motivation) in a separate section at the top.
- Flag anything that contradicts the current card's pick (especially #11 Texas State QB Brad Jackson, #14 Washington QB Demond
  Williams, #2 Tulsa, #5 Alabama, #16 Air Force, #37 Missouri opt-outs, #6 Indiana QB Josh Hoover, #12 Miami (OH) QB).
- Update docs/antigravity/source-inventory-and-freshness-latest.md with processed/skipped sources.

Do not:
- change any card, confidence points or ESPN entry; promote anything to official picks;
- write to data/podcasts/actionable_betting_recommendations_2026.json, bankroll/portfolio/odds caches, ledgers or Supabase;
- quote more than a short phrase from any article or episode (paraphrase).

At closeout, report: processed sources, skipped sources and why, files written, games with new intel, items that contradict
the current card, gaps remaining, exact commands/tools used, and confirmation of no card/official-pick/bankroll/Supabase mutation.
Re-run this sweep before each lock window (12/14, 12/17, 12/20, 12/25, 12/28, 12/31).
```
