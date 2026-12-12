# Antigravity request: Week 9 Thursday midday podcast sweep (Pass 2a, run Thu 11/05 before TNF)

Paste the code block as the first message to Antigravity. Written by Claude 2026-11-05. Same rules as
`ANTIGRAVITY_W09_PASS2_PODCAST_SWEEP.md`; differences: TNF is not final yet (keep its picks), TNF picks reported first,
SEA/CLE QB news added. The Thu night / Sat Pass 2 then only covers episodes released after this run.

```text
Platinum Rose, Week 9 (2026), THURSDAY MIDDAY podcast sweep (Pass 2a). Repo: E:\dev\projects\NFL_Dashboard.
Today is Thu 11/05. TNF JAX@BAL kicks off 5:15 PM PT and is NOT final: keep its picks (do NOT pass --final JAX@BAL).
Sunday early kickoff 10:00 AM PST. PIT and TEN are on bye.
QB facts (flag any rationale that assumes otherwise): BAL QB Joe Fagnano (Lamar, Huntley IR). PHI QB Tanner McKee (Hurts IR).
NYG: Dart IR. SEA: Sam Darnold OUT (quad), Drew Lock starts (Lock questionable, elbow) - news broke Wed 11/04 afternoon, so any
SEA pick recorded before that may assume Darnold: flag it with note "pre-Darnold-news". CLE: Deshaun Watson concussion protocol (DNP Wed).

PRIORITY: TNF FIRST. By 2:30 PM PT, post a short TNF-only report (reports/intel/antigravity-w09-tnf-podcast-picks-2026-11-05.md):
every JAX@BAL pick and lean from new episodes (side/total/props, line as spoken, units, speaker per rule 4, timestamp URL).
Then continue with the full slate.

READ FIRST
- reports/intel/w09-podcast-veracity-2026-11-04.md  (what went wrong in Pass 1)
- data/podcasts/youtube-extracted-picks-2026-w09.claude-verified.json  (per-pick verdicts, missed_picks, dropped_leans)
- agents/dev/ANTIGRAVITY_W09_PASS2_PODCAST_SWEEP.md  (Step 0 corrections + hard rules; follow them exactly)
- agents/dev/ANTIGRAVITY_W08_SATURDAY_PODCAST_SWEEP.md  (schema)

GUARDRAILS: $0 spend (no Gemini API / --run-gemini / AssemblyAI / OpenAI); no Supabase writes, promotion or git commits;
team null for props; extract each episode once (audio + short URLs count as the same episode).

HARD RULES (from the Pass 1 review)
1. price: null unless a price is SPOKEN. Never fill -110.
2. units: record whenever spoken; "best bet" -> best_bet: true.
3. line: the number the SPEAKER says, not public/schedule.json; none spoken -> null + note.
4. speaker: a name only if the transcript names the speaker at that turn; joint endorsement -> "<show> (both hosts)";
   otherwise "<show> (speaker not attributable)". You are reading captions: never claim on-screen identifiers.
5. leans ("lean", "gravitating", "if you made me pick", survivor opinions) go in leans[], not extracted_picks.
6. quote: a verbatim substring of the captions; paraphrase goes in rationale.

STEP 0: apply the Pass 1 corrections exactly as listed in STEP 0 of ANTIGRAVITY_W09_PASS2_PODCAST_SWEEP.md
   (4 staging files: youtube-kq21OfxY1Mk, -WbYwN5iWNGY, -KjbSWUbYkeI, -OtB_TD5uMgE).

STEP 1: discovery since Wed 11/04 noon PT
   `npm run youtube:sweep:capped -- --lookback-days 2` (no --run-gemini) plus direct channel checks.
   Expected today/yesterday: Sharp or Square Thursday (bets + Sharp Calls), Ross Tucker "Week 9 PICKS" (if not already extracted),
   Even Money Thursday line-move episode, Warren Sharp Matchups (Thu), Action Network TNF preview / Big Bets, BettingPros TNF props
   and best bets, VSiN TNF. Episodes already in the w09 digest: skip. Shows with no picks: list them as "no picks" (don't skip silently).

STEP 2: extract (same schema + fields above). Coverage >= 90% of runtime, otherwise mark "partial".

STEP 3: verify before the digest
   python scripts/master-intel/verify_staging_quotes.py youtube-<id> [...]   -> zero "quote MISS" lines.
   Spot-read 3 picks per episode at their timestamps (side, line, speaker).

STEP 4: digest: copy data/podcasts/youtube-extracted-picks-2026-w09.json to .bak-20261105-pre-pass2a, then
   python scripts/master-intel/youtube_digest_from_staging.py --week 9
   Don't hand-edit the output. If the script drops units, best_bet or leans[], report it and STOP (don't patch the script).

OUTPUTS
- TNF report (by 2:30 PM PT): reports/intel/antigravity-w09-tnf-podcast-picks-2026-11-05.md
- corrected/new staging JSONs (+ .captions.txt); rebuilt digest (+ .bak)
- reports/intel/antigravity-w09-pass2a-thursday-podcast-sweep.md: Step 0 correction log, episode table (show, date, runtime, coverage,
  picks/leans), picks by game (units, best bets), leans by game, SEA picks flagged pre-Darnold-news, line moves >= 1 point vs
  public/schedule.json, unattributed speakers, verifier output, $0 spend confirmation.
Finish with a summary of 10 lines or fewer, TNF picks first.
```
