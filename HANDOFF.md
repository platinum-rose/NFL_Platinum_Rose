# NFL_Dashboard — Current Handoff
> Auto-generated at session end. Reconcile live Git before trusting prose.

## Current Pick Up Here

- **PICK UP HERE (Fri 2027-01-01 ~10:55 AM PT, Claude Team 2): `handoffs/2027-01-01-1055-claude-w17-friday-weekend-START-HERE.md`.** Next: BYU +17.5, final SuperContest five after the Gibbs news, playoff-hedge parlay.
- **PICK UP HERE (Wed 2026-12-23 ~12:55 PM PT, Claude Team 2, W16 card lane): `handoffs/2026-12-23-1255-claude-w16-intake-fairlines-START-HERE.md`.** Intake done, fair lines v0 built; next: SC lines, synthesis OK, HOU@PHI + Christmas proposals.
- **PICK UP HERE (Mon 2026-12-21 ~6:15 PM PT, Claude Team 2): `handoffs/2026-12-21-1815-claude-h2c2-w15-postmortem-w16-prep-START-HERE.md`.** Next: confirm MNF is settled, W15 post-mortem, W16 prep (Thu HOU@PHI + Christmas card due Thursday AM).
- **PICK UP HERE (Sat 2026-12-19 ~2:15 PM PT, Claude Team 2): `handoffs/2026-12-19-1415-claude-h2c2-fantasy-hedge-stacks-START-HERE.md`.** Next task: fantasy-opponent hedge stacks. Also lists Saturday placements, live tickets, open grading, BEO DEF capture fix, Saturday delta build.
- **SCHEDULED-TASK FAILOVER (Sat 2026-12-19 ~12:45 AM PT, for the OTHER Claude team): `docs/scheduled-tasks/CLAUDE_SCHEDULED_TASKS_FAILOVER.md`** (also DEV project doc `claude/scheduled-tasks-failover-2026-12-19-START-HERE.md`). Create the 8 recurring + 1 one-shot failover copies listed there on your account (same prompts, +30 min, with a did-the-primary-run guard) so nothing is lost if this team is offline.
- **PICK UP HERE (H2C2, Fri 2026-12-18 ~8:00 PM PT, for Claude Team 2): `handoffs/2026-12-18-2000-claude-h2c2-team2-briefing-w15-friday-build.md`.** W15 Friday Master Intel + SuperContest build done and gated (roster, SC format, layout lock PASS); Saturday games, Saturday delta run, NE QB and needs-Andy items in its §0/§6. Snapshot: `reports/handoff-snapshots/2026-12-18-h2c2-w15-friday-build/`. Resume prompt: briefing §9.
- Superseded, kept for history: `handoffs/2026-12-18-1900-claude-h2c2-w15-master-intel-sc-build.md` (the brief this build executed). The auto-generated sections below date from 2026-12-05 and are stale.

**Last verified HEAD:** `2b972fb4` (+ the H2C2 handoff commit), branch `claude/w5-prop-cards-2026-10-11`, unpushed.


**Date:** 2026-12-05T07:10:21.707Z
**Branch:** claude/w5-prop-cards-2026-10-11

## Uncommitted Changes

