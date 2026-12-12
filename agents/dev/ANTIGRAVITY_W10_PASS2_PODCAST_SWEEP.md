# Antigravity request: Week 10 Pass 2a podcast sweep (launch Thu 11/12 afternoon)

Paste the code block as the first message to Antigravity. Written by Claude Team 2, Thu 11/12 ~1:35 PM PT.
Pass 1 (Tue): `reports/intel/antigravity-w10-tuesday-podcast-sweep.md`; veracity check: `reports/intel/w10-podcast-veracity-2026-11-10.md`
(clean overall: 0 quote misses; two fixes below). Pass 2b (Friday shows) gets its own prompt Friday.

```text
Platinum Rose, Week 10 (2026), Pass 2a podcast sweep (Thursday). Repo: E:\dev\projects\NFL_Dashboard.
Today is Thu 11/12. TNF WAS @ NYG kicks off 5:15 PM PT tonight: it is NOT final, so keep its picks (no --final flag).
Sunday early kickoff: NE @ DET 6:30 AM PT (Munich); main window 10:00 AM PT. Byes: CHI, DEN, PHI, TB.
Deadline: TNF-only note by 3:15 PM PT if you find any new WAS@NYG picks (it can't help after kickoff);
full Pass 2a report by Fri 11/13 10:00 AM PT.

READ FIRST
- agents/dev/ANTIGRAVITY_W10_TUESDAY_PODCAST_SWEEP.md  (schema, steps and HARD RULES 1-6: all still binding)
- reports/intel/w10-podcast-veracity-2026-11-10.md  (Pass 1 check; Step 0 comes from it)
- reports/intel/antigravity-w10-tuesday-podcast-sweep.md  (your Pass 1 output; copy its format)
- docs/antigravity/CANONICAL_EXTRACTION_PIPELINE.md

GUARDRAILS (unchanged)
- $0 spend: no Gemini API, no --run-gemini, no AssemblyAI, no OpenAI. Read captions/transcripts in-session with your own model.
- No Supabase writes, no promotion, no git commits. Claude stages files by explicit path.
- Team null for props. Extract each episode once; note audio and YouTube URLs if both exist.

HARD RULES (repeat; Pass 1 kept them, keep doing it)
1. price null unless SPOKEN; never fill -110.  2. units whenever spoken; "best bet" -> best_bet: true.
3. line = the number the SPEAKER says; none spoken -> null + note.
4. speaker only if the transcript names the speaker at that turn; else "<show> (both hosts)" or "<show> (speaker not attributable)".
5. leans ("lean", "gravitating", "if you made me pick", survivor opinions) -> leans[], not picks.
6. quote = verbatim caption substring; paraphrase goes in rationale.
7. NEW: futures, awards, win totals, division/playoff props -> game null and market as stated (Pass 1 filed three under games).

STEP 0: fix the Pass 1 staging files (the digest rebuilds from staging)
- youtube-pLohunqs7es @361 NYG -1.5: speaker -> "Sharp or Square (speaker not attributable)" (pick and line are correct).
- Set game null (futures, rule 7): David Bailey DROY (was BUF@NYJ), LV win total Under 7.5 (was SEA@LV), BAL division finish (was LAC@BAL).
- youtube-gPvvFoj26CY Fezzik MIA@IND teaser/Under: add note "rationale assumes a Jonathan Taylor trade that did not happen (Colts kept him)".
Log every change in the report.

CURRENT FACTS (flag any pick whose rationale contradicts these; note published time vs the news)
- TNF: McCarthy, Skattebo, Nabers and Abdul Carter have NO injury designation (all full Wed). NYG LB Malik Harrison Q.
  WAS: C Lucas Patrick and TE Yankoff OUT; Burks DNP Wed. McLaurin out for the season. Line NYG -2 to -2.5, total 41.
- MIN @ GB: MIN starter still not named (Cousins acquired Tue; Wentz ankle; Brosmer; Murray expected out). Jacobs OUT for GB.
- LV: rookie Fernando Mendoza starts. ARI: rookie Carson Beck starts. MIA: Kyle McCord starts. BAL: Jacoby Brissett starts MNF.
- CLE: Deshaun Watson named the starter. KC: Mahomes practicing in full. LAC: Herbert Q (finger). SEA: Lock Q (oblique).
- IND: Jonathan Taylor was NOT traded. LAR: Puka Nacua DOUBTFUL.
- SuperContest W10 lines are posted: data/supercontest/week-10-lines.json. Note any podcast pick made at a contest line.

STEP 1: discovery since Tue 11/10 6:00 PM PT (free)
   `npm run youtube:sweep:capped -- --lookback-days 3` (no --run-gemini) plus direct channel checks.
   Already found but NOT extracted yet (do these first):
   - BettingPros "NFL Week 10 Early Picks & Line Movement Predictions (2026)" (published 11/09)
   - Ross Tucker "2026 NFL Week 10 PICKS & Trade Deadline REACTION!" (published 11/11; straight-up picks -> market "pickem_pick")
   Expected Thursday posts: Sharp or Square Thursday bets + Sharp Calls (Tue/Thu only, never Sunday episodes),
   Even Money Thursday line-move episode, Warren Sharp Week 10 Matchups, Action Network (Koerner/Anderson, Big Bets),
   BettingPros best bets / props shows, VSiN (Adam Burke). Fantasy-only and Week 9 recap shows: list them as skipped with the reason.
   Priority: BettingPros (best-graded podcast source in the mid-season post-mortem, +14.3u). Anytime-TD long shots and alt ladders
   from any show: extract them, but set note "low-trust market (post-mortem: podcast ATD picks 10-54)".

STEP 2: transcript + extract
   Captions (manual first, then auto); none -> local Parakeet ASR. Record transcript_source exactly.
   Staging: data/shadow-harness/antigravity-staging/youtube-<videoId>.json ("week": 10) + .captions.txt.
   Every pick needs a source_timestamp; coverage >= 90% of runtime else "partial" with the gap recorded.

STEP 3: verify before the digest
   python scripts/master-intel/verify_staging_quotes.py youtube-<id> [...]  -> zero "quote MISS" lines (new AND corrected files).
   Spot-read 3 picks per episode at their timestamps: side, line, speaker.

STEP 4: digest
   Copy data/podcasts/youtube-extracted-picks-2026-w10.json to .bak-20261112-pre-pass2a, then
   python scripts/master-intel/youtube_digest_from_staging.py --week 10
   Don't hand-edit the output. If the script drops units, best_bet, leans[] or the game-null futures, or pulls in non-Week-10
   staging files, report it and STOP (don't patch the script).

OUTPUTS: corrected + new staging JSONs (+ .captions.txt); rebuilt digest (+ .bak);
reports/intel/antigravity-w10-pass2a-thursday-podcast-sweep.md with: Step 0 change log, episode table (show, title, URL,
published PT, runtime, captions, disposition), TNF picks FIRST, then picks by game (units, best bets), leans by game,
futures/survivor separately, speakers left unattributed, line moves >= 1 point vs Pass 1 or the spoken line vs current market,
picks contradicting CURRENT FACTS, verifier output, $0 spend.
Finish with a summary of 10 lines or fewer, including a vote count per game (one vote per speaker, spreads/ML only).
```
