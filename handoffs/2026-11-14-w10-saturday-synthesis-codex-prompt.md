# Codex team — Week 10 Saturday-night synthesis re-run (3 games)

You are the Codex team for Platinum Rose (NFL_Dashboard), Week 10, Saturday night 2026-11-14.
Repo: `E:\dev\projects\NFL_Dashboard`.

**Your games (only these three):** NE@DET, KC@ATL, HOU@CLE.
Claude A is running the other 10 games at the same time: MIN@GB, JAX@TEN, MIA@IND, CAR@NO, BUF@NYJ, SEA@LV, LAR@ARI, SF@DAL, PIT@CIN, LAC@BAL. Do not touch those games or their files.

## Rules

Read and follow `agents/dev/GAME_SYNTHESIS_SESSION_PROMPT.md` for every game and both passes. Its hard prohibitions are binding:
- no wagers or sportsbook clicks;
- no Supabase writes;
- no paid model or API calls;
- no ledger, portfolio, official-picks or bankroll edits;
- no tickets or stakes;
- no git add, commit or push;
- do not rerun the roster gate.

## What is new since Friday's run

Your Friday outputs already exist, for example `reports/intel/games/2026-w10-game-NE_at_DET-sides.md` and `-props.md`. They were built before Saturday's intel.

**The queues were rebuilt at about 7:25 PM PT on fresh inputs:**
- `scratch/w10-game-synthesis-queue-sides.json`
- `scratch/w10-game-synthesis-queue-props.json`

**Fresh inputs behind those queues:**
- Bookmaker (BKR) capture at 7:01 PM PT. KC −3 is now −108, and the NE@DET total is 50.
- BetOnline (BEO) capture at 5:00 PM PT. It now includes the **Props Builder** over/under board, about 70+ player-prop rows per game, marked `source: betonline_props_builder_dst`. These rows are executable at BetOnline.
- DK Predictions feed (`prop_boards.draftkings_predictions_feed_reference_only`). Reference only.
- **NEW: Kalshi** player-prop ladders (`prop_boards.kalshi_reference_only`; weekly file, filter `game`). Reference only. Use `american_ask_with_fee` as its price.
- Action Network splits refreshed at about 4 PM PT. KC@ATL has 86% of bets on KC.
- Saturday articles: Erickson's primer, Reynolds, Youmans, Cohen, Conner, and Servodidio's same-game parlays (SGPs).
- Two new podcasts: BettingPros MNF and The Favorites.
- X picks: Sal Vetri and Cody Brown's NE@DET SGP.
- Final injury designations.

Expert picks are verified in `data/generated/master-intel/w10-expert-verified.json`.

## What to run, per game

1. **Back up first.** Copy each existing output to `<file>.bak-codex-20261114-sat` before writing anything. That covers the `.md` in `reports/intel/games/` and the `.json` in `data/research-intel/proposed/games-w10/`, for both passes.
2. **Pass `sides`: a delta re-check, not a rewrite.**
   - Start from your Friday recommendation box.
   - For spread, total and ML/SU, re-price against the fresh BKR line and re-run the simulator at the current line.
   - Re-weigh against the Saturday deltas above: line moves, splits, new expert picks, injuries.
   - For each market, say **KEEP / FLIP / DROP / UPGRADE / DOWNGRADE** and give the reason.
   - Keep the output format from the session prompt. Add a short "Saturday delta" section at the top listing what changed and why.
3. **Pass `props`: a full re-run.** Friday's boards were thin, so do not trust Friday's props.
   - Use the BKR and BEO rows, including Props Builder, as the executable prices.
   - Cite DK Predictions and Kalshi as reference prices.
   - **Andy's rule (2026-11-14): no prop recommendations on players listed Questionable, Doubtful or Out.** The final injury list is in `reports/intel/w10-final-injury-check-2026-11-14.md`. For NE@DET that excludes, for example, A.J. Brown, Amon-Ra St. Brown, Rhamondre Stevenson and Cameron Latu (all Q). For HOU@CLE it excludes Montgomery, Harrison Jr. and Brevin Jordan (all Out), plus Denzel Boston (Q).
   - Andy still wants Anytime-TD and First-TD candidates, but only from active, non-Q players.
4. **Outputs.** Use the same paths as in section 7 of the session prompt (overwrite after backing up). Append one line per game and pass to `reports/intel/games/2026-w10-game-RUNLOG.md`, tagged `SAT-RERUN codex`.

## When done

Reply with an 8-line-max summary per game: the recommendation box, the KEEP/FLIP/DROP changes from Friday, the top risk and the output paths. Andy will relay it to Claude A, who will fold all 13 games into the Saturday digest and the final Master build.
