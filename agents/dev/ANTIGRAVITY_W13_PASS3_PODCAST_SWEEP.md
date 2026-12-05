# Antigravity request: Week 13 Pass 3 (Saturday) podcast sweep + article refresh

Written by Claude Team 2 on Sat 2026-12-05 (adapted from the Pass 2 prompt; the generator only supports --pass 1|2). Paste the code block as the
first message in a **fresh Antigravity session**. $0 podcast path (Andy 2026-12-03).

```text
Platinum Rose, Week 13 (2026), Pass 3 (Saturday): podcast sweep + article refresh. Repo: E:\dev\projects\NFL_Dashboard.
Today is Sat 12/5. TNF (KC 17-10 LAR) is FINAL: TNF picks go to dropped (--final KC@LAR).
Focus: Sunday (13 games) and MNF DAL @ SEA (Mon 12/7 17:15 PT), plus futures and survivor. Byes: BAL, IND, LV, NYJ.
Sunday kickoffs (PT): 10:00 DET@ATL, LAC@TB, WAS@TEN, CIN@CLE, SF@NYG, GB@NO, JAX@CHI; 13:05 MIA@DEN, PHI@ARI; 13:25 CAR@MIN, BUF@NE; 17:20 HOU@PIT.
Deadline: Sat 12/5 at 6:00 PM PT (hard stop Sun 12/6 7:00 AM PT) so Claude can build the Sunday card.

READ FIRST
- reports/intel/antigravity-w13-pass2-podcast-article-sweep.md  (Pass 2 output, Thu 12/3 14:53-15:21 PT; copy its format)
- agents/dev/ANTIGRAVITY_W09_PASS2_PODCAST_SWEEP.md  (its NEW HARD RULES section is binding)
- docs/antigravity/CANONICAL_EXTRACTION_PIPELINE.md
- data/expert-tracking/preferred-experts-2026.json and data/expert-tracking/excluded-experts-2026.json

ALREADY EXTRACTED IN PASS 2 (do NOT re-extract; they stay in staging and in the digest):
439s7u8Di9o, 4UrtOEQ8GbE, 9HZPyadeNZw, A5OohQYwZSY, BjtczAAJZa0, F-RugJfTRgM, NueaK5xWX9U, PYd2E9Emsuw, WPbg5Ccd_gk,
_3E3tDQYpr0, f2Yk9I-fL_k, hmfuFKSIkKw, nBGuXlGPxqk. Pass 2 excluded mVe5P5vFac4 and G7nfdE2WbTE: keep them excluded.
Only NEW episodes published after Thu 12/3 14:00 PT are in scope (plus any pre-12/3 episode Pass 2 missed that holds Week 13
Sunday/MNF picks: flag it as a Pass 2 miss).

GUARDRAILS
- $0 spend: no Gemini API, no --run-gemini, no AssemblyAI, no OpenAI, no Anthropic API. Read captions/transcripts in-session with
  your own model; local Parakeet ASR is fine.
- No git commits. No promotion. Claude stages files by explicit path.
- Supabase: the ONLY write allowed is B1 (research-intel-ingest; it dedups). Nothing else writes to Supabase.
- Team null for props (the digest fills it from the roster map). Extract each episode once; note audio and YouTube URLs if both exist.

HARD RULES
1. price: null unless a price is SPOKEN. Never fill -110.
2. units: record whenever spoken; "best bet" -> best_bet: true.
3. line: the number the SPEAKER says, not public/schedule.json. No number spoken -> line null + note.
4. speaker: a name only if the transcript names the speaker at that turn. Both hosts endorse -> "<show> (both hosts)".
   Otherwise "<show> (speaker not attributable)". Never claim on-screen identifiers.
5. Leans ("lean", "gravitating", "if you made me pick", survivor opinions) go in leans[], NOT extracted_picks.
6. quote: a verbatim substring of the captions; paraphrase goes in rationale.

QB / AVAILABILITY CHECK (Friday final report + Saturday news)
Read data/player-availability/latest.json, then cross-check this Saturday news (RotoWire / Fantasy4Casts 12/5):
- SF: Brock Purdy did NOT travel to New York, QUESTIONABLE (personal); Mac Jones (ankle) is Q. Flag every SF@NYG pick and the QB it assumes.
- CIN: Joe Burrow Q (ankle), left Friday practice early, limited; Taylor expects him to play. Flag CIN@CLE picks made before Friday.
- ATL: Michael Penix Jr. Q (back, DNP Fri). LAC: Herbert Q (concussion), full practice Fri.
- ARI: Carson Beck OUT, Kedon Slovis starts. NE: Drake Maye OUT (Tommy DeVito). NO: Tyler Shough OUT (Spencer Rattler).
- JAX: Tuten, P. Washington, TE Strange OUT. CHI: TE Loveland OUT. NYG: Skattebo OUT, Tracy out, Nabers Q.
Record each episode's published time (PT) and flag any pick whose rationale assumes a different QB or a player now OUT.

========== PART A: PODCAST SWEEP ==========
A1 discovery (free): on Windows `npm run youtube:sweep:capped -- --lookback-days 3` (no --run-gemini; reaches back to
   Thu 12/3), plus direct checks of each preferred expert's channel/feed for Fri/Sat Week 13 episodes: Action Network (Koerner,
   Sunday best bets / last-minute), BettingPros (Erickson, Perrault, Fitzmaurice), Sharp or Square (Thursday bets episode only;
   NEVER Sunday episodes), Even Money / Ross Tucker, VSiN (Adam Burke, Saturday shows), Warren Sharp, Sal Vetri, Lock & Cash,
   Cody Brown, Move the Sticks, The Favorites, PFF NFL Podcast.
   List each episode: show, title, URL, published PT, duration, captions yes/no. Skip non-betting content and recaps
   unless they hold Week 13 Sunday/MNF picks, futures or survivor picks (flag, don't skip silently).
A2 transcript + extract: YouTube captions (manual first, then auto); none -> local Parakeet ASR (scratch/parakeet-*).
   transcript_source exactly "youtube_manual_captions", "youtube_auto_captions" or "parakeet_local".
   Write data/shadow-harness/antigravity-staging/youtube-<videoId>.json (same schema as Pass 2, "week": 13) + .captions.txt.
   Straight-up picks: market "pickem_pick". Futures/survivor: market as stated, game null. Every pick needs a source_timestamp;
   none -> drop and record why. Coverage >= 90% of runtime, else status "partial" with the gap recorded.
A3 verify: python scripts/master-intel/verify_staging_quotes.py youtube-<id> [...]  (NEW episodes) -> zero "quote MISS" lines.
   Spot-read 3 picks per episode at their timestamps (side, line, speaker).
A4 digest: copy data/podcasts/youtube-extracted-picks-2026-w13.json to .bak-20261205-pre-pass3, then
   python scripts/master-intel/youtube_digest_from_staging.py --week 13 --exclude mVe5P5vFac4,G7nfdE2WbTE --final KC@LAR
   Don't hand-edit the output. Check: every Pass 2 episode is still present, TNF picks moved to dropped, Sunday/MNF picks intact.
   If it drops units, best_bet or leans[], loses Pass 2 episodes, or pulls in other weeks' staging files, report and STOP.
A5 line-move check: compare each SPOKEN side/total line to current DK lines in
   reports/intel/w13-model/dk-lines-2026-12-05-1225.json (fallback public/schedule.json); flag moves >= 1 point.

========== PART B: ARTICLE REFRESH ==========
B1 node agents/research-intel-ingest.js  (record feeds polled, new, duplicates, failures/403s; Claude ran it Sat 12:39 PM PT: 1 new note)
B2 node scripts/build-article-intel-review.js --since 2026-11-29T08:00:00.000Z
B3 node scripts/build-player-props-intel.js
B4 confirm both review files have a generated_at from this run; list analyst selections by game (Sunday/MNF only). No hand edits.

OUTPUTS
- Staging JSONs (+ .captions.txt) per NEW episode; data/podcasts/youtube-extracted-picks-2026-w13.json (Pass 2 + Pass 3, --final)
- reports/intel/antigravity-w13-pass3-saturday-podcast-article-sweep.md: episode table (found / skipped + reason / extracted / partial / Pass 2 misses),
  NEW picks by game (units, best bets), leans by game, QB/injury flags (Purdy, Burrow, Penix first), line-move flags,
  unattributed speakers, verifier output, article counts, $0 spend confirmation.
Finish with a summary of 12 lines or fewer: episodes found/extracted/skipped, new picks, QB flags, line-move flags, articles, paths.
```

## After Antigravity reports back (Claude)
1. Veracity spot-check 5 new picks (quote, timestamp, speaker); roster-gate every named player; confirm $0 spend.
2. Fold Pass 2 + Pass 3 into the Sunday card / game synthesis. Proposals are not limited by the rules; rules check placed tickets only.
