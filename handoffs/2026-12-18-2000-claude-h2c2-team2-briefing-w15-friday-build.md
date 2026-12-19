# H2C2 cross-team briefing: W15 Friday Master Intel + SuperContest build (done) → Saturday delta and next development, for Claude Team 2

H2C2 = "Handoff 2 Claude 2". Written Fri 2026-12-18 ~8:00 PM PT by Claude (the W15 build session that picked up `handoffs/2026-12-18-1900-claude-h2c2-w15-master-intel-sc-build.md`). For: Claude Team 2 (analyst + builder lane; you have no memory of this session). Window: Fri 12/18 7:00-8:00 PM PT; one prior handoff (the 19:00 one above), three commits (`0b90c698`, `2b972fb4`, plus the handoff commit that adds this file). Replaces the 19:00 handoff as the pick-up point; that file's status table is now complete except the items in §6.
Git at writing: branch `claude/w5-prop-cards-2026-10-11`, HEAD `2b972fb4` before the handoff commit (parent of this session's work: `0d86231e`). **Nothing is pushed** (Andy pushes; push needs his per-action OK). The main `.git/index` still holds a parallel session's staged changes (incl. staged deletions); every commit here went through a temp index.
> Everything referenced is in the repo; non-committed files (scratch/, gitignored data) are copied to `reports/handoff-snapshots/2026-12-18-h2c2-w15-friday-build/copies/` (see `file-manifest.md` there).

## 0. TL;DR: where things stand
1. **Saturday games tomorrow are the first deadline.** SEA@PHI Sat 2:00 PM PT (inactives ~12:30 PM), CHI@BUF Sat 5:20 PM PT (inactives ~3:50 PM). This Friday build is the only report that covers them; the runbook's Saturday re-run happens after they finish. Check SEA RB Charbonnet (Questionable), the CHI@BUF wind (Under 56.5 PLAY needs 15+ km/h), and that SEA -11 / Under 56.5 prices hold.
2. **W15 Friday build is DONE and gated:** roster gate PASS, `check_sc_report.py --week 15` PASS, `check_layout_lock.py --week 15` PASS. Master Intel (275-page PDF) and SuperContest Intel (12 pages) in `dist/nfl_week15_master_packet/`, archived in `reports/intel/packets-archive/2026-w15/` (latest `2026-12-18-1951-build`; PDFs attached to `2026-12-18-1935-build`, re-export after the 19:51 build is optional, see §6b).
3. **Platinum Rose (7):** JAX +4 -106, SEA -11 -107, Unders CHI@BUF 56.5 -108, BAL@PIT 39 -103, MIA@GB 42.5 -113, CIN@CAR 56 -116, NE@KC 37 -104 (all Bookmaker, Fri 6:00-6:09 PM PT). **SC AI five:** IND +1.5, DET +4.5, JAX +3.5, KC -10.5, CLE +3 (alts SEA -11.5, TB -6.5).
4. **Saturday delta run (runbook Step 2 criteria) is next for Sunday/Monday games:** snapshot `dist/nfl_week15_master_packet` to `_friday` first, recapture BKR, run the **BetOnline Props Builder** capture (it timed out Friday; it is the only source of tackles/sacks/kicker props), gate `--stage saturday`, re-synthesize changed games, rebuild with the commands in §4.6.
5. **NE QB is open until Monday** (Tommy DeVito QUESTIONABLE; backup Behren Morton). NE@KC carries both scenarios; DeVito props void if Morton starts. MNF inactives ~3:45 PM PT Monday.
6. **Needs Andy (do not do without him):** republish the hosted report, Drive archive (`Platinum Rose / Master Intel / 2026 / Week 15`), client send, git push; R12-1 exceptions for BKR 743353593 and 743357437; review of the podcast pick files; the Week 14 official SC five was never frozen.
7. **FYI for the card:** Andy's placed BKR 743357437 includes **Caleb Williams over 1.5 passing TDs** (CHI@BUF SGP); the card's prop lean is **Caleb Under 1.5 passing TDs**. That lean is not a Platinum Rose play, so no rule is broken (R13-1 covers PR plays), but don't present it as consistent with his ticket. Arguments for or against legs use market/intel only, never his own tickets.

## 1. Read these first (in order)
| # | File | Why |
|---|---|---|
| 1 | this briefing | pick-up document |
| 2 | `STATE.md` → entry "2026-12-18 ~19:30 PT: W15 Friday build DONE" (end of file) | current state in one block; earlier 12/18 entries for the intel pass and gate |
| 3 | `handoffs/2026-12-18-1900-claude-h2c2-w15-master-intel-sc-build.md` | the brief this session executed (inputs, hard rules, Saturday note) |
| 4 | `agents/dev/WEEKLY_INTEL_REPORT_RUN_PROMPT.md` | the runbook (Steps 0-8; Saturday stage = delta) |
| 5 | `reports/bets/2026-w15-card.md` | the card: §3 Saturday, §4 Sunday templates, §5 props/7e/8a, §6 islands |
| 6 | `reports/intel/master-intel-narratives-2026-w15.md` (`## TICKETS`, `## SUPERCONTEST`, `## GAPS`) | narratives + gaps that feed the report |
| 7 | snapshot `copies/scratch/w15build/` (live copy: `scratch/w15build/`) | the generator and override modules that produced card/digest/narratives/pitches |
| 8 | `docs/MASTER_INTEL_REPORT_RUNBOOK.md` §6, `docs/specs/MASTER_INTEL_LAYOUT_LOCK.md` (Changes, newest 2026-12-18) | QA checklist; locked layout + tonight's change |

## 2. Who did what (Fri 12/18, all times PT)
- **19:00** Prior team stopped (spend limit); props pass 0/15.
- **~19:00-19:15** 15 props agents (one per game, Sonnet model, `agents/dev/GAME_SYNTHESIS_SESSION_PROMPT.md`, PASS=props) → 15 `reports/intel/games/2026-w15-game-*-props.md` + 15 json in `data/research-intel/proposed/games-w15/` + 15 RUNLOG lines (30 total). Some agents hand-typed RUNLOG timestamps (approximate).
- **~19:00** Live search: Darnold's rib "completely healed", not on the W15 injury report → removed stale `'SEA': (-1.0, 'CARRIED: Darnold')` from `reports/intel/w15-model/fair_lines_w15.py` (backup `.bak-claude-20261218-darnold`; line kept as a comment) → `fair-lines-w15-fri3.json` (also copied to `fair-lines-w15.json`, the name build.py reads). Margin sims → `margin-sims-w15-fri3.json` (`scratch/w15build_sims.py`).
- **~19:05** Weather refresh on Windows (`python scratch\w15settle\weather_w15.py`; backup `.bak-claude-20261218-wx1900`).
- **~19:10-19:30** Generator `scratch/w15build/synth_w15.py` → digest `scratch/w15-synthesis-digest-sat.md`, card, narratives, `data/research-intel/review/2026-w15-gun-to-my-head.json`, `2026-w15-gtmh-props.json`, `reports/intel/w15-model/sim-w15-sat.json`. Pitches → `reports/intel/master-pitches-2026-w15.json`, `reports/intel/supercontest-pitches-2026-w15.json` (hand-written). Expert files: `verify_expert_rows.py` → `data/generated/master-intel/w15-expert-verified.json` + `reports/intel/expert-verification-2026-w15.md`; `expert_narratives_from_picks.py` → `reports/intel/expert-narratives-2026-w15.md` (post-fixed, §4.5).
- **~19:10-19:25** build.py iterations: two string-notes crashes fixed, 29 roster-gate false positives reworded, cp1252 crash avoided, SC format gate 40 → 0 failures (standings + W14 review + pitch length), layout lock fixed (DEN@LV anchor). PDFs via cloud Chrome.
- **19:2x** Commit `0b90c698` (80 files). **~19:35** Saturday section + pushState fix, commit `2b972fb4`. **~19:50** Props Lab "Quick list by game" + kicking pass (in the handoff commit).

## 3. Results / state of record
- **Verdicts.** Sides: JAX +4 PLAY (fri3 edge 2.4 vs BKR -4; LEAN at +3.5), SEA -11 PLAY (edge 2.1, thin, model-only; LEAN at -11.5). All other sides LEAN; JAX ML +180 the only ML lean. Totals: 5 Under PLAYs (wind gate S22), 7 Under leans, 3 Over leans (SEA@PHI 39, NYJ@ARI 43.5, DEN@LV 45). IND@TEN total lean was flipped from Over to Under 48 by the coordinator (wind 19.7 km/h). DET +4.5 shows 2.1 in fri3 but the DET@MIN synthesis judged 1.25 (OL injuries, Gibbs ankle) → kept LEAN.
- **Props.** No prop PLAYs anywhere; ~74 prop LEANs. JAX@HOU and DEN@LV: no Bookmaker or BetOnline player rows Friday → all player props PASS. Scorer (ATD/FTD) prices: DK Predictions reference except NE@KC (BKR has ATD/FTD rows only for that game). Kicking: CHI@BUF game Under 3.5 FG made -150 BEO (LEAN, +3.9 pts) and SEA@PHI game Under 3.5 FG made -145 BEO (LEAN, +3.2), Poisson judgment, `scratch/w15build/w15_kick.py`. Defense: none posted on any captured book.
- **Card:** 31 proposal tickets (none placed), incl. 7e Anytime TD 7-leg (~+3026, DKP ref prices except Walker BKR) and 8a First TD 3-leg (~+9546, DKP ref). Saturday section: 7 finish-Saturday tickets + SEA@PHI and CHI@BUF ladders + 4 bridges ending on the SNF MIN ML cap.
- **Money of record (placed tickets, generated from `data/official-picks/user-placed-wagers-2026.json`, nothing edited):** 14 W15 tickets; official-bankroll cash risk $149.00, off-bankroll $49.84; settled official P/L so far -$31.50; PENDING 743308668, 743308713, 743319332, 743353593, 743357437. Table: snapshot `week15-ticket-ledger.md`.
- **Recommendation ledger:** the W15 paper recs have NOT been written to the recommendation ledger yet (open, §6b).

## 4. Workstreams: state, how to run, open
### 4.1 Per-game props pass
- Prompt `agents/dev/GAME_SYNTHESIS_SESSION_PROMPT.md`, queue `scratch/w15-game-synthesis-queue-props.json` (1.6 MB; key `packets`; rebuild with `python3 scripts/intel/build-game-synthesis-queue.py --week 15 --pass props --date <BKR capture date>`). Agents get device_bash only; extra instructions used tonight: may read only their game's sides md; label `youtube_picks_approved` as unapproved podcast context; note thin BEO/BKR boards in Ambiguity; scorer candidates always listed. Outputs: `reports/intel/games/2026-w15-game-<AWAY>_at_<HOME>-props.md`, json, one RUNLOG line.
- Agents wrote prop selections in mixed formats (team in parentheses, line as string, player in a separate `player` field). `scratch/w15build/w15_overrides.py` normalizes them in memory; per-game files are untouched.
### 4.2 Quant
- Fair lines: `MKT_FILE=dk-lines-2026-12-18-1750.json OUT_NAME=fair-lines-w15-fri3.json python3 reports/intel/w15-model/fair_lines_w15.py` (VM is fine; reads the latest `data/generated/props/bookmaker-gamelines-*-week15.raw.txt`). For Saturday: new DK pull, new OUT_NAME (fri3 → sat1), then copy to `fair-lines-w15.json` (build.py reads only that name; gate Q4 warned it was missing).
- Sims: `python3 scratch/w15build_sims.py` (margin_adj = BKR or contest home line minus fair home line) → `reports/intel/w15-model/margin-sims-w15-fri3.json`.
- Weather: Windows only (VM proxy blocks Open-Meteo): `python scratch\w15settle\weather_w15.py` → `data/research-intel/review/2026-w15-weather-venue.json` (back it up first; uses max wind/gust over the 4 kickoff hours).
### 4.3 Report-input generator (the main tool to reuse)
- `python3 scratch/w15build/synth_w15.py --week 15 --date 2026-12-18 --sc IND,DET,JAX,KC,CLE --sc-alt SEA,TB` (VM). It is a W15 copy of `scripts/master-intel/synth_to_report_inputs.py` with W13 text replaced and these exec'd modules: `w15_overrides.py` (SEA PLAY, CIN@CAR Under PLAY, IND@TEN flip, weather reasons, prop-selection normalizer, `HYBRID`, `MORN_PRI`), `w15_td.py` (7e/8a legs, RB1 map from DKP), `w15_sat.py` (Saturday + bridge tickets), `w15_kick.py` (kicking GTMH legs), `w15_gaps.md` (narratives GAPS lines). It also holds the roster-gate rewording list (search `fix = [` / `('Mac McWilliams Questionable'`).
- It **overwrites** the card, digest, narratives, sim json and both GTMH json files every run. Edit the modules, not the outputs. After any synthesis or price change: re-run it, then `python3 scratch/w15build/pitches_w15.py` (master pitches) and, if SC picks change, edit and run `scratch/w15build/sc_pitches_w15.py`.
- Saturday: the card text says "Friday build" in several strings and prices say "Fri 6:00-6:09 PM PT"; update those strings in synth_w15.py and the modules when you re-price.
### 4.4 Pitch / Pushback
- Master: one entry per Platinum Rose rec, key `GID|Side` or `GID|Total`; build lists any missing in Gaps.
- SuperContest: hand-written, spread only (no total/ML/prop words), `check_sc_report.py` needs ≥2 pitch and ≥2 pushback bullets per pick and alternate, each ≥120 characters (`MIN_ITEMS, MIN_CHARS = 2, 120`).
### 4.5 Expert section
- `python3 scripts/master-intel/verify_expert_rows.py --week 15 --date <capture date>` then `python3 scripts/master-intel/expert_narratives_from_picks.py --week 15` then **`python3 scratch/w15build/expert_narr_post.py`** (the generator writes a W13 header and calls podcast picks "approved"; the post-script relabels them unapproved and adds the publisher-transcript picks and the no-card expert list).
### 4.6 Build and gates (Windows, Desktop Commander `start_process`, PowerShell)
```
cd E:\dev\projects\NFL_Dashboard; $env:PYTHONIOENCODING='utf-8'
.venv\Scripts\python.exe scripts/master-intel/build.py --week 15 --date 2026-12-18 --standings-date 2026-12-17 *> scratch\w15build\build-N.log
.venv\Scripts\python.exe scripts/master-intel/check_sc_report.py --week 15
.venv\Scripts\python.exe scripts/master-intel/check_layout_lock.py --week 15
```
- Logs are UTF-16; read on the VM with `iconv -f utf-16le -t utf-8`. `read_process_output` often returns nothing for long jobs: poll the log from device_bash. Build takes ~3-4 min.
- Without `PYTHONIOENCODING=utf-8` the build crashes at the very end printing "✗" (cp1252). Without `--standings-date 2026-12-17` the SC standings vanish (the file is `data/supercontest/standings-week-15-2026-12-17.md`).
- Roster gate BLOCK on narrative prose: reword at the source (the rewording list in synth_w15.py), never `--allow-roster-issues` without Andy.
- If Saturday's date changes, the BKR capture must be `data/generated/props/bookmaker-live-<date>-week15.json` and `--date` must match.
### 4.7 PDFs
- Device has no Chromium. Stage the html (`device_stage_files`), copy into the cloud working dir, patch a local copy of `scripts/master-intel/export_pdf.py` to `p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])` (Playwright's Chromium download is blocked), run it, `SendUserFile` the PDF, then `device_commit_files` with the returned file_uuid to `dist/nfl_week15_master_packet/`. Archive: `cd scripts\master-intel; ..\..\.venv\Scripts\python.exe -c "import packet_archive,pathlib; print(packet_archive.attach_pdf(pathlib.Path(r'...pdf')))"`.
### 4.8 Code changes this window (all backed up, committed)
- `scripts/master-intel/build.py` (bak `-ytnotes`): drops non-dict `analysis_notes` from the YouTube picks file at load (W15 file holds extraction-log strings).
- `scripts/master-intel/build_site.py` (bak `-propsanchor`): adds a `#props-<game>` anchor for games with pool rows but no GTMH card (DEN@LV).
- `scripts/master-intel/convert_summary.py` (bak `-pushstate`): `history.pushState` in the anchor click handler wrapped in try/catch (sandboxed previews threw and blocked navigation).
- `scripts/master-intel/site_extras.py` (bak `-bygame`): Props Lab "Quick list by game" (`#props-by-game`, `_BYG`, `.byg-*` CSS). Logged in `docs/specs/MASTER_INTEL_LAYOUT_LOCK.md` Changes (2026-12-18).
- Data: `data/supercontest/standings-week-15-2026-12-17.md` (copy of Andy's 12/17 paste + quarterly table derived from its Qtrly column); `data/supercontest/dashboard-ai-review-2026.json` W14 row (AI five 3-2, `graded_ai_only`; bak `-w14row`).

## 5. Rules and decisions
**Confirmed (sources: the 19:00 handoff hard rules, `STATE.md` Standing decisions, `agents/dev/GAME_SYNTHESIS_SESSION_PROMPT.md` §4; Andy's memory notes):**
- S14 side PLAY needs a 2+ pt fair-line edge vs Bookmaker; LEAN is never a cash parlay leg. S22 Under PLAY needs wind 15+ km/h or a named QB downgrade; an Over PLAY needs a named non-model reason; the model fair total is never a reason. S6/S13: experts and splits are context only.
- Props: PLAY only at 4+ pts over no-vig; Unders screened first; probabilities shrunk halfway to no-vig.
- Cash parlays max 4 legs (S1); R12-1 max two 7+ leg cash tickets at $10; R13-1 Platinum Rose plays go straight before any parlay uses the game, no leg opposite a same-week PR play; R13-3 cash parlay legs must be AI-backed; R11-1 $60 single-game cash. Units $10 parlays / $20 singles. Single book per ticket; BKR props same-game only, multi-game prop stacks at BetOnline (≤2 legs per game); no BKR QB INT legs in BKR SGPs; no prop round robins. SNF ML cap is the last-resolving leg (no other SNF leg, no Monday leg).
- 7e Anytime TD 7-leg and 8a First TD parlay are always included. SC report is spread only, Pitch/Pushback on every AI pick. Podcast pick files pending Andy's review = unapproved context.
- Rules grade official placed tickets only; proposals are an unconstrained menu (flag conflicts after he places).
**Not adopted:** R11-2 island limits (still proposed), R14-2 (declined).
**Coordinator judgment calls tonight (not rules; revisit Saturday):** SEA -11 elevated on fri3; CIN@CAR Under elevated on its own synthesis wind trigger (16.9 km/h, thin); IND@TEN flip; DET kept LEAN; SC five ranked by fri3 edge vs contest line; kicking LEANs from a Poisson baseline; the CHI@BUF Under now sits on more than two tickets (Hybrid, SAT 2-leg, BRIDGE 1, ladder): Andy was told to pick at most two.

## 6. Open items
**6a Time-sensitive**
1. Sat ~12:30 PM PT SEA@PHI inactives: Charbonnet (Q) → SAT TD Double / BRIDGE ATD use JSN; switch to Charbonnet (-133 ref) only if he is active and Andy wants it. Milton could be pulled for McKee (Milton props).
2. Sat ~3:50 PM PT CHI@BUF inactives (Swift knee, no designation) and wind re-check (Under 56.5 PLAY, game FG Under).
3. Saturday delta run for Sunday/Monday games (runbook Step 2 criteria); BEO Props Builder capture for DEF/kicking; reprice 7e/8a at real books; rebuild 7a/7b/7d at BetOnline once Sunday boards post.
4. Mon ~3:45 PM PT NE QB: if Morton starts, KC side moves toward PLAY at -11.5 and DeVito props void.
**6b Team can do**
1. Write the W15 paper recs to the recommendation ledger (project doc `claude/recommendation-ledger-2026.md`; repo mirror `docs/claude-project-dev/recommendation-ledger-2026.md` is older).
2. Fix the queue field `youtube_picks_approved` mislabel in `scripts/intel/build-game-synthesis-queue.py` (holds unapproved picks this week).
3. Port the generator into the repo properly (`scripts/master-intel/synth_to_report_inputs.py` still has W13 strings hardwired; tonight's fixes live only in scratch).
4. Saturday slot logic: `synth_to_report_inputs.py` treats a Saturday 5 PM game as SNF; the W15 copy adds `'SAT'`.
5. Optional: re-export the PDFs from the 19:51 build (the `dist/` PDFs predate the By-game list and kicking legs).
6. build.py parses BKR "FG scored in quarter", "1st to make a FG", "longest FG" as `unknown`; map them if kicking props should use them.
**6c Needs Andy**
1. Publication: hosted republish, Drive archive, client send; git push (branch `claude/w5-prop-cards-2026-10-11`, commits `0b90c698`, `2b972fb4`, handoff commit).
2. R12-1 exceptions for BKR 743353593 and 743357437; review of `data/podcasts/publisher-transcript-picks-2026-w15.json` and `youtube-extracted-picks-2026-w15.json`.
3. W14 official SC five (`data/supercontest/locked-card-week-14.json` missing) and the W15 official five when locked.
4. Carried from STATE "NEEDS ANDY": GB no-fault hedge, M7 hedge network / DEN ML fill before Sun 12/20, delete scheduled task `trig_01FKuqiwdik6evzGBjZ94Doy`, etc.
**6d Backlog** (from STATE.md Backlog): props game-context layer, article prop parsers, BKR capture HHMM stamps, BEO Props Builder locator, live-tracker First-TD grading.

## 7. Guardrails and git procedure (binding)
- No wagers, account actions, Supabase writes, paid model calls (no Gemini/AssemblyAI/OpenAI), TheOddsAPI, publication or push without Andy's per-action OK. Never touch `data/official-picks/user-placed-wagers-2026.json`, bankroll or the futures ledger except to record what Andy reports.
- Never state a player's team or status from memory: packet `qb_operator_notes`, roster gate, live search.
- Back up before editing: `<file>.bak-claude-<YYYYMMDD>-<tag>`. The VM cannot delete (`mv -n` into `_to_delete/`).
- Every device_bash call starts with `cd $HOME/mnt/dev/projects/NFL_Dashboard; export TMPDIR=$PWD/scratch/tmp`. VM cannot reach Supabase, ESPN (Node), jina, open-meteo; use Windows for those and for `.venv`.
- Git: temp index only, named files only, never `git add -A`, never touch the main index's staged entries:
```
$env:GIT_INDEX_FILE="$PWD\scratch\w15build\tmpN.index"; git -c core.fsmonitor=false read-tree HEAD
git -c core.fsmonitor=false add -- <named files>; git -c core.fsmonitor=false diff --cached --numstat HEAD
$old = git rev-parse HEAD; $br = git symbolic-ref HEAD; $tree = git -c core.fsmonitor=false write-tree
$c = "<msg>" | git commit-tree $tree -p $old; git update-ref $br $c $old; Remove-Item Env:GIT_INDEX_FILE
```
  Check `git check-ignore` first (dist/ and data/generated/ are ignored); never commit scratch/, `data/research-intel/source-evidence/`, media or files >1 MB. Re-serialize JSON with the file's original indent (the review file uses indent 2, ensure_ascii False) to avoid whole-file churn.

## 8. Corrections to older docs
- 19:00 handoff "props 0/15": now 15/15. "SEA CARRIED: Darnold may be stale": confirmed stale, removed. "KC -10.5 (2.0)": fri3 edge vs contest is 1.7. "JAX edge 2.1": synthesis 2.1, fri3 2.4.
- 19:00 handoff / runbook say build.py uses Python 3.12: the `.venv` runs 3.13 (and `site_extras.py` uses 3.12+ f-string syntax, so the VM's 3.10 cannot parse it).
- Gate Q4 "fair-lines-w15.json" warning: file now exists (copy of fri3).
- `data/supercontest/standings-week-14-2026-12-17.md` is the standings going into Week 15; the W15 build reads the copy `standings-week-15-2026-12-17.md`.
- Card section numbering: §3 Saturday was inserted; Sunday templates are §4.
- 19:00 handoff "W14 post-mortem" for SC: now a W14 AI-only review row exists; the official W14 five is still unknown.

## 9. Resume prompt for Claude Team 2
```text
You are Claude Team 2 picking up Andy's NFL_Dashboard repo ("Platinum Rose") after the W15 Friday build. You have no memory of prior sessions.
Repo: Windows E:\dev\projects\NFL_Dashboard. Use device_bash (start EVERY call with: cd $HOME/mnt/dev/projects/NFL_Dashboard; export TMPDIR=$PWD/scratch/tmp) for reading/editing; use Desktop Commander start_process (PowerShell, cwd E:\dev\projects\NFL_Dashboard) for .venv, build.py, git, Open-Meteo, Supabase-reachable work. If Desktop Commander tools are missing, run RefreshMcpTools on remote-devices.

READ FIRST, IN ORDER:
1. handoffs/2026-12-18-2000-claude-h2c2-team2-briefing-w15-friday-build.md (this briefing: §0 TL;DR, §4 how to run everything, §6 open items)
2. STATE.md, last entry ("2026-12-18 ~19:30 PT: W15 Friday build DONE")
3. agents/dev/WEEKLY_INTEL_REPORT_RUN_PROMPT.md (runbook; Saturday stage = delta re-run)
4. reports/bets/2026-w15-card.md and scratch/w15build/ (generator + modules; snapshot copy in reports/handoff-snapshots/2026-12-18-h2c2-w15-friday-build/copies/scratch/w15build/)

FIRST ACTIONS:
1. Confirm git state: git log --oneline -3 (expect the handoff commit on top of 2b972fb4 and 0b90c698, branch claude/w5-prop-cards-2026-10-11, unpushed). Do not touch the main index's staged entries.
2. Ask Andy which of these he wants now: (a) Saturday checks for SEA@PHI/CHI@BUF (inactives, wind, prices) and a card refresh, (b) the Saturday delta build for Sunday/Monday games, (c) development items from briefing §6b, (d) publication/push (needs his explicit OK per action).
3. For a Saturday delta build: snapshot dist/nfl_week15_master_packet to dist/nfl_week15_master_packet_friday once (never overwrite), recapture BKR (scripts/props/cron-bkr-scrape.mjs on Windows, Chrome 9222), run the BetOnline Props Builder capture, rerun python3 scripts/master-intel/final_gate_check.py --week 15 --stage saturday, re-synthesize only games meeting runbook Step 2 criteria (agents/dev/GAME_SYNTHESIS_SESSION_PROMPT.md, one agent per game), refresh fair lines (new OUT_NAME, copy to fair-lines-w15.json), weather (Windows), then python3 scratch/w15build/synth_w15.py ... + pitches + expert post-script, then build.py with PYTHONIOENCODING=utf-8 and --standings-date 2026-12-17 (update --date to the new BKR capture date), check_sc_report.py --week 15, check_layout_lock.py --week 15, PDFs via cloud Chrome (briefing §4.7), QA runbook §6, temp-index commit, STATE.md entry, summary to Andy in 15 lines or fewer.

GUARDRAILS (binding): no wagers, account actions, Supabase writes, paid model calls, TheOddsAPI, publication or git push without Andy's per-action OK. Never edit the placed-wager ledger, bankroll or futures ledger except to record what Andy reports. Never state a player's team/status from memory. Never --allow-roster-issues without Andy. Back up every file before editing (.bak-claude-<YYYYMMDD>-<tag>). Git: temp index, named files only, never git add -A, never commit scratch/, source-evidence, media or files >1 MB. Podcast pick files are unapproved context. Betting rules: briefing §5.
Deliver every file Andy should see in-session (SendUserFile) and post any copy-paste text inline.
```
