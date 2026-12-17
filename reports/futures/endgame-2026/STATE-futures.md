# STATE-futures (endgame-2026 track) — max 40 lines
Updated: 2026-12-16 ~1:25 PM PT. Owner: futures-endgame track (separate from Team 2 / root STATE.md).

## Done
- M1 (12/3) portfolio reconciled; M2 engine (tiebreakers.py; m2_fetch_espn -> m2_check_schedule -> m2_probs -> m2_sim); M3 open-spot/DKP plan; M4 exacta gaps;
  M5 (12/10) SF-KC $52.39 + SF-BUF placed; Kalshi bonus + BEO free bet SPENT.
- M6 (12/15, AWAITING ANDY): GB no-fault hedge -> m6/GB-NOFAULT-HEDGE.md. Ticket A W15 = GB+SEA+DET ML 3-leg $2.50 (DK +256, floor +240), DKP winnings,
  before SEA@PHI Sat 12/19; W16 opens LAR $2.60 / SEA-lite $6.50 only if alive. M6's W18 legacy pair DROPPED (ticket reassigned).
- M7 (12/15): hedge network W16-W18 -> m7/HEDGE-NETWORK.md (Summary + sec 5; its legacy text superseded by LEGACY-PLAN.md). Scripts m7_fetch_kalshi, m7_scenarios,
  m7_strata, m7_design, m7_report, m7_check. Network now: F1 = N1 converted (DEN ML v BUF 12/25 + 2 OPEN kept for playoffs; $30 from 731063264 proceeds,
  else $20 BKR BetPoints); N3 $4; N5 $8 from $15 reserve only if GB dead after 12/25; N4 WITHDRAWN. New-stake cap < $100 incl. M6.
- M7c (12/16): legacy spots SIDES ONLY -> m7/LEGACY-PLAN.md (m7_legacy_sides.py -> legacy-sides-plan.json). Corrections: the one-side+one-total rule was not Andy's
  (struck 12/16 from ledger, open-parlays-2026.json, ticket 742587754 note); Andy 12/15: every legacy spot filled or killed by mid-January.
  Hedge: 731536472 CHI v GB 12/25 + DEN v LAC W18; 731062665 DEN v BUF 12/25 + DEN v LAC W18. Carry: 731063264 JAX @DAL; 730888303 DEN @LV W15 + DET v NYG;
  730737412 CIN @IND + SF @KC. All settled by W18; proceeds = January hedge fund.
- M7d (12/16): by GB world (m7_gb_combo.py -> gb-combo.json). Re-priced from Kalshi 20261216-1310 (ESTIMATED: mid + 4.5% hold; BKR not captured):
  combined E GB makes it +13 | GB 4-0 misses +37 | GB 3-1 misses -193 (worst, 22%) | GB 2-2 or worse -173. E back $1,075 mkt / $1,002 model.
  Only opposite-side game GB@CHI 12/25 (M6 GB vs 731536472 CHI; intended). F-GB postseason carrier rejected.
  DECISION 1 (Andy 12/16): 730737412 KEEP CIN + SF. Switch to CHI v GB + CIN tested (LEGACY_VARIANT=chi -> *-chi.json): worse in 3 of 4 GB worlds
  (3-1 miss -244; GB in -88), EV equal, $316 on one game. Scripts now take env LEGACY_VARIANT (default = plan; outputs unchanged).
  Kalshi moves since 12/15: CHI 69/70 (was 65/67), SF @KC 60/61 (57/59), DEN @LV 72/73 flat.
- Kalshi 12/15 SB matchups: SF-CIN 6/7c (model 5.8%), CHI-CIN 2/3c (model 1.2%, skip). Raw m7/raw/kalshi-kxnflmatchup-27sb-20261216-0340.json.

- M7e (12/16 PM): W15 futures-defense build D1 = CHI ML @BUF + JAX ML @HOU $9, est +411, floor +380 (ai-proposals w15-m7-D1; LEGACY-PLAN.md M7e).

## Next
- FIRST FILL before Sun 12/20 kickoff: 730888303 spot 1 = DEN ML @ LV. Kalshi 72/73 (fair ~-273); expect BKR ~-300/-310; FLOOR -330 (worse = skip, tell this lane).
- W15 places (Andy): Ticket A by Sat 12/19; D1 before CHI@BUF kickoff (floor +380); DEN @LV fill floor -330.
- Andy open: (2) M6 Ticket A go/no-go by Sat 12/19; (3) SF-CIN exacta on Kalshi at <= 6c?; (4) fresh open parlays funded 100% by legacy proceeds = off-bankroll?;
  BKR 2026 open tickets 742743614 / 742857115 / 742857676 / 742857778 still alive? (unknown since W13; if alive = free January slots); BetPoints cash value + DKP balance.
- ai_record entries unchanged (plan unchanged; prices in records are the 12/16 AM estimates; floors live in LEGACY-PLAN.md).
- Mon 12/21 after MNF (fresh chat), repo root, foreground: m2_fetch_espn -> m2_check_schedule -> m2_probs -> m2_sim 10000 s 4 (s=1..4)
  -> m6 chain (STAGE=s1,s2m,s2k,final m6_nofault 36 240 4 -> m6_analyze -> m6_hedge -> m6_report) -> m7_fetch_kalshi <stamp> -> m7_scenarios -> m7_strata
  -> m7_design -> m7_report -> m7_check -> m7_legacy_sides -> m7_gb_combo. Report W15 deaths/advances; W16 list + floors (DEN-BUF Fri 12/25 1:30 PM PT;
  CIN@IND Sat 12/26; JAX@DAL Sun 12/27; NYG@DET Mon 12/28); apply the M6 W15 roll/stop table.
- Housekeeping: uncommitted by design: andy-portfolio-ledger-2026.json, user-placed-wagers-2026.json + public copy + live tracker. Backups *.bak-claude-20261216-*.
  Supabase unreachable from VM: Andy re-runs node scripts/sync-placed-wagers-to-bankroll.mjs on Windows (no-op for Supabase).
