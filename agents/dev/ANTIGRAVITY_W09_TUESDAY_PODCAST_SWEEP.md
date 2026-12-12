# Resume prompt: wrap up Week 8, start Week 9 prep (Tue 2026-11-03)

First step: run the Gemini (Antigravity) zero-cost podcast protocol in a **fresh Antigravity session**.
Paste everything in the code block below as its first message. The Week 8 wrap-up queue (after the block) is for the next Claude session, after Antigravity reports back.

```text
Platinum Rose, Week 9 (2026): Week 8 close-out and first Week 9 podcast sweep. Repo: E:\dev\projects\NFL_Dashboard.
Today is Tue 11/03. Week 9 TNF is JAX @ BAL, Thu 11/05 at 5:15 PM PST (DST has ended, so times are PST). PIT and TEN are on bye.
Deadline: Wed 11/04 at 12:00 PM PT, so Claude can build TNF proposals Wednesday afternoon.

READ FIRST
- docs/antigravity/CANONICAL_EXTRACTION_PIPELINE.md
- agents/dev/ANTIGRAVITY_W08_SATURDAY_PODCAST_SWEEP.md  (last week's protocol; this one copies its schema and rules)
- reports/intel/antigravity-w08-saturday-podcast-sweep.md  (what you found last time)
- data/expert-tracking/preferred-experts-2026.json

GUARDRAILS (unchanged from Week 8)
- Zero API spend: no Gemini API, no --run-gemini, no AssemblyAI, no OpenAI. You read captions/transcripts in-session with your own model.
- No Supabase writes, no promotion, no git commits. Claude stages files by explicit path.
- Never guess a speaker. Name one only from an on-screen name bar, a self-introduction or direct address; otherwise use "unknown_<n>".
- Never state a player's team from memory. Leave team null for props; the digest fills it from the roster map.
- Extract each episode once. If it exists as both audio and YouTube, note both URLs.
- Week 9 rosters have changed: BAL's QB is Joe Fagnano (Lamar on IR) and PHI's QB is Tanner McKee. Flag any pick whose rationale
  assumes Lamar or Hurts plays, because the price has moved since.

PART A: Week 8 close-out (free, local; do this first, ~30 min)
1. Grade the 177 picks in data/podcasts/youtube-extracted-picks-2026-w08.json against final scores and box scores.
   Use data/archive/2026/week-08/ (ESPN summaries; all 14 games are final) and public/schedule.json. Grade with the line
   and price as stated in the pick. If a prop isn't decided by the box score, mark it "ungradable" and give the reason.
2. Write reports/intel/w08-podcast-pick-grades.md and a matching .json (pick, speaker, show, line/price stated, result W/L/P/ungradable,
   units at -110 if no price was given). Add a per-expert and per-show rollup and a season-to-date column if earlier
   grade files exist under reports/intel/. Don't edit the w08 digest itself.

PART B: Week 9 sweep, Pass 1 (Tuesday early lines + TNF)
1. Discovery (free): on Windows run `npm run youtube:sweep:capped -- --lookback-days 3` (no --run-gemini). Also check each preferred
   expert's channel or feed directly. Tue/Wed posters: Action Network (early lines / look-ahead, Koerner, Anderson), BettingPros
   (Early Best Bets & Survivor: Erickson, Perrault, Fitzmaurice), Sharp or Square (Tue/Thu bets; NEVER Sunday episodes),
   Even Money / Ross Tucker (Week 9 PICKS), VSiN (Adam Burke), Warren Sharp, Sal Vetri, Lock & Cash, Cody Brown,
   Move the Sticks. List each episode: show, title, URL, published PT, duration, captions yes/no.
2. Skip non-betting content and Week 8 reaction/recap shows, unless they contain Week 9 picks, futures or survivor picks.
3. Transcript: use YouTube captions (manual first, then auto). With no captions, run local Parakeet ASR (scratch/parakeet-*, same setup as
   Weeks 7-8). Record transcript_source exactly: "youtube_manual_captions", "youtube_auto_captions" or "parakeet_local".
4. Extract in-session into data/shadow-harness/antigravity-staging/youtube-<videoId>.json. Use the same schema as youtube-B52fNE-Gm4k.json,
   with week 9. Keep the .captions.txt next to it. Straight-up picks use market "pickem_pick". Futures and survivor picks use the market
   as stated, with game null. Every pick needs a source_timestamp you can point to in the transcript; a pick without one is dropped,
   with the reason recorded.
5. Coverage: the transcript must cover >= 90% of the runtime; otherwise set status "partial" and record the gap. Flag any betting
   episode with zero picks instead of leaving it silent. Ross Tucker had no captions last week, and Gemini's timestamps ran past the
   video's end; use Parakeet and check that your last timestamp is <= the runtime.
6. Build the digest: `python scripts/master-intel/youtube_digest_from_staging.py --week 9`. It writes
   data/podcasts/youtube-extracted-picks-2026-w09.json with status pending_andy_review. If that file already exists, copy it to
   .bak-20261103-pre-tue first. Don't hand-edit the output. If the script hard-codes Week 8 or needs a --final list, report that
   and stop rather than patching it.
7. Line-move check: for each Week 9 side/total pick, compare the stated line to the current one in public/schedule.json
   (DraftKings snapshot 11/03 10:00 AM PT). Flag moves of >= 1 point. Known moves: JAX -8.5 to -9.5 at BAL with the total 42.5 to 41.5;
   GB +3 to +2.5 at NE; NYG/PHI total 40.5 to 39.5; BUF/MIN total 46.5 to 45.5.

OUTPUTS
- reports/intel/w08-podcast-pick-grades.md + .json
- New staging JSONs (+ .captions.txt) for each Week 9 episode
- data/podcasts/youtube-extracted-picks-2026-w09.json (+ .bak if one was needed)
- reports/intel/antigravity-w09-tuesday-podcast-sweep.md: an episode table (found / skipped + reason / extracted / partial),
  picks per episode, JAX@BAL picks called out first, line-move flags, speaker-unknown picks, and $0 spend confirmation.

Finish with a summary of 12 lines or fewer: Week 8 grade headline (record and units, best and worst expert), Week 9 episodes
found/extracted/skipped, TNF picks, flags, file paths. Pass 2 (Thu night/Sat sweep for Sunday games) is a separate request.
```

