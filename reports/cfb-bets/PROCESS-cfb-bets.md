# CFB bets lane — repeatable process (per betting window)
1. Lines: `NODE_USE_ENV_PROXY=1 node scripts/pickem/cfb-bowl-line-monitor.mjs` (VM prefix; plain `node` on Windows). Writes the DK snapshot; ignore its Bowl Mania pivots (other lane).
2. Massey: read masseyratings.com/cf/fbs/games?dt=<YYYYMMDD> (firecrawl/browser text); write data/cfb-bets/massey-<YYYYMMDD>.json {espn_id:{home_margin,total}} (home minus away, Pred scores).
3. Fair table: `NODE_USE_ENV_PROXY=1 node scripts/cfb-bets/cfb-fair-lines.mjs --from <d1> --to <d2> --massey data/cfb-bets/massey-<date>.json --tag <date>` (pulls ESPN FPI itself).
4. News: SBD opt-out tracker (game sections) + one search per team for QB / interim coach / eligibility. Log source + time.
4b. Podcasts (context only, S6): on Windows `node scripts/cfb-bets/cfb-podcast-sweep.mjs --since <season start 2026-12-06> --from <d1> --to <d2> --tag <date>` -> reports/cfb-bets/podcast-intel-<tag>.md (publisher transcripts; data in data/podcasts-cfb/, never data/podcasts/). The VM shell cannot reach podcast hosts: from the cloud side, capture the RSS/VTT with firecrawl into data/podcasts-cfb/_captures/<date>/ and add --offline-dir. Episodes without transcripts go to the Antigravity sweep (docs/antigravity/cfb-bowl-podcast-sweep-prompt-2026-12-17.md). Expert totals that oppose a lean = flag in the proposals file.
5. Weather (outdoor only, ~24-48h out): NWS point forecast forecast.weather.gov/MapClick.php?lat=..&lon=.. (api.weather.gov is blocked in both shells; read the page via firecrawl).
6. Gates (NFL rules ported):
   - Side PLAY: composite (FPI+Massey mean) edge >= 2 pts vs the price Andy can get (BKR first), every rating on the same side of the line, and no news that cuts against it. News that ratings cannot see (QB out, opt-outs, coach gone) can create a PLAY on its own only with a named, sized reason.
   - Under PLAY: wind >= 15 km/h or a named QB downgrade (S22). Over PLAY: named non-model reason. Model total alone = LEAN.
   - C4: no totals on a shaky-QB game until the final availability report (CFP: 90 min pre-kick).
   - Every game gets a side LEAN and a total LEAN; LEANs never go on cash parlays (S14). Max $60 per game (R11-1). 1u = $10.
7. Write reports/cfb-bets/<dates>-cfb-proposals.md; rewrite STATE-cfb-bets-2026.md; commit named files with a temp index; never push.
8. After Andy places: he says what he took; log to the recommendation ledger only with his OK. Grade from ESPN finals next session.
