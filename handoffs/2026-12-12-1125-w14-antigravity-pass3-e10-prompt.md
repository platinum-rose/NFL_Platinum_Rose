# Week 14 Saturday: Antigravity prompt (Pass 3 podcast/article sweep + E10 expert-card chase)

Work in `E:/dev/projects/NFL_Dashboard` on the existing branch. Do not switch branches, reset, stash, clean, stage, commit or push. Do not write to Supabase. Do not place wagers or touch ledgers or official picks. Do not spend money on paid APIs (Gemini billing is depleted; use YouTube captions + local Parakeet ASR only, as in Pass 1). Target finish: **4:00 PM PT Saturday 12/12**. Partial results are fine; list what remains.

## Slate (only these 14 games count)
Sunday 12/13: TEN@DET, DEN@NYJ, NO@CAR, KC@CIN, CHI@MIA, ATL@CLE, IND@PHI, HOU@WAS, TB@BAL, LAC@LV, NYG@SEA, LAR@SF, BUF@GB (SNF). Monday 12/14: PIT@JAX (MNF). TNF MIN@NE is FINAL: drop every MIN@NE pick (look up the final score and record it). Byes: ARI, DAL.

## Task A: Pass 3 (Saturday) podcast + article sweep
Same procedure and report shape as `reports/intel/antigravity-w13-pass3-saturday-podcast-article-sweep.md`, starting from W14 Pass 1 (`reports/intel/antigravity-w14-pass1-podcast-article-sweep.md`, 10 episodes, 66 picks).
1. Back up `data/podcasts/youtube-extracted-picks-2026-w14.json` to `.bak-20261212-pre-pass3` first.
2. Add episodes published Wed 12/9 08:00 PT or later that preview Week 14 (Sunday/MNF). Skip episodes already in Pass 1. Drop recap episodes about Week 13.
3. Re-run the digest with the TNF game finalized (drop MIN@NE). Keep status `pending_andy_review`.
4. Write `reports/intel/antigravity-w14-pass3-saturday-podcast-article-sweep.md` (totals: new picks, leans, dropped, episodes, $0 spend).

## Task B: E10 expert-card chase (17 experts the Saturday gate lists as missing)
Doug Kezirian (Action Network / ESPN betting), Collin Wilson (Action Network), Jason Radowitz (BettingPros), Rich Hribar (Sharp Football), Scott Bogman (Action Network / podcasts), Kendra Middleton (podcast), Chris Welsh (podcast), Seth Woolcock (articles), Brandon Kravitz (podcast), Joe Madden (articles), John Ewing (Action Network), Ed Feng (The Power Rank), Sal Vetri (Sal Bets / X / podcast), Cody Brown, The Prop Dealer, The Prop Guru, Marc Gartenberg.
- Accept only content published 2026-12-07 or later that clearly refers to Week 14.
- Append verified records to `data/intel/articles/2026-w14/reviewed-podcast-picks.json` (create it with the same `sources[]` structure as `data/intel/articles/2026-w13/reviewed-podcast-picks.json` if it does not exist; back up first if it does): `analyst`, `outlet`, `url`, `published_at`, `reviewed_at`, `game_picks[]` / `picks[]`, `timestamp_seconds` for audio.
- Write `reports/intel/antigravity-w14-e10-expert-chase.md`: per expert, the picks found with links, or "no Week 14 card found" with exactly where you looked (URLs, episode titles, dates). Paywalled = "not readable"; never guess.
- Label each item: standalone pick, contest card (SuperContest etc.), winner forecast, team total, or parlay leg. Only standalone picks count.

## Caveats every matching item must carry (status as of Sat 12/12 10:45 AM PT)
- NO@CAR: "Spencer Rattler starts (Shough OUT, shoulder)". ATL@CLE: "Andy Dalton starts (Penix IR)".
- CHI@MIA: "MIA QB unresolved: Malik Willis Q (IR activation by Sat) vs Kyle McCord". If you see a confirmed decision from the team or a source-attributed report, record it with the link at the top of your report.
- TEN@DET: "Gibbs Q (ankle, DNP/DNP/Limited)". Also Q: D'Andre Swift (CHI), Josh Jacobs (GB), Brock Bowers (LV), Deebo Samuel + Mike Evans (SF). OUT: Colston Loveland (CHI), Dallas Goedert (PHI), Quinshon Judkins (CLE), Kimani Vidal (LAC).
- Check each player name against `data/nfl-rosters/espn-full-rosters-latest.json` (e.g. Tyrique Stevenson is now MIA, Mike Evans is SF). Never write a player's team from memory.

When done, tell Andy both report paths. Claude Team 2 will re-run `python3 scripts/master-intel/final_gate_check.py --week 14 --stage saturday` and move any expert with no card into the gate's `experts_no_card` exception, using your report as evidence.
