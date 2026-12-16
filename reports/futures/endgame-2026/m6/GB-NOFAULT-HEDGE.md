# GB no-fault hedge plan (futures endgame M6), 2026-12-15 PM PT. Proposal only; Andy places.
Scripts: m6/m6_exposure.py, m6_nofault.py, m6_analyze.py, m6_hedge.py, m6_report.py. Data: gb-exposure.json, nofault-*.json/npz, hedge-options.json, gb-nofault-hedge.json.

## Summary
- **GB wins out (11-6) and still misses: 10.5% (model) / 9.7% (market)**, exhaustive over the 13 games that can matter
  (all 8,192 outcomes, full tiebreakers); the unconditional 40k sim agrees (10.0%). GB wins out 9.3% / 8.9%,
  so the no-fault miss is about **0.9%** of all worlds. GB in overall: model 19.1%, Kalshi 20/21c, BEO YES +325. At 11-6 GB is the 7th seed 45%, 6th 43%.
- **Andy's read is right, with one amendment.** DET, SEA and LAR results decide it, but the tiebreak team is **MIN** (swept GB 2-0): a GB-MIN tie at 11-6 is lost every time.
  How GB goes out at 11-6 (pts of the 10.5%): beaten on record 4.6% (SEA 12-5 plus both North non-champions at 12-5+), MIN head-to-head 3.8%,
  LAR head-to-head 2.1% (LAR wins out; beat GB 26-13 in W12), SEA on SOV 0.07% (SEA 11-6 only if its loss is at PHI: common games 5-1 each).
- **Kill sets:** 44 minimal sets, **all 8 results long and none confirmable before W18** (no early lock). Core = SEA wins out (22 sets) or LAR wins out (22 sets), plus both North non-champions banking enough non-GB wins (DET winning at MIN in W15 is in 30 of 44).
  They cover 9.5% of the 10.5%; SOV/SOS-dependent outcomes 0.08%.
  GB opponents CHI (W16) and DET (W18) are kill-set teams: hedge legs never include CHI in W16 or DET in W18 (GB must win those).
- **Recommended plan (c):** a no-fault-exact ML ladder that only pays if GB also wins: W15 3-leg starter **GB + SEA + DET ML, $2.50** (DK now +256), rolled weekly through W18 (about **$321**
  if it lands); open a LAR-path ladder ($2.60) and/or a SEA-lite ladder ($6.50) in W16 only if GB has won W15 and that path is still alive; add the legacy BKR 731536472 open-spot pair
  (GB + SEA ML) in W18 only if the ladder is alive. Cash at risk $2.50 now, at most $11.60 total. **Skip Kalshi NO:** it needs $1,010 to win back $235 and almost all of its payout lands in the GB-loses worlds (out of scope).

## Payoff matrix (model scenario probabilities; prices below)
| option | cost / source | S1 GB in (19%) | S2 no-fault miss (0.9%) | S3 loses & misses (80%) | GB stake recovered | break-even |
|---|---|---|---|---|---|---|
| (a) Kalshi GB playoffs NO x1,245 @80c | $1,010 cash (bankroll) | -$1,010 | +$235 (always) | +$235 | 100% (S2+S3) | needs P(miss) > 81.1%; mkt 80%, model 80.9% |
| (b1) NF-SEA exact ladder W15-18, $2.50 start | $2.50 DKP winnings (fallback BEO cash) | +0.61 (hits 1.0%) | +$321 if it lands; hits 47% (E +148) | -$2.50 | 137% when it lands | dec 128.5 vs fair 163.9 (model) |
| (b2) + W16 opens if alive: NF-LAR $2.60, NF-SEA-lite $6.50 | up to $9.10 more, same source | ~0 (rare double win) | LAR +$237 (29% of S2); SEA-lite +$235 (+17 pts) | opened only if GB won W15; dies with the next GB loss | ~100% when one lands; S2 coverage ~93% combined | LAR dec 91.0 / SEA-lite 36.1 |
| (b3) kill-only SEA 4-0 parlay (no GB legs) | $53 cash | hits 6% | +$235 if it lands; hits 64% | hits 17% | 100% when it lands | dec 4.5 vs fair 6.5 |
| (c) RECOMMENDED = b1 + b2 + W18 legacy pair (conditional) | $2.50 now; <= $9.10 W16 if alive; legacy $77.01 only if alive at W18 | ~0; double win if GB gets in anyway | E[payout | S2] ~ $400 (SEA path $321 + legacy ~$246) | -$2.50 to -$11.60 (rarely -$77 legacy if GB loses W18 with the ladder alive) | stake 100%+, protection ~45% in expectation | all pieces ~fair minus vig |

