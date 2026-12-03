# Podcast ingest investigation (Thu 2026-12-03, Claude)

## Bottom line
There are two podcast pipelines, and only the paid one runs on its own.
1. **Antigravity $0 sweep (canonical since W7; OPERATIONS_MAP):** YouTube captions, else local Parakeet ASR; extraction by the Antigravity session's own model; output `data/shadow-harness/antigravity-staging/youtube-<id>.json` -> `scripts/master-intel/youtube_digest_from_staging.py --week N` -> `data/podcasts/youtube-extracted-picks-2026-wNN.json`. **No paid APIs.** It runs only when Claude writes a weekly prompt (`agents/dev/ANTIGRAVITY_Wxx_*.md`) and Andy pastes it into Antigravity. **Last prompt: W11 Tuesday (11/18); last staging output 11/21. Nothing for W12 or W13.** It is not in STATE.md, HANDOFF.md or NFL_WEEKLY_CARD_PROCESS.md, so it gets skipped silently whenever a session doesn't think of it.
2. **Legacy automated pipeline (`agents/podcast-ingest.js`):** Windows task `NFL_Dashboard_Podcast_Ingestion_Sync` (podcast-ingestion-sync.cmd, 6:30 AM + 2:30 PM daily; scripts/setup-all-nfl-scheduled-tasks.ps1) plus `scripts/overnight.js`. GitHub Actions cron is commented out. Writes Supabase `podcast_episodes`/`podcast_transcripts`/`user_picks`. This is what the cadence reports describe as "the podcast ingest", and it was never retired or switched to $0 when Antigravity became canonical.

## Why the legacy pipeline keeps failing
- 9 of 11 feeds have `needs_diarization = true` (The Favorites, Sharp or Square, Even Money, Action Network, Athletic Football Show, Move the Sticks, PFF, BettingPros, Sharp Football). Diarized feeds skip free Groq by design: **Gemini audio first, then AssemblyAI**.
- Gemini prepaid credits are depleted (HTTP 402), so every diarized episode falls through to AssemblyAI, whose balance is negative. Only the 2 non-diarized feeds can use free Groq.
- `MAX_PER_RUN` defaults to 3, so the queue never drains.
- Supabase `podcast_episodes` by discovery week: done 22 (wk 11/9) -> 3 (11/16) -> **0 (11/23, 11/30)**; AssemblyAI "balance is negative" errors on 1-10 episodes a week since 10/12; pending backlog 17-31 per week.
- The same depleted Gemini key also zeroes pick extraction in the Twitter bookmarks agent (agents/twitter-bookmarks-agent.js is Gemini-only for OCR/extraction).
- AssemblyAI going *negative* means it billed past the prepaid balance before refusing.

## Cost reference (docs/antigravity/GEMINI_AUDIO_MIGRATION_SPEC.md)
Gemini Flash audio ~$0.006 per 30-min episode (~$2 per season); AssemblyAI + GPT-4o ~$0.17/hr episode (~$30 per season). Antigravity sweep: $0.

## Fix options (Andy decides)
A. **Antigravity-only (recommended):** make the $0 sweep a fixed cadence step (Tue night pass 1, Fri pass 2), generated from one template so no hand-written weekly prompt is needed; put the legacy task in $0 mode (no AssemblyAI fallback; diarized feeds via free Groq without speaker labels, or skipped) so it stops failing and alerting.
B. **Keep the automated pipeline as well:** top up Gemini (~$10 covers the season at spec rates and also fixes bookmark pick extraction), drop the AssemblyAI fallback so it can't go negative again, raise MAX_PER_RUN.
C. Both: A plus a small Gemini top-up for the bookmarks agent only.

## Decision and changes (Andy 2026-12-03: option A, Antigravity-only)
- `scripts/master-intel/make_antigravity_sweep_prompt.py`: one template for Pass 1 (Tue) / Pass 2 (Thu/Fri); slate, byes, TNF, deadline and lookback filled from data. First output: `agents/dev/ANTIGRAVITY_W13_PASS2_PODCAST_SWEEP.md`.
- `agents/podcast-ingest.js`: zero-spend by default (`PODCAST_ALLOW_PAID=1` restores the old chain). Diarized feeds use free Groq without speaker labels; no Gemini audio, AssemblyAI or OpenAI Whisper; pick extraction skipped (`model_used ...+skipped-zero-spend`); exits cleanly if no GROQ_API_KEY. Backup: `agents/podcast-ingest.js.bak-claude-20261203-zerospend`. Tests: extractionMerge, extractionProviders, podcastDiarizeBackfill 30/30 pass. Not exercised live (device can't reach supabase.co); first real check is the 2:30 PM / next 6:30 AM Windows task run.
- Cadence: new section in docs/NFL_WEEKLY_CARD_PROCESS.md; STATE.md carries the weekly pass status.
- Not changed: Twitter bookmarks agent still uses Gemini for OCR/pick extraction (dead while credits are 0); bookmarks are read by hand in the browser instead. The AssemblyAI negative balance is still owed on that account; topping it up is optional now.
