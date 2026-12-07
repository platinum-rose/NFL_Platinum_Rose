# Week 13 close-out — DRAFT (Mon 2026-12-07, updated ~1:25 PM PT, Claude Team 2)
Pre-MNF draft. DAL@SEA (Mon 5:15 PM PT) still open: SC RR #742856607, official SC SEA -6.5, GTMH DAL +7 / Under 51.5, 3 MNF paper stacks.
Post-mortem pipeline already run once with --allow-pending --force (page builds: reports/bets/season-recap/week13-post-mortem.html; scorecard/rules/crosscheck in reports/bets/season-recap/work/w13/). After MNF: `$HOME/py312/bin/python reports/bets/season-recap/scripts/postmortem.py --week 13 --fetch` (no --force needed once DAL@SEA is final; cfg_w13/recaps_w13 are still AUTO DRAFT so they regenerate).

## Finals (ESPN)
KC 17 @ LAR 10 · DET 20 @ ATL 12 · JAX 9 @ CHI 27 · CIN 10 @ CLE 27 · WSH 20 @ TEN 27 · GB 33 @ NO 20 · SF 33 @ NYG 23 · LAC 12 @ TB 20 · MIA 10 @ DEN 41 · PHI 38 @ ARI 39 · CAR 17 @ MIN 30 · BUF 24 @ NE 26 · HOU 10 @ PIT 13 · DAL @ SEA Mon.

