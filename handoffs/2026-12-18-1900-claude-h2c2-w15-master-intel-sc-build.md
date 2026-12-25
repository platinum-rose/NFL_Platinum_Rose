# Platinum Rose NFL: Week 15 SuperContest + Master Intel build (Fri 12/18 handoff)

You are the Claude team building the Week 15 SuperContest report and the Master Intelligence report for Andy's NFL_Dashboard repo ("Platinum Rose"). The intel pass, the final gate and the per-game syntheses are done or finishing. Your job is runbook steps 4-8: pull in every Week 15 output, quant refresh, digest + card + pitches, narratives, build both reports, QA, and a short summary. Do not redo intel gathering.

## STATUS: what is unfinished (Team 2 stopped at 6:45 PM Fri 12/18 on Andy's instruction)
| # | Item | State | Owner now |
|---|---|---|---|
| 1 | Final gate (friday) | DONE: GREEN 6:18 PM (0 required, 8 advisory) | none |
| 2 | Synthesis queues (sides + props, BKR 12/18) | DONE | none |
| 3 | Sides syntheses, 15 games | DONE 15/15 + RUNLOG | none |
| 4 | **Props syntheses, 15 games** | **NOT DONE 0/15** (all sessions hit the spend limit, nothing written) | you |
| 5 | Quant refresh (fri3 fair lines, SEA ADJ check, margin sims) | NOT STARTED | you |
| 6 | Weather refresh before Under verdicts | NOT STARTED (last file 12/18 afternoon) | you |
| 7 | Digest + card + master pitches (incl. 7e ATD 7-leg, 8a FTD parlay) | NOT STARTED | you |
| 8 | Narratives, expert narratives, SC five pitches | NOT STARTED | you |
| 9 | build.py + check_sc_report + PDF | NOT STARTED | you |
| 10 | QA §6, temp-index commit, STATE.md entry, ≤15-line summary | NOT STARTED | you |
| 11 | STATE.md entry for the props failure + this handoff | NOT WRITTEN (add one when you start) | you |
| 12 | Queue field `youtube_picks_approved` mislabeling (holds unapproved podcast picks) | OPEN code fix in `scripts/intel/build-game-synthesis-queue.py` (fix after the build, not during) | you / later |
| 13 | Andy decisions: R12-1 exceptions for BKR 743353593 + 743357437; review of the podcast pick files | WAITING ON ANDY | Andy |
| 14 | Git push of local commits (through 36f63b5e and the parallel CFB commit f642e82d) | WAITING ON ANDY | Andy |

**Git warning:** the main git index has staged changes from a parallel session, including staged deletions (`agents/dev/ANTIGRAVITY_W14_PASS1_PODCAST_SWEEP.md`, `config/cfb-*.json`) and modified `.gitignore`/`STATE.md`. Do not commit with the main index or touch those staged entries. Commit only through the temp index, with named files.

## Access
- Repo: Windows `E:\dev\projects\NFL_Dashboard`. From the Linux VM: `cd $HOME/mnt/dev/projects/NFL_Dashboard; export TMPDIR=$PWD/scratch/tmp` at the start of every device_bash call.
- VM limits: no deletes; the proxy blocks Supabase, ESPN via Node fetch, jina, open-meteo. Anything that needs those, or the `.venv` (Python 3.12), runs on Windows through Desktop Commander `start_process` (PowerShell, cwd E:\dev\projects\NFL_Dashboard).
- build.py runs on Windows: `.venv\Scripts\python.exe scripts/master-intel/build.py --week 15 --date 2026-12-18`.
- PDF: the device has no Chromium. Stage the html into the cloud container, run `scripts/master-intel/export_pdf.py` there, commit the pdf back to `dist/`.

