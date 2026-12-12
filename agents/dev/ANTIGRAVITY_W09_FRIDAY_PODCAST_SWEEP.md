# Antigravity request: Week 9 Friday podcast sweep (Pass 2b, run Fri 11/06 afternoon)

Paste the code block as the first message to Antigravity. Written by Claude 2026-11-06. Same rules as Pass 2a
(`ANTIGRAVITY_W09_THURSDAY_PODCAST_SWEEP.md`); differences: TNF is final (drop JAX@BAL), Friday injury/QB facts added,
discovery already ran (Andy, Fri 1:11 PM PT), so the episode list is fixed below.

```text
Platinum Rose, Week 9 (2026), FRIDAY podcast sweep (Pass 2b). Repo: E:\dev\projects\NFL_Dashboard.
Today is Fri 11/06. TNF JAX@BAL is FINAL (JAX 33-10): pass --final JAX@BAL to the digest and drop its picks.
Sunday early kickoff 6:30 AM PT (CIN@ATL, Madrid), then 10:00 AM PT. PIT and TEN are on bye. MNF BUF@MIN.
QB facts (flag any rationale that assumes otherwise): CLE Shedeur Sanders starts (Watson questionable, protocol). SEA Drew Lock starts
(Darnold OUT). ARI Gardner Minshew starts. MIN Carson Wentz starts (Murray out). PHI Tanner McKee. NYG J.J. McCarthy.
OUT (Friday): Mike Evans + Deebo Samuel (SF); A.J. Brown, Hunter Henry, TreVeyon Henderson (NE); Garrett Wilson (NYJ);
David Montgomery (HOU); Bam Knight (ARI); Brian Robinson Jr. (ATL); CJ Donaldson (NO). Flag picks that assume any of them play.

READ FIRST
- reports/intel/antigravity-w09-pass2a-thursday-podcast-sweep.md  (what Pass 2a covered)
- agents/dev/ANTIGRAVITY_W09_THURSDAY_PODCAST_SWEEP.md  (hard rules 1-6 and schema; follow them exactly)

GUARDRAILS: $0 spend (no Gemini API / --run-gemini / AssemblyAI / OpenAI); no Supabase writes, promotion or git commits;
team null for props; extract each episode once.

EPISODES TO EXTRACT (in this order; all are in data/podcasts/youtube-discovery-candidates-2026.json)
1. Warren Sharp - "(41-16, 72%) NFL Week 9 Best Bets & Player Props 2026"            youtube-Mu7rp2dud08  (Fri)
2. Action Network - "NFL Week 9 Best Bets: Player Props, SGPs & Longshots | Brandon's Playground"  youtube-BCjhcmBqSyU  (Fri)
3. BettingPros - "Top 10 NFL Player Props Picks for Week 9 | Prop Bets & TD Scorers"  youtube-EZOAMBBA8AE  (Fri)
4. Action Network - "NFL Week 9 Betting Preview & ATS Picks | The Favorites"          youtube-eHq820lcs8E  (Thu, missed by Pass 2a)
5. Ross Tucker - "Greg Cosell's 2026 NFL Week 9 PREVIEW: Part 2 + Jaguars-Ravens REACTION"  youtube-jRxxvVGGJBE  (film; picks unlikely:
   record leans/notes only, list "no picks" if none)
Skip (fantasy, not betting): Sal Vetri RB rankings (oR3gyu4NX4I), Action Network fantasy rankings (HqvBWWqOTtA).
Also check directly for anything posted Fri after 1 PM PT: Sharp or Square Friday, VSiN, Even Money, BettingPros Friday best bets.
Already in the w09 digest (skip): kq21OfxY1Mk, OtB_TD5uMgE, KjbSWUbYkeI, WbYwN5iWNGY, 1WvWNHJbOT0, F0YFKBQRENI, hd9zdjvmNUo, 0AX1W1o8D2k.

STEP 1: extract (same schema; units, best_bet, leans[], speaker rule 4). Coverage >= 90% of runtime, otherwise mark "partial".
STEP 2: verify: python scripts/master-intel/verify_staging_quotes.py youtube-<id> [...] -> zero "quote MISS" lines;
   spot-read 3 picks per episode at their timestamps.
STEP 3: digest: copy data/podcasts/youtube-extracted-picks-2026-w09.json to .bak-20261106-pre-pass2b, then
   python scripts/master-intel/youtube_digest_from_staging.py --week 9 --final JAX@BAL
   Don't hand-edit the output. If the script drops units, best_bet or leans[], report it and STOP.

OUTPUTS
- new staging JSONs (+ .captions.txt); rebuilt digest (+ .bak)
- reports/intel/antigravity-w09-pass2b-friday-podcast-sweep.md: episode table (show, date, runtime, coverage, picks/leans),
  picks by game (units, best bets), player props by game, leans, picks flagged against the Friday QB/OUT facts,
  unattributed speakers, verifier output, $0 spend confirmation.
Finish with a summary of 10 lines or fewer: best bets and units first, then props.
```
