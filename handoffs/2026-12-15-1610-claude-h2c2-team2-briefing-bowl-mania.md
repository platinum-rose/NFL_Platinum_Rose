# H2C2 cross-team briefing: CFB Bowl Mania 2026 lane, 12/9-12/15 → Claude Team 2

H2C2 = "Handoff 2 Claude 2". Written Tue 2026-12-15 ~16:10 PT by Claude (the Bowl Mania lane session that ran the 12/14 8 PM PT scheduled review and the follow-up chat with Andy). For: Claude Team 2, taking over the Bowl Mania lane. Window: 16 lane commits `3dd705f0` (Thu 12/10 00:30) → `50204937` (Tue 12/15 12:30); no dated lane handoffs existed before this one (the lane ran on its own STATE file). Replaces: nothing; the lane STATE file stays the live state. Git at writing: branch `claude/w5-prop-cards-2026-10-11`, HEAD `3109b32d` (= origin; that commit is the W15 NFL lane, not this lane), `main` is not used for this work.

> Everything referenced is in the repo. Files a fresh clone would not have are copied to `reports/handoff-snapshots/2026-12-15-h2c2-bowl-mania/copies/` (see `file-manifest.md` there).

## 0. TL;DR: where things stand

1. **Tonight:** game #3 Frisco Football Classic, Buffalo vs North Texas, locks 6:00 PM PT 12/15. Andy's pick: **North Texas, 43 pts** (already entered). Game #2 Salute to Veterans (Tulsa, **23 pts**) was at halftime at writing: Kennesaw State 17, Tulsa 14.
2. **Game #1 is lost.** Celebration Bowl 12/12: Prairie View A&M 51, South Carolina State 34. Andy had **South Carolina State 38** (the card's pick, 76% favorite). 0 of 38 so far.
3. **Card of record = S4**, entered on ESPN by Andy on 12/15 (whole card, all 47 games). Files: `reports/cfb-bowls/bowl-mania-2026-card-s4.md`, `data/pickem/cfb-bowl-mania-2026-card-s4.json`. Full list in §3.
4. **Next action: the 12/17 8 PM PT review** (scheduled task `trig_012bneHveBokVNifMun6pGkb`) for the 12/18-12/19 locks: Boca Raton 8:00 AM PT, Gasparilla 11:30 AM, CFP first round x4 (Indiana@BYU 5 PM 12/18; Iowa@Tennessee 9 AM, Boise State@Texas 12:30 PM, Texas Tech@Miami 4:30 PM 12/19). Decide with Andy whether the scheduled task keeps running or Team 2 does it by hand (§6c); don't do both.
5. **The line monitor is broken** in its card step since the first kickoff (12/12 09:00). Scheduled Windows runs still save odds snapshots but produce no card diff and no report. Workaround in §4.2; the fix needs Andy's OK.
6. **Three pick switches in S4 came from line moves only, not yet news-checked:** #21 Northwestern 3 (was Virginia 6), #36 USC 5 (was Ole Miss 5), #42 Memphis 25 (was Louisiana Tech 7). All lock 12/26 or later.
7. Biggest single risk on the card: **#11 Texas State 45 pts** (QB Brad Jackson portal risk), locks 12/21 11:30 AM PT; check it at the 12/20 review.

## 1. Read these first (in order)