## 1. Exposure (data/futures-imports/andy-portfolio-ledger-2026.json; 19/19 rows reconciled with positions-reconciled.json; nothing edited)
| piece | n | stake | face to-win |
|---|---|---|---|
| GB Super Bowl (BEO; $70 cash + $9.12 promo reload, blended +3714) | 4 | $79.12 | $3,202 |
| GB SB exactas vs BUF/BAL/KC/CIN/PIT/DEN/JAX (BEO, cash) | 14 | $136.00 | $22,816 |
| GB make playoffs YES -120 (BEO 995676044) | 1 | $20.00 | $16.67 |
| **Total** | 19 | **$235.12** (cash $226.00, promo $9.12) | $26,035 |
- In every GB-miss world all 19 tickets lose: **$235.12 stake**, face payout $26,270. Market value of the GB book (BEO 12/15) $99.81, i.e. **$424 expected return given GB gets in** (payout-protection target; stake + that = $659).
- Out of scope (GB in, then loses in the playoffs): the 4 SB + 14 exacta tickets die there too; only the make-playoffs YES pays.
- No other GB-dependent legs: no pending GB legs in user-placed-wagers; 2026 open-spot tickets are both dead (742743614 lost 12/7); Kalshi holds DET SB + BUF-CHI only.
  Natural partial offsets if GB misses: SEA exactas ($67.09), LAR exactas ($20), CHI exactas ($74.87), DET (Kalshi SB $40 + BUF-DET $5).
- Hedge funding left: Kalshi $25 bonus and BEO $17.39 free bet are both already spent (m5). Legacy BKR open spots (off-bankroll): 731536472 ($77.01, 2 spots), 731062665 ($104.32, 2),
  730888303 ($312.64, 2), 730737412 ($238.90, 2); 731063264 ($200.84 shown, 1 spot, must be a total).

## 2. Standings + engine (all W14 final, incl. MNF)
- m2_fetch_espn -> m2_check_schedule (272/272, standings 32/32 vs ESPN) -> m2_probs (now on fair_lines_w15.py, W15 Tue v0 ADJ; DK via ESPN for W15-16) -> m2_sim 4 x 10k.
  Tiebreaker tests 10/10. 12/8 outputs archived in m2/archive-2026-12-08/. m2_analyze not rerun (its file names are hard-wired to 12-08); fresh odds are in nofault-results.json.
- NFC: SF 12-1, CHI 11-2, DET 10-3, MIN 10-3, SEA 8-5, NYG 7-5-1, GB 7-6, CAR 7-6, LAR 7-6, WAS 6-6-1. Playoff odds (model): SEA 68%, LAR 18%, DET 95%, GB 19%.
- GB at 4-0 cannot win the North (each CHI/DET/MIN collapse path forces another of them to 12+ wins). Why only 13 games matter: SF wins the West in every world (12 wins, swept SEA);
  NYG can reach .647 only as East champ (WAS max 10-6-1), CAR only as South champ (TB max 9-8). So the race is GB vs the two North non-champions, SEA and LAR.
- P(GB in) by GB wins (sim): 4-0 90.0%, 3-1 31.5%, 2-2 1.8%.

