# H2C2 cross-team briefing: Weeks 14-15 status, 2026-12-03 -> 2026-12-15 -> Claude Team 2

H2C2 = "Handoff 2 Claude 2". Written Tue 2026-12-15 ~4:20 PM PT by the current Claude session (device-bridge, Andy's laptop) for whichever Claude Team 2 chat picks this up next (fresh chat, no memory of this window). Purpose: Andy wants Team 2 active on this repo now, before a Team 2 account credit expires.

Window covered: 135 commits, `110031b5`..`3109b32d` (2026-12-03 ~8 PM PT through 2026-12-15 ~4:02 PM PT), on branch `claude/w5-prop-cards-2026-10-11` (fully pushed to `origin/claude/w5-prop-cards-2026-10-11` as of this writing). Replaces/extends: `handoffs/2026-12-03-1320-claude-h2c2-team2-briefing-w13-tnf-sc-sunday.md`. Does **not** cover the Bowl Mania CFB pool side-lane, already handed off separately on 12/15: `handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md` (live state `reports/cfb-bowls/STATE-bowl-mania-2026.md`) — leave that lane alone unless Andy says otherwise.

> **No separate snapshot-copies folder this time.** The generic H2C2 procedure copies gitignored/dirty files into `reports/handoff-snapshots/<date>/copies/` so a *fresh clone* has them. Team 2 connects to this exact same machine and path (`E:\dev\projects\NFL_Dashboard`) via its own device bridge, so it already sees the live filesystem -- there is nothing a copy would add. If a future handoff really is to a different machine or a git clone, run `scripts/handoff/h2c2_snapshot.py` first.

> This repo already runs a two-team workflow (`handoffs/2026-12-07-1400-team2-lean-sync-w14-START-HERE.md`): Team 2 has been actively committing on this same branch throughout the window (commits tagged "Claude Team 2" below), working on this same physical machine via its own device-bridge connection to `E:\dev\projects\NFL_Dashboard`. This briefing is the formal pickup for a **new** Team 2 chat, not an introduction to a new team.

## 0. TL;DR

1. **W14 is fully closed and settled.** 25 tickets, 0 open. Ledger net **+$659.48** on $441.32 staked; Andy's share **+$669.48**; official bankroll (20 counted tickets) **+$719.45**. Season cash through W14: **+$336.09**. Full breakdown: `reports/bets/2026-w14-postmortem.md`.
2. **W15 rules are locked, effective this week:** R14-1 (DKP combos as proposed) and R14-3 (island-ladder $60 single-game precheck under R11-1) **accepted**; R14-2 **declined**. See §5.
3. **W15 intel capture is pass-1-only (Tuesday baseline), not done.** AN expert picks, article archive/classification, primer, rosters, dossiers, and the slate are in; most prop articles for W15 haven't published yet. **No W15 card exists — card waits for intel**, per Andy's own instruction logged 12/15.
4. **Next lane, in Andy's and the repo's own words (`STATE.md`):** "W15 intel capture pass 2 (fresh chat, Wed 12/16+): re-run capture as prop articles + AN expert picks land (Wed-Sat), hand-extract article props, then fair lines -> card."
5. Several items need Andy directly before they can close — see §6c. None are blocking for starting pass 2.
6. Git: this branch (`claude/w5-prop-cards-2026-10-11`) is the live working branch and is fully pushed. `main` is a separate, mostly-automated lane (weekly schedule refresh + pickem captures) that hasn't merged with this branch since 2026-10-11 — **don't try to reconcile that; it's normal for this repo.**

## 1. Read these first (in order)

| # | File | Why |
|---|---|---|
| 1 | `CLAUDE.md` → "Lean Session Rules" (top section only) | Binding session rules for every team/account. One lane per chat, ~60 tool calls or ~100k tokens max, never read `HANDOFF.md`, orient from `STATE.md` + `git log -3` only. |
| 2 | `STATE.md` (repo root, <=40 lines) | The single current-state file. Already reflects everything through this afternoon's W15 intel pass 1. This briefing exists because Andy wants a *new* team picking it up, not because STATE.md is stale. |
| 3 | `reports/bets/2026-w14-postmortem.md` | W14 full money/results breakdown (what §0.1 summarizes). |
| 4 | `handoffs/2026-12-07-1400-team2-lean-sync-w14-START-HERE.md` | The two-team lean-session convention and resume-prompt template this briefing's §9 follows. |
| 5 | `docs/ANTI_PATTERNS.md` → "Betting Rules & Card Building" | The only place standing betting rules live, alongside `agents/dev/WEEKLY_SYNTHESIS_SESSION_PROMPT.md` §7.2 and §5 data rules 1-7. |
| 6 | `data/research-intel/review/player-props-manual-2026-w15.json` + `docs/player-props-intel/player-props-intel-latest.*` | Where W15 pass 2 resumes hand-extracting article props. |

Do **not** read `HANDOFF.md` (auto-generated dirty-file list, ~2,500 paths, not useful for orientation) or run a bare `git status` (same reason). `git log -3 --oneline` is the orientation command this repo uses.

## 2. Who did what, 2026-12-03 -> 2026-12-15 (by day, with commit hashes)

- **Thu 12/3 - Fri 12/4** — W13 TNF closed and futures reconciled end-to-end ("futures endgame" M1/M2/M4): BEO/Kalshi/BKR positions confirmed, GB SB ticket #996867475 confirmed live, playoff-odds engine (40k sims) rebuilt with a W14 hedge flag. `5e413df0`..`6ccffe39`.
- **Sat 12/5** — W13 Saturday build (Team 2 session): SC five, Saturday intel sweep, player-props parsing overhaul, Sunday+MNF card (9 proposals via H2C2 doc `2026-11-13-supercontest-reading-room...`), gate issues (thin boards) waived by Andy. `832bf3dd`..`a768e19a`.
- **Mon 12/7** — W13 wrap: Master Intel + SC Intel builds, Sunday/MNF ticket logging, NE free bet, paper ledger settled, lean-sync doc written for Team 2 (`a6da8bf8`). W14 slate drafted.
- **Tue 12/8** — W14 ingest: ESPN rosters + roster-vet PASS, Tuesday v0 fair lines, futures M2 re-run, slate **confirmed by Andy** (`e5180fe3`), pools/SC W14 opened.
- **Wed 12/9** — W14 Wednesday cadence: fair-line refreshes (FTN EPA/play thru W13), pickem per-book averaging fix (Andy-approved), plus a BETBIG.ai competitor teardown (design research, 4 commits).
- **Thu 12/10** — W14 TNF (MIN@NE) lane: 6 tickets logged (DKP 6-pick, 2 BKR SGPs, 2 open-spot parlays, BEO 8-leg prop parlay), all PENDING at close; futures promo cash deployed (BEO $46.59, Bills free bet $17.39); CFB Bowl Mania side-lane heavy activity (S3-S3e cards) started here.
- **Fri 12/11** — W14 Sunday DKP lane: Andy placed 4 DKP combos (9-pick, 6-pick W1, 6-pick X1, 6-pick H1), each logged PENDING same-day.
- **Sat 12/12** — W14 Saturday synthesis + card: QB status closed (MIA: McCord; Willis not activated), card built (4 PR singles, SC five, BEO 4-leg, SNF ladder), roster vet PASS 15 legs. SC Intel built (AI five + alternates). **Note:** `42da469f` is a large one-off cleanup commit (1,418 new + 173 modified files <=1MB — code/docs/handoffs/reports/curated data cleared from the worktree); it's informational, not a betting action.
- **Sat 12/12 (evening)** — Live Mobile Tracker rewritten to re-grade open legs from ESPN CDN box scores (4.5-min auto-refresh, 450 reads/day cap) — this is now how in-progress tickets get graded live.
- **Sun-Mon 12/13-12/14** (Claude Team 2) — Saturday-night + Sunday-AM card builds: 50 AI proposals logged, 11 tickets placed and loaded into the ledger (6 Sat-night solo, AJ splits x3, solo ATD, SC-mirror BKR parlay), Mobile Tracker republished.
- **Tue 12/15 (Claude Team 2)** — **W14 closeout**: 4 more tickets added (3 MNF PIT@JAX BKR SGPs + ownership fixes), full AI proposal record finalized (64 proposals), **W14 settled** (`520a0357`): 0-3 on MNF, 8/9-pick DKP losses, net still **+$669.48** Andy's share. Postmortem written. Then **W15 setup**: 32 team dossiers + 16 matchups + postmortems validated (0 errors), slate confirmed by Andy, team-profile snapshots + power ratings regenerated, **W15 rules decided** (`0c6eed37`), and **W15 intel capture pass 1** run (`e5cf1502`): AN expert picks (16/16 games), article archive (208 indexed), primer feed, manual prop extraction started.

## 3. Results / state of record

- **Ledger of record:** `data/official-picks/user-placed-wagers-2026.json` (real) and `data/official-picks/paper-wagers-2026.json` (paper/AI). W14: 25 real tickets, all settled, 0 open. W15: no real tickets placed yet (card doesn't exist — intel isn't done).
- **Futures:** `data/futures-imports/andy-portfolio-ledger-2026.json`. All available promo/bonus cash (BEO $46.59, Bills free bet $17.39) was deployed into SF-KC / SF-BUF futures positions on 12/10; nothing promotional is sitting idle.
- **W14 full writeup:** `reports/bets/2026-w14-postmortem.md` (money table, field results, our-proposals-vs-results, builder comparison — see §0.1 for the top-line numbers; don't re-derive them, they're already computed there).
- **Live tracker:** `generate-live-tracker-mobile.mjs --week N` → publish as artifact slug `bb25b564-71ba-426d-82bf-7ae16b1da5a2`. W14's tracker was regenerated but **not republished** after the final rebuild (STATE.md flags this — low priority since W14 is settled, but don't assume the public artifact matches the ledger until it's republished for W15).

## 4. Workstreams: state, how to run, open items

### W15 intel capture (the active workstream)
- **State:** pass 1 (Tuesday baseline) done 12/15 ~4:05 PM PT. AN expert picks 16/16 games (0 props); articles 208 indexed/205 saved, classified; primer 145 trends/51 systems; manual props file has 2 entries (Undery Allen o249.5 + ATD, no price) because most W15 prop articles haven't published yet (it's Tuesday).
- **Re-run commands** (Desktop Commander, repo root, Windows):
  ```
  node scripts\intel\an-expert-picks-capture.mjs
  node scripts\intel\archive_week_articles.mjs --week 15 --max 80
  python scripts\intel\classify_week_articles.py --week 15
  python scripts\intel\primer_feed.py --week 15
  node scripts\build-player-props-intel.js
  ```
  Then hand-extract new props into `data/research-intel/review/player-props-manual-2026-w15.json` and re-run the builder.