## Money (scorecard_w13 + ledger, week-tagged 13)
- Settled this morning (one grader, mobile tracker ESPN grading, 08:03 PT): 11 tickets — 10 losses (-$147.94) + NE +9.5 BEO free bet #1021185807 WON +$13.04.
- Cash (pipeline convention, as in W11: DKP winnings-balance tickets count as cash): **35 settled, 0 won, $498.01 staked, net -$498.01**. Pending: SC RR #742856607 $15 (DET+SF already $4.83; SEA+DET and SEA+SF ride on SEA -6.5).
  - Of that, 4 TNF DKP combos ($49.94) were funded from the DKP winnings balance; card-funded cash alone is 31 tickets, -$448.07 (Alejandro's half -$39.95).
- Official bankroll (bankroll.mjs): week **-$328.25** on 21 counted tickets; season -$1,008.21. Exempt (DKP/FDP/flagged), Andy's share: week -$116.78, season +$829.98.
- Free bet: +$13.04. Legs (stored grades) 51 W / 93 L; full regrade incl. legs left pending on dead tickets 89-111.
- By family: game-line parlays 0/7 (-$177.80), prop parlays/stacks 0/14 (-$159.89), island SGP ladders 0/13 (-$135.32), SC 5-team 0/1 (-$25). By legs: 2-leg 0/3, 4-leg 0/4, 5-6 leg 0/18, 7+ 0/10.
- Builder: AI-built 0/8 (-$144.97), mixed 0/22 (-$308.10), Andy-built 0/5 (-$44.94). Positions hit: AI-backed sides/totals 16/28 (57%) vs Andy-only 1/7; unplaced AI props 23/43 (53%) vs placed props 39/90.
- One leg short: 11 placed tickets, four with $1,000+ to win (BKR 9-leg #742857115 BUF ML; BKR 10-leg #742743614 CIN ML; DKP 8-pick Alejandro Caleb Williams INT; BKR 7-leg #742857676 Olave 5.5 rec). Paper hybrid 4-Under parlay (the four Platinum Rose Unders) missed only GB@NO.
- Repeat killers: Mumpfield 4+ rec (4 tickets), Stafford INT (5 across books), Montgomery ATD (2), Hubbard TD (3), Cousins U1.5 pass TD (2), McCord INT (2), BUF ML/-6.5 (3).

## Recommendation grades
- Platinum Rose (4 Unders): **3-1** — JAX@CHI U43.5 (36) W, CIN@CLE U40.5 (37) W, HOU@PIT U36.5 (23) W, GB@NO U44 (53) L.
- Gun to my head, sides: **6-6**, DAL +7 pending. W: CLE +7, DET -6.5, TB -6, SF -7.5, ARI +4, PIT +2. L: NO +6, JAX +3, WAS -3.5, MIA +17, BUF -9.5, CAR +7.
- Gun to my head, totals: **5-7**, DAL@SEA U51.5 pending (4 of the 5 wins are the Platinum Rose Unders + WAS@TEN O42.5; misses PHI@ARI U38 by 39, MIA@DEN U36, SF@NYG U47, BUF@NE U44, CAR@MIN U45, LAC@TB O41.5, GB@NO U44).
- Official SC five: **2-2**, SEA -6.5 pending (DET -5.5 W, SF -6.5 W, JAX +3.5 L, CAR +6.5 L).
- AI SC five: **3-2** final (DET -5.5 W, SF -6.5 W, PIT +2.5 W, JAX +3.5 L, MIA +16.5 L). AI beat official unless SEA covers (then tie 3-2).
- Paper ledger (settled 1:20 PM from tracker grades; backup scratch/paper-wagers-2026.json.bak-claude-20261207-settle): **38 settled, 8 won, $480 imaginary → $224.69 (-$255.31)**; 5 pending (open-slot _open_a/_open_c, 3 MNF stacks). Winners: TNF Stafford completions/attempts + KC +1, Platinum Unders JAX@CHI/CIN@CLE/HOU@PIT, Milton U18.5 completions, SC 2-team paper RR (+$1.27).
- Fixed: the tracker graded the paper SC 2-team round robin as a parlay (loss). With DET/SF/PIT winning, 3 of 10 pairs cashed: $10 → $11.27. Added round_robin.combinations to that ticket. Paper RR tickets need combinations at logging time, same as real ones.

## Alejandro (rolling balance, settles after the Super Bowl)
- W13: 8 split tickets (2 TNF, 6 Sunday), all lost; his half of stakes $39.95 → balance change -$39.95. No Alejandro splits on MNF.
- Running balance from the last statement (PR-2026-W10-AL: Andy owed him $3.06 through W10 TNF) + ledger W10 Sun/Mon -$49.95, W12 -$24.98, W13 -$39.95 = **Alejandro owes Andy $111.82**.
- Check: ledger W9 shows his half as $10.00; statement PR-2026-W09-AL used $15.00 ($5 gap; the statement figure is the one carried).

## R11-1 review (max $60 cash per game per week; first enforced week)
- HOU@PIT single-game cash **$73.01** (BKR SGP $40 + DKP $9.99 + DKP $14.98 + BEO $8.04), all lost. $48.04 of it on counted (non-exempt) tickets.
- Also over, not flagged before: **KC@LAR (TNF) single-game cash $112.17** (BKR SGPs $39.80 + $20.00 live, BEO $7.41/$5/$10/$10, FDP $10, DKP $9.96); $92.21 counted.
- As written, the rule also counts a parlay's full stake against every game in it. On that basis all 14 games exceeded $60 (HOU@PIT $222.96, CAR@MIN $157.96, DET@ATL $152.97 …). Andy to decide: enforce as written (cuts multi-game parlay volume hard), or amend to single-game cash only.
- HOU@PIT note: the BKR SGP paired PIT +3 (won) with Over 34 (lost, 23 total) against our own Platinum Rose HOU@PIT Under 36.5, which cashed.

## Rules check (work/w13/rules_w13.md; every cash ticket lost, so "helped?" is about damage size)
- S1 (leg caps) broken on 21 cash tickets: -$283.44 vs compliant -$229.57.
- R12-1 (max 2 cash 7+ leg longshots, $10 each) broken on 9: -$118.44. R12-2 (receiving props at main line or lower) broken on 11: -$117.26. R12-3 (max 2 tickets per player/total per slate) broken on 19: -$218.26.
- By hand: S6, S14, S20, S22, R11-1 (above).
- Up to 3 W14 rules via `rules.py propose --week 13 --id R13-n ...`. Candidates from this week: (1) a Platinum Rose play is bet straight before any parlay touches that game; (2) no ticket may hold a total or side opposite a same-week Platinum Rose play; (3) R11-1 wording fix (see above).

## Data fix
- data/official-picks/ai-proposals/2026-w13.json: 23 Sunday legs were saved with player+stat in `team` and no `dir` (crashed crosscheck/ai_record). Normalized to player/key/dir; backup scratch/2026-w13.json.bak-claude-20261207-dirfix.