## 3. No-fault elimination paths (conditional on GB 4-0)
Top minimal kill sets (prob. model / market, independent of GB's own games):
| prob | results (all required) | confirmed |
|---|---|---|
| 1.74% / 1.79% | SEA (W15 SEA@PHI); DET (W15 DET@MIN); SEA (W16 LAR@SEA); MIN (W16 WAS@MIN); DET (W16 NYG@DET); SEA (W17 SEA@CAR); CHI (W17 DET@CHI); SEA (W18 SEA@LAR) | W18 |
| 1.68% / 1.65% | SEA (W15 SEA@PHI); SEA (W16 LAR@SEA); MIN (W16 WAS@MIN); DET (W16 NYG@DET); SEA (W17 SEA@CAR); DET (W17 DET@CHI); SEA (W18 SEA@LAR); CHI (W18 CHI@MIN) | W18 |
| 1.59% / 1.43% | SEA (W15 SEA@PHI); DET (W15 DET@MIN); SEA (W16 LAR@SEA); MIN (W16 WAS@MIN); DET (W16 NYG@DET); SEA (W17 SEA@CAR); SEA (W18 SEA@LAR); CHI (W18 CHI@MIN) | W18 |
| 1.51% / 1.67% | SEA (W15 SEA@PHI); DET (W15 DET@MIN); SEA (W16 LAR@SEA); DET (W16 NYG@DET); MIN (W17 MIN@NYJ); SEA (W17 SEA@CAR); CHI (W17 DET@CHI); SEA (W18 SEA@LAR) | W18 |
| 1.46% / 1.54% | SEA (W15 SEA@PHI); SEA (W16 LAR@SEA); DET (W16 NYG@DET); MIN (W17 MIN@NYJ); SEA (W17 SEA@CAR); DET (W17 DET@CHI); SEA (W18 SEA@LAR); CHI (W18 CHI@MIN) | W18 |
| 1.38% / 1.33% | SEA (W15 SEA@PHI); DET (W15 DET@MIN); SEA (W16 LAR@SEA); DET (W16 NYG@DET); MIN (W17 MIN@NYJ); SEA (W17 SEA@CAR); SEA (W18 SEA@LAR); CHI (W18 CHI@MIN) | W18 |
(Full list of 44: nofault-results.json. 22 contain SEA 4-0, 22 contain LAR 4-0; the rest of each set keeps both North non-champions ahead of GB.)

Per-game leverage, P(GB out | 4-0) if the home or away side wins (model):
| game | kill side | P(out) home / away | P(home) model / market |
|---|---|---|---|
| W15 DET@MIN | DET | 5.1% / 17.6% (home/away win) | 0.57 / 0.66 |
| W17 SEA@CAR | SEA | 3.6% / 15.0% (home/away win) | 0.40 / 0.36 |
| W15 SEA@PHI | SEA | 3.9% / 12.0% (home/away win) | 0.19 / 0.17 |
| W18 SEA@LAR | SEA | 6.9% / 14.0% (home/away win) | 0.49 / 0.45 |
| W18 CHI@MIN | CHI | 7.7% / 13.3% (home/away win) | 0.50 / 0.52 |
| W17 LAR@TB | LAR | 7.4% / 12.7% (home/away win) | 0.41 / 0.43 |
| W16 NYG@DET | DET | 12.0% / 7.1% (home/away win) | 0.70 / 0.68 |
| W15 DAL@LAR | LAR | 12.2% / 7.4% (home/away win) | 0.65 / 0.64 |

After W15, P(miss | GB wins out), by W15 results (SEA@PHI, CHI@BUF, DAL@LAR, DET@MIN winners):
| W15 winners | P(that W15) | P(miss) model / market |
|---|---|---|
| SEA CHI LAR DET | 9.1% | 27.0% / 28.0% |
| SEA BUF LAR DET | 13.6% | 20.2% / 21.6% |
| SEA CHI DAL DET | 5.0% | 17.8% / 20.3% |
| SEA BUF DAL DET | 7.4% | 13.5% / 15.8% |
| PHI CHI LAR DET | 2.1% | 10.8% / 9.6% |
| SEA CHI LAR MIN | 12.0% | 9.6% / 8.6% |
| PHI BUF LAR DET | 3.2% | 8.5% / 8.0% |
| SEA CHI DAL MIN | 6.5% | 6.0% / 6.0% |
| SEA BUF LAR MIN | 17.9% | 4.8% / 4.1% |
| PHI CHI LAR MIN | 2.8% | 3.9% / 3.0% |
| SEA BUF DAL MIN | 9.7% | 3.0% / 2.9% |
| PHI BUF LAR MIN | 4.2% | 2.1% / 1.6% |
| PHI CHI DAL DET | 1.1% | 1.1% / 1.4% |
| PHI BUF DAL DET | 1.7% | 1.1% / 1.5% |
| PHI CHI DAL MIN | 1.5% | 0.1% / 0.1% |
| PHI BUF DAL MIN | 2.3% | 0.1% / 0.1% |

## 4. Hedge design
- **(a) Kalshi GB playoffs NO** (KXNFLPLAYOFF-27-GB, YES 20/21c -> NO ask 80c, fee ~1.1c): +18.9c per contract when GB misses. Recovering $235 takes 1,245 contracts = $1,010 at risk,
  lost in full whenever GB gets in (~20%). It pays the same in S3 as in S2, and S2 is about 1% of its payout weight. Kalshi is cash and counts toward the bankroll. Not recommended.
- **(b) Kill-set ladders.** The legs are compounding ML rolls, one ticket a week, because W17-18 aren't posted and BKR open-spot tickets cap out at 2 open slots.
  - b1 NF-SEA exact: GB ML every week + SEA ML every week + DET ML W15. Dec 128.5 (fair 163.9); lands in 47% of S2, ~1% of S1, never in S3.
  - NF-SEA-lite (no DET leg) 46.1x covers 64%. NF-LAR (GB + LAR ML every week) 151.6x covers 29%. The SEA and LAR paths can't both be alive after 12/25 (LAR@SEA), so their coverage adds up.
  - b3 kill-only SEA 4-0 (no GB legs) 4.5x: needs $53 to pay $235 and mostly pays in S3. Not recommended for this goal.
- **(c) Mix = recommended:** b1 now, b2 opens in W16 only if alive, and the legacy W18 pair as payout protection. Sizing: stake recovery first (b1 at $2.50 returns ~$321 >= $235);
  the legacy pair (~$246) moves S2 toward the $659 protection target. Every piece is fair-priced minus vig (ladder EV about -20 to -35% of a few dollars).

## 5. Week-by-week schedule (Andy places; re-verify every price at placement)
| week / deadline | place | floor price | stop / roll trigger |
|---|---|---|---|
| W15, before SEA@PHI kicks off Sat 12/19 | **Ticket A**: 3-leg ML parlay GB (v MIA) + SEA (@PHI) + DET (@MIN), **$2.50**, DKP winnings (fallback BEO cash) | parlay >= +240 (DK now GB -930, SEA -660, DET +179 = +256) | GB loses to MIA: STOP everything (the no-fault world is gone) |
| W15 settle, Mon 12/21 | nothing new | - | A won: roll all of it into W16 A2. A lost only on DET (GB+SEA won): open SEA-lite if P(miss) >= 5% in the W15 table, $3 if 3-5%, else skip. GB+LAR won: open LAR ladder |
| W16, before the first Christmas kickoff Fri 12/25 | A2 / SEA-lite: GB ML @CHI + SEA ML v LAR ($6.50 if a fresh SEA-lite). LAR ladder: GB ML @CHI + LAR ML @SEA, $2.60 | GB >= +170 (Kalshi 34c = +181); SEA >= -200 (66c); LAR >= +160 (35c) | exactly one of the SEA/LAR ladders survives 12/25; any lost leg = ladder dead, no re-buy |
| W17, before the first W17 kickoff (lines post ~12/27) | roll: GB ML v HOU + SEA ML @CAR (est. dec None) or + LAR ML @TB (est. None) | rung >= 2.4 (SEA) / 2.7 (LAR) | rerun m6 (below) first; pause if P(miss given GB wins out) < 10% |
| W18, before the first W18 kickoff (~1/9) | final roll: GB ML v DET + SEA ML @LAR (est. None) or + LAR ML v SEA (est. None). Protection: legacy BKR **731536472** both spots = GB ML + SEA ML (~$77.01 -> ~$246) | pair >= 2.8 | legacy fill only if the SEA ladder is alive and P(miss given GB+SEA win W18) >= 50% on the rerun |
Bankrolls: ladders = DKP winnings (off the NFL bankroll; check the Saturday-reset weekly limit) or BEO cash (counts). Legacy open spots = off-bankroll. No Kalshi.
Weekly rerun (repo root): m2_fetch_espn.py -> m2_probs.py -> m6/m6_nofault.py (STAGE=s1, s2m, s2k, final; args 36 240 4) -> m6/m6_analyze.py -> m6/m6_hedge.py -> m6/m6_report.py.

## 6. Prices and flags
- DK W15 MLs: reports/intel/w15-model/dk-lines-2026-12-15-1750.json (Team 2 capture, 12/15 5:50 PM PT): fresh. DK W16: look-ahead spreads via ESPN (no ML). Kalshi game + playoff markets: m6/raw/kalshi-*.json (12/16 ~02:00Z): fresh.
- **W17-18 prices are ESTIMATED** (no market posted): market-implied ratings ridge-fit to the 32 DK W15-16 spreads + 4.5% hold. BEO futures: betonline-2026-12-15.json (12/15 18:01Z); BEO NO side not captured. DK futures not captured (no browser by rule; no TheOddsAPI).
- Model probabilities use the W15 Tue v0 injury ADJ (DET -1.0 OL, BAL Brissett, PHI Milton, etc.), to be re-verified after Wed/Thu practice reports. The market variant reuses model background draws for SOV/SOS (effect < 0.1 pt).
