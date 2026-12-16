# STATE-futures (endgame-2026 track) — max 40 lines
Updated: 2026-12-15 ~7:40 PM PT. Owner: futures-endgame track (separate from Team 2 / root STATE.md).

## Done
- M1 (12/3): portfolio reconciled (BEO 35, Kalshi 2, BKR open-spot); ledger backups *.bak-claude-20261203-futures-m1. M2 engine (tiebreakers.py 10/10; m2_fetch_espn -> m2_check_schedule -> m2_probs -> m2_sim).
- M3 open-spot/DKP plan; M4 exacta gaps; M5 (12/10) SF-KC $52.39 + SF-BUF adds placed; Kalshi bonus + BEO free bet SPENT (no free hedge money left).
- M6 (12/15, AWAITING ANDY): GB no-fault hedge -> m6/GB-NOFAULT-HEDGE.md. P(miss | GB 4-0) 10.5% model / 9.7% mkt (~0.9% of worlds).
  Ticket A W15 = GB ML + SEA ML + DET ML 3-leg $2.50 (DK +256, floor +240), DKP winnings, before SEA@PHI Sat 12/19; W16 opens LAR $2.60 / SEA-lite $6.50 only if alive.
- M7 (12/15, AWAITING ANDY): open-slot hedge network W16-W18 -> m7/HEDGE-NETWORK.md (+ hedge-network.json, live-book.json, scenario-map.json, strata-map.json,
  proposal-w16-hedge-network.json; scripts m7/m7_fetch_kalshi.py, m7_scenarios.py, m7_strata.py, m7_design.py, m7_report.py, m7_check.py; raw Kalshi 12/15 19:35 + ESPN W16-18).
  - W15 not final -> no rerun: 12/15 sims (40k) + exact seeded bracket per world (check vs Monte Carlo: max diff 0.003). Stake $661.73 (live $636.73; PHI/BAL $25 dead).
    Book E[net] -5.7, P(loss) 54.5%. Dead (<2%): ARI ATL BAL HOU IND LAC LV MIA NO NYJ PHI TEN.
  - GB out (81%) = base world (99% of whole-book shortfall; unhedged by design). Dominant hedgeable scenario S1 BUF loses the AFC #1 seed 28.1%
    (hurt $126; 98% of within-GB-stratum bad-world loss); S1a DEN #1 21.7%; S1b BUF #3+ 9.3% (hurt $162); S2 GB no-fault 0.9% (M6); S3 SEA out while GB out 16.7%.
    W16 BUF@DEN = $102 swing (biggest game). P(S1 | DEN beats BUF) 21-94% by W15 branch; 1-12% if BUF wins.
  - Recommended W16 (new stake max $62.60 incl. M6 + $15 reserve; all BKR BetPoints / DKP winnings = off-bankroll):
    N1 BKR DEN ML v BUF 12/25 + 2 OPEN $20; N3 DEN + OPEN MIA v BUF W17 + OPEN DEN v LAC W18 $4; N4 carrier CIN ML @IND 12/26 + 2 OPEN $12;
    legacy 731536472 side = DEN ML v BUF (equity $77.01); N5 $8 from reserve in W17 only if GB is dead. Gate: skip N1/N3/legacy if BUF beats CHI AND DEN loses at LV.
    Effect: E[book | S1] -132 -> -25 (with legacy); fine worlds +61 -> -3; E[net] -5.7 -> -18.5.
  - Legacy: 731536472 -> S1; 731062665 -> S2 (W18 SEA ML side if M6 ladder alive; replaces M6's two-side pair); crown 730888303/730737412 -> playoff layer
    (postseason-only rule); 731063264 -> total only. 2026 BKR open-spot tickets 7427xxxx/7428xxxx: status unknown since W13.
  - Logged ai-proposals/2026-w16.json: w16-m7-N1, w16-m7-N3, w16-m7-N4, w16-m7-L1 (proposed).
  - Conflicts for Andy (HEDGE-NETWORK.md sec 6): legacy usage/composition rules; M6 LAR@SEA straddle in W16; CHI side vs GB not taken.
  - Prices ESTIMATED: W16 Kalshi mids + 4.5% hold (BKR/DK MLs not captured), W17-18 model; BetPoints value and DKP balance unverified.

- M7b (12/15 ~7:55 PM, AWAITING ANDY): legacy liquidation + fresh postseason open parlays -> m7/LEGACY-PLAN.md (m7_legacy.py, legacy-plan.json). Pot $1,134.55 -> E ~$1,046 back.
  W15 NOW: all five legacy TOTALS (first game TNF 12/17); W16 DEN side on a small survivor only; big survivors W18 SEA@LAR (GB alive) / LAR v SEA, else edge side; all settled by 1/10.
  F1 = N1 converted (DEN 12/25 + 2 OPEN kept for playoffs, $30 from 731063264 proceeds); F2 at WC from proceeds; N4 withdrawn in ai_record. Check 2026 BKR open tickets 7427xxxx/7428xxxx.

## Next
- Andy: pick the five W15 legacy totals with the W15 Wed/Thu intel pass (before TNF 12/17 for any TNF total); decide M6 Ticket A (by 12/19) and the M7 conflicts/legacy assignment; confirm BetPoints cash value + DKP winnings balance.
- Mon 12/21 after MNF (fresh chat), repo root, foreground: m2_fetch_espn -> m2_check_schedule -> m2_probs -> m2_sim 10000 s 4 (s=1..4)
  -> m6 chain (STAGE=s1,s2m,s2k,final m6_nofault 36 240 4 -> m6_analyze -> m6_hedge -> m6_report)
  -> m7_fetch_kalshi <stamp> -> m7_scenarios -> m7_strata -> m7_design -> m7_report -> m7_check. Read the W15 branch row; finalize W16 (DEN-BUF Fri 12/25 1:30 PM PT; CIN@IND Sat 12/26 1:30 PM PT).
- Still open from M4: SF exacta holes (model SF-JAX 12.1%, SF-CIN 5.8%, SF-DEN 4.4%). Optional: date-parameterize m2_analyze.
- Git: M7 committed via temp index (git log). Root STATE.md got one pointer line under NEEDS ANDY (left uncommitted for its owner).