- **Gap to fix:** the archived "ESPN Early bets for Week 15" body currently shows W14 MNF lines — re-run that one archive call with `--refetch`.
- **Rule for this lane:** article props/picks = Claude hand-extraction only; Antigravity paste-in prompt is the fallback. **Never call the Gemini API for this** — Andy said so explicitly on 12/15 (`3109b32d`).
- **After pass 2 completes:** fair lines (`reports/intel/w15-model`) → card. Card does not start before intel is done.

### Futures / bankroll
- Playoff-odds engine (M2) was re-run as of W14 ingest with a hedge flag; no new futures action logged since 12/10. Nothing pending here.

### CFB Bowl Mania (side lane — reference only, don't work it)
- Already handed to Team 2 separately on 12/15. If a Team 2 chat picks up *this* briefing and starts seeing Bowl Mania commits/files, point it at `handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md` instead — it's a distinct lane with its own STATE file (`reports/cfb-bowls/STATE-bowl-mania-2026.md`) and should run in its own chat per Lean Rule 1.

### NCAA_Dashboard (separate repo, separate chat, not covered here)
- `E:\dev\projects\NCAA_Dashboard\ncaa-basketball-dashboard`, branch `alpha`. Mentioned only so a new Team 2 chat doesn't confuse it with this repo. Its own STATE.md governs it.

