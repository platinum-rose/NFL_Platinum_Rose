# STATE-futures (endgame-2026 track) — max 40 lines
Updated: 2026-12-03 ~22:30 PT. Owner: futures-endgame track (separate from Team 2 / root STATE.md).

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

## Next (fresh chat) — Milestone 2
- Standings + W14-W18 schedule (official), NFL tiebreaker engine + 2025 tests, 20k Monte Carlo, buckets.
- Plan a hedge for the Kalshi $25.01 bonus before 12/14 (W14 games); $17.39 BEO cash also available.
