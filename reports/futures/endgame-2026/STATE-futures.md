# STATE-futures (endgame-2026 track) — max 40 lines
Updated: 2026-12-03 ~21:40 PT. Owner: futures-endgame track (separate from Team 2 / root STATE.md).

## Done
- M1 draft reconciliation: positions-reconciled.json (43 rows: BEO 35, Kalshi 2, BKR 6) + reconciliation.md.
- Sources: ledger (stale 11-19), legacy-open-spot-parlays.json (authoritative BKR paste 11-15), Kalshi snapshot 12-03 08:00, wagers file (read-only).
- Cash outlay $503.27; bankroll-exempt $226.62 (legacy BKR $125 + BEO promo $101.62).
- Unused funding: Kalshi bonus $25.01 (expires ~12/14 6:30 PM PT); BEO Bills free-bet $17.39 (unconfirmed).
- Scripts: scripts/reconcile.py, scripts/render_table.py (re-runnable, read-only on sources).

## Waiting on Andy
- Resolved: #1 (no BEO futures after 11/19), #9 (Kalshi confirmed), #10-13 (BKR open bets = 6 tickets, match table); no Polymarket/DKP positions. BEO paste 12-03: items 2-6 resolved; GB SB +2800 $10 #996867475 = confirmed live CASH, missing from ledger (in reconciled; raw paste kept as receipt). Open: #7 exempt flag, #8 $17.39, ledger write-back OK in reconciliation.md (dup ticket #s, stale ledger, #730685358, Kalshi sizes, $17.39).
- OK (or not) to write confirmed corrections back to the master ledger. Nothing written yet.

## Next (fresh chat)
- M2: standings + W14-W18 schedule, NFL tiebreaker engine + tests, 20k Monte Carlo, buckets.
- Use the Kalshi bonus on a hedge before 12/14 (plan it in M4; may need to fast-track).
