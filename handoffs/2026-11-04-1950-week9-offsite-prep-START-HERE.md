# Handoff 2026-11-04 7:50 PM PT: Week 9 prep done offsite; TNF waits on Thursday captures (START HERE)

Repo `E:\dev\projects\NFL_Dashboard`, branch `claude/w5-prop-cards-2026-10-11`, origin at c1f7caa (pushed 6:30 PM).
Previous: `handoffs/2026-11-04-1740-postmortem-pipeline-built-tnf-thursday.md`. No wagers, no Supabase writes, no commits/pushes since c1f7caa.

## Done this evening
- **Week 8 PENDING legs settled** (Andy OK 6:50 PM): 3 placed (PIT TD u2.5 L, DET FG o1.5 W, Barkley 60+ R+R L) + 2 paper (Lamar 2+ pass TD L).
  Ticket results unchanged. Backups `data/official-picks/*.bak-claude-20261104-w8-pending-legs`. Supabase synced by Andy (296 rows).
- **Week 8 archive refresh** run by Andy (`weekly-archive.mjs --week 8 --refresh`).
- **Git repo repaired** by Andy (stale lock files removed; `git gc` + `fsck` clean). Claude runs only read-only git from the bridge now.
- **DK Predictions capture fixed** (`scripts/props/draftkings-prediction-dump-parse.mjs`, backup `.bak-claude-20261104-espnroster`): players missing from
  `roster-map-latest.json` now resolve from `espn-full-rosters-latest.json`, accepted only when the roster team is in that event. Tonight's capture passes
  (1,104 rows / 15 games); master written `data/generated/props/draftkings-predictions-live-2026-11-04-week9.json` (+ source-evidence mirror).
- **BKR capture hardened** (`scripts/props/cron-bkr-scrape.mjs`, backup `.bak-claude-20261104-timeoutdiag`): reload + 45 s retry, then saves
  screenshot/URL/title/NFL links to `data/generated/props/diagnostics/` and says if it looks logged out. Chrome on 9222 was running at the 6:50 PM failure.
- **Sunday/MNF slate packet** `reports/bets/2026-w09-slate-prep-packet.md` (14 games) from new generator `scripts/analysis/slate_prep_packet.py --week N`.
  News-checked QB notes at top: **SEA Darnold OUT (quad), Lock starts (Lock Q elbow)**; CLE Watson concussion protocol, DNP Wed; TB Mayfield full practice.
- **TNF build plan** `reports/bets/2026-w09-tnf-build-plan.md`: cash C1 (Fagnano U pass yds / Roquan 8+ / Oluokun 7+) and C2 branched on Tuten
  (in: Tuten rush o / Oluokun 7+ / Fagnano U; out: Rodriguez rush o / Roquan 8+ / JAX sacks 2.5+ or Fagnano INT), promo shapes, rule checks
  (C4: both cash tickets wait for the ~3:45 PM inactives). Week 9 card has an "Update Wed 11/04 ~7:30 PM PT" note.

## Thursday (onsite)
1. `node scripts/toolbox.mjs --cadence thursday`.
2. Captures: open the BKR Chrome (9222) and sign in if needed, then `runbkrprops.cmd`, `rundkprops.cmd`, `runbolprops.cmd`.
3. Claude prices the plan (floor -350), writes final tickets to the card, logs each with `ai_record.py add --week 9`.
4. ~3:45 PM PT inactives -> C2 branch -> roster gate -> Andy pastes slips.
5. Thu night or Sat by 5 PM: Antigravity Pass 2 podcast sweep (`agents/dev/ANTIGRAVITY_W09_PASS2_PODCAST_SWEEP.md`).

## Deferred
- Week 5-7 page narratives and W5/W6 AI records (picks are spread across several W5/W6 draft docs). Pages are accurate auto drafts.

## Commit batch when back (scoped; Andy runs on Windows)
```powershell
git add -- scripts/props/draftkings-prediction-dump-parse.mjs scripts/props/cron-bkr-scrape.mjs scripts/analysis/slate_prep_packet.py `
  reports/bets/2026-w09-slate-prep-packet.md reports/bets/2026-w09-tnf-build-plan.md reports/bets/2026-w09-card.md `
  data/research-intel/source-evidence/2026-11-04-draftkings-predictions-week9-props-parsed.json `
  data/official-picks/user-placed-wagers-2026.json `
  handoffs/2026-11-04-1740-postmortem-pipeline-built-tnf-thursday.md handoffs/2026-11-04-1950-week9-offsite-prep-START-HERE.md
git commit -m "Week 9 prep: DK capture roster fallback, BKR timeout diagnostics, slate packet, TNF build plan; settle Week 8 PENDING legs" `
  -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```
`data/official-picks/paper-wagers-2026.json` also changed (the 2 Lamar legs) but it already carried older uncommitted edits; review with
`git diff data/official-picks/paper-wagers-2026.json` before adding it. `scripts/props/README.md` has someone else's pending change; left out.