## Read first (in order)
1. `STATE.md` (latest dated entries, 12/18: gate GREEN, run started)
2. `agents/dev/WEEKLY_INTEL_REPORT_RUN_PROMPT.md`: the runbook. You start at Step 4.
3. `docs/MASTER_INTEL_REPORT_RUNBOOK.md` §6 (QA) and `docs/BETTING_LESSONS_LEARNED.md`
4. `agents/dev/WEEKLY_SYNTHESIS_SESSION_PROMPT.md`, `agents/dev/PITCH_PUSHBACK_AGENT.md`, `agents/dev/PROP_STACK_AGENT.md`
5. `reports/analysis/week15-intel/2026-12-18-fri-intel-pass6.md` (Friday intel pass summary)

## Hard rules (non-negotiable)
- No wagers, account actions, Supabase writes, paid API/model calls (no Gemini, no AssemblyAI), publication (artifact, Drive, client send) or git push without Andy's per-action OK.
- Paper recs go to the recommendation ledger only. Never touch `data/official-picks/user-placed-wagers-2026.json`, bankroll or the futures ledger.
- Never state a player's team, role or status from memory: roster gate + live search. build.py runs the strict roster gate; on BLOCK, fix names in the source files. Never `--allow-roster-issues` without Andy.
- The gate is GREEN, so finish the run. Later gate-style issues go in the report's Gaps section and do not stop you.
- Podcast pick files (`data/podcasts/publisher-transcript-picks-2026-w15.json`, `data/podcasts/youtube-extracted-picks-2026-w15.json`) are **pending Andy's review**: use them as unapproved context only, label them as such, and do not count them as approved expert picks. The queue field `youtube_picks_approved` is mislabeled this week (it holds unapproved picks).
- Betting rules: S14 side PLAY needs a 2+ pt edge vs BKR; S22 Under PLAY needs wind ≥15 km/h or a named QB downgrade; S6 experts and splits are context only; cash parlays max 4 legs; R12-1 max two 7+ leg cash tickets at $10. Units: $10 parlays, $20 singles. No same-game legs outside SGP at BKR; no BKR QB INT legs in BKR SGPs; no prop round robins.
- Git: temp index on Windows only (`$env:GIT_INDEX_FILE="$PWD\scratch\w15build\tmp.index"; git -c core.fsmonitor=false read-tree HEAD; git add <named files>; write-tree; commit-tree; update-ref`). Never `git add -A`. Never commit `data/research-intel/source-evidence/` (session JWTs), `scratch/`, media, or files >1 MB. Andy pushes.
- Back up any file before editing it (`.bak-claude-20261218-<tag>`).

## Current state (Fri 12/18 ~7:00 PM PT)
- Final gate (`final_gate_check.py --week 15 --stage friday`): **GREEN** at ~6:18 PM: 0 required, 8 advisory warnings. Copy the warnings into Gaps. Manual attestations are in `data/generated/master-intel/w15-gate-manual.json` (gitignored); one item is still open: NE DeVito QUESTIONABLE for MNF.
- BKR capture date **2026-12-18** (6:00-6:09 PM PT, after Andy signed in): `data/generated/props/bookmaker-live-2026-12-18-*.json` plus the sides/totals capture. BetOnline 12/18 evening props exist only for SEA@PHI, CHI@BUF, CIN@CAR. Kalshi/DKP = reference only.
- Fair lines: `reports/intel/w15-model/fair-lines-w15-fri2.json` (DK 17:50 + fresh BKR). Script: `reports/intel/w15-model/fair_lines_w15.py` (JAX ADJ -5.0 for Lawrence OUT / Quinn Ewers start; JAX scenario removed).
- **Sides syntheses: 15/15 done**: `reports/intel/games/2026-w15-game-<AWAY>_at_<HOME>-sides.md`, `data/research-intel/proposed/games-w15/`, RUNLOG `reports/intel/games/2026-w15-game-RUNLOG.md`.
- **Props syntheses: 0/15 done.** Fifteen props sessions were launched around 6:45 PM. Every one stopped at ~6:50 PM on an account spend limit, before writing any output (verified: no `*-props.md`, no props json, no props RUNLOG lines). **You run all 15 props syntheses first (runbook Step 3)**: one independent session or agent per game, prompt `agents/dev/GAME_SYNTHESIS_SESSION_PROMPT.md`, PASS=props, queue `scratch/w15-game-synthesis-queue-props.json`. Each game may read only its own sides output (`reports/intel/games/2026-w15-game-<AWAY>_at_<HOME>-sides.md`) for game script. No git, no Supabase or ledger writes, no deletes, only the three section-7 outputs. Note in each game's Ambiguity section that BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR, and that the BKR boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin. Done = 15 `...-props.md` files + 15 props RUNLOG lines. If a game cannot finish, carry it as a Gap. Do not hold up the build for it.
- Slate (15 games, WAS not WSH): SEA@PHI, CHI@BUF, MIA@GB, IND@TEN, CLE@NYG, BAL@PIT, NO@TB, ATL@WAS, CIN@CAR, JAX@HOU, NYJ@ARI, DEN@LV, DAL@LAR, DET@MIN, NE@KC (MNF). Thursday SF@LAC is final and settled; it is out of scope.

