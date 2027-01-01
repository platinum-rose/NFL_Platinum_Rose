# Antigravity request: Week 17 Pass 2 (Thursday) podcast sweep
Written by Claude Team 2, Thu 12/31 ~2 PM PT, from the Pass 1 prompt. Paste the code block as the first message in a fresh Antigravity session.

```text
Platinum Rose, Week 17 (2026), Pass 2 (Thursday): podcast sweep. Repo: E:\dev\projects\NFL_Dashboard. Today is Thu 12/31.
Goal: transcribe, extract and stage every Week 17 betting episode posted since Pass 1 (Wed 12/30 10:15 AM PT).
Deadlines (PT): BAL @ CIN picks by 4:15 PM today (kickoff 5:15 PM). Everything else by Fri 1/1 12:00 PM. Partial results are fine.
Priority: BAL @ CIN, then Sat 1/2 (WAS @ JAX 1:30 PM, KC @ LAC 5:00 PM), then Sun/Mon, futures, survivor.

READ FIRST
- agents/dev/ANTIGRAVITY_W17_PASS1_PODCAST_SWEEP.md: its GUARDRAILS, HARD RULES 1-6 and steps A2-A4 are binding here too.
- agents/dev/ANTIGRAVITY_W09_PASS2_PODCAST_SWEEP.md (NEW HARD RULES), docs/antigravity/CANONICAL_EXTRACTION_PIPELINE.md
- reports/intel/antigravity-w17-pass1-podcast-article-sweep.md (copy its format)
- data/expert-tracking/preferred-experts-2026.json and excluded-experts-2026.json

GUARDRAILS (short form)
- $0: no Gemini API, no --run-gemini, no AssemblyAI, OpenAI or Anthropic API. Local Parakeet ASR is fine.
- No Supabase writes at all this pass. No git commits. No promotion. No bets or contest entries.
- Never overwrite a staging file. ESPN returned 403 to this laptop: don't loop or work around it.

EPISODES ALREADY FOUND. "C" = captions already in scratch/yt-1231/<id>.en-orig.json3; use those, don't download again.
 1. BAL @ CIN FIRST:
    NwqYwpNlBos C Even Money props + parlays | fV3QjGsFuug C Action BAL-CIN clip (same talk is inside kUquU90VWFs: extract once)
    nFuqzzj_FK8 C Action Touchdown Show | 0boksMxJCxg C VSiN Fezzik hour | WWB3xrVUNP8 C Cosell preview
    2M_oiHdDcNw, mNocmCugYkA, pM2e9-FLGX8 C Joe Holka | -q2Z7_6P_pI C Action TD short
 2. FULL SLATE:
    9dTRnk4KTes The Favorites W17 preview: NO captions at 1 PM PT. Recheck, then Parakeet. Highest-value gap.
    3LXl_Wgn2hQ C Sharp or Square | kUquU90VWFs C Action W17 preview | PloYksgs_Gc C VSiN MegaPod
    eTplnwO9yIk C Warren Sharp best bets | cwHUzZyAQZI C BettingPros SNF
 3. NOT OPENED YET: LfD7ce8aFbM VSiN moneylines | fsGB3t8c3UM VSiN trends | 0ji8mqhfJu4 Joe Holka incentives
 4. CLIPS, duplicates of the shows above (log, don't extract twice): FxM_g_J-9Bg, KRWW6-D93dQ. Check j_JR5Mi85Rg, 5-RGv4EnbUs and
    yo7JDOJyPNE against 9dTRnk4KTes; stage them only if their picks are not in it.
 5. SKIP: KtgC42BOoR0 (fantasy rankings), OqvF-hiKCwk (fantasy), NBA videos.

A1 DISCOVERY: node scripts/youtube-podcast-sweep.js --lookback-days 2 --max-per-run 60   (never --run-gemini)
   That sweep missed 12 videos since Wed. Also read the channel feeds directly
   (https://www.youtube.com/feeds/videos.xml?channel_id=<id>): Action Network UCLbe62TJjEM1a7gnvTIsxkw, VSiN
   UCTZVetvz6GVreC_N4fp92VA, Joe Holka UCkz9wOHIZR62kbQ1600htZQ, Ross Tucker UCJnAJWzQVTyR9AfAPGZLF1g, BettingPros
   UC8hVLL1dC1NjEtL1208U--g, Sharp or Square UCzWldAuZDg1ctieD_SJdDSw, Warren Sharp UC5Me5Jw0nSj1qF6ZfibrFMw.
   AUDIO-ONLY RSS (not checked since Pass 1): The Favorites, PFF NFL Podcast, Move the Sticks (Week 17 picks, published VTT),
   Action Network, SportsLine, FantasyPros, VSiN. State which had nothing new. Same episode in two places: extract once.
   New downloads: --sub-langs en-orig only, at least 15 seconds apart. Never use Sunday Sharp or Square bets.
A2 STAGE: data/shadow-harness/antigravity-staging/youtube-<id>.json + .captions.txt, "week": 17, same schema as Pass 1.
   Audio-only: youtube-audio-<show-slug>-<yyyymmdd>.json. Read each transcript in full, coverage >= 90% or mark "partial".
A3 VERIFY: python scripts/master-intel/verify_staging_quotes.py youtube-<id> [...]  -> zero "quote MISS" lines. Spot-read 3 per show.
A4 DIGEST: copy data/podcasts/youtube-extracted-picks-2026-w17.json to .bak-20261231-pre-pass2, then
   python scripts/master-intel/youtube_digest_from_staging.py --week 17
   No Pass 1 row may be lost (76 picks / 28 leans before this run). If rows, units, best_bet or leans drop, report and STOP.
A5 CROSS-CHECK, don't merge: data/podcasts/youtube-extracted-picks-2026-w17-thu-addendum.json is Claude's quick read (80 picks, 5 leans).
   List picks in one file but not the other, and any line, side or speaker mismatch. Unclear there: Action TD host's name;
   Kmet or Loveland; Savion Williams or Zay Jones; the MegaPod speaker on MIN-NYJ under 38.5.
A6 LINE MOVES: compare each SPOKEN side/total with data/generated/props/bookmaker-gamelines-2026-12-30-week17.raw.txt; flag >= 1 point.
   BAL @ CIN is newer: CIN -11 / 51.5 (Bookmaker, Thu 10:48 AM). Don't use public/schedule.json.

QB / AVAILABILITY (Thu 12/31): NYG Winston (McCarthy out). MIA McCord (Willis out for season). PIT Allar. NO Rattler (Shough IR).
   NE DeVito (Maye missed practice again). BAL Brissett. NYJ Geno Smith practicing, undecided vs Klubnik. ATL: confirm the starter.
   BAL OUT: Hamilton, Humphrey, Awuzie, Stanley. CIN OUT: Dax Hill, Risner, Stewart, C. Johnson, Bozeman; Chase Brown plays.
   DAL Lamb in concussion protocol. DET Gibbs not seen at Thursday practice. Check data/player-availability/latest.json for changes.
   Flag any pick that assumes a different player status, and give each episode's published time (PT).

NO ARTICLE STEP: Claude refreshed articles at 1:14 PM PT and the scheduled ingest is running.

OUTPUT
- Staging files, the rebuilt w17 digest, and reports/intel/antigravity-w17-pass2-podcast-sweep.md: episode table (extracted / skipped +
  reason / partial), picks by game with units and best bets, leans, QB flags, line moves, cross-check differences, verifier output, $0 confirmation.
- By 4:15 PM PT: first post a BAL @ CIN summary of 10 lines or fewer, then continue with the rest.
- Finish with 12 lines or fewer: episodes found/extracted/skipped, picks, leans, flags, paths.
```
