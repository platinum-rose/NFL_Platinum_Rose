# HANDOFF — W12 Sunday (Sun 2026-11-29, updated 12:30 PM PT) — START HERE

Session: Claude (cloud), Sat 11/28 10 PM → Sun 11/29 12:30 PM PT. Read STATE.md first, then this.

## State of play
- 10 AM games finishing ~1:15 PM PT (settle from finals). Remaining: NE@LAC 1:05, WAS@ARI 1:25, SEA@SF 1:25, LV@CLE SNF 5:20, CAR@TB MNF Mon 5:15 PT.
- Inactives: ~11:35 AM (NE@LAC), ~11:55 (1:25 games), 3:50 PM (SNF).

## Built this session
- W12 fair lines + sim: `reports/intel/w12-model/` (fair_lines_w12.py, fair-lines-w12.json, w12-fair-lines-summary.md, bol-lines-2026-11-28-2010.json). FTN 11-24 export has a BLANK DVOA column → used 11-20.
- Supabase pull rebuilt via Supabase MCP connector (VM can't reach Supabase): `data/generated/master-intel/w12-pull.json` (gitignored).
- Slate `data/generated/team-dossiers/w12-slate.json` — drafted by Claude, operator_confirmed=false.
- Sides synthesis 11/11 (agents): `reports/intel/games/2026-w12-game-*-sides.md`, `data/research-intel/proposed/games-w12/`, RUNLOG. Roll-up + weather review: `reports/intel/2026-w12-sides-synthesis-rollup.md`.
  - PLAYs: CIN −10 (downgraded to LEAN by weather review), SF +2, LV@CLE Under 38.5.
  - SC: NE +1.5 (top), SEA +3, IND +7, ARI +7.5; CIN −10 dropped (heavy rain). SC picks not yet confirmed entered — ask Andy.
- Prop screens: `scratch/w12-sun-prop-screen.py` (BKR props vs PBP hit rates), `scratch/w12-sun-dkp-def-atd-screen.py` (DKP ATD/QB/DEF). Stacks: `reports/bets/2026-w12-sun-prop-stacks.md` (latest = "Afternoon + SNF DKP stacks v2", tickets A–E; none confirmed placed).

## Official tickets logged today (data/official-picks/user-placed-wagers-2026.json; desktop tracker rebuilt)
| Book | Ticket | Stake → pays | Notes |
|---|---|---|---|
| Bookmaker | 6-leg #742583721: NO/CIN U49, NYJ ML, BAL/HOU O46.5, WAS −6, LV +6, SEA −1 | $24.32 → $716.63 | cash; WAS −6 / SEA −1 oppose our synthesis |
| DKP 70948927 | 3-pick McCarthy U1.5 pTD / Kamara U1.5 rec / Hall O2.5 rec | $4.96 → $29 | Kamara Under = Andy misread, stands |
| DKP 70965518 | 4-pick Kamara 2+ rec / Hall 3+ rec / Watson U1.5 pTD / Henry ATD (+10%) | $9.94 → $92.51 | |
| DKP 70985557 | 4-pick ATD JSN / Bijan / Chase Brown / Jeanty (+10%) | $9.98 → $271.80 | 2 legs live at placement |
| DKP 70989997 | 5-pick Hall 60+ rush / Skattebo ATD / Ward 1+ INT / Ward 2+ pTD / Cousins 2+ pTD | $5 → $138 | live; Hall now on 3 tickets |
| DKP 68598085 | 8-pick M1 alt (Thu) — Thu legs marked WON | $10 → $525 | Sun legs pending |
| Pick6 | 7-pick Darnold 2+ pTD / Jeanty TD / Mac Jones INT / Kittle TD / CMC TD / Deebo 9+ rush / A. Williams 3+ rec | $10 → $750 (confirm $740 profit vs payout) | OFF bankroll |
- 11:30 fix: BKR #742583721 legs had lost game/game_id/kickoff (add-placed-wager.mjs strips them); restored from scratch/w12-bkr-742583721.json, tracker rebuilt.
- Exposure now at cap (2): Jeanty, Watson (if B placed), Darnold/CMC (if A), Mac Jones/Kittle (if D), JSN (if E).

## Not done / next
1. Log any afternoon stacks Andy places (A–E). Settle 10 AM tickets after finals (ESPN; VM can't reach ESPN → use WebSearch/WebFetch or Andy's terminal).
2. Mobile tracker NOT rebuilt (needs ESPN): Andy runs `node scripts/generate-live-tracker-mobile.mjs --week 12`.
3. Model fixes owed: IND QB = Anthony Richardson (no QB ADJ); JAX "Travis Hunter OUT" row may be stale 2025.
4. Props synthesis pass (queue `--pass props`) not run; Master Intel + SuperContest Intel reports not written.
5. Confirm w12-slate; DKP WAS@ARI board still thin (54 rows).
6. `add-placed-wager.mjs` default rebuilds tracker as Week 1 and tries Supabase sync — append directly to the JSON (indent=2, ensure_ascii=False) and run `generateLiveTracker({week:12})`.
7. Orphaned legs (Andy rule 11-29): pending legs on busted tickets must be surfaced before every card. `scripts/analysis/orphan_legs.py --week N` → `reports/bets/2026-wNN-orphan-legs.md`. Automated: `toolbox --cadence orphans`, task NFL_Dashboard_Toolbox_Orphans Fri + Sat 21:30 (registered by Andy 12:28 PM). Settle Thu/Sat tickets before 21:30 or their orphans won't appear. Known gap: 'Covered' column matches exact wording only (MIN ML vs 'MIN Vikings To Win'). W12 orphans missed today: TEN@JAX Over 48 / alt Over 42.5, JAX −13, CIN ML, MIN −6.5; SF ML still pregame at 12:28.

## Commit (Andy's terminal; device git times out; leave the other session's staged files alone)
Paths: STATE.md, data/official-picks/user-placed-wagers-2026.json, public/live-tracker-sunday.html, docs/tracked-wagers/live-tracker-sunday.html, data/generated/team-dossiers/w12-slate.json, reports/intel/w12-model/{fair_lines_w12.py,fair-lines-w12.json,w12-fair-lines-summary.md,bol-lines-2026-11-28-2010.json}, reports/intel/games/2026-w12-game-*, data/research-intel/proposed/games-w12, reports/intel/2026-w12-sides-synthesis-rollup.md, reports/bets/2026-w12-sun-prop-stacks.md, reports/bets/2026-w12-orphan-legs.md, scratch/w12-sun-prop-screen.py, scratch/w12-sun-dkp-def-atd-screen.py, scripts/analysis/orphan_legs.py, scripts/toolbox.mjs, scripts/windows/register-toolbox-cadence-tasks.ps1, scripts/setup-all-nfl-scheduled-tasks.ps1, scripts/windows/hidden-tasks/toolbox-orphans.cmd, this handoff. `git add -- <paths>; git commit -m ... -- <paths>; git push`. Exclude *.bak-claude-*. Not yet confirmed committed.
