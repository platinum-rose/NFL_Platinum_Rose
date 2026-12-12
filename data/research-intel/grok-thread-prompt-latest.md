# Grok Thread Capture Packet — 2026-12-12 (Week 14)
*Built manually by Claude Team 2 on 2026-12-12 from a Claude-in-Chrome read of Andy's X Bookmarks tab (12/8–12/12). The scanner found no W14 bookmark notes in Supabase because twitter-bookmarks-cron.js was not run (it writes to Supabase and uses Gemini). Week 13 version: grok-thread-prompt-latest.md.bak-claude-20261212-w13.*

Found **7** current-week, unprocessed NFL bookmark threads for **Week 14**. Skipped: TNF MIN@NE items (game played 12/10), and non-NFL or off-topic bookmarks.

## Unprocessed Threads (7)

| Author | URL | Type | Context |
| :--- | :--- | :--- | :--- |
| @GBERGFF | [Tweet Link](https://x.com/GBERGFF/status/2131722488686243901) | Multi-Tweet Thread | 3 NFL Picks that I LOVE for the Week 14 NFL slate |
| @salbets_ | [Tweet Link](https://x.com/salbets_/status/2131767323904110815) | Multi-Tweet Thread | 3 NFL bets I like for Week 14 that no one is talking about |
| @PatrickE_Vegas | [Tweet Link](https://x.com/PatrickE_Vegas/status/2131063745875149258) | Market Note | Sharp action at Caesars, Week 14 (line moves, not picks) |
| @SharpFootball | [Tweet Link](https://x.com/SharpFootball/status/2131437606412181648) | Stat Note | Bengals light boxes vs Kenneth Walker |
| @JimmySportPicks | [Tweet Link](https://x.com/JimmySportPicks/status/2130779576829665541) | Linked Card | Gameweek 14 Top Anytime TD Projections |
| @VSiNLive | [Tweet Link](https://x.com/VSiNLive/status/2130863704690590058) | Linked Video | Dave Tuley dog-or-pass best bets, Week 14 |
| @lockandcash | [Tweet Link](https://x.com/lockandcash/status/2130706428419801458) | Video | Week 14 Falcons vs Browns betting 101 |

---

## Ready-to-Paste Grok Prompt
Copy the block below and paste it directly into Grok:

```markdown
You are extracting NFL betting intel from X/Twitter posts for a betting-research database. Today is 2026-12-12; the current slate is NFL 2026 Week 14.

For EACH URL below, open the post AND the author's full self-reply thread (every tweet the same author posted under it), read every attached image/graphic, and — if the post links to a video (X video, YouTube) or an article — use the linked content too. Do not rely on the first tweet alone.

Return exactly TWO things, in this order, both in the chat (you cannot attach files). Never skip part 1, even if it has only the header row.

### 1) The CSV for `grok-twitter-picks-2026-12-12.csv`, as plain text inside ONE ```csv code block
Header row exactly:
`author,tweet_url,bet_type,team_or_market,market,selection,line,odds,rationale`

One row per individual bet. Rules:
- `author`: the X handle without @ (e.g. `CodyBrownBets`).
- `tweet_url`: the ORIGINAL URL I gave you for that thread (format `https://x.com/<handle>/status/<id>`), even when the pick came from a reply, image, video or linked article. Never truncate it.
- `bet_type`: one of `spread`, `total`, `moneyline`, `team_total`, `player_prop`, `anytime_td`, `first_td`, `parlay_leg`, `futures`, `survivor`, `trend`.
- `team_or_market`:
  - sides/moneylines: the full team name (`Chicago Bears`);
  - game totals: `AWAY @ HOME` with abbreviations (`MIN @ CHI`);
  - player props / TD bets / player trends: the PLAYER'S FULL NAME (`Justin Jefferson`) — never a game or team in place of a player. If the post names no player, skip that bet.
- `market`: for player bets, the stat in plain words (`receiving yards`, `receptions`, `rushing attempts`, `passing yards`, `anytime TD`, `first TD`); for sides/totals leave blank.
- `selection`: team name, `OVER`, `UNDER`, or `YES` (for TD/yes-no bets).
- `line`: the number only (`-4.5`, `3.5`, `47.5`, `76.5`). For "N+" ladders (`100+ receiving yards`) put `99.5`. Blank for moneylines/TD bets.
- `odds`: American odds as written (`-110`, `+250`), or blank if not stated. Never invent odds or lines.
- `rationale`: ≤160 characters, the author's reason, paraphrased. Put it in double quotes if it contains a comma.
- Hit-rate / streak lists the author posts for bettors (e.g. "props that cashed 4 straight", "C. Watson 3+ Rec — 80%"): one row per line with `bet_type` = `trend`, `selection` = `OVER` (or `YES` for TD streaks), and the hit rate in `rationale`.
- Parlays: one row per leg with `bet_type` = `parlay_leg` and the leg's real market in `market`; put the parlay's total odds in `rationale`.
- ONLY picks the author is making or recommending. Do NOT include public-betting splits ("80% of money on…"), line-move reports, other people's picks the author is quoting, or recaps of games already played.
- Skip anything about games already played before 2026-12-12 and anything that is not NFL (college, other sports).
- If a thread has no concrete bet, include no rows for it (list it in section 2 instead).
- Inside that code block: plain CSV only, with no markdown, no extra fences and no blank lines; every row must have all 9 columns. Put nothing else in the block.

### 2) A short Markdown summary (in the chat, not a file)
A table with one row per URL: `handle | tweet_url | picks captured | source used (tweet / thread / image / video / article) | notes`.
In `notes`, say why a thread produced zero picks (e.g. "public money splits only", "game already played", "picks behind paywall", "video had no audio") and flag anything you could NOT access.

URLs:
https://x.com/GBERGFF/status/2131722488686243901
https://x.com/salbets_/status/2131767323904110815
https://x.com/PatrickE_Vegas/status/2131063745875149258
https://x.com/SharpFootball/status/2131437606412181648
https://x.com/JimmySportPicks/status/2130779576829665541
https://x.com/VSiNLive/status/2130863704690590058
https://x.com/lockandcash/status/2130706428419801458
```

---

## Instructions Once Grok Generates CSV
1. Save Grok's output CSV to:
   `data/vault-seed/manual/grok-week14-threads/grok-twitter-picks-2026-12-12.csv`
2. Ingest into Supabase:
   ```powershell
   node scripts/load-external-intel-picks.mjs --dry-run
   node scripts/load-external-intel-picks.mjs --replace
   ```
*(The scanner will detect `grok-twitter-picks-2026-12-12.csv` on its next run and retire those URLs from future prompt packets).*
