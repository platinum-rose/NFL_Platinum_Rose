# Handoff 2026-11-05 7:50 PM PT: Week 9 Sunday intel refresh (START HERE)

Repo `E:\dev\projects\NFL_Dashboard`, branch `claude/w5-prop-cards-2026-10-11`, origin c1f7caa. No wagers, Supabase writes, commits or pushes since.
Previous: `handoffs/2026-11-04-1950-week9-offsite-prep-START-HERE.md`.

## TNF
- No new tickets placed (FDP N1/N2a/N2b promo tickets were already live). Inactives: JAX - CJ Williams, Huzzie, Silmon-Craig, W. Williams (Tuten, Walker active);
  BAL - Wiggins, Sarratt, Hawkins, E. Jones, Peebles, Slovis (Fagnano starts). AI C1 logged unplaced (`w09-tnf-c1-beo`). Grade Tuesday.
- BKR capture: logged out (diagnostics in `data/generated/props/diagnostics/`). Sign in to the 9222 Chrome before the next BKR capture.

## Done today
- **FTN Stats IQ Week 9** (stats through W8): 36 tables from Andy's Chrome -> `data/research-intel/source-evidence/2026-11-05-ftn-stats-iq/`;
  context rebuilt `--week 9` (36 tables, 4,704 rows, 0 unmapped; GP matches the schedule for all 32 teams). Backup `...latest.json.bak-claude-20261105-pre-w9`.
  Old Downloads exports moved by Andy to `source-evidence/2026-11-05-ftn-old-downloads/`; the 36 new CSVs are still in Downloads.
- **SuperContest Week 9 lines** -> `data/supercontest/week-09-lines.json` (+ latest.json; backup `latest.json.bak-claude-20261105-w9`). Source: public sheet via web
  fetch (VM can't reach the site); confirm against the official sheet. **ARI +12.5 vs BEO +8.5 = 4 pts**; HOU +1; WAS +1; NYG -3.5 is 0.5 worse than market.
  `sync-live-market-lines.mjs` still needs Supabase snapshots (run on Windows).
- **Podcasts:** Antigravity Pass 2a done (`reports/intel/antigravity-w09-pass2a-thursday-podcast-sweep.md`, TNF report too). Digest builder
  `scripts/master-intel/youtube_digest_from_staging.py` now carries units / best_bet / leans (backup `.bak-claude-20261105-units`); digest rebuilt:
  same 56 picks, 22 with units, 10 best bets, 26 leans (backup `youtube-extracted-picks-2026-w09.json.bak-claude-20261105-pre-units`).
- **Slate packet** regenerated with SuperContest column + value, FTN matchup table (DVOA / rush DVOA / pressure with ranks), podcast units/best bets/leans,
  and a news-notes file `reports/bets/2026-w09-slate-qb-notes.md` (SEA Lock, MIN Wentz, CLE Watson, TB/NYG/NYJ/PHI practice news).
- Week 9 card: "Update Thu 11/05 ~7:45 PM PT".

## Friday (onsite)
1. `node scripts/toolbox.mjs --cadence friday` (final injury reports, starters, secondary matchups, props intel, FTN step, prediction markets, alpha packet).
2. `node scripts/sync-live-market-lines.mjs` (SC vs market, needs Supabase).
3. Master Intel synthesis + SuperContest five (ARI +12.5 is the headline edge).
4. Sunday prop captures Saturday; BKR sign-in first.

## Commit batch (Andy, scoped) - add to the 11/04 7:50 PM list
scripts/master-intel/youtube_digest_from_staging.py scripts/analysis/slate_prep_packet.py reports/bets/2026-w09-slate-prep-packet.md
reports/bets/2026-w09-slate-qb-notes.md reports/bets/2026-w09-card.md agents/dev/ANTIGRAVITY_W09_THURSDAY_PODCAST_SWEEP.md
data/supercontest/week-09-lines.json data/supercontest/latest.json data/official-picks/ai-proposals/2026-w09.json
data/podcasts/youtube-extracted-picks-2026-w09.json data/research-intel/source-evidence/2026-11-05-ftn-stats-iq/
data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json (if tracked) handoffs/2026-11-05-1950-week9-sunday-intel-START-HERE.md
