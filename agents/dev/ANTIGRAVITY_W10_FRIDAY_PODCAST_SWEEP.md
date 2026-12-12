# Antigravity request: Week 10 Friday podcast sweep (Pass 2b, run Fri 11/13 afternoon)

Paste the code block as the first message to Antigravity. Written by Claude, Fri 11/13 ~3:50 PM PT.
Replaces the Thursday prompt (`ANTIGRAVITY_W10_PASS2_PODCAST_SWEEP.md`, Pass 2a, already done: see
`reports/intel/antigravity-w10-pass2a-thursday-podcast-sweep.md`). Same rules; differences: TNF is FINAL, discovery must run
(the candidates file was last refreshed Thu 1:32 PM PT), Friday injury/QB facts below.

```text
Platinum Rose, Week 10 (2026), FRIDAY podcast sweep (Pass 2b). Repo: E:\dev\projects\NFL_Dashboard.
Today is Fri 11/13. TNF WAS @ NYG is FINAL (WAS 24, NYG 21): pass --final WAS@NYG to the digest so its picks drop out.
Sunday: NE @ DET 6:30 AM PT (Munich), main window 10:00 AM PT, late 1:05/1:25, SNF PIT @ CIN. MNF LAC @ BAL. Byes: CHI, DEN, PHI, TB.
Deadline: report + rebuilt digest by 7:30 PM PT tonight (the Master Intel build waits on it).

READ FIRST
- reports/intel/antigravity-w10-pass2a-thursday-podcast-sweep.md  (what Pass 2a covered; copy its format)
- agents/dev/ANTIGRAVITY_W10_PASS2_PODCAST_SWEEP.md  (HARD RULES 1-7 and schema; all still binding)
- docs/antigravity/CANONICAL_EXTRACTION_PIPELINE.md

GUARDRAILS: $0 spend (no Gemini API / --run-gemini / AssemblyAI / OpenAI; local Parakeet ASR is fine); no Supabase writes,
promotion or git commits; team null for props; extract each episode once.

HARD RULES (short form): 1 price null unless SPOKEN, never -110. 2 units when spoken; "best bet" -> best_bet true.
3 line = the number the speaker says, else null + note. 4 speaker only if named at that turn, else "<show> (both hosts)" /
"<show> (speaker not attributable)". 5 leans -> leans[]. 6 quote = verbatim caption substring. 7 futures/awards/win totals ->
game null. Anytime-TD long shots and alt ladders: extract, note "low-trust market (post-mortem: podcast ATD picks 10-54)".

CURRENT FACTS (Fri 11/13; flag any pick whose rationale contradicts these, with the episode's published time)
- MIN: Kirk Cousins STARTS at GB (named Fri). Kyler Murray OUT. Also OUT: T.J. Hockenson, Jauan Jennings, LB Blake Cashman.
  Jordan Addison Q.  GB: Josh Jacobs OUT.
- SEA: Drew Lock starts (Darnold OUT).  CLE: Deshaun Watson starts.  LV: Fernando Mendoza starts.  MIA: Kyle McCord starts.
  BAL: Jacoby Brissett starts MNF (Lamar on IR).  LAC: Herbert expected to play (finger, non-throwing hand).
  ARI: QB per Wed reports is rookie Carson Beck; our feed is inconsistent, so VERIFY and note what each show assumes.
- OUT/IR (Friday feed): NE TreVeyon Henderson; ATL Zachariah Branch (Brian Robinson IR); HOU Marvin Harrison Jr., Brevin Jordan,
  LB Azeez Al-Shaair, DE Danielle Hunter; TEN Carnell Tate; SF Brandon Aiyuk; DAL Jake Ferguson; LAR Puka Nacua (IR);
  IND Alec Pierce (IR), Mo Alie-Cox; NO CJ Donaldson (Travis Etienne IR); DET S Kerby Joseph, CB D.J. Reed.
- Questionable: A.J. Brown, Rhamondre Stevenson (NE); Amon-Ra St. Brown (DET); Kenneth Walker III (KC); Garrett Wilson (NYJ);
  Deebo Samuel (SF); Ladd McConkey (LAC); Rashod Bateman (BAL); Tyjae Spears (TEN). Picks on these: note "Q - check inactives".
- IND: Jonathan Taylor was NOT traded.
- SuperContest W10 lines: data/supercontest/week-10-lines.json. Note any pick made at a contest line.

ALREADY IN THE W10 DIGEST (skip): C4EGJDqCerY, gPvvFoj26CY, pLohunqs7es, T0GY7nhyhzs, -_DSqkusksQ, lM-iEknXgHc,
IDhp2X0rg0A, 3iNIqQKbRzc, nIO5K0aAtMg, fs0pAxKtD10.

STEP 1: discovery since Thu 11/12 1:30 PM PT (free)
   `npm run youtube:sweep:capped -- --lookback-days 2` (no --run-gemini) plus direct channel checks.
   Expected Friday posts: Warren Sharp Week 10 Best Bets & Props (Fri), Action Network (Brandon's Playground props/SGPs,
   The Favorites ATS, Big Bets), BettingPros Friday props / best bets / TD scorers, Sharp or Square Friday, VSiN (Adam Burke),
   Even Money Friday, Ross Tucker (Greg Cosell preview, film: leans/notes only), Sal Vetri (fantasy: skip).
   Priority: BettingPros (best-graded podcast source, +14.3u), then Warren Sharp, Action Network.
   List fantasy-only and recap shows as skipped with the reason.

STEP 2: transcript + extract
   Captions (manual first, then auto); none -> local Parakeet ASR. Record transcript_source exactly.
   Staging: data/shadow-harness/antigravity-staging/youtube-<videoId>.json ("week": 10) + .captions.txt.
   Every pick needs a source_timestamp; coverage >= 90% of runtime, else "partial" with the gap recorded.

STEP 3: verify
   python scripts/master-intel/verify_staging_quotes.py youtube-<id> [...]  -> zero "quote MISS" lines.
   Spot-read 3 picks per episode at their timestamps: side, line, speaker.

STEP 4: digest
   Copy data/podcasts/youtube-extracted-picks-2026-w10.json to .bak-20261113-pre-pass2b, then
   python scripts/master-intel/youtube_digest_from_staging.py --week 10 --final WAS@NYG
   Don't hand-edit the output. If the script drops units, best_bet, leans[] or game-null futures, keeps WAS@NYG picks,
   or pulls in non-Week-10 staging files, report it and STOP (don't patch the script).

OUTPUTS: new staging JSONs (+ .captions.txt); rebuilt digest (+ .bak);
reports/intel/antigravity-w10-pass2b-friday-podcast-sweep.md with: episode table (show, title, URL, published PT, runtime,
captions, disposition), picks by game (units, best bets), player props by game, leans, futures separately, picks flagged
against CURRENT FACTS, unattributed speakers, line moves >= 1 point vs the spoken line, verifier output, $0 spend,
and the digest counts before vs after (picks / leans / dropped / context).
Finish with a summary of 10 lines or fewer: best bets and units first, then props, then a vote count per game
(one vote per speaker, spreads/ML only, Pass 2a + 2b combined).
```
