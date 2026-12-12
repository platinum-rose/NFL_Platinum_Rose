# Week 10 — Pass 3 Saturday podcast sweep (Claude, 2026-11-14)

The pipeline cost nothing: YouTube captions, manual extraction, `verify_staging_quotes.py`, then `youtube_digest_from_staging.py --week 10 --final WAS@NYG`.
All quotes pass verification (0 MISS). The digest was backed up to `data/podcasts/youtube-extracted-picks-2026-w10.json.bak-claude-20261114-pre-pass3`.
Digest totals: picks 72 → 87, leans 31 → 37, dropped 25 → 26, context 14 → 18. Status is still `pending_andy_review`, and nothing was promoted.

## New episodes extracted
### HC-Q9QiZMLc — BettingPros MNF (Welsh & Bogman), LAC@BAL
- Bogman: BAL -4.5; Brissett u214.5 pass yds -114; Omarion Hampton u4.5 rec yds -116; score BAL 24-17
- Welsh: Zay Flowers o69.5 rec yds; Justice Hill o2.5 receptions +130; score BAL 24-10; lean BAL; lean Under 38 (he said he wasn't confident)
- Joint 3-leg parlay (about 5-1): Brissett u214, Justice Hill o11.5 rec yds, Hampton u4.5 rec yds. Filed as context.

### EeN437hmevI — Action Network "The Favorites" (Kravitz, Middleton, guest Emerson Lotzia)
- Official five contest plays, at contest lines:
  - NYG -2.5: dropped, because the game is final
  - DET -2.5
  - PIT +3.5: replaced KC -3.5
  - IND -2.5
  - ARI +9.5: Emerson's peg of the week
- Kravitz personal bets:
  - LV +6.5
  - DAL +4.5
  - DET ML / KC ML parlay +202 (context)
  - JSN 100+ rec yds +122 (DK)
- Kendra:
  - Justin Jefferson anytime TD
  - Freiermuth o2.5 receptions
  - bet the BUF@NYJ Under (no line stated; reprice before use)
- Leans:
  - MIN +3 (Emerson)
  - BUF team total o30.5 (speaker inferred as Kravitz)
  - Kyren Williams receiving props (Kendra)
  - SF -3.5 (Emerson)

## Reviewed, zero picks
- 3iZ1KVsCBxs — Warren Sharp Week 10 matchup show: analysis only, no explicit bets (one ladder-bet promo read)
- Kw7zH0uqHmo — Jason Horowitz on the Raiders: news and analysis, no bets
- GtIzBh3APc4 — "This News Changes Everything (Week 10)": no bets

## Notes
- Staging specs were written with `$HOME/mkstage.py` on the device VM; the new staging JSONs are `youtube-HC-Q9QiZMLc.json` and `youtube-EeN437hmevI.json`.
- Auto captions garble Omarion Hampton ("Ozigbo and Hampton") and Jaxon Smith-Njigba. Both are tagged in their pick notes.