## 5. Rules and decisions

**Confirmed (binding), effective W15**, from commit `0c6eed37`:
- **R14-1 accepted**: DKP combos "as proposed" — an added leg becomes a separate paper ticket (not folded into the real one).
- **R14-3 accepted**: island-ladder / single-game cash bets get a **$60 precheck** inside the existing R11-1 $60-per-game single-game cash rule.
- **R14-2 declined** — do not apply it; it was proposed, Andy said no.

**Standing rules carried over (unchanged), from `STATE.md` "Standing decisions"** — these are the only other confirmed rules; everything else in old playbook docs that reads like a rule and isn't here or in `docs/ANTI_PATTERNS.md` → Betting Rules & Card Building / `agents/dev/WEEKLY_SYNTHESIS_SESSION_PROMPT.md` §7.2 + §5 rules 1-7 is a **proposal, not a rule**:
- Rules grade OFFICIAL placed tickets only. Max 2 open slots per parlay.
- R13-1: PR straight first. R13-3: cash legs must be AI-backed.
- S14: PLAY needs a 2+ point edge vs. BKR; LEAN is never a cash parlay leg.
- R11-1: $60/game single-game cash cap (now with the R14-3 precheck folded in).
- R12-1: max two 7+-leg cash parlays, at $10 each.
- BKR props: same-game only. Multi-game prop stacks: BEO only, <=2 legs/game.
- Podcasts: Antigravity's $0 sweep only. Brandon Anderson excluded as a source.
- Legacy NCAA open-spot parlays do **not** count toward the NFL bankroll.
- Tickets log SOLO unless Andy names a split partner. AJ-ticket legs may be reused as intel, never as "Andy's own position" evidence.