| # | File | Why |
|---|---|---|
| 1 | this briefing | full context |
| 2 | `reports/cfb-bowls/STATE-bowl-mania-2026.md` | live lane state (28 lines); rewrite it every session |
| 3 | `reports/cfb-bowls/bowl-mania-2026-card-s4.md` | the 47 picks/points on ESPN now, with win %, public %, notes |
| 4 | `reports/cfb-bowls/review-20261215.md` | the 12/14 review: causes, sources, monitor bug |
| 5 | `reports/cfb-bowls/bowl-mania-2026-season-plan.md` | how points work, hedge bank, endgame playbook (its point numbers are S3d-era; S4 wins) |
| 6 | `reports/cfb-bowls/bowl-mania-group-review-2024-2025.md` | why the card is near-chalk: what won this group in 2024/2025 |
| 7 | `reports/cfb-bowls/bowl-mania-2026-intel-articles-20261211.md` | watch list per game (QBs, opt-outs, sharp money) |
| 8 | `data/pickem/cfb-bowl-mania-2026-adjustments.json` | per-game notes shown on the card + the one probability tweak (Alabama -0.03) |
| 9 | `CLAUDE.md` → "Lean Session Rules" only | session discipline (grep that section; don't load the file) |

## 2. Who did what, 12/9-12/15

All work by Claude sessions on Andy's account (this lane), with Andy entering picks on ESPN himself.

- **Thu 12/10 00:30-02:25** (one long session, S1-S3d): `3dd705f0` S2 ESPN pick-page moneyline + public % snapshot and intel report; `701576d5` S3 card script `scripts/pickem/cfb-bowl-card.mjs` (wrapper around the pick'em planner; bracket-path probabilities for CFP QF/SF/final); `d47efa12` S3b re-run for a ~27-entry field; `dae8b7ec`, `8c858e69` 2024 and 2025 group pick grids + two-year review; `4bba3553` underdog notes (Baylor, SDSU, Louisiana); `5bf68c82` S3c (Baylor/Louisiana low-point flyers via `--force`), the ESPN-API line monitor and its Windows Task Scheduler registration; `4d67d21d`, `f136cce1` STATE lists the scheduled check-ins; `c979324a` S3d with the endgame hedge bank (`--pts`), season plan + playbook.
- **Thu 12/10 20:56** `5c9144ed` S3e on 12/10 20:55 lines (Louisiana became the favorite → 14 pts).
- **Fri 12/11 07:35** `3a127546` S3f: Clemson 3 (was Oklahoma State), Stanford 2 (was Oregon State 8), Ole Miss 5 (was USC); Action Network article intel; Antigravity CFB podcast sweep prompt `docs/antigravity/cfb-bowl-podcast-sweep-prompt-2026-12-11.md` (whether Antigravity ran it is unknown, §6c).
- **Before 12/12 09:00:** Andy entered the card on ESPN (game #1 South Carolina State 38).
- **Mon 12/14 20:39 PT** scheduled review (this session): found the monitor crash, worked around it, re-ran the card → Tulsa 36 → 23, three line-driven switches. News checks for #2/#3 (sources in the review file). Andy's computer disconnected mid-run.
- **Tue 12/15 ~12:30** `50204937`: S4 card files, `review-20261215.md`, lane STATE rewrite. Andy confirmed game #1 locked as recommended and that he **entered the entire S4 list** on ESPN.

## 3. State of record

**Entry:** "Andrew's 1st Entry", ESPN College Football Bowl Mania 2026, Confidence 1-47, entry id `75add5f0-f46f-11f1-a17c-2bbbf58149aa`, fantasy.espn.com/games/college-football-bowl-mania-2026/. Max 3 entries; Andy plays one. Group "RIP Super Spreadsheet" (~24-30 entries; 2024 group id 92ba8981-…, 2025 id 427c0dcd-7877-4739-b9ac-d03ac8fa3c11; the 2026 group's id/join status is not recorded, §6c). Tiebreaker = CFP final total points: **48** (provisional).

**Results so far:** #1 lost (0/38). #2 in progress at writing. #3 tonight. The ESPN public scoreboard API gives results for free: FBS `https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?seasontype=3&week=1&groups=80&limit=200`; the Celebration Bowl is FCS (`groups=81`, `dates=20261212`).

**S4 card as entered** (pick, points; ◆ = pick against the market favorite, ⚠ = line-driven switch from S3f, not news-checked). Win % = DraftKings no-vig via ESPN API 12/14 20:39 PT.

| # | Lock PT | Bowl | Pick | Pts | Win % |
|---|---|---|---|---|---|
| 1 | 12/12 9:00 | Celebration | South Carolina State (LOST 34-51) | 38 | 76 |
| 2 | 12/15 2:30 | Salute to Veterans | Tulsa | 23 | 64 |
| 3 | 12/15 6:00 | Frisco Classic | North Texas | 43 | 78 |
| 4 | 12/18 8:00 | Boca Raton | UConn | 13 | 54 |
| 5 | 12/18 11:30 | Gasparilla | Alabama | 41 | 78 |
| 6 | 12/18 17:00 | CFP R1 Indiana@BYU | BYU | 6 | 50 |
| 7 | 12/19 9:00 | CFP R1 Iowa@Tennessee | Tennessee | 32 | 66 |
| 8 | 12/19 12:30 | CFP R1 Boise State@Texas | Texas | 47 | 89 |
| 9 | 12/19 16:30 | CFP R1 Texas Tech@Miami | Miami | 36 | 70 |
| 10 | 12/21 8:00 | Myrtle Beach | App State | 31 | 66 |
| 11 | 12/21 11:30 | Famous Idaho Potato | Texas State | 45 | 78 |
| 12 | 12/22 10:30 | Puerto Rico | Delaware | 17 | 56 |
| 13 | 12/22 14:00 | Cure | Georgia Southern | 37 | 71 |
| 14 | 12/22 17:30 | Independence | Washington | 30 | 67 |
| 15 | 12/23 11:00 | New Orleans | Louisiana | 14 | 55 |
| 16 | 12/23 14:30 | Armed Forces | Air Force | 39 | 72 |
| 17 | 12/23 16:30 | Poinsettia | Stanford ◆ | 2 | 46 |
| 18 | 12/23 18:00 | Frisco Bowl | Liberty | 18 | 58 |
| 19 | 12/24 11:30 | New Mexico | Wyoming | 8 | 54 |
| 20 | 12/24 16:00 | Hawaii | UNLV | 7 | 55 |
| 21 | 12/26 9:00 | Pinstripe | Northwestern ⚠ | 3 | 52 |
| 22 | 12/26 11:00 | Fenway | James Madison | 22 | 62 |
| 23 | 12/26 12:30 | Duke's Mayo | North Carolina | 34 | 69 |
| 24 | 12/26 14:30 | 68 Ventures | Marshall | 15 | 58 |
| 25 | 12/26 16:30 | Cactus | UCF | 19 | 59 |
| 26 | 12/28 11:00 | Military | Virginia Tech | 16 | 60 |
| 27 | 12/28 14:00 | Holiday | Arizona | 28 | 64 |
| 28 | 12/29 11:00 | Birmingham | South Carolina | 46 | 82 |
| 29 | 12/29 14:30 | Pop-Tarts | Clemson | 11 | 54 |
| 30 | 12/29 18:00 | Alamo | Oregon | 20 | 61 |
| 31 | 12/30 8:30 | Gator | Auburn | 35 | 70 |
| 32 | 12/30 12:00 | Music City | Kentucky | 12 | 57 |
| 33 | 12/30 16:30 | CFP QF Fiesta | Texas Tech/Miami winner | 21 | 59 |
| 34 | 12/31 9:00 | ReliaQuest | Florida | 9 | 56 |
| 35 | 12/31 11:00 | Sun | UCLA | 26 | 64 |
| 36 | 12/31 12:45 | Las Vegas | USC ⚠ | 5 | 52 |
| 37 | 12/31 16:30 | Texas Bowl | Baylor ◆ | 1 | 42 |
| 38 | 1/1 9:00 | CFP QF Cotton | Notre Dame | 29 | 65 |
| 39 | 1/1 13:00 | CFP QF Peach | Georgia | 42 | 78 |
| 40 | 1/1 17:00 | CFP QF Rose | Boise State/Texas winner | 10 | 54 |
| 41 | 1/2 9:00 | Citrus | Oklahoma | 27 | 64 |
| 42 | 1/2 12:30 | First Responder | Memphis ⚠ | 25 | 61 |
| 43 | 1/2 13:30 | Arizona Bowl | North Dakota State | 40 | 77 |
| 44 | 1/2 16:30 | Liberty Bowl | LSU | 33 | 68 |
| 45 | 1/14 16:30 | CFP SF Orange | Peach winner (bank) | 44 | 68 |
| 46 | 1/15 16:30 | CFP SF Sugar | Cotton winner (bank) | 4 | 60 |
| 47 | 1/25 16:30 | CFP NC | Orange winner (bank) | 24 | 61 |

Card EV (expected points, model): chalk 776.9 vs this card 774.3. Winning score in this group: 794 (2025) and 844 (2024).

## 4. Workstreams: state, how to run, open

### 4.1 Card builder `scripts/pickem/cfb-bowl-card.mjs`
- Inputs: an ESPN-style games JSON (`--espn`; the monitor writes `data/pickem/odds/monitor/card-input-latest.json`), CFP title futures `data/pickem/odds/cfb-cfp-title-futures-fd-20261207.json` (bracket-path probabilities for QF/SF/final rows), adjustments `data/pickem/cfb-bowl-mania-2026-adjustments.json`.
- Options: `--field 27` (group size), `--force "<n>:<team>,…"` (keep a low-point pick against the favorite), `--pts "45:44,46:4,47:24"` (pin the hedge bank), `--locked <json>` (`{"<n>": {"team": "<side as on ESPN>", "confidence": <pts>}}` for already-locked picks), `--tag sN`, `--captured "<ts>"`.
- Outputs: `data/pickem/cfb-bowl-mania-2026-card-<tag>.json` + `reports/cfb-bowls/bowl-mania-2026-card-<tag>.md`. Prints `{"ev_chalk":…,"ev_contrarian":…,"flips":[…]}`.
- Standard re-run (from repo root):
  `node scripts/pickem/cfb-bowl-card.mjs --espn data/pickem/odds/monitor/card-input-latest.json --captured "2026-12-17 20:05 PT (ESPN API DK)" --field 27 --force "37:Baylor,15:Louisiana,29:Clemson,17:Stanford" --pts "45:44,46:4,47:24" --tag s5`
- **Gotcha (the bug):** with a `--captured` value that parses as an ISO time (`2026-12-14T20:39`), the planner drops games whose kickoff is before the capture time, then line ~100 throws `no probability for game 1`. A non-ISO string (space instead of `T`) is ranked "oldest" with a warning and keeps every game. Output is otherwise identical.
- Already-played games stay in the card with their entered pick/points. Once games are locked, a cleaner approach is `--locked` with the S4 values for #1-#3 (and later locks) so the optimizer can't move their points; not yet done.

### 4.2 Line monitor `scripts/pickem/cfb-bowl-line-monitor.mjs`
- Free ESPN public scoreboard API (DraftKings open + current moneyline, spread, total); 39/40 set games matched (Celebration is FCS). Each run writes `data/pickem/odds/monitor/espn-api-<YYYYMMDD-HHMM>pt.json`, merges into `card-input-latest.json`, appends alerts to `data/pickem/odds/monitor/alerts.jsonl`, writes `reports/cfb-bowls/line-monitor-latest.md`, and re-runs the card as tag `monitor` and diffs it against `--card`.
- Alert types: FAV_FLIP_OPEN, MOVE_PREV (≥4 pp since last snapshot), MOVE_OPEN (≥8 pp since open), SPREAD_PREV (≥1.5), UNMATCHED, PIVOT (card pick below 50% or re-run changes the pick or moves points ≥3).
- Windows Task Scheduler runs it at 07:05/12:05/17:05/22:05 daily to 1/26 (`scripts/pickem/register-bowl-monitor.ps1`; `-Unregister` removes). Snapshots exist for 12/15 07:15 and 12:05.
- **Broken since 12/12 09:00:** the internal card call passes an ISO `--captured`, so it crashes as in 4.1 after writing the snapshot and `card-input-latest.json`; no report, no alerts, no PIVOTs. Workaround used 12/14:
  1. `node scripts/pickem/cfb-bowl-line-monitor.mjs --card data/pickem/cfb-bowl-mania-2026-card-s4.json --no-card` (report + alerts; "prev" = newest snapshot, so move aside any crashed snapshot from your own runs first: `mkdir -p data/pickem/odds/monitor/_aside-<date>; mv <files> …`)
  2. the card re-run from 4.1 with `--tag monitor` and a non-ISO `--captured`
  3. diff `data/pickem/cfb-bowl-mania-2026-card-monitor.json` vs `…-card-s4.json` for games not yet locked (one-liner in `review-20261215.md`'s spirit: compare `pick` and `pts` by `n`).
- `--card` takes the `data/pickem/…` JSON path (the `reports/…` path is the markdown).
- Proposed fix (needs Andy's OK, it's a code change): in the monitor, pass `--captured` as `"<YYYY-MM-DD HH:MM> PT (ESPN API DK)"`, or better, make the card script keep started games (feed locked ones via `--locked`).

### 4.3 News/intel checks (each review)
- Opt-outs/injuries/coaching: sportsbettingdime "2026 College Football Bowl Opt-Out Tracker" (updated often; last read 12/14 6:15 PM ET). Game previews: predictem.com, oddspedia, pickswise; line confirmation: sportsline game-forecast pages, foxsports boxscore odds, dimers.
- Weather for outdoor games within ~48 h (NWS forecast.weather.gov; cached copies can be stale, check the issue time).
- Log every source with a timestamp in the review file.

### 4.4 Group history
- `data/pickem/history/bowl-mania-2024-group-picks.json`, `…-2025-group-picks.json` (raw grids), summarized in `reports/cfb-bowls/bowl-mania-group-review-2024-2025.md`.

### 4.5 Scheduled tasks on Andy's account (fire as fresh sessions, need his computer on)
| When (PT) | Task id | Covers |
|---|---|---|
| Thu 12/17 8 PM | trig_012bneHveBokVNifMun6pGkb | locks 12/18-12/19 (incl. Indiana QB Hoover) |
| Sun 12/20 8 PM | trig_017JRmrGaRrT4zumpC64b9kF | locks 12/21-12/24 (Texas State QB, Miami OH QB, Georgia Southern line, Louisiana flyer) |
| Fri 12/25 8 PM | trig_011NXWMokkwatAZRgxHpdDur | locks 12/26-12/28 |
| Mon 12/28 8 PM | trig_01WXrJeZwmStss88k9zMPYAX | locks 12/29-12/31 (Baylor flyer, Fiesta QF) |
| Thu 12/31 8 PM | trig_01AP84wqnpwwTEfyj6D2TtRj | locks 1/1-1/2, tiebreaker |
| Sat 1/2 8 AM | trig_01NzhQUVDVUm2fkyce9jhRT1 | set the hedge bank before 4:30 PM |
| Thu 1/14 9 AM | trig_012wSC69wjxWGEhtwBGwEBpK | Orange SF decision |
| Fri 1/15 9 AM | trig_015jQDKaUeTE12J1ds4HHrXJ | Sugar SF + final |
- Their stored prompts predate S4: they say `--force "37:Baylor,15:Louisiana"`, "pass --card if not s3c" and don't mention `--pts`. Each reads the lane STATE first, and the STATE now carries the S4 card, the full `--force`/`--pts` and the workaround, so they should run correctly. If Team 2 takes the lane over by hand, Andy should disable these (or Team 2 updates their prompts with his OK) to avoid double messages.

## 5. Rules and decisions

**Confirmed (Andy or the lane prompts he set):**
- Andy enters and changes all ESPN picks himself. No ESPN submissions or entry edits by Claude (scheduled-task prompts; lane STATE "Lane rules").
- No paid calls; no ledger/Supabase writes; free sources only, logged with source + timestamp; commit named paths only with a temp index; never push from scheduled runs (scheduled-task prompts).
- Field ~27 (`--field 27`); stay near chalk; picks against the market favorite only at low points; keep the low-point flyers unless news breaks against them (scheduled-task prompts).
- Rolling locks: enter all 47 picks early, keep editing unlocked games (season plan; Andy did this).
- Game #1 locked as recommended; S4 entered in full (Andy, 12/15).
- Tiebreaker 48 until the title-game total posts.

**Lane decisions (Claude analysis, accepted by Andy entering the card, not "rules"):**
- Hedge bank 44/24/4 on Orange SF / Sugar SF / final; re-size by 1/2 4:30 PM PT (season plan: {40,24,8} costs ~0 EV, {47,46,45} ~5).
- Flyers: Baylor 1, Stanford 2, Louisiana 14 (now the market favorite), Clemson 11 (now favorite too).
- SDSU over UNLV researched and rejected (single-source line, no edge).
- Endgame playbook (protect if leading/within ~10; contrarian on the closest game if trailing 10-45).

**Not adopted:** the monitor fix (needs OK); `--locked` for played games (proposal).

## 6. Open items

### 6a Time-sensitive
- 12/15 6:00 PM: #3 North Texas 43 locks (nothing to do unless news breaks before kickoff: Tayven Jackson game-time decision, Ditta out; line held at -11.5/-12.5 since open).
- 12/17 8 PM review for 12/18-12/19 locks. S4 points there: UConn 13, Alabama 41, BYU 6, Tennessee 32, Texas 47, Miami 36. Check Indiana QB Josh Hoover (shoulder since 10/17), FAU interim HC Dewhurst / UConn line drift, Alabama opt-outs, Texas injuries (LT Goosby, S Black, RB Smothers, TE Townsend out; DT Kanu out), Tennessee QB Brandon out (priced).

### 6b Team can do
- News-check the three ⚠ switches (#21, #36, #42) before 12/25.
- Watch list from `bowl-mania-2026-intel-articles-20261211.md`: Texas State QB (#11), Washington QB/opt-outs (#14), Miami (OH) QB (#12, before 12/22), Georgia Southern line second source (#13), Air Force LB Fletcher (#16), Missouri opt-outs (#37 Baylor flyer), Oklahoma State QB Mestemaker (#29).
- After CFP R1 (12/19): re-point the QF "winner" rows (#33, #38-#40) at the 12/20 review.
- Keep a per-game results tally (not built yet) so standings checks are quick; ESPN API gives finals.

### 6c Needs Andy
1. Scheduled check-ins (§4.5): keep them running, or Team 2 takes over and Andy disables them?
2. OK to fix the line monitor (a small code change in `scripts/pickem/cfb-bowl-line-monitor.mjs` and/or `cfb-bowl-card.mjs`)?
3. The 2026 group: is Andy in "RIP Super Spreadsheet 2026", and what's its id/URL? (Needed for standings at the endgame.)
4. Does the tiebreaker field lock with game #1? If yes, 48 stands.
5. Did Antigravity run the CFB podcast sweep (`docs/antigravity/cfb-bowl-podcast-sweep-prompt-2026-12-11.md`)? No output file is in the repo.

### 6d Backlog
- `--locked` support wired into the monitor so locked games stay fixed.
- Clean the stale `.git` index so `git status` stops showing lane files as deleted (it's the known stale real index; files are fine on disk and in HEAD).

## 7. Guardrails and git procedure (binding)
- Read-only toward ESPN: Claude never submits or edits picks. Give Andy exact pick + points per game; he enters them.
- No paid APIs (no TheOddsAPI), no Supabase or ledger writes for this lane.
- Lean Session Rules (CLAUDE.md): one goal per session, batch commands, cap output ~40 lines, no whole-file reads over ~5 KB, fresh chat at ~60 tool calls.
- Rewrite `reports/cfb-bowls/STATE-bowl-mania-2026.md` (max 40 lines) at the end of every session.
- Git: never `git add -A`, never reset/clean/stash/pull over local work; the real index is stale. Commit with a temp index on the current branch:
  `export GIT_INDEX_FILE=/tmp/idx-bowl; git read-tree HEAD; git add <named files>; T=$(git write-tree); P=$(git rev-parse HEAD); C=$(printf '<msg>\n' | git commit-tree $T -p $P); git update-ref refs/heads/$(git branch --show-current) $C $P`
  then move a leftover `.git/HEAD.lock` aside (`mv .git/HEAD.lock .git/stale-HEAD-lock-<date>`; `rm` is blocked on the device mount). Other lanes (W15 NFL) commit to the same branch; always re-read HEAD right before committing. Push only if Andy asks (scheduled runs: never).

## 8. Corrections to older docs
- `bowl-mania-2026-season-plan.md` lists S3d points (SC State 39, Tulsa 36, BYU 11, Tennessee 29, Miami 35, UConn 20…). **S4 is what's on ESPN** (§3).
- The scheduled-task prompts say "pass --card if it is not s3c" and use `--force "37:Baylor,15:Louisiana"` without `--pts`. Current: `--card data/pickem/cfb-bowl-mania-2026-card-s4.json`, the four-flyer `--force`, and `--pts "45:44,46:4,47:24"`.
- The older lane STATE said "NOTHING submitted on ESPN yet". Now: the full S4 card is entered; #1 locked.
- `reports/cfb-bowls/line-monitor-latest.md` (12/14 20:39) shows "Pivots (0)" because it was run with `--no-card`; the real diff is in `review-20261215.md`.
- S3f's Virginia 6, Ole Miss 5, Louisiana Tech 7 are superseded by Northwestern 3, USC 5, Memphis 25.
- `HANDOFF.md` is auto-generated by a hook (a dirty-file list); it carries no pick-up pointer in this repo. The pointer for this lane is in root `STATE.md` and the lane STATE.

## 9. Resume prompt for Claude Team 2

```
You are taking over the CFB Bowl Mania 2026 lane (ESPN confidence pool, 47 games, Andy's entry "Andrew's 1st Entry", group "RIP Super Spreadsheet", ~27 entries) from another Claude session. You have no memory of it; everything is in the repo.

Repo: NFL_Dashboard at E:\dev\projects\NFL_Dashboard on Andy's computer (device_bash: find it under $HOME/mnt/ with ls). Branch claude/w5-prop-cards-2026-10-11 (shared with the W15 NFL lane).

Read, in order and nothing else to orient:
1. handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md (this briefing; sections 0, 3, 4.2, 6, 7)
2. reports/cfb-bowls/STATE-bowl-mania-2026.md
3. CLAUDE.md "Lean Session Rules" only (grep the section)
Snapshot of everything as of 12/15: reports/handoff-snapshots/2026-12-15-h2c2-bowl-mania/ (read-only).

First three actions:
1. Ask Andy the needs-Andy questions in briefing §6c (scheduled check-ins: keep or take over; monitor fix OK; 2026 group id; tiebreaker lock; Antigravity podcast sweep).
2. Get results for games #2 and #3 from the free ESPN scoreboard API (URL in briefing §3) and start a results tally in the lane STATE.
3. Before Thu 12/17 8 PM PT (unless the scheduled review does it): run the monitor workaround (briefing §4.2), news-check games locking 12/18-12/19 (briefing §6a) with free sources, and send Andy the exact pick + points to change on ESPN, or "no changes".

Guardrails: never submit or edit ESPN picks (Andy does); no paid calls; no ledger/Supabase writes; log source + timestamp for every fact; near-chalk, picks against the favorite only at low points; commit named files only with a temp index (briefing §7); push only if Andy asks; rewrite the lane STATE (max 40 lines) at session end.
```