### What the sides syntheses produced (verify against the files; do not just copy)
- PLAY (wind-gated Unders): **Under 39 BAL@PIT (-103), Under 56.5 CHI@BUF (-108), Under 42.5 MIA@GB (-113), Under 37 NE@KC (-104)**. Re-check each against the latest weather before keeping it a PLAY (S22).
- PLAY side: **JAX +4 -106** (edge 2.1 vs BKR HOU -4; PLAY to +4, LEAN at +3.5). JAX ML +180 = small LEAN.
- SuperContest candidates: **IND +1.5** (edge 2.3; contest line TEN -1.5 is stale), **KC -10.5** (2.0), **JAX +3.5** (1.6), **CLE +3**, **DET +4.5** (secondary; 2.1 in fri2 fair lines).
- Everything else: LEAN or PASS; MLs PASS apart from JAX.

### Open flags to resolve or list in Gaps
1. `fair_lines_w15.py` ADJ `'SEA': (-1.0, 'CARRIED: Darnold')` may be stale (Darnold reported healthy); without it the SEA side edge is ~2.1. Verify Darnold's status by live search. If the ADJ is stale, back up, remove it, rerun, and say so.
2. Weather: `data/research-intel/review/2026-w15-weather-venue.json`: NE@KC HIGH (wind 37.7 km/h, gusts 73); CHI@BUF and BAL@PIT moderate (gusts 47). Refresh on Windows (curl.exe to Open-Meteo with retries; see `scratch/w15settle/weather_w15.py`) before final verdicts.
3. QB / availability notes: `scratch/w15-qb-confirmations-1218.md`. JAX Lawrence OUT → Ewers; NE DeVito Q (backup Behren Morton): present both scenarios for NE@KC; DEN LT Bolles illness; MIA McCord starts; ARI Slovis starts; LV Mendoza starts; BAL Brissett / PIT Rudolph; WAS Aiyuk OUT; TB Bucky Irving OUT. Re-verify every name before it goes in a report.
4. The Action Network primer's opening totals conflict with the openers file in several games. Use the openers file and note the conflict.
5. Agents left temp files in `scratch/tmp` (deletes are blocked). Ignore them; do not commit them.

