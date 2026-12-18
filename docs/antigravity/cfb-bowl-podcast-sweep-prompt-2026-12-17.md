# Antigravity prompt — CFB bowl podcast + article sweep (both CFB lanes) — refreshed 2026-12-17 19:15 PT
Supersedes cfb-bowl-podcast-sweep-prompt-2026-12-11.md (kept for history). Andy pastes the block below into Antigravity.

```text
Resume in E:\dev\projects\NFL_Dashboard.

Read first (nothing else to orient):
- docs/antigravity/CANONICAL_EXTRACTION_PIPELINE.md
- reports/cfb-bowls/STATE-bowl-mania-2026.md (Bowl Mania card, game numbers 1-47, lock times)
- reports/cfb-bets/STATE-cfb-bets-2026.md and the newest reports/cfb-bets/*-cfb-proposals.md (CFB betting lane: plays/leans)
- data/podcasts-cfb/manifest.json (episodes already pulled; their transcripts are in data/podcasts-cfb/<show>/*.txt)
- config/cfb-podcast-sources.json

Step 1 (free, no transcription): refresh publisher transcripts:
  node scripts/cfb-bets/cfb-podcast-sweep.mjs --since 2026-12-06 --from <next lock date> --to <+1 day> --tag <YYYYMMDD>
  Big Bets On Campus ships VTT transcripts in its feed, so its episodes need no local transcription.
Step 2: transcribe ONLY the episodes the sweep lists under "Needs transcription" (manifest needs_transcription=true), with the
  existing free local pipeline (Parakeet/M6). Save under data/podcasts-cfb/<show>/ next to the others, same base name, .txt.
  Priority shows: The College Football Experience (SGPN; Apple id 1494554560), Sports Gambling Podcast bowl episodes,
  VSiN college shows, Action Network YouTube bowl/CFP lives. No paid transcription or paid model/API calls; if anything paid
  would be needed, report it and stop.
Step 3: articles since 12/6: Action Network bowl/CFP picks + Stuckey's Bowl News / Opt Out Tracker; BettingPros NCAAF;
  SBD opt-out tracker (sportsbettingdime.com/news/college-football/2026-bowl-opt-out-tracker-players-injuries/).

Required output:
- reports/cfb-bowls/antigravity-cfb-intel-<YYYYMMDD>.md: one table keyed to Bowl Mania game numbers 1-47: game #, bowl,
  side discussed, classification (explicit pick / lean / fade / pass / total-only / market_context / news), speaker (name if
  the episode makes it clear, else Speaker N), source + timestamp, one-line paraphrase. NEWS section first (opt-outs, portal,
  QB status, coaching changes, eligibility).
- Two flag lists at the end: (a) items that contradict the current Bowl Mania card (S4e); (b) items that bear on the CFB
  betting lane's PLAYS/LEANS for the next window (QB/opt-out news first; expert sides are context only, expert totals are a flag).
- Priority by lock: 12/19 CFP (#7 Iowa-Tennessee, #8 Boise-Texas, #9 Texas Tech-Miami: Castellanos eligibility), then
  12/20-12/23 bowls (#10-#16 incl. #11 Texas State QB Brad Jackson, #12 Miami (OH) QB, #14 Washington QB Demond Williams),
  then #21 Northwestern, #36 USC, #42 Memphis, #37 Missouri opt-outs.
- Update docs/antigravity/source-inventory-and-freshness-latest.md with processed/skipped CFB sources.

Do not: change any card, confidence points, ESPN entry, proposal file or STATE file; promote anything to official picks;
write to data/podcasts/ (NFL corpus), data/podcasts/actionable_betting_recommendations_2026.json, ledgers, bankroll,
odds caches or Supabase; quote more than a short phrase from any source (paraphrase).

Closeout report: sources processed/skipped (why), files written, games with new intel, contradictions, gaps, commands used,
and confirmation of no card/proposal/ledger/bankroll/Supabase mutation. Re-run before each lock window: 12/20, 12/25, 12/28, 12/31.
```
