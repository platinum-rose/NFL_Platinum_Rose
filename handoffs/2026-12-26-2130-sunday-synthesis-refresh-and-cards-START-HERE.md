# Handoff Sat 2026-12-26, 9:30 PM PT: refresh the Sunday W16 synthesis, then build Sunday's cards

Repo `E:\dev\projects\NFL_Dashboard` (device_bash `$HOME/mnt/dev/projects/NFL_Dashboard`), branch `claude/w5-prop-cards-2026-10-11`. The repo is PUBLIC, so ticket numbers, stakes and balances are only in the ledger, `scratch/` and the DEV project docs.

**Rules (Andy):** no wagers, contest entries, Supabase writes, paid calls or pushes without his per-action OK. Never commit the ledger, `scratch/` or files over 1 MB. Commit with a temp index and named files only. Do not push this branch: it carries an unpushed Bowl Mania commit. Do not fill open spots on existing tickets (saved for W17-18). Do not republish Alejandro's tracker without asking. Look up player statuses yourself. Never type passwords.

## 1. State
- Saturday is closed: all tickets logged and settled, ledger 642 rows, 4 PENDING (open spots only, leave them). Live Tracker rebuilt, open-spot check 0 bad settles.
- Git index was stale (Saturday files showed as staged deletions). Fixed 9:19 PM: it now matches HEAD. Backup `scratch/backups/git-index.pre-reset-20261226`.
- DKP price master restored to 12 games (8,790 rows, 12:40 PM Sat).
- FTN was skipped Saturday at Andy's request.

## 2. Task A: refresh the synthesis (nine Sunday games)
The Sunday write-ups in `reports/intel/games/2026-w16-game-*-{sides,props}.md` were written Fri 12/25 1:16 AM in one session from the packets, not one agent per game. The card `reports/bets/2026-w16-card.md` uses Thursday-night prices. Nothing gathered Saturday is in them.

1. **Fix the model inputs first.** `reports/intel/w16-model/fair_lines_w16.py` ADJ is dated Wed 12/23. It has QBs (Daniel Jones ATL, Howard PIT, DeVito NE, Rattler NO, Beck ARI, Mendoza LV) but NOT Bijan Robinson or Drake London out, nor the losses in section 3. Back up the script, state each change and its size, keep QB rules as they are.
2. Save fresh DK lines as `reports/intel/w16-model/dk-lines-<stamp>.json` (same shape as `dk-lines-2026-12-24-2059.json`, from the ESPN scoreboard API with `curl --compressed`), then run `MKT_FILE=<that file> python3 reports/intel/w16-model/fair_lines_w16.py`. It uses the last `bookmaker-gamelines-*-week16.raw.txt`; the latest is Sat 12:42 PM, so recapture first. Check what it overwrites before running.
3. Recapture props: `scripts/props/cron-bkr-scrape.mjs`, `cron-bol-scrape.mjs`, `dkp-event-feed-capture.mjs` (Windows, via Desktop Commander) and `scripts/props/kalshi-props-capture.py`. `scratch/cap-1226c/run.ps1` shows the calls. Check no capture is already running. Bookmaker needs Andy signed in (port 9222). Never run DKP with `--event`: it overwrites the week master with only those games.
4. Fold in Saturday's intel: digest `data/podcasts/youtube-extracted-picks-2026-w16.json` (176 picks, pending Andy's review), `reports/intel/antigravity-w16-saturday-podcast-sweep.md`, article files under `data/intel/extracted/`, prop intel `data/research-intel/review/player-props-intel-latest.json` (Sat 11:37 AM). Experts are context only.
5. Rewrite all 18 files with a "Changes vs Friday" section (keep Friday copies). Every game gets a side LEAN and a total LEAN.

**Gates:** side PLAY needs a 2+ point fair-line edge; Under PLAY needs wind 15+ km/h or a named QB downgrade; prop PLAY needs 4+ points over no-vig. "No play" is a valid answer. Shrink probabilities halfway to market.