## Inputs to pull in (all Week 15)
- Per-game syntheses: sides + props md and json (above) + RUNLOG.
- Queues: `scratch/w15-game-synthesis-queue-sides.json`, `scratch/w15-game-synthesis-queue-props.json`.
- Props: `data/research-intel/review/player-props-manual-2026-w15.json` (104 hand-extracted article/podcast props), BKR per-game boards, BetOnline (3 games).
- Experts: `data/expert-tracking/preferred-experts-2026.json` + gate E10 coverage table; Grok/X picks `data/vault-seed/manual/grok-week15-threads/grok-twitter-picks-2026-12-18.csv` (gitignored, 17 loaded to research_pick_signals); bookmark digest `data/intel/articles/2026-w15/bookmark-text-intelligence-digest.md`; Twitter media queue `data/twitter/w15-media-extraction-queue.json`; articles under `data/intel/articles/2026-w15/`.
- Podcasts (unapproved context): publisher-transcript picks (14 picks / 3 leans) and YouTube picks (98 picks / 70 leans; JAX +3 lean = MOOT, MIA +3.5 = CHECK).
- Splits: the latest AN browser pull (see the runbook's "Known trap" if you re-pull).
- SuperContest: `data/supercontest/locked-card-week-15.json` if it exists (show the official five alongside; it is not required).

## Steps to run
**Step 4: quant refresh.** Resolve flag 1, then rerun `fair_lines_w15.py` on the current BKR capture → `fair-lines-w15-fri3.json`. Run `node scripts/intel/margin-simulator.mjs` for every game with a candidate rec (the PLAYs + SC candidates). Synthesis judgment adjustments: soft cap 2.0, hard cap 3.0.

**Step 5: digest, card, pitches.** Use `WEEKLY_SYNTHESIS_SESSION_PROMPT.md` to write `scratch/w15-synthesis-digest-sat.md` and `reports/bets/2026-w15-card.md`. Write Pitch/Pushback for every elevated rec → `reports/intel/master-pitches-2026-w15.json`; non-elevated recs go in "Leans: not elevated". **Always include the 7e Anytime TD 7-leg and the 8a First TD parlay recs.** Prop stack: one leg per game across the slate, BEO for cross-game props. Parlay templates: morning / afternoon / SNF ML cap as the last-resolving leg.

**Step 6: narratives, experts, SuperContest.**
- `reports/intel/master-intel-narratives-2026-w15.md`: game script, why the card leans, what breaks it; plus `## TICKETS` and `## SUPERCONTEST`.
- `reports/intel/expert-narratives-2026-w15.md`: one block per preferred expert, attributed to the person, not the outlet. Verify every pick against the actual matchup. The same pick from one show via audio and YouTube counts as one opinion. Experts with no card are listed as such. Tag unapproved podcast picks.
- `reports/intel/supercontest-pitches-2026-w15.json`: AI five, spread only, contest lines, Pitch/Pushback each. Start from IND +1.5, KC -10.5, JAX +3.5, CLE +3, DET +4.5 and confirm or replace them on the evidence.

**Step 7: build.**
```
.venv\Scripts\python.exe scripts/master-intel/build.py --week 15 --date 2026-12-18
.venv\Scripts\python.exe scripts/master-intel/check_sc_report.py
```
check_sc_report FAIL = do not send the SC report; fix and rebuild. SC layout v4 (locked 2026-10-31; reference `docs/reference/supercontest-report-locked-w08.html`), only via build.py + sc_layout.py; never hand-edit the output. Gaps = every advisory gate warning + every synthesis Ambiguity that affected a rec + the flags above. Then the PDF via the cloud container.

**Step 8: QA + summary.** Go through runbook §6 item by item; open the html and the pdf. Commit the named outputs with the temp-index pattern (no push). Add a dated STATE.md entry. Send Andy a summary of ≤15 lines: verdicts, recs with line + price, SC five, gaps, file paths. Show the files (SendUserFile) and inline any copy-paste text. Then stop: hosted republish, Drive archive (`Platinum Rose / Master Intel / 2026 / Week 15`), client send and push each need Andy's OK.

## Saturday note
If Andy asks for a Saturday delta build: snapshot first (`cp -r dist/nfl_week15_master_packet dist/nfl_week15_master_packet_friday`, once only), re-capture BKR, rerun the gate with `--stage saturday`, and re-run only games with material change (runbook Step 2 criteria). BetOnline Sunday props become gate-required on Saturday.