## 6. Open items

### 6a. Time-sensitive
- **W15 intel pass 2** is the live clock: prop articles land Wed-Sat, and the card can't be built before pass 2 finishes. This is the thing a new Team 2 chat should start on.
- Re-fetch the W15 "Early bets" ESPN archive with `--refetch` (currently showing stale W14 data) before it's used for anything.

### 6b. Team can do without Andy
- W15 intel pass 2 (above) — proceed per STATE.md's own next-lane instructions.
- Republish the Mobile Live Tracker for W15 once there's a card to track (not urgent while W15 has no tickets).

### 6c. Needs Andy (carried from STATE.md, still open as of this writing)
- Delete scheduled task `trig_01FKuqiwdik6evzGBjZ94Doy` (stale, Andy-side).
- SC (SuperContest) standings capture is still the one blocking item on an intel gate (gate had read FAIL 4 in W14; status for W15 not yet re-checked).
- `register-kalshi-cron.ps1` needs Andy to run it.
- BETBIG.ai: a competitor-teardown was done (design research only, `3b8ed35c`..`b793b976`); Andy dropped the "mobile pass" idea per his own instruction (`b793b976`) — nothing further pending unless he asks.
- Drive archive of the W14 Master Intel.
- W14 "rec-ledger" needs D-numbers reconciled.
- 12/13: the Tracker was republished 3x in one session despite a "do not republish" instruction — flagged, not fixed; confirm with Andy whether that caused any visible issue.
- R11-2 has been "proposed" since W13 with no decision yet.
- **Money item:** AJ is owed $116.82 pre-W14, which becomes $126.82 if his $10 W14 split share is handled the same way as prior splits — **needs Andy's confirmation**, don't pay/log it either way until he says.

