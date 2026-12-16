# STATE-futures (endgame-2026 track) — max 40 lines
Updated: 2026-12-15 ~7:45 PM PT. Owner: futures-endgame track (separate from Team 2 / root STATE.md).

## Done
- M1 (signed off 12/3): portfolio 43 positions (BEO 35, Kalshi 2, BKR 6 open-spot); ledger write-back + backups *.bak-claude-20261203-futures-m1.
- M2 engine: scripts/tiebreakers.py (tests 10/10) + m2_fetch_espn -> m2_check_schedule -> m2_probs -> m2_sim. M3 open-spot/DKP plan (m3/). M4 exacta gaps + 12/4 price check (m4/).
- M5 (12/10): Andy placed SF-KC $52.39 @+900 and SF-BUF $52.99 (BEO 1023085078 / 1023086560). Kalshi $25 bonus and BEO $17.39 free bet are SPENT (no free hedge money left).
- M6 (12/15, AWAITING ANDY): GB no-fault hedge -> m6/GB-NOFAULT-HEDGE.md (+ gb-nofault-hedge.json; scripts m6/m6_*.py).
  - Pipeline rerun thru W14 final (208 done, 272/272, standings 32/32). m2_probs now reads reports/intel/w15-model/fair_lines_w15.py (W15 Tue v0 ADJ);
    m2/sim chunks 1-4 = 12/15 (40k). 12/8 outputs + old m2_probs.py in m2/archive-2026-12-08/. m2_analyze NOT rerun (output names hard-wired to 12-08).
  - GB exposure: 19 tickets, $235.12 ($226 cash + $9.12 promo); face $26.3k; market EV $99.81 = $424 given GB in. No other GB-dependent legs.
  - GB 7-6 (W15 v MIA, W16 @CHI, W17 v HOU, W18 v DET). P(GB in) model 19.1%, Kalshi 20/21c, BEO YES +325.
  - P(miss | GB 4-0) = 10.5% model / 9.7% market (exhaustive 2^13 + full tiebreakers; sim 10.0%); no-fault miss ~0.9% of worlds.
    Paths: record 4.6, MIN H2H 3.8 (MIN swept GB), LAR H2H 2.1, SEA SOV 0.07. 44 minimal kill sets (22 SEA 4-0, 22 LAR 4-0), all 8 results, none confirmable before W18.
  - Recommended (c): W15 Ticket A = GB ML + SEA ML + DET ML 3-leg $2.50 (DK +256) rolled weekly (~$321 if it lands); W16 opens (LAR $2.60 / SEA-lite $6.50)
    only if alive; legacy BKR 731536472 pair (GB+SEA ML) in W18 only if alive. Skip Kalshi NO ($1,010 at risk to win $235). Logged: ai-proposals/2026-w15.json w15-gb-nofault-A.
  - Price flags: W17-18 ESTIMATED (market-implied ratings + 4.5% hold); BEO NO side and DK futures not captured.

## Next
- Andy: approve/place Ticket A before SEA@PHI Sat 12/19 (parlay floor +240; DKP winnings off-bankroll, or BEO cash).
- Mon 12/21 after MNF (fresh chat): m2_fetch_espn -> m2_probs -> m6_nofault (STAGE s1,s2m,s2k,final; 36 240 4) -> m6_analyze -> m6_hedge -> m6_report;
  apply the W15 roll/stop table (GB-NOFAULT-HEDGE.md sec 5); log any W16 rung with ai_record --week 16.
- Still open from M4: SF NFC / exacta gap decisions. Optional: date-parameterize m2_analyze.
- Git: M6 committed via temp index (git log). Root STATE.md got one pointer line under NEEDS ANDY (left uncommitted for its owner).