### Modified
- HANDOFF.md
- STATE.md
- agents/dev/ANTIGRAVITY_W13_PASS2_PODCAST_SWEEP.md
- agents/dev/WEEKLY_SYNTHESIS_SESSION_PROMPT.md
- data/alpha/alpha-packet-2026.json
- data/archive/2026/drafts/2022-414.l.32749-CC_Bowl_XV_CHAMPIONS_LEAGUE.json
- data/archive/2026/drafts/2022-414.l.42951-2022_-_The_League.json
- data/archive/2026/drafts/2022-414.l.643376-RFI_XV.json
- data/archive/2026/drafts/2022-414.l.666541-The_Honey_Badgers.json
- data/archive/2026/drafts/2022-414.l.680077-Rose_Bowl_XVIII.json
- data/archive/2026/drafts/2023-423.l.154782-2023_-_The_League.json
- data/archive/2026/drafts/2023-423.l.193090-The_Honey_Badgers.json
- data/archive/2026/drafts/2023-423.l.467142-RFI_XVI.json
- data/archive/2026/drafts/2023-423.l.47725-CC_Bowl_XV_CHAMPIONS_LEAGUE.json
- data/archive/2026/drafts/2023-423.l.6512-Rose_Bowl_XVIII.json
- data/archive/2026/drafts/2024-449.l.213356-Rose_Bowl_XVIII.json
- data/archive/2026/drafts/2024-449.l.213390-2024_-_The_League.json
- data/archive/2026/drafts/2024-449.l.319353-The_Honey_Badgers.json
- data/archive/2026/drafts/2024-449.l.644492-CC_Bowl_XV_CHAMPIONS_LEAGUE.json
- data/archive/2026/drafts/2024-449.l.770548-RFI_XVII.json
- data/archive/2026/drafts/2025-461.l.202201-Rose_Bowl_XIX.json
- data/archive/2026/drafts/2025-461.l.202207-CC_Bowl_XV_CHAMPIONS_LEAGUE.json
- data/archive/2026/drafts/2025-461.l.219429-The_Honey_Badgers.json
- data/archive/2026/drafts/2025-461.l.31798-2025_-_The_League.json
- data/archive/2026/drafts/2025-461.l.508354-RFI_XVIII.json
- data/archive/2026/drafts/2026-470.l.117200-2026_-_The_League.csv
- data/archive/2026/drafts/2026-470.l.117200-2026_-_The_League.json
- data/archive/2026/drafts/2026-470.l.351555-The_Honey_Badgers.csv
- data/archive/2026/drafts/2026-470.l.351555-The_Honey_Badgers.json
- data/archive/2026/drafts/2026-470.l.735815-Rose_Bowl_XIX.csv
- data/archive/2026/drafts/2026-470.l.735815-Rose_Bowl_XIX.json
- data/archive/2026/drafts/2026-470.l.735870-CC_Bowl_XV_CHAMPIONS_LEAGUE.csv
- data/archive/2026/drafts/2026-470.l.735870-CC_Bowl_XV_CHAMPIONS_LEAGUE.json
- data/archive/2026/drafts/2026-470.l.772245-RFI_XIX.csv
- data/archive/2026/drafts/2026-470.l.772245-RFI_XIX.json
- data/archive/2026/drafts/drafts-2026.csv
- data/archive/2026/drafts/vault/2022 2022 - The League.md
- data/archive/2026/drafts/vault/2022 CC Bowl XV CHAMPIONS LEAGUE.md
- data/archive/2026/drafts/vault/2022 RFI XV.md
- data/archive/2026/drafts/vault/2022 Rose Bowl XVIII.md
- data/archive/2026/drafts/vault/2022 The Honey Badgers.md
- data/archive/2026/drafts/vault/2023 2023 - The League.md
- data/archive/2026/drafts/vault/2023 CC Bowl XV CHAMPIONS LEAGUE.md
- data/archive/2026/drafts/vault/2023 RFI XVI.md
- data/archive/2026/drafts/vault/2023 Rose Bowl XVIII.md
- data/archive/2026/drafts/vault/2023 The Honey Badgers.md
- data/archive/2026/drafts/vault/2024 2024 - The League.md
- data/archive/2026/drafts/vault/2024 CC Bowl XV CHAMPIONS LEAGUE.md
- data/archive/2026/drafts/vault/2024 RFI XVII.md
- data/archive/2026/drafts/vault/2024 Rose Bowl XVIII.md
- data/archive/2026/drafts/vault/2024 The Honey Badgers.md
- data/archive/2026/drafts/vault/2025 2025 -  The League.md
- data/archive/2026/drafts/vault/2025 CC Bowl XV CHAMPIONS LEAGUE.md
- data/archive/2026/drafts/vault/2025 RFI XVIII.md
- data/archive/2026/drafts/vault/2025 Rose Bowl XIX.md
- data/archive/2026/drafts/vault/2025 The Honey Badgers.md
- data/archive/2026/drafts/vault/2026 2026 -  The League.md
- data/archive/2026/drafts/vault/2026 CC Bowl XV CHAMPIONS LEAGUE.md
- data/archive/2026/drafts/vault/2026 RFI XIX.md
- data/archive/2026/drafts/vault/2026 Rose Bowl XIX.md
- _...and 155 more; run git status -sb for the full live list_

