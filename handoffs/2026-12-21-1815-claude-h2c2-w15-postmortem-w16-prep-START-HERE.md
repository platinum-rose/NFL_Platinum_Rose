# H2C2: W15 post-mortem + W16 prep (fresh session)

Written Mon 2026-12-21 ~6:15 PM PT by Claude Team 2, during MNF NE@KC (KC 14-10, 8:51 2Q). Replaces `handoffs/2026-12-21-1125-...`. Repo: Windows `E:\dev\projects\NFL_Dashboard`. device_bash: `cd $HOME/mnt/dev/projects/NFL_Dashboard; export TMPDIR=$PWD/scratch/tmp`. Use Desktop Commander `start_process` (PowerShell) for node, git, Open-Meteo and the book Chromes. ESPN APIs also work from device_bash.

## 0. First: is MNF settled?
The previous session has a check-in scheduled for **Mon 12/21 8:45 PM PT** to settle MNF and log it in STATE.md. **Read the last STATE.md entries first.** If there is a "MNF settled" entry, skip section 2. If not and the game (ESPN 401873139) is final, do section 2 yourself. Never settle twice.

## 1. Clock
W16: Thu 12/24 HOU@PHI 5:15 PM PT. Fri 12/25 GB@CHI 10:00, BUF@DEN 1:30, LAR@SEA 5:15. Sat 12/26 CIN@IND 1:30, WAS@MIN 5:00. Sun 12/27 slate. Mon 12/28 NYG@DET. Card for Thu + Christmas is due Thursday morning.

## 2. MNF settlement (9 tickets)
Guard (`python3 scripts/check-open-spot-settles.py`) before and after. Back up the ledger (`.bak-claude-20261221-mnf`). `node scripts/reconcile-settlement.mjs --week 15 --dry-run`, review, apply.
| Ticket | Stake -> return | MNF legs |
|---|---|---|
| BKR 743425569 | $15 -> $559.07 | KC ML (+ 2 open spots) |
| BKR 743497830 | $25 -> $655.73 | KC 1H ML (+ W16 LAR +6, CAR -2, 2 open) |
| BKR 743517835 | $20 -> $961.73 | NE 1H +6.5 (+ W16 DEN +3.5, MIN ML, DET ML, SEA -2, CIN ML, 2 open) |
| BKR 743534818 | $15 -> $98.40 | KC 1H -2 live (exactly 2 = push) (+ 2 open) |
| FDP 01A29A69 (off bankroll) | $11.84 -> $224.09 | Walker TD, Douglas 3+ rec, Raridon 2+ rec, Kelce 4+ rec, Hollins 3+ rec |
| DKP #1 (off) | $10 -> $210.20 | Tucker 2+ FG, Mahomes 200+, Walker U89.5 rush, Stevenson 3+ rec, Henry 3+ rec, Walker 3+ rec |
| DKP #2 (off) | $10 -> $1,453.20 | DeVito INT, Emmett Johnson TD, Douglas 3+ rec, Stevenson TD, Mahomes 200+, Kelce 4+ rec |
| DKP #3 (off) | $10 -> $267.40 | Mahomes 200+, Henry 3+ rec, Walker TD, Kelce 4+ rec, Downs 30+ yds, Douglas 30+ yds |
| BEO 1026129534 (cash, official) | $6.04 to win $2,832.76 | Bolton 8+ T+A, Douglas 2+ rec + TD, DeVito INT, Walker 3+ rec + TD, Emmett Johnson TD, Downs 30+ yds |
- A tied half on the KC 1H ML needs Bookmaker's rule: flag it, don't guess. A lost leg settles the whole ticket as a loss. Never settle a win with an unfilled open spot.
- SuperContest W15: 2-2 with KC -10.5 left (IND, CLE lost; LAR, DET won).
- Before MNF: W15 -$359.91 on 23 counted, season -$654.45 (`node scripts/lib/bankroll.mjs --week 15`).

Also open, no MNF leg: 743308668 (5/5 won, 2 open, $25 -> $622.80); legacy, off bankroll: 731063264 and 730737412 (1 open each).

