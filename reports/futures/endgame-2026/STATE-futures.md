# STATE-futures (endgame-2026 track) — max 40 lines
Updated: 2026-12-03 ~23:15 PT. Owner: futures-endgame track (separate from Team 2 / root STATE.md).

## Milestone 1 — DONE, signed off by Andy 2026-12-03 22:15 PT
- Portfolio = 43 positions: BEO 35 (pending paste 12-03 matches ledger), Kalshi 2, BKR 6 open-spot parlays.
- Cash outlay $513.27 (counts vs bankroll). Exempt $226.62 = legacy NCAA BKR $125 + BEO promo $101.62.
- No positions at Polymarket, DKP or BetUS.
- Hedge funding: Kalshi bonus $25.01 (EXPIRES ~12/14 6:30 PM PT); BEO free-bet cash $17.39 (confirmed in balance).
- Open spots: legacy BKR 9 (731063264's 1 spot must be a TOTAL); 742743614 has 2 more if its 7 legs win thru MNF 12/7.
- Receipt for the unlogged GB SB +2800 $10 cash ticket #996867475 (9/17): beo-pending-paste-raw-2026-12-03.txt.

## Ledger write-back (approved) — done 12-03
- andy-portfolio-ledger-2026.json: +GB 996867475 cash (GB cash $70, blended +3714); promo tickets bankroll_exempt;
  +Kalshi DET SB and BUF–CHI positions; funding $17.39 + Kalshi bonus; open_parlays refreshed; as_of 12-03.
- legacy-open-spot-parlays.json: 9-team marked dead, +742743614. open-parlays-2026.json marked superseded.
- Backups: *.bak-claude-20261203-futures-m1. Preflight "ledger (live exposure)" passes.
- scripts/futures/playoff_hedge_planner.py: selftest pins the 10-22 review, so it now excludes the
  two tickets added today (selftest PASS). The planner reads the ledger (incl. Kalshi) for SB/conf/middle plans; reuse in M4.

## Milestone 2 — DONE 12-03 (awaiting Andy review). Read m2/README.md, then m2/PLAYOFF-ODDS.md.
- Schedule/standings: ESPN = public/schedule.json = nflverse (272/272); standings from results = ESPN 32/32. TNF KC 17-10 @LAR in.
- Engine scripts/tiebreakers.py (nfl.com rules cited); tests 10/10 incl. exact 2025 seeds + NFC South 3-way.
- 40k sims (92 games left). Andy's teams: BUF SAFE 100 (#1 seed 82); KC 100 (div 76); GB BUBBLE 25.5; SEA 36; LAR 50;
  DET 93; CHI 96; SF 100 (#1 85); PIT 80; CIN 99; DEN 98; JAX 99.8; BAL 1.0; PHI 0.4 (DEAD).
- Gaps > 8: KC div +21 vs Kalshi; DET po +10 vs Kalshi; CLE +23 vs FPI; HOU -14 vs Kalshi; LAR -13 vs FPI; SEA -9 vs Kalshi.
- W14 hedge flag (m2/W14-HEDGE-FLAG.md): Kalshi bonus -> GB make playoffs NO ~73c (~34 contracts) preferred;
  alt BUF ML vs GB on Kalshi 61c. Not placed. Bonus expires ~12/14 6:30 PM PT.

## Milestone 3 (drafted 12-04 ~1 AM, awaiting Andy): m3/OPEN-SPOT-AND-DKP-PLAN.md
- $400+ = DKP winnings, off-bankroll; goal = recapture outlay. GB hedges via legacy open spots (NO ML W13, BUF ML W14),
  bank 731063264 ($401.68, TOTAL) with a live near-lock total; DKP ~$150 on GB-miss NO if listed, keep ~$250 for January.
- Git: commit 5e413df0 landed but .git/HEAD.lock is stale (bridge can't delete) -> Andy: del .git\HEAD.lock; git reset -q -- reports/futures/endgame-2026

## 12-04 PM: Andy placed NO M3 fills yet. M4 step 1 done: m4/EXACTA-GAPS.md (scripts/m4_bracket.py, bracket on M2 sims).
- 46.8% of worlds = full loss; top holes SF-KC 11%, SF-JAX 10%, SF-CIN 6%. Andy's idea: DKP $400 -> those exactas (~$190 at fair).
- Web 12/4: GB -7 @NO (DK), NO ML ~+250-270; Jacobs (hand) Q/out, Shough (NO QB) Q. Check SF NFC market price vs model 44%.
- 12-04 4 PM price check (m4/PRICE-CHECK-2026-12-04.md): Kalshi only has matchups (ordered); asks too rich except JAX>SF 3.1c;
  market SF NFC 35.5 vs model 44.4. Options: resting bids at model fair, or SF wins NFC 36c.
## Next — Milestone 3+
- Re-run after W13 Sunday/MNF (m2_fetch_espn -> m2_probs -> m2_sim x4 -> m2_analyze); refresh injury ADJ in m2_probs.py.
- Map positions-reconciled.json to sim outcomes (SB-matchup paths need playoff-bracket sim) -> M4 hedges via playoff_hedge_planner.py.
