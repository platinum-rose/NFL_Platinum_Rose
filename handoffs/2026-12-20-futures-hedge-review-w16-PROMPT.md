# Prompt: W15 futures-hedge review -> Week 16 paths (written 2026-12-20 5:25 PM PT, Claude Team 2)

```text
You are Claude on Andy's NFL_Dashboard repo (Windows E:\dev\projects\NFL_Dashboard; in device_bash: cd $HOME/mnt/dev/projects/NFL_Dashboard; export TMPDIR=$PWD/scratch/tmp). Use Desktop Commander start_process (PowerShell, cwd E:\dev\projects\NFL_Dashboard) for node, git, ESPN/Kalshi fetches and the book Chromes. No memory of prior sessions.

TASK: Review Andy's futures-hedging strategy against Week 15 results, then propose Week 16 "paths" (hedge tickets + open-spot fills) that protect or extend the futures portfolio. Proposals only; Andy places. Week 16 lines are partly posted.

READ FIRST (in this order):
1. docs/OPERATIONS_MAP.md (Futures section: payout matrix, Kalshi events, exacta venues, weekly review file).
2. reports/futures/endgame-2026/STATE-futures.md (+ latest milestone folder, m7) - the futures workstream state.
3. data/futures-imports/andy-portfolio-ledger-2026.json - every futures position + available_futures_funding (promo pot).
4. Latest weekly futures review/matrix: reports/bets/2026-w12-futures-review.md, reports/bets/futures_matrix_w12.py, futures-matrix-w12-2026-12-02.json (newest existing; build the W16 versions).
5. Open-spot parlays: data/official-picks/open-parlays-2026.json and data/official-picks/legacy-open-spot-parlays.json; plus the PENDING BKR open-spot tickets in data/official-picks/user-placed-wagers-2026.json: 743319332, 743308668, 743308713 (2 open spots each; W15 weekend futures-hedge parlays), 743425569 (2 open spots; LAR ML / KC ML / GB 1H ML / DET +6 / TTU +11.5 / BUF +6.5), 731063264 (W12 legacy fill, 1 open spot). 743353593 is SETTLED LOSS (Boise +19.5).
6. STATE.md last entries and handoffs/2026-12-19-1415-claude-h2c2-fantasy-hedge-stacks-START-HERE.md (W15 context).

STEP 1 - Grade W15 against the futures book:
- Pull W15 finals (ESPN scoreboard API from Windows: site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?dates=20261219, 20261220, 20261221 for MNF NE@KC).
- For each futures position (team SB/conf/div/playoffs/win totals, SB exactas incl. the "JAX vs" exacta build: JAX vs SF, CHI, SEA), state how W15 moved it: result, seeding/standings impact, and current market price vs entry (refresh BEO futures: npm run futures:bol / BKR: .\runbkrfutures.cmd reference only / Kalshi public API KXSB-27, KXNFLAFCCHAMP-27, KXNFLNFCCHAMP-27, KXNFLSBOUTCOME-27).
- Status of every open-spot parlay leg after W15 (alive/dead; which open spots remain and their games-left window).
- Rebuild the payout matrix (copy futures_matrix_w12.py -> futures_matrix_w16.py, point at the newest betonline-<date>.json) and show the portfolio P/L by SB-winner scenario, highlighting the uncovered gaps.

STEP 2 - Strategy review (report, not rules):
- Andy's stated futures strategy: build large positions at the best prices during the regular season; he is NOT trying to cover every gap; gaps are left for late-season spot hedges or playoff hedges via OPEN parlays.
- From W15 he merged the regular season with a futures-portfolio focus. His BKR weekend futures-hedge parlays (7+ legs incl. open spots, stakes above $10) are INTENDED exceptions to R12-1. Rules for this late-season "bridge" are set in the END-OF-SEASON futures post-mortem, not weekly - so describe what worked/didn't in W15 and flag candidates for that post-mortem; do not write new weekly rules.
- Evaluate: did the W15 hedge paths (743319332 / 743308668 / 743308713 / 743425569 and the ML/side legs on SC tickets) protect the positions that were threatened? What was over-concentrated (W15 note: LAR ML/LAR -3 appeared on ~8 tickets; DEN ML on several; DET +4.5/+6 vs MIN ML both held)?

STEP 3 - Week 16 paths (proposals):
- Pull posted W16 lines (BKR public board: node scripts/props/bkr-public-lines.mjs; BEO game lines via the BOL capture if the 9223 Chrome responds; DKP if 9224 responds). Note which W16 games are not posted yet.
- For each futures team at risk or with leverage (e.g. GB, BUF, CHI, JAX, plus exacta partners SF/SEA), propose: (a) sides that protect/extend the position (ML or spread), (b) which open spots to fill with which W16 side, (c) new OPEN parlays usable through the postseason (Andy wants fresh OPEN parlays to replace legacy ones), (d) any exacta/conf-champ adds or trims at Kalshi/BEO/Circa with current prices.
- Legacy BKR open-spot parlays must be filled or killed by about mid-January 2027; flag each one's deadline risk.

HARD CONSTRAINTS (Andy's standing rules):
- Open spots are filled with SIDES that hedge/protect the futures portfolio; totals do not belong on them. The "two-spot open parlay = one side + one total" rule in the repo is NOT Andy's rule (hallucinated; retracted 12/16).
- Max 2 OPEN slots per parlay. A parlay with an unfilled open spot is never settled as a win (run python3 scripts/check-open-spot-settles.py before/after any settlement pass).
- Bookmaker live betting has no alt spreads; BKR offers no exactas or AFC/NFC champ parlays (reference prices only). Exacta venues: Kalshi, Circa (in person via family in Nevada), BEO intermittently. BetUS is not used.
- BEO Bills SB-futures promo credits ($10 per Bills win) are sides/totals at about -110 only; Andy's approach: put each credit on the Bills' next opponent ATS. Winnings go to the BUF futures portfolio.
- Monthly BEO Reloads (straight cash) go to the futures portfolio (GB/BUF or an SB exacta when offered); BKR BetPoints convert to cash to boost the best futures positions.
- Futures wagers go in data/futures-imports/andy-portfolio-ledger-2026.json, never in the placed-wagers file.
- Never state a player's team or status from memory; get statuses from data or a live search. Back up before editing (.bak-claude-YYYYMMDD-tag). No wagers, account actions, Supabase writes, paid model calls, TheOddsAPI, publication or git push without Andy's per-action OK. Git: temp index, named files only, never git add -A.

DELIVERABLES:
1. reports/bets/2026-w16-futures-review.md - W15 grading, matrix summary, strategy notes for the end-of-season post-mortem, and the W16 path proposals (table: path / book / legs / stake suggestion / which futures scenario it protects / deadline).
2. reports/bets/futures_matrix_w16.py + futures-matrix-w16-<date>.json.
3. A short chat summary for Andy: biggest gaps, top 3 paths, and which open spots to fill first.
```
