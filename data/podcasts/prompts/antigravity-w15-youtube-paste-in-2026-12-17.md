# Antigravity paste-in: W15 YouTube podcast pick extraction (2026-12-17)

Zero-cost lane (Antigravity, captions only). Output stages to `data/podcasts/youtube-extracted-picks-2026-w15.json` with status `pending_andy_review`; nothing is promoted. Process in this order (TNF SF@LAC episodes first; kickoff 5:15 PM PT today). Updated Thu 12/17 ~2:00 PM PT: +4 Thursday uploads from the youtube:sweep (lookback 2 days); skipped Sal Vetri "My Week 15 Running Backs Rankings and Tiers" (fantasy, no bets).

```text
You are extracting NFL Week 15 (2026 season) betting picks from YouTube episode captions for a research database. Today is Thu 2026-12-17. Week 15 slate (away@home): SF@LAC (Thu 12/17), SEA@PHI and CHI@BUF (Sat 12/19), JAX@HOU, BAL@PIT, CLE@NYG, IND@TEN, MIA@GB, NO@TB, CIN@CAR, ATL@WAS, NYJ@ARI, DAL@LAR, DEN@LV, DET@MIN (Sun 12/20), NE@KC (Mon 12/21).

Episodes, in this order:
1. The Action Network — "NFL Expert Bettors Build A Same Game Parlay For 49ers vs. Chargers On Thursday Night Football!" — https://www.youtube.com/watch?v=Kd3j76uK5tg (SGP: one item per leg, note "parlay leg")
2. Sharp or Square — "NFL WEEK 15 BETS: 49ers-Chargers, Seahawks-Eagles, Bears-Bills, Colts-Titans, Lions-Vikings" — https://www.youtube.com/watch?v=G0R6lUraR0o
3. Sharp or Square — "SHARP NFL Week 15 Bets: Bears-Bills, Saints-Bucs, Bengals-Panthers, Browns-Giants, Lions-Vikings" — https://www.youtube.com/watch?v=YYjdjNrzlb0 (Thu 12/17 upload; same show as #2, keep both episodes' picks separate)
4. BettingPros — "10 BEST BETS for NFL Week 15: Top Picks & Predictions to Make NOW (2026)" — https://www.youtube.com/watch?v=q1qtvbwvMsU (Thu 12/17 upload)
5. Ross Tucker — "2026 NFL Week 15 Prop Bets & Parlays" — https://www.youtube.com/watch?v=l09TSO6kJSc (Thu 12/17 upload; split parlays into legs)
6. BettingPros — "Early NFL BEST BETS & Survivor Pool Picks: Week 15 Predictions (2026)" — https://www.youtube.com/watch?v=b6-1Nin674I
7. Ross Tucker — "NFL Week 15 Picks & Predictions: Will the Bills beat the Bears??" — https://www.youtube.com/watch?v=Htsu_C3QtnY
8. The Action Network — "Week 15 Fantasy Rankings: Who We LOVE & HATE + Our Top 5 at Every Position!" — https://www.youtube.com/watch?v=Vr1euHgsauU (fantasy show: keep only explicit bets/props; rankings alone go to `context`)
9. Sal Vetri — "The Flock League Playoffs Are Set (My Predictions)" — https://www.youtube.com/watch?v=IGCsnAxKmHs (likely not NFL: if no Week 15 NFL bets, return it under `dropped` with reason)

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

After Antigravity returns: save the JSON as `data/podcasts/youtube-extracted-picks-2026-w15.json`, then mark those 9 episodes `mapped` in the candidates file (next session; not done here).