### 6d. Backlog (not urgent, from STATE.md)
- `dkp-event-feed` alt-total decode mismatch (shows "L" in `w14legs.json` but stored as WON).
- `settle_from_mobile_state.py` doesn't skip OPEN legs correctly.
- `roster_vet` has false BLOCKs on its NAME_RE matcher.
- `roster_vet --card` overwrites `w14-roster-vet.json` — needs a `--out` flag.
- BKR needs a new-site capture path for ATD/First-TD markets. BEO Props Builder needs a locator fix.
- Live tracker doesn't grade First-TD legs. `ai_record` is missing targets/team-TD keys.
- Ledger should carry AI-proposal IDs on placed tickets (for the comparisons in postmortems).
- `build-player-props-intel.js` parses 0 props from most article formats — manual extraction is carrying this lane; a real fix is still backlog.

## 7. Guardrails and git procedure (binding, unchanged from prior H2C2 briefings)

- **Read-only on sportsbooks** — this account never places bets. Andy places every real ticket; the team logs what he reports.
- **No TheOddsAPI.**
- **No Supabase writes** (including `game_odds_snapshots` pricing) without Andy's per-action OK.
- **Ledgers change only to record what Andy reports** — never invent or adjust a ticket.
- **Roster gate before any card:** `python3 scripts/nfl-rosters/roster_vet.py --week <N> --date <capture-date> --fetch --strict --card <file>` must run and pass (or Andy must explicitly waive a flagged gate item, as he did for E10/S2 in W14).
- **Never call the Gemini API for article props/picks** (Andy, 12/15).
- **Git, from Windows (Desktop Commander), always use a temp index** — the repo's main `.git/index` has ~524 permanently staged D/MM entries from other lanes that must never be touched:
  ```
  $env:GIT_INDEX_FILE=<temp>; git read-tree HEAD; git add <only the named files>;
  git write-tree; git commit-tree; git update-ref
  ```
  Re-read `HEAD` immediately before committing (another session may have moved it).
- **Never `rm` in this worktree** (device mount blocks deletes) — use `mv -n` into a `_to_delete/` subfolder; tell Andy what's there.
- **Never commit:** `data/research-intel/source-evidence/` (BetOnline session JWTs), `scratch/`, media files, anything over 1 MB.
- This branch (`claude/w5-prop-cards-2026-10-11`) is the one to push to. `main` is a separate, mostly-automated lane — don't try to merge or reconcile the two.

## 8. Corrections to older docs

- None found. `STATE.md` is current and accurate as of this writing (verified against the live ledger and git log, not just read and trusted) — this briefing adds context and history around it rather than correcting it.
- One thing worth flagging explicitly rather than letting a new chat discover it the hard way: `main` (origin) and this working branch have been diverged since 2026-10-11 (merge-base `26024d95`, the prior H2C2 round) — `main` only gets weekly "auto-update schedule" bot commits plus some pickem-standings captures. That's expected behavior for this repo, not a merge conflict to resolve.

## 9. Resume prompt for Claude Team 2

```
Resume NFL_Dashboard as Claude Team 2. Repo E:\dev\projects\NFL_Dashboard
(device_bash: $HOME/mnt/dev/projects/NFL_Dashboard), branch claude/w5-prop-cards-2026-10-11.

Read, in order: (1) CLAUDE.md "Lean Session Rules" top section, (2) STATE.md,
(3) git log -3 --oneline. Then, only if you need the fuller window behind
STATE.md, read handoffs/2026-12-15-1620-claude-h2c2-team2-briefing-w14w15.md.

This chat's one lane: W15 intel capture pass 2 (re-run AN expert picks +
article archive/classify/primer for W15, hand-extract any new player-prop
articles into data/research-intel/review/player-props-manual-2026-w15.json,
then build fair lines in reports/intel/w15-model). Do not build a card yet --
the card waits for intel to finish, per Andy.

Guardrails: read-only on sportsbooks, no TheOddsAPI, no Supabase writes
without Andy's OK, never call the Gemini API for article props, roster-vet
gate before any card, commit only through a temp git index (never touch the
main .git/index), never rm in this worktree (mv -n to _to_delete/ instead).

Stop at the lane's milestone, ~60 tool calls, or end of day: rewrite
STATE.md and give Andy the next paste-in prompt.
```
