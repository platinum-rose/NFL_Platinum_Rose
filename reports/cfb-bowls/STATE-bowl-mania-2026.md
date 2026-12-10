# STATE — CFB Bowl Mania 2026 (Claude Team 2) — rewritten 2026-12-10 ~01:05 PT, end of S3

Entry: Andrew's 1st Entry · Confidence 1–47 · id 75add5f0-f46f-11f1-a17c-2bbbf58149aa
URL: fantasy.espn.com/games/college-football-bowl-mania-2026/ (make-picks redirects to /picks; parse body text, picks render after ~5s)
Group: NONE. Card sized to the national leaderboard (N≈250k, an estimate). Re-run with --field <N> if Andy joins a group.
Format: 47 games, rolling locks, max 3 entries, tiebreaker = CFP final total points.

## Files
- S1 STILL MISSING: slate.json, odds/…-dk-20261210-0007pt.json, bowl-mania-2026-baseline.md. Andy said he'd attach them in S3; none arrived. Place + commit when attached (not blocking: the card runs off the S2 ESPN JSON).
- S2: data/pickem/odds/cfb-bowl-mania-2026-espn-ml-public-20261210-0020pt.json; reports/cfb-bowls/bowl-mania-2026-intel-s2.md
- S3: scripts/pickem/cfb-bowl-card.mjs (wrapper: ESPN JSON → buildGames → planPool chalk → contrarian layer via assignSlots; CFP TBD rows = bracket-path probs fitted to title futures)
  data/pickem/odds/cfb-cfp-title-futures-fd-20261207.json; data/pickem/cfb-bowl-mania-2026-adjustments.json (intel deltas + per-game notes)
  data/pickem/cfb-bowl-mania-2026-card-s3.json; reports/cfb-bowls/bowl-mania-2026-card-s3.md (ranked card); reports/cfb-bowls/bowl-mania-2026-s3-linemoves.md
- Run: node scripts/pickem/cfb-bowl-card.mjs --espn <new ESPN json> --captured "<ts>" --tag s4 [--field N] [--locked locked.json] [--tiebreak T]

## S3 results (proposal only; NOT submitted)
- EV chalk 776.9 · contrarian 766.2 (cost 10.7). α=0.18, 4 flips: Virginia (Pinstripe, 50/50, pub 24%), Louisiana (New Orleans, 49%), SDSU (Hawai'i, 45%, pub 9%), Baylor (Texas Bowl, 45%, pub 9%).
- Leverage ordering lifts market sides the public fades: Texas State 46, GaSo 45, Air Force 44, Delaware 36, Liberty 29, UConn 28, BYU 19.
- MUST SET BEFORE 12/12 09:00 PT: #1 Celebration = South Carolina State, 38 pts (chalk card: 40). Tiebreaker 48 (provisional; set now if ESPN locks it with game 1).
- W2 (12/15): Tulsa 34, North Texas 42. W3 (12/18-19): Texas 47, Alabama 39, Miami 37, UConn 28, Tennessee 23, BYU 19.
- CFP path probs: QF Utah 41% vs TTU/MIA 59%; ND 65%; Georgia 78%; Wake 46% vs BOIS/TEX 54%; Orange: Peach side 68%; Sugar: Cotton side 60%; NC: Orange side 61%.

## Open items / verify
- ESPN feed static 00:20→00:51 (one source). Need a 2nd live line before W3+: GaSo -298 (single-source), UConn (-6.5 on 12/7 vs ~-3 now), IND/BYU.
- Delaware flip likely = Miami (OH) on its 4th-string QB (TheGameHaus 12/4); confirm MOH starter before 12/22.
- Opt-out tracker (SBD) last updated 12/09 6:32 PM ET; re-read each session. Weather ~48h before outdoor locks.
- No BKR/BOL CFB capture tool (NFL-only scripts); Andy's call whether to build one.

## Lane rules
No ESPN submissions without Andy's OK on the final card · no paid calls · no ledger/Supabase writes · free sources, log source + timestamp · commit named paths only · rewrite this file each session.