## After Antigravity reports back: Week 8 wrap-up queue (next Claude session)

Repo `E:\dev\projects\NFL_Dashboard` (device_bash `$HOME/mnt/dev/projects/NFL_Dashboard`), branch `claude/w5-prop-cards-2026-10-11`. Read root `HANDOFF.md` and `handoffs/2026-11-02-week8-monday-resume.md` first. Reconcile live Git with `git -c core.fsmonitor=false` (20 s timeouts; no `git status` unless you're about to commit). Live Git beats prose.

1. **Review the Antigravity outputs.** Spot-check 5 Week 9 picks against their captions (quote, timestamp, speaker). Roster-gate every named player. Confirm $0 spend.
2. **Weekly archive Week 8:** it ran 11/03 at 7:05 AM PT. ESPN, grading and Yahoo are OK (Week 8 net +$267.83, 0 open tickets). **The `player_games` step failed:** `build_player_games.py` hit a JSONDecodeError ("Unterminated string", line 6055, char 200674), and validation reported errors. Find the truncated JSON input (likely a non-atomic write) and propose a fix. Andy re-runs `node scripts/archive/weekly-archive.mjs --week 8 --refresh` on Windows.
3. **Pick'em captures:** only `data/pickem/yahoo-472-g-4087-2026-w08.json` exists for Week 8. Check whether the CBS BUKBUK and SimplySportsware captures ran (the Tue 06:52 task needs the desktop app open).
4. **Settlement:** MNF CHI@SEA is final, and the archive grader shows 0 open tickets. Confirm `docs/tracked-wagers/reconciliation-latest.*` is current (read-only). Only the FanDuel Predicts Day 4 qualifier (DET + KC, Week 9) is pending.
5. **Git push (still pending from 11/02):** use the commands in DEV doc `claude/handoff-2026-11-02-1030-fdp-day4-git-push-cloud-migration.md` §2. Andy pushes.
6. **Week 9 fantasy:** Germie Bernard (PIT bye) is starting in Honey Badgers; Payton Wilson (PIT) too. Re-sync Yahoo rosters (snapshot is from 10/28). RJ Harvey is a drop candidate (Jonah Coleman is locked as DEN's RB). Derrick Henry has a Fagnano downgrade. See `logs/cadence-reports/2026-w09-tuesday.md`.
7. **Week 9 prep:** SEA needs a manual depth chart (the only team flagged). Wednesday cadence runs tomorrow. TNF proposals need the Antigravity digest plus FTN JAX/BAL read plus a roster gate, saved in `reports/bets/2026-w09-card.md`.

Guardrails: no wagers, sportsbook or pool-site actions, Supabase writes, `--live` odds calls, paid model calls (including Gemini API), ledger edits, settlement apply, publication or push without Andy's per-action OK. Never `git add -A`; stage literal reviewed paths only.
