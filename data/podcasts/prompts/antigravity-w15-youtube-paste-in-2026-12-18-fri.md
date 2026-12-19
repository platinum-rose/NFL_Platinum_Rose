# Antigravity paste-in: W15 YouTube podcast pick extraction — Friday add-on (2026-12-18)

Zero-cost lane (Antigravity, captions only). Friday 12/18 youtube:sweep (3:30 + 4:25 PM PT): 5 new uploads; 4 here (incl. 1 from an X bookmark). The BettingPros SNF Lions-Vikings video (mHoLS8ajXOQ) was REMOVED: Claude extracted it from the free publisher transcript (data/podcasts/publisher-transcript-picks-2026-w15.json). Skipped: The Action Network "NFL Week 15 Best Bets: Player Props, SGPs & Longshots | Brandon's Playground" (ZQknvraosAc) — Brandon Anderson is excluded. Thursday's 9 episodes are already in `data/podcasts/youtube-extracted-picks-2026-w15.json`; this run returns ONLY the 4 episodes below, to be MERGED (appended) into that file, status stays `pending_andy_review`.

```text
You are extracting NFL Week 15 (2026 season) betting picks from YouTube episode captions for a research database. Today is Fri 2026-12-18. SF@LAC (Thu) is FINAL: ignore any SF@LAC pick except as `context`. Week 15 slate (away@home): SF@LAC (Thu 12/17), SEA@PHI and CHI@BUF (Sat 12/19), JAX@HOU, BAL@PIT, CLE@NYG, IND@TEN, MIA@GB, NO@TB, CIN@CAR, ATL@WAS, NYJ@ARI, DAL@LAR, DEN@LV, DET@MIN (Sun 12/20), NE@KC (Mon 12/21).

Episodes, in this order:
1. BettingPros — "Top 10 NFL Player Props Picks for Week 15 | Prop Bets & TD Scorers (2026)" — https://www.youtube.com/watch?v=gSyHEeQgXow (Fri 12/18 upload; one item per prop)
2. Ross Tucker — "Greg Cosell's 2026 NFL Week 15 Preview: Part Two + 49ers - Chargers Reaction" — https://www.youtube.com/watch?v=050wfWnXaZA (film preview: explicit bets/leans only; matchup/film observations go to `context` with the game; SF@LAC reaction = `context`)
3. The Action Network — "FULL NFL Week 15 Betting Preview & ATS Picks! | The Favorites" — https://www.youtube.com/watch?v=FHBDJ-ORcBk (Fri 12/18 upload; ATS picks; audio has no publisher transcript)
4. Sharp Football (Warren Sharp + Rich Hribar) — "NFL Week 15 Preview: Bears-Bills, Bengals-Panthers and more" — https://www.youtube.com/watch?v=ZPsxXnbMzp8 (from an X bookmark 12/17; CHI@BUF, CIN@CAR, NYG/CLE, DET@MIN matchups; explicit bets/leans only, matchup notes to `context`)

For each episode, read the full caption transcript (not the title or description alone). Return ONE JSON object, in a single ```json block, with keys: week (15), season (2026), status ("pending_andy_review"), source (string: "Antigravity zero-cost caption extraction, N episodes: <video id> (<pick count>); ..."), picks, leans, dropped, context, analysis_notes.

Each item in `picks` (an explicit bet the speaker says they are making or recommending) and `leans` (soft opinions, "I like", "leaning", no commitment):
{"episode": "youtube-<video id>", "show": "<Show> — <episode title>", "speaker": "<full name if identifiable, else null>", "timestamp_url": "https://www.youtube.com/watch?v=<id>&t=<seconds>s", "rationale": "<speaker's reasons, 1-2 sentences, include injury caveats they mention>", "raw": {"team": "<abbr or null>", "player": "<full player name or null>", "market": "<spread|total|moneyline|team_total|passing yards|rushing yards|receiving yards|receptions|anytime TD|first TD|interceptions|...>", "side": "<team abbr|OVER|UNDER|YES>", "line": <number or null>, "price": <American odds or null>}, "pick": "<compact text, e.g. 'SF -10.5' or 'Ladd McConkey o4.5 receptions'>", "price": <same as raw.price>, "week": 15, "game": "<AWAY@HOME from the slate above>", "kickoff_utc": null, "verify": "<anything you are unsure of, else null>", "note": null, "quote": "<the speaker's exact sentence stating the bet>", "units": <number or null>, "best_bet": <true if called best bet / top play, else null>}

Rules:
- Only Week 15 NFL games from the slate. Week 14 recaps, futures and survivor picks go to `context` (survivor: {"type":"survivor","speaker":...,"team":...}).
- Use team abbreviations exactly as in the slate (WAS, LAR, LV, LAC). Player names in full, never a team in place of a player.
- One item per bet; split parlays into legs with note "parlay leg".
- Never invent a line or price; if the speaker gives none, use null and say so in `verify`.
- `dropped`: [{"episode": ..., "reason": ...}] for anything unusable (no captions, not NFL, no Week 15 bets).
- `analysis_notes`: per episode, one line with counts (picks / leans) and caption quality.
```

After Antigravity returns: APPEND its picks/leans/dropped/context/analysis_notes to `data/podcasts/youtube-extracted-picks-2026-w15.json` (back up first; dedupe by episode+pick), extend `source`, keep status `pending_andy_review`; then mark mHoLS8ajXOQ, 050wfWnXaZA (and ZPsxXnbMzp8 if listed) `mapped` (and ZQknvraosAc `excluded`) in the candidates file.