## 3. Injuries (ESPN and NFL.com, Sat 9:20 PM PT; recheck in the morning)
| Game (PT) | Line, total | Friday synthesis | Out / Doubtful | Questionable |
|---|---|---|---|---|
| TB @ ATL 10:00 | TB -3.5, 40.5 | ATL +3 lean; total pass | ATL Bijan Robinson, London, Bowman; TB Irving, Winfield | TB Anzalone; ATL Henderson |
| LAC @ MIA 10:00 | LAC -4.5, 42.5 | **MIA +4 PLAY** (fair LAC -1.6) | LAC OT World, LB Henley, WR Tre' Harris; MIA G Savaiinaea, S Z. Anderson, WR Reagor | LAC Vidal, Njoku; MIA Brents |
| ARI @ NO 10:00 | NO -7, 44.5 | ARI +6.5 lean; total pass | NO Shough, Barion Brown, Jennings, CB Emerson (IR); ARI Slovis, Sharar | ARI S Wingard; NO Broughton |
| NE @ NYJ 10:00 | NYJ -2.5, 40.5 | NYJ -3 lean; total pass | NE Maye; NYJ G Parham (D), Baron | NE Gonzalez, Stevenson; NYJ Bailey, Ruckert |
| CAR @ PIT 10:00 | CAR -3, 42.5 | CAR -3 lean; total pass, no props | PIT Freiermuth, Kent; CAR Horn, P. Jones, Waller (D) | CAR Ekwonu, Coker |
| CLE @ BAL 10:00 | BAL -3, 41.5 | CLE +3 lean; Under 41 lean | BAL Wiggins, Hawkins; CLE T. Campbell, Mike Hall | BAL Humphrey, Hamilton; CLE OT Howard |
| TEN @ LV 1:05 | LV -3, 51.5 | TEN +3 lean; total pass | TEN Tate, Franklin-Myers, T. Jones, P Townsend; LV Chinn, Mayer | LV Crosby |
| SF @ KC 1:25 | SF -2.5, 46.5 | KC +3 lean; total pass | SF Deebo Samuel, Puni, Lenoir, Guerendo (Mike Evans was ruled out earlier); KC Norman-Lott, Anudike-Uzomah | KC C Humphrey; SF Greenlaw |
| JAX @ DAL 5:20 | JAX -3.5, 54.5 | JAX -4 lean; total pass, no props | JAX L. Allen; DAL Camden Brown (IR) | JAX Hunter, Faalele; DAL Goodson, Ogbonnia |

Lawrence was cleared for JAX. Monday NYG @ DET: St. Brown and Pacheco questionable; OTs Manu and Miller out.

First question to settle: does MIA +4.5 still clear 2 points with Miami's guard and safety out?

## 4. Task B: Sunday cards
- Slots: 10:00, 1:05/1:25, SNF, then hybrids. Andy wants many varied stacks. For each give book, legs, stake, fair chance and the lowest payout worth taking.
- Limits: 4 legs cash, 5-6 DKP, 7+ promo only, 2 tickets per player per slate. A LEAN is not a cash parlay leg. He breaks these on purpose; flag once and log it.
- Bookmaker: single-game player props only, plus open spots. BetOnline: multi-game props. DKP and Pick6 are off the official bankroll. DK boosts are same-day; ask which he has.
- Orphan legs from busted tickets: CAR -2 (now -3) Sunday, Lions ML Monday. Rerun `python3 scripts/analysis/orphan_legs.py --week 16`.
- Lesson from Saturday: DKP tickets shared players (Hockenson on three) and all lost; the 2-leg Commanders +7 / Under 43 SGP won. Spread the anchors.
- Fair chances: Kalshi midpoints, `https://api.elections.kalshi.com/trade-api/v2/markets?event_ticker=KXNFL<SERIES>-26DEC27<AWAY><HOME>`.
- Deadlines (PT): inactives 8:30 AM for the 10:00 games, about 11:35 and 11:55 AM for the afternoon, 3:50 PM for SNF.
- Logging recipe: section 6 of `handoffs/2026-12-25-1730-weekend-ncaaf-nfl-ncaab-START-HERE.md`; newest working example `scratch/settle-log-sat-20261226.py`.

## 5. Waiting on Andy
1. Make the repo private? 2. OK to push the Bowl Mania commit? 3. Monday NCAAB paper or real? 4. Approve the W16 podcast digest? 5. Saturday's tickets assumed solo, Bookmaker ones on season bankroll. 6. Sunday budget and DK boosts. 7. Refresh the hosted Master Intel page (still the preliminary version)?

Still to do: grade Saturday's remaining bowl leans in `reports/cfb-bets/2026-12-26-saturday-picks-and-stacks.md`. Finals: NU 20-14 UVA, JMU 31-17 PITT, ILL 35-14 UNC, MRSH 41-24 CMU, UCF 24-3 MINN.