### Staged
- CLAUDE.md
- STATE.md
- agents/dev/ANTIGRAVITY_W13_PASS2_PODCAST_SWEEP.md
- agents/dev/GAME_SYNTHESIS_SESSION_PROMPT.md
- agents/podcast-ingest.js
- data/futures-imports/andy-portfolio-ledger-2026.json
- data/futures-imports/betonline-2026-12-01.json
- data/futures-imports/kalshi/kxnflmatchup-27sb-2026-12-03-0800.json
- data/futures-imports/open-parlays-2026.json
- data/official-picks/ai-proposals/2026-w13.json
- data/official-picks/legacy-open-spot-parlays.json
- data/official-picks/paper-wagers-2026.json
- data/official-picks/user-placed-wagers-2026.json
- data/pickem/leans-2026-w13.json
- data/pickem/odds/odds-2026-w13-bkr-1202-2054.json
- data/pickem/picks-2026-w13.json
- data/pickem/plan-2026-w13.json
- data/supercontest/week-13-lines.json
- data/tweet-drops/processed/2026-12-03/x-bookmarks-2026-12-03-1235.json
- docs/NFL_WEEKLY_CARD_PROCESS.md
- docs/tracked-wagers/live-tracker-sunday.html
- handoffs/2026-12-03-1320-claude-h2c2-team2-briefing-w13-tnf-sc-sunday.md
- public/live-tracker-mobile.html
- public/live-tracker-sunday.html
- reports/bets/2026-w12-futures-review.md
- reports/bets/2026-w13-tnf-card.md
- reports/bets/futures-matrix-w12-2026-12-02.json
- reports/bets/futures_matrix_w12.py
- reports/bets/season-recap/rules/rules-2026.json
- reports/bets/season-recap/scripts/rules.py
- reports/engineering/podcast-ingest-investigation-2026-12-03.md
- reports/futures/endgame-2026/STATE-futures.md
- reports/futures/endgame-2026/beo-pending-2026-12-03.json
- reports/futures/endgame-2026/beo-pending-paste-raw-2026-12-03.txt
- reports/futures/endgame-2026/m2/PLAYOFF-ODDS.md
- reports/futures/endgame-2026/m2/README.md
- reports/futures/endgame-2026/m2/W14-HEDGE-FLAG.md
- reports/futures/endgame-2026/m2/game-probs.json
- reports/futures/endgame-2026/m2/games-2026.json
- reports/futures/endgame-2026/m2/playoff-odds-2026-12-03.json
- reports/futures/endgame-2026/m2/raw/espn-fpi-2026-12-03.json
- reports/futures/endgame-2026/m2/raw/kalshi-markets.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w01.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w02.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w03.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w04.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w05.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w06.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w07.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w08.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w09.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w10.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w11.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w12.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w13.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w14.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w15.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w16.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w17.json
- reports/futures/endgame-2026/m2/raw/scoreboard-w18.json
- _...and 33 more; run git status -sb for the full live list_

## In Progress
_No In Progress tasks._

## Last Session Summary
- **Duration:** short

---
_Resume by reading CLAUDE.md → this file → TASK_BOARD.md_
