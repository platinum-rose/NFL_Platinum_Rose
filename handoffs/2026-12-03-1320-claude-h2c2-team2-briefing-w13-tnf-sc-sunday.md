# H2C2 cross-team briefing: W13 TNF, SC five, Sunday card → Claude Team 2

H2C2 = "Handoff 2 Claude 2". Written Thu 2026-12-03 ~1:20 PM PT by Claude Team 1 for Claude Team 2, who own NFL W13 through MNF 12/7.
> Repo on Andy's machine: `E:\dev\projects\NFL_Dashboard` = `$HOME/mnt/dev/projects/NFL_Dashboard` in device_bash. Branch `claude/w5-prop-cards-2026-10-11`.
> **Git:** all Team 1 work is committed locally (HEAD after this file = the "H2C2 W13 handoff" commit). **Not pushed:** device push = 403 and the cloud session push is refused (the Claude GitHub app has no write access to platinum-rose/NFL_Platinum_Rose). **Andy: `git push origin claude/w5-prop-cards-2026-10-11` from Windows.** A bundle of the first 15 commits is at `E:\dev\nfl-w13-push-20261203.bundle` (superseded once Andy pushes; safe to delete).

## 0. TL;DR (time-sensitive first)
1. **TNF KC @ LAR kicks off today, Thu 12/3 5:15 PM PT.** Inactives ~3:45 PM PT: check Kyren Williams (toe, LP, no designation) and Kenneth Walker (groin, cleared). The card is `reports/bets/2026-w13-tnf-card.md`; the menu is in §3. Andy places; enter what he places in `data/official-picks/user-placed-wagers-2026.json` (0 W13 tickets as of 12:45 PM), then run the rules check on the placed tickets only (§4).
2. **SuperContest W13 lines are POSTED** (captured 1:15 PM to `data/supercontest/week-13-lines.json`; 12/2 9:25 PM they were all 0). The SC five is due before the contest lock (Andy and Amanda's entry; confirm the deadline with Andy). First-look edges in §5.
3. **Pools are SUBMITTED** (all 3 pools, all favorites; Yahoo TB SEA 29-23, HOU 20-17, most DET, fewest MIA) → `data/pickem/picks-2026-w13.json`. A JAX flip is possible only if the Sunday card gives JAX a non-model reason; Andy must edit it before Sun 10 AM.
4. **Podcasts: Antigravity-only from now on (Andy 12/3).** The W13 Pass 2 prompt is `agents/dev/ANTIGRAVITY_W13_PASS2_PODCAST_SWEEP.md`. **Andy pastes it into a fresh Antigravity session; due Sat 12:00 PM PT.** Fold its digest (`data/podcasts/youtube-extracted-picks-2026-w13.json`) into the Sunday card. Check today's 2:30 PM Windows podcast task logged "Zero-spend mode" with no billing errors (§6).
5. **Sunday card after Friday's injury report:** re-run the W13 fair-line model, refresh BKR (`NODE_USE_ENV_PROXY=1 node scripts/props/bkr-public-lines.mjs --league nfl --week 13 --gamelines`), Sunday props via OddsPapi (the Thu cadence should have run; else `python scripts/props/oddspapi-props.py --week 13`), then per-game synthesis (`scripts/intel/build-game-synthesis-queue.py`, `agents/dev/GAME_SYNTHESIS_SESSION_PROMPT.md`, W12 roll-up `reports/intel/2026-w12-sides-synthesis-rollup.md` is the format). **JAX@CHI weather:** 15 mph wind, 26 mph gusts, 97% rain (Fantasy Forecasts, Wed night); that clears S22's wind bar for an Under PLAY. Recheck Fri/Sat.
6. **Futures (Andy reviewing, no action without his OK):** `reports/bets/2026-w12-futures-review.md` + Kalshi addendum. Proposal: resting 5¢ limit buys, $20 each, on Kalshi KXNFLMATCHUP-27SB JAX/SF (fair +1653; priority) and CIN/SF; don't lift the 6¢ ask. Hold the $17.39 BUF credit. Log any fill in `data/futures-imports/andy-portfolio-ledger-2026.json`.

## 1. Read these first (in order)
| # | File | Why |
|---|---|---|
| 1 | `CLAUDE.md` → "Lean Session Rules" (top section only) | binding token-burn protocol |
| 2 | `STATE.md` (repo root) | single current-state file; rewrite at milestones |
| 3 | this briefing | context and how-to |
| 4 | `reports/bets/2026-w13-tnf-card.md` | TNF plays + Thursday deltas (articles, bookmarks, sacks) |
| 5 | `reports/intel/w13-model/w13-fair-lines-summary.md` | W13 fair lines (BOL 12/2 2:37 PM market) |
| 6 | `reports/pickem/2026-w13-pickem.md` | pools card + notes |
| 7 | `reports/engineering/podcast-ingest-investigation-2026-12-03.md` | podcast decision and changes |
| 8 | `docs/NFL_WEEKLY_CARD_PROCESS.md` (grep "Antigravity $0 sweep") | new twice-weekly podcast step |

## 2. Standing decisions made this week (binding)
- **W13 rules** (rules-2026.json, effective W13): R12-1 longshot allowance (max 2 cash tickets of 7+ legs/week, $10 each), R12-2 receiving props on cash at main line or lower (replaces C3), R12-3 max 2 tickets per player or game total per slate across books, hedges exempt (replaces S5). R11-2 (island 6 tickets, 2-3 legs) is still *proposed*; Andy accepts or drops.
- **Rules scope (Andy 12/3):** rules grade OFFICIAL placed tickets only. **Proposals are a wide, unconstrained menu**; flag conflicts only when tickets are placed.
- **HFA stays 1.5**; keep hand weights + 50% shrink (fair-line backtest, reports/intel/backtest/fair-line-backtest-2026.md).
- **Podcasts:** Antigravity $0 sweep is the only pick source; `agents/podcast-ingest.js` is zero-spend by default (`PODCAST_ALLOW_PAID=1` restores paid).

## 3. TNF menu (details + basis in the card; all $10 unless noted)
| # | Proposal | Price | Status |
|---|---|---|---|
| s1 | Stafford U20.5 completions | BKR +109 | PLAY |
| s2 | Stafford U31.5 attempts | BOL +100 | PLAY |
| s3 | Parkinson U2.5 receptions | BKR +136 | PLAY (AN likes his Over 21.5 yds; our basis stands) |
| s4 | Higbee U29.5 rec yds | BKR -108 | PLAY |
| s5 | Stafford O0.5 INT | needs +100 or better | PLAY at price (INT in 9/11, 6 straight) |
| s6 | Byron Young O0.5 sacks | needs +130 or longer | PLAY at price (KC RG Trey Smith + RT Jaylon Moore OUT) |
| s7 | Mahomes sacked O1.5 / LAR team sacks O1.5 | needs -105 or better | PLAY at price |
| s8 | Myles Garrett O0.5 sacks | +200 or longer | LEAN |
| - | Walker O14.5 rec yds | DK -117 | LEAN (first game back) |
| - | KC side; Under 42.5 | BKR KC -1.5 / 42.5 | LEANs |
No INT or sack prices were captured (BKR 12/2 board and OddsPapi had none); Andy quotes them. s1-s4 are saved as IMAGINARY in `paper-wagers-2026.json`.

## 4. After Andy places TNF tickets
Log them in user-placed-wagers (Alejandro/Amanda splits per memory/ledger rules), then `python3 reports/bets/season-recap/scripts/rules.py check --week 13 --out /tmp/rc13.json` (writes nothing official; read the S1/R12-x flags back to Andy). Expected flag if s1+s2+s5 are all placed: Stafford on 3 tickets (R12-3). R11-1 cap $60/game.

## 5. SC five first look (model fair vs SC contest line; pre-Friday, BOL-market model)
Biggest model edges on the SC board: **JAX +3.5** (fair JAX +0.3 → ~3.8 pts; JAX@CHI wind/rain cuts both ways), **MIA +16.5** (fair DEN -13.0 → 3.5), **TB -7** (fair TB -8.9 → 1.9; Herbert status), **CAR +6.5** (fair MIN -4.7 → 1.8), **ARI +4.5** (fair PHI -3.0 → 1.5; ARI on its 5th QB, Kedon Slovis). TNF KC -2.5 is locked by kickoff (model LAR +2.6 → LAR +2.5 ~0.1; skip). Recompute after Friday availability; SC standings/quarter context in `data/supercontest/standings-week-12-2026-12-02.md` (quarter ends W13; Amanda Rose T-11th, 3.5 back).

## 6. What Team 1 did 12/2-12/3 (all committed)
- W13 rules R12-1..3 + checks (`longshot_cap`, `player_cap` exempt_hedges) in rules.py; W12 re-check 20/17/46 flags.
- BKR full slate refresh (Node needs `NODE_USE_ENV_PROXY=1` on the device).
- Pools card + leans (JAX/PIT tier 3) + submitted picks/tiebreakers.
- W12 futures review (EV +$17.59; GB branch dead) + Kalshi exacta snapshot `data/futures-imports/kalshi/kxnflmatchup-27sb-2026-12-03-0800.json`.
- TNF card deltas: 94 new research_intel_notes (12 TNF), X bookmarks (`data/tweet-drops/processed/2026-12-03/`), sack + INT proposals.
- Podcast investigation + fix: generator `scripts/master-intel/make_antigravity_sweep_prompt.py`, W13 Pass 2 prompt, zero-spend podcast-ingest.js (30/30 related tests pass; not exercised live).

## 7. Gotchas
- Device git: never plain `git status`/`git diff`. Commit via temp index: `GIT_INDEX_FILE=$HOME/tmp-idx-x; git read-tree HEAD; git add <paths>; git write-tree; git commit-tree; git update-ref`, then move any `.git/HEAD.lock` aside to `.git/stale-HEAD-lock-<tag>` (rm is not permitted).
- Device can't reach supabase.co: use the Supabase connector (project `aambmuzfcojxqvbzhngp`). Article intel = `research_intel_notes` (captured_at filter).
- X bookmarks: the scheduled bookmark agent can't reach X from the device, and Gemini credits are 0 (no pick extraction). Read them in the **desktop browser pane** (signed in to X as of 12/3): https://x.com/i/bookmarks redirects to /i/history; extract `article` text with javascript_tool. Claude in Chrome was NOT connected from this conversation.
- AssemblyAI balance is negative and Gemini prepaid is 0; neither is needed now.
- Expert content is context only (S6); props need 4+ pts over no-vig after shrinking halfway (S20); Overs need a named volume reason except core four.
- Aaron Donald claims in outside intel are false (retired); Myles Garrett is a Ram here (3 sacks, all W9).

## 8. Backlog (not this week unless Andy asks)
Schedule `bkr-public-lines.mjs` on Windows; wire `fetch_sportsleader.py` into roster_vet; paper W9/W10; half-sack grading; roster_vet plain-name gap; publish-alejandro --week; Andy: register-oddspapi-cadence.ps1 once; Yahoo fantasy waiver claims.
