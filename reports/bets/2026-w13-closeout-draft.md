# Week 13 close-out — FINAL (Tue 2026-12-08, Claude Team 2, lane 1; rules decided by Andy)
Post-MNF runs: `postmortem.py --week 13 --fetch` (final run 20261208-1552 UTC after the #742945715 revert, exit 0, crosscheck blocking 0 / warn 6). W13 box files unchanged vs HEAD. Page: reports/bets/season-recap/week13-post-mortem.html; scorecard/rules/crosscheck in reports/bets/season-recap/work/w13/.

## Finals (ESPN)
KC 17 @ LAR 10 · DET 20 @ ATL 12 · JAX 9 @ CHI 27 · CIN 10 @ CLE 27 · WSH 20 @ TEN 27 · GB 33 @ NO 20 · SF 33 @ NYG 23 · LAC 12 @ TB 20 · MIA 10 @ DEN 41 · PHI 38 @ ARI 39 · CAR 17 @ MIN 30 · BUF 24 @ NE 26 · HOU 10 @ PIT 13 · DAL 10 @ SEA 36.

## Ledger fix (Andy OK 12/8)
- BKR #742945715 (live DAL@SEA Under 63 WON + 1 OPEN slot, $25) had been written into the ledger as `win` +$57.31 at 2026-12-07 23:30 PT (note "Settled ... by Claude Team 2 from ESPN final box score"), after the 9 PM commit. Reverted to its HEAD entry (PENDING, slot open); backup scratch/user-placed-wagers-2026.json.bak-claude-20261208-revert715. public/ copy already showed PENDING. Backlog: settle_from_mobile_state.py must skip tickets with an OPEN leg.

## Money
- All W13 tickets (ledger, incl. free bet + promo): 48 logged, 47 settled, net **-$588.31**.
- Cash (pipeline convention; DKP winnings-balance tickets count as cash): **45 settled, 0 won, $612.98 staked, $14.63 returned (SC RR), net -$598.35**.
- Official bankroll (bankroll.mjs): week **-$383.62** on 27 counted tickets; season **-$1,063.58**. Exempt (DKP/FDP/flagged), Andy's share: week -$159.75, season +$787.01.
- MNF DAL@SEA: 11 tickets, $129.97 ($127.97 cash; FDP 01A2533F $3 cash + $2 bonus). 10 lost (-$102.97 cash), #742945715 open with $25 riding. Charbonnet TD hit on every ticket that carried it; JSN TD (5 tickets), Javonte TD/yds (6), Lamb rec (3), Aubrey kicking (3) all missed.
- Legs per ticket: 2-leg 0/3, 4-leg 0/5, 5-6 leg 0/24, 7+ 0/11. Island SGP ladders (TNF/SNF/MNF) **0/21, -$210.29**. Game-line parlays 0/7 (-$177.80), prop parlays/stacks 0/14 (-$159.89).
- Builder: AI-built 0/9 (-$145.34), mixed 0/27 (-$353.10), Andy-built 0/9. Positions: sides/totals AI-backed **18/30 (60%)** vs Andy-only **2/9 (22%)**, unplaced AI 4/5; props AI-backed 16/35 (46%) vs Andy-only 30/82 (37%), unplaced AI 23/43 (53%).
- Projection (13 games): home-margin MAE 9.7, total MAE 12.5 (bias -0.5), winners 8/13.
- Sunday detail (pre-MNF, unchanged):
  - One leg short: 11 placed tickets, four with $1,000+ to win (BKR 9-leg #742857115 BUF ML; BKR 10-leg #742743614 CIN ML; DKP 8-pick Alejandro Caleb Williams INT; BKR 7-leg #742857676 Olave 5.5 rec). Paper hybrid 4-Under parlay (the four Platinum Rose Unders) missed only GB@NO.
  - Repeat killers: Mumpfield 4+ rec (4 tickets), Stafford INT (5 across books), Montgomery ATD (2), Hubbard TD (3), Cousins U1.5 pass TD (2), McCord INT (2), BUF ML/-6.5 (3).

## Recommendation grades (final)
- Platinum Rose (4 Unders): **3-1** — JAX@CHI U43.5 (36) W, CIN@CLE U40.5 (37) W, HOU@PIT U36.5 (23) W, GB@NO U44 (53) L. Paper straight: +$33.95 on $80. None was bet straight with cash.
- Gun to my head: sides **6-7** (DAL +7 L), totals **6-7** (DAL@SEA U51.5 W, 46).
- Official SC five: **3-2** (DET -5.5 W, SF -6.5 W, SEA -6.5 W, JAX +3.5 L, CAR +6.5 L). SC RR #742856607 returned $14.63 on $15 (DET+SF, SEA+DET, SEA+SF).
- AI SC five: **3-2** (DET, SF, PIT W; JAX, MIA L): tied with official.
- Paper ledger: **41 settled, 8 won, $500 → $224.69 (-$275.31)**; 3 MNF paper stacks lost ($20); _open_a/_open_c open (open slots). Paper SC 2-team RR fixed to combinations (+$1.27).

## Alejandro (rolling balance, settles after the Super Bowl)
- W13: 9 split tickets (2 TNF, 6 Sunday, MNF BEO #1022350347), all lost; his half **-$44.95**.
- From PR-2026-W10-AL (Andy owed him $3.06) + W10 Sun/Mon -$49.95, W12 -$24.98, W13 -$44.95 → **Alejandro owes Andy $116.82**.
- Check: ledger W9 shows his half as $10.00; statement PR-2026-W09-AL used $15.00 ($5 gap; the statement figure is the one carried).

## R11-1 review (max $60 cash per game per week; first enforced week)
- Single-game cash over $60: **DAL@SEA $127.97** (11 MNF tickets incl. 2 live open-slot), **KC@LAR $112.17** (TNF), **HOU@PIT $73.01** (SNF).
- As first written (a parlay's full stake counts against every game in it) all 14 games broke it; amended 12/8 to single-game cash only (see Rules).
- HOU@PIT: the $40 BKR SGP paired PIT +3 (W) with Over 34 (L) against our own Platinum Rose Under 36.5, which cashed.

## Rules check (work/w13/rules_w13.md; every cash parlay lost, so "helped?" is about damage size)
- S1 (leg caps) broken on 25: -$318.44 vs compliant -$304.91. R12-1 (max 2 cash 7+ leg longshots) broken on 10: -$128.44. R12-2 (receiving props at main line or lower) broken on 12: -$127.26. R12-3 (max 2 tickets per player/total per slate) broken on 26: -$283.23 (MNF: JSN TD on 5 tickets).
- C4 followed. By hand: S6, S14, S20, S22, R11-1.
- **W14 rules (Andy 12/8, active from W14 in rules/rules-2026.json):**
  - R13-1 Platinum Rose straight first: every PR play is bet straight (flat 1u) before any parlay uses that game; no cash ticket may carry a leg opposite a same-week PR play.
  - R13-3 Andy-only legs ride paper: every cash parlay leg must be AI-backed (AI record, Platinum Rose, or the LEAN list); Andy-only positions go on paper.
  - R11-1 amended: max $60 cash per game per week on single-game tickets (singles, SGPs, same-game pick'em combos, live bets); multi-game parlays fall under S1/R12-1 instead.
  - Not adopted: island 3-ticket cap, "one leg short" rule.

## Data fix
- data/official-picks/ai-proposals/2026-w13.json: 23 Sunday legs were saved with player+stat in `team` and no `dir` (crashed crosscheck/ai_record). Normalized to player/key/dir; backup scratch/2026-w13.json.bak-claude-20261207-dirfix.

