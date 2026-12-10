# STATE — CFB Bowl Mania 2026 (Claude Team 2) — rewritten 2026-12-10 ~00:35 PT, end of S2 (retry pass)

Entry: Andrew's 1st Entry · Confidence 1–47 · id 75add5f0-f46f-11f1-a17c-2bbbf58149aa
URL: fantasy.espn.com/games/college-football-bowl-mania-2026/ (slug fixed in S2)
Group: NONE joined. The entry plays the national leaderboard only. Ask Andy about a private group.
Format: 47 games, rolling locks (PT times on the pick page), max 3 entries, tiebreaker = CFP final total points.

## Files
- S1 (MISSING from disk; confirmed 12/10 00:30 PT): data/pickem/cfb-bowl-mania-2026-slate.json, data/pickem/odds/cfb-bowl-mania-2026-dk-20261210-0007pt.json, reports/cfb-bowls/bowl-mania-2026-baseline.md. Andy to attach them.
- S2 (on disk, committed): data/pickem/odds/cfb-bowl-mania-2026-espn-ml-public-20261210-0020pt.json (ML + public % + no-vig, 47 games); reports/cfb-bowls/bowl-mania-2026-intel-s2.md; this file. Pointer line added to STATE.md.

## Tooling findings (S2 retry)
- BKR/BOL capture: scripts/props/cron-bkr-scrape.mjs (CDP 9222) and cron-bol-scrape.mjs (9223) are NFL-only (hard-coded NFL board URLs, NFL week calendar, NFL team-coverage check). No CFB capture was run. CFB would need a separate board-reader (Andy's call).
- Pick'em reuse: scripts/lib/pickem.mjs is reusable (impliedProb, buildGames, assignSlots, planPool, expectedPoints, gradePool). Rows need {game_id, home_team, away_team, home_price, away_price, book, captured_at, commence_time, market:'moneyline'}. normTeam passes non-NFL names through uppercased, which is fine as keys. scripts/pickem-card.mjs is NFL-week and Supabase bound, so S3 needs a thin CFB wrapper (ESPN JSON → rows → planPool). CFP QF/SF/final rows with TBD teams need path probabilities outside planPool.
- Line-move compare vs the 00:07 DK capture: blocked until the S1 odds file is restored.

## Status
- S1 rules/slate/baseline: done in S1 but files lost; restore from Andy's attachments
- S2 intel: done for early locks and movers (intel-s2.md)
- S3 next: restore S1 → CFB wrapper → ranked card + contrarian logic + tiebreaker; first lock is 12/12 09:00 PT (Celebration)

## Key intel carried forward
- Public-vs-market gaps (fade candidates): UTSA (interim HC), W. Michigan (interim), Miami OH (line flip, cause unknown), Toledo, Missouri (QB Simmons out), New Mexico (interim), FAU (interim), Indiana (line flip to BYU, cause unknown).
- Early locks: SC State; Tulsa (backup QB); UNT; UConn; Bama (OC gone, WR out, asked for an early bowl); IND@BYU unresolved; Tenn without QB Brandon; Texas missing 4 starters; Miami -265.
- Re-check first in S3: Delaware/Miami OH, Indiana/BYU, Toledo/GaSo.

## Lane rules
No ESPN submissions without Andy's OK on the final card · no paid calls · no ledger/Supabase writes · free sources, log source + timestamp · commit named paths only · rewrite this file each session.