## 3. Next steps, in order
1. **W15 post-mortem** (Tue). The Windows Tuesday cadence runs `postmortem.py --week 15 --fetch` at 10:00 AM PT by itself; check `logs/toolbox-tuesday.log` before running it again. Then crosscheck, scorecard, at most 3 lessons. Grade the MNF proposals `w15-mnf-dkp-*` in `data/official-picks/ai-proposals/2026-w15.json` (Andy placed A2 as DKP #1; the other tickets were his own builds).
   - Rule flags: Walker and Douglas on 4 tickets each, Kelce and Mahomes on 3 (max 2); BEO 8 legs in cash (max 4).
   - Context: DKP paid about 14% and 30% under the straight product on #1 and #2 before boosts.
2. **Fix the Tuesday step 10 failure.** `weekly_team_refresh.py` has failed two weeks running: `fetch_nflverse_data.py --datasets games team_stats` returns HTTP 404 on `games`. It feeds the W16 team dossiers (gate A2).
3. **Partner statements** (`scripts/settlements/partner_*`). Alejandro: running balance incl. last season's carry; he owes $4.985 on the lost DKP 7-pick SNF/MNF. Amanda if she has tickets.
4. **End-of-week capture**: Yahoo, pick'em, SuperContest to the vault.
5. **W16 intake**: availability, weather refresh, lines, articles, Antigravity podcast sweep (Tue + Wed; Andy runs).
6. **Wed**: fair lines (FTN EPA model), then the game synthesis. It is Claude agent sessions (one per game per pass), so it uses Andy's account usage. **Andy said it isn't needed until Wednesday: ask again then**, suggested scope HOU@PHI, GB@CHI, BUF@DEN, LAR@SEA (8 sessions). Do not run `agents/portfolio-synthesize.js` (API billing).
7. **Futures review**: `handoffs/2026-12-20-futures-hedge-review-w16-PROMPT.md`, with this correction: **Andy decided 12/21 not to fill the existing legacy open-spot tickets yet. In W16 he is building NEW open parlays that hedge the futures; open spots are saved for W17-W18.** Legacy spots still need fill-or-kill by mid-January.
8. **Thu AM**: card for HOU@PHI + Christmas.

## 4. W16 intel already gathered
- PHI: Milton high-ankle sprain, likely out for the season; McKee expected to start. Barkley and Shipley questionable; Goedert out.
- CHI: CB Gordon and S Hicks doubtful; TE Loveland out; S Thieneman in concussion protocol. GB: Jacobs questionable (illness).
- DEN: RT McGlinchey and LB Singleton left Sunday's game (ankles). SEA: Jobe, Knight, Charbonnet questionable.
- Weather (12/21 forecast, refresh): `data/research-intel/review/2026-w16-weather-venue.json`, script `scratch/w16/weather_w16.py`. HOU@PHI HIGH (rain 86%, gust 46 km/h); GB@CHI moderate (gust 44).
- Lines ~3:24 PM: CHI -4/49.5, BUF -3/52, SEA -4/40 (BKR). HOU -7/37 (BKR 12:57 PM), -6.5/36.5 (DKP).
- Results-based check (`scratch/w16/nfl_xmas.py`, not the official model): CHI by 4.3, BUF by 4.0, SEA by 4.7.

## 5. New tools and jobs
- `npm run lines:dkp`: signed-out DKP game lines. `NFL_Public_Lines_Sync` (Task Scheduler) runs BKR + DKP public lines daily 7:45/11:45/15:45/19:45; log `logs/public-lines.log`. Neither the fair-line model nor price_movement reads the DKP output yet.
- Props: DKP needs Chrome 9224 (signed in 12/21): `node scripts/props/dkp-event-feed-capture.mjs --game A@B --week N --keep-raw`, or `--event <id>` (faster, one game). BEO 9223 works signed out. **BKR 9222 is signed out: Andy must sign in at be.bookmaker.eu.**
- BEO's slate gate needs 500 rows and fails early in the week; the rows are still in `betonline-movement-<date>-week<N>.json`.
- Live tracker: `node scripts/generate-live-tracker.mjs --week N`; the 4567 server is off (`node scripts/toolbox-app-server.mjs --open`).

## 6. BetOnline contests (free, Andy enters)
- **Christmas pick'em** (16 picks, locks ~Fri 12/25 9:00 AM PT): `reports/cfb-bowls/beo-christmas-pickem-picks-2026-12-21.md`. NBA lines match August openers. **Recheck Thu 12/24 evening for injuries: offered, Andy hasn't answered, no reminder set.**
- **College bowl pick'em** (27 games ATS from Sat 12/26 9:00 AM PT): `reports/cfb-bowls/beo-bowl-pickem-picks-2026-12-21.md`. Reminders set: Fri 12/25 9:30 AM (opt-outs), Wed 1/13 (semis), Fri 1/22 (final), 10:00 AM PT.
- Entry of either contest is not confirmed.

## 7. Needs Andy
1. Bookmaker sign-in (9222). 2. W16 SuperContest lines when posted. 3. Git push (unpushed commits on `claude/w5-prop-cards-2026-10-11`). 4. Wed: OK for the synthesis and its scope. 5. Christmas contest recheck, yes or no. 6. Confirm the FDP ticket and three DKP tickets are solo.

## 8. Guardrails (binding)
- No wagers, account actions, contest entries, Supabase writes, paid API calls, TheOddsAPI, publication or push without Andy's per-action OK. `add-placed-wager.mjs` syncs to Supabase: log tickets by editing the ledger JSON (back up first, keep formatting).
- Another session also writes the ledger: re-read it right before every write and check the mtime.
- Never state a player's team or status from memory.
- Open spots: sides that protect futures, never totals, max 2 per parlay.
- Card rules W11+: cash max 4 legs; 5-6 DKP only; 7+ promo; max 2 tickets per slate per player or game total; DKP max 1 DEF leg; BKR props same-game only. Rules grade placed tickets; proposals can be many.
- Git: temp index, named files only, never `git add -A` (the main index holds stale staged deletes).

## 9. Resume prompt
```text
You are Claude Team 2 on Andy's NFL_Dashboard repo (Windows E:\dev\projects\NFL_Dashboard). No memory of prior sessions.
Read first: handoffs/2026-12-21-1815-claude-h2c2-w15-postmortem-w16-prep-START-HERE.md, then the last STATE.md entries.
Task: finish the Week 15 post-mortem, then Week 16 prep. W16 opens Thu 12/24 HOU@PHI 5:15 PM PT with three Christmas games Friday, so the first card is due Thursday morning.
Start with section 0 (is MNF settled?), then section 3 in order. Ask Andy for the items in section 7. Follow section 8 guardrails.
```
