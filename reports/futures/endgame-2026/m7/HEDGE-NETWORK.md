# M7 open-slot hedge network, W16-W18 (futures endgame), 2026-12-15 PM PT. Proposal only; Andy places every ticket.
Scripts (m7/): m7_fetch_kalshi.py, m7_scenarios.py, m7_strata.py, m7_design.py, m7_report.py. Data: live-book.json, scenario-map.json, strata-map.json, hedge-network.json, raw/.
Engine: the 12/15 M2 sims (40,000 seasons, W14 final; W15 is NOT final, so no rerun) + an exact seeded bracket per world, so every world carries the full book's expected net (SB winner, exactas, Kalshi, GB playoffs YES, BUF O10.5).

## Summary
- **Book now:** live stake $636.73 (+$25.00 dead PHI/BAL), face $34,450. Model E[net] -5.7, P(lose money) 54.5%.
- **GB missing the playoffs is the base world (GB out 80.9%).** It holds 99% of the whole-book shortfall, but hedging it costs about $1 per $1 (Kalshi GB NO 19/20c YES), so it stays unhedged by design (M6). Only its no-fault slice is hedged (M6 ladder).
- **One scenario dominates everything else: BUF loses the AFC #1 seed (S1), 28.1%.** E[book] drops $126 when it happens; it holds 97.8% of the bad-world loss inside either GB stratum (85.9% of the whole book).
  Sub-paths: S1a DEN takes #1 21.7%; S1b BUF falls to #3 or lower 9.3% (hurt $162, the worst). Hurt positions: SF-BUF (stake $52.99) -58.8; SB BUF (stake $59.09) -32.3; CHI-BUF (stake $50.18) -18.5; SEA-BUF (stake $44.09) -11.9.
  The 12/25 game decides it: **BUF@DEN is worth $102 to the book** (the biggest swing of any W15-W18 game). If DEN wins, P(S1) is 21-94% depending on W15; if BUF wins, 1-12%.
- Other named scenarios: S2 GB wins out and still misses 0.9% (M6); S3 SEA misses while GB is out 16.7% (hurts SEA-BUF/SEA-CIN/SEA-KC). S1+S2+S3 cover 99.4% of the bad-world loss within GB strata (96.0% of the whole book). CHI, PIT, CIN, MIN and SF-seed events each capture under $10 (P x hurt); "KC loses the West" ($16) is the DEN side of S1.
- **Recommended W16 network (new stake max $62.60 incl. M6 and a $15 W17-18 reserve; under the $100 cap):**
  1. **N1 BKR open-slot "DEN path", $20 BetPoints:** DEN ML v BUF 12/25 +131 (floor +125; p 0.41) + OPEN W17 + OPEN W18. Fill DEN@NE -165 (floor -174; p 0.6 model) + DEN v LAC -418 (floor -454; p 0.784 model); if S1 is already >=85% after 12/25, re-aim both slots (GB alive: SEA@CAR + SEA@LAR, the M6 kill legs; GB dead: CAR v SEA + LAR v SEA).
  2. **N3 BKR open-slot "BUF slips twice", $4:** DEN v BUF 12/25 + OPEN W17 MIA ML v BUF +509 (floor +466; p 0.142 model) + OPEN W18 DEN v LAC. Pays ~$70; aimed at S1b.
  3. **N4 BKR open-slot CARRIER, $12:** CIN ML @IND 12/26 -500 (floor -549; p 0.811) + 2 OPEN. The versatile piece: after 12/25 its slots go to whichever scenario is live (DEN path / GB no-fault / SEA-out).
  4. **Legacy 731536472 (equity $77.01): side = DEN ML v BUF 12/25**, total later (WC/Div). $178 of equity if DEN wins.
  5. **M6 GB ladder unchanged** (Ticket A $2.50 W15; W16 opens $2.60/$6.50 only if alive). Gate: skip 1, 2 and 4 if BUF beats CHI **and** DEN loses at LV in W15 (then P(S1 | DEN beats BUF) is only 21%).
- **Effect (model):** E[book | S1] -132 -> -101 with the new pieces -> -25 with the legacy side (S1 stake mostly recovered). Cost: E[net] -5.7 -> -13.2 -> -18.5 (vig on ~$45 of tickets and the $77 legacy side); 'book does fine' worlds +61 -> +34 -> -3.
- Every price is ESTIMATED: W16 from Kalshi game mids + 4.5% hold (BKR/DK W16 moneylines not captured; DK W16 spreads are posted), W17-18 from the model (no lines yet). Verify at placement.

## Payoff matrix (model; columns are a partition of the 40k worlds, hit % / expected net $ in that column)
| piece | cost (max) | source / bankroll | S2 (0.9%) | S1b (9.2%) | S1a (14.5%) | S1c (4.2%) | S3 (11.9%) | fine (59.3%) | E net all |
|---|---|---|---|---|---|---|---|---|---|
| M6-A | $2.50 | DKP winnings (fallback BEO cash) / off (DKP) / cash (BEO) | 47% / +157 | 0% / -2 | 0% / -2 | 0% / -2 | 0% / -2 | 0% / -2 | -0.43 |
| M6-LAR | $2.60 | DKP winnings / off | 29% / +56 | 0% / -1 | 0% / -0 | 0% / -1 | 0% / -2 | 0% / -0 | -0.09 |
| M6-SEAlite | $6.50 | DKP winnings / off | 17% / +40 | 1% / -1 | 1% / -0 | 1% / -1 | 0% / -2 | 1% / -1 | -0.54 |
| N1 | $20.00 | BKR BetPoints (fallback BKR cash) / off (BetPoints) | 20% / +7 | 32% / +20 | 58% / +42 | 5% / -11 | 1% / -14 | 1% / -14 | -2.61 |
| N3 | $4.00 | BKR BetPoints / off | 5% / +0 | 25% / +14 | 7% / +1 | 2% / -2 | 0% / -3 | 0% / -3 | -0.75 |
| N4 | $12.00 | BKR BetPoints / off | 47% / +7 | 30% / -1 | 44% / +2 | 15% / -5 | 22% / +2 | 15% / -5 | -2.46 |
| N5 | $8.00 | DKP winnings / reserve / off (DKP) | 0% / +0 | 13% / -1 | 12% / -1 | 13% / -1 | 33% / +6 | 9% / -2 | -0.61 |
| L-731536472 | $77.01 | legacy equity $77.01 / off (legacy) | 34% / -3 | 87% / +82 | 96% / +96 | 30% / -10 | 12% / -37 | 12% / -36 | -4.98 |
| L-731062665 | $104.32 | legacy equity $104.32 / off (legacy) | 64% / +56 | 2% / -1 | 3% / -1 | 2% / -1 | 0% / +0 | 3% / -1 | -0.35 |
| **new pieces total** | | | +267 | +29 | +42 | -22 | -15 | -27 | -7.49 |
| **+ legacy sides** | | | +320 | +110 | +138 | -33 | -52 | -64 | -12.82 |
| book alone, E[net] in column | | | -50 | -168 | -112 | -119 | -42 | +61 | -5.7 |
Columns: S2 = GB no-fault miss; S1b = BUF #3 or lower; S1a = DEN #1 with BUF #2; S1c = another team #1 with BUF #2; S3 = SEA out while GB out (not S1); fine = everything else.
Cash at risk by week (max, new stake): W15 $2.50, W16 $45.10, W17 $8.00, W18 $0.00; reserve $15 (N5 uses $8 only if GB is dead). Off-bankroll if BetPoints/DKP cover it; fallback BKR/BEO cash counts.
Legacy equity at risk: W16 $77.01 (731536472, if placed); W18 $104.32 (731062665, only if the M6 ladder is alive). Legacy and rolled winnings are not new stake.

## 1. Live book and dead list
| position | tickets | stake | face (stake+win) | bankroll-exempt stake | funding |
|---|---|---|---|---|---|
| SB GB | 4 | $79.12 | $3,281.04 | $9.12 | cash, promo cash |
| GB-BUF | 2 | $60.00 | $6,210.00 | $0.00 | cash |
| SB BUF | 2 | $59.09 | $645.45 | $0.00 | cash |
| SF-BUF | 2 | $52.99 | $1,009.25 | $52.99 | free money, promo cash |
| SF-KC | 2 | $52.39 | $523.90 | $52.39 | promo cash |
| SEA-BUF | 3 | $44.09 | $1,686.87 | $19.09 | cash, promo cash |
| SB DET (Kalshi) | 1 | $40.00 | $937.00 | $0.00 | cash |
| CHI-JAX | 1 | $34.87 | $836.88 | $34.87 | promo cash |
| CHI-BUF (Kalshi) | 1 | $30.18 | $566.00 | $0.00 | cash |
| GB-KC | 4 | $27.00 | $4,363.00 | $0.00 | cash |
| CHI-KC | 1 | $20.00 | $1,120.00 | $0.00 | cash |
| CHI-BUF | 1 | $20.00 | $1,100.00 | $0.00 | cash |
| WINS BUF | 1 | $20.00 | $34.81 | $0.00 | cash |
| PLAYOFFS GB | 1 | $20.00 | $36.67 | $0.00 | cash |
| SEA-CIN | 1 | $13.00 | $1,014.00 | $0.00 | cash |
| GB-CIN | 2 | $10.00 | $1,792.00 | $0.00 | cash |
| SEA-KC | 1 | $10.00 | $440.00 | $0.00 | cash |
| LAR-KC | 1 | $10.00 | $420.00 | $0.00 | cash |
| LAR-BUF | 1 | $10.00 | $360.00 | $0.00 | cash |
| GB-PIT | 2 | $7.00 | $4,674.00 | $0.00 | cash |
| GB-JAX | 1 | $7.00 | $1,029.00 | $0.00 | cash |
| DET-BUF | 1 | $5.00 | $390.00 | $0.00 | cash |
| GB-DEN | 1 | $5.00 | $1,980.00 | $0.00 | cash |
Totals: stake $636.73 (exempt $168.46, counted $468.27); Kalshi is cash. BUF O10.5 is already won (BUF 11-2). No conference-winner positions are open.
Ignored (PHI/BAL out): buf_phi_exacta $5.00, gb_bal_exacta $12.00, gb_bal_exacta_1000995399 $8.00. Effectively dead (<2% playoffs, no positions): ARI, ATL, HOU, IND, LAC, LV, MIA, NO, NYJ, TEN.
Legacy BKR open spots (off-bankroll): 731536472 2 spot(s) equity $77.01; 731063264 1 spot(s) equity $401.68; 731062665 2 spot(s) equity $104.32; 730888303 2 spot(s) equity $312.64; 730737412 2 spot(s) equity $238.90. 731063264 = TOTAL only.
2026 BKR open-spot tickets 742743614 / 742857115 / 742857676 / 742857778: status not updated since W13 (unknown); if alive they are 2026-bankroll resources. Check BKR open bets.
Exposure by team (stake in tickets that need the team; model P(playoffs) / P(conf) / P(SB)): BUF $301 100%/33%/16%; GB $215 19%/1%/0%; KC $119 100%/23%/12%; SF $105 100%/56%/35%; CHI $105 100%/11%/5%; SEA $67 68%/7%/3%; DET $45 95%/9%/4%; JAX $42 100%/22%/11%; CIN $23 99%/10%/4%; LAR $20 18%/1%/0%; PIT $7 85%/2%/1%; DEN $5 100%/8%/3%
Holes after the 12/10 SF-KC / SF-BUF adds (no exacta; model P of the SB pairing): SF-JAX 12.1%, SF-CIN 5.8%, SF-DEN 4.4%, MIN-BUF 2.6%, DET-KC 2.1%, DET-JAX 2.0%, MIN-KC 1.8%, MIN-JAX 1.7%, SEA-JAX 1.5%, CAR-BUF 1.4%, SF-PIT 1.2%, CHI-CIN 1.2%. MIN-BUF/CAR-BUF pay only via SB BUF; DET-x only via Kalshi DET SB.
Model check: NFC champ SF 56% in the model vs Kalshi SF NFC 45/46c; the model is far longer on SF (M5), which inflates SF-BUF's share of S1's hurt. S1 still ranks first at market SF odds (SB BUF, CHI-BUF, GB-BUF, SEA-BUF all fall with the BUF bye).

## 2. Scenario map
Book E[net] by seed path (model): BUF #1 72% -> +44; #2 19% -> -114; #3 7% -> -153; #4 3% -> -208. DEN #1 22% -> -131; DEN #2 -> +32. GB in 19% -> +190; GB out -> -52. Full table: scenario-map.json seed_path.
Book leverage, W16-W18 (E[book | home wins] - E[book | away wins]; hedge side = the result that hurts the book):
| week | game | P(home) model | delta $ | hedge side | network leg |
|---|---|---|---|---|---|
| W16 | BUF@DEN | 0.40 | -101.6 | DEN | DEN (N1, N3, legacy 731536472) |
| W18 | DET@GB | 0.49 | +70.9 | DET | GB (M6) |
| W16 | GB@CHI | 0.61 | -65.9 | CHI | GB (M6); CHI not taken (M6 conflict; GB-loses worlds unhedged by design) |
| W17 | HOU@GB | 0.58 | +56.5 | HOU | GB (M6) |
| W17 | BUF@MIA | 0.14 | -53.8 | MIA | MIA (N3 W17 slot) |
| W18 | NYJ@BUF | 0.78 | +45.5 | NYJ | NYJ (reserve re-aim) |
| W17 | SEA@CAR | 0.39 | +31.9 | SEA | SEA if GB alive / CAR if GB dead |
| W18 | LAC@DEN | 0.78 | -24.7 | DEN | DEN (N1 W18 slot) |
| W17 | DEN@NE | 0.40 | +24.6 | DEN | DEN (N1 W17 slot) |
| W17 | DET@CHI | 0.54 | +21.4 | DET | - |
| W16 | NYG@DET | 0.69 | -17.2 | DET | - |
| W16 | JAX@DAL | 0.34 | +15.4 | JAX | - |
| W17 | WAS@JAX | 0.80 | -15.2 | JAX | - |
| W17 | LAR@TB | 0.41 | +15.2 | LAR | - |
Named scenarios (sim-based near-sufficient W16-W18 result sets; P(E | set) >= 85%, minimal):
- **S1 BUF loses the AFC #1 seed**: P 28.1%; E[book | S1] -132 (hurt $126); share of bad-world loss 97.8% within GB strata / 85.9% whole book. Hurts: SF-BUF (stake $52.99) -58.8; SB BUF (stake $59.09) -32.3; CHI-BUF (stake $50.18) -18.5; SEA-BUF (stake $44.09) -11.9.
  - W16 DEN beats BUF + W17 DEN beats NE + W18 DEN beats LAC + W16 SF beats KC: P(set) 10.2%, P(S1 | set) 88%, 31.9% of S1
  - W16 DEN beats BUF + W18 NYJ beats BUF: P(set) 8.8%, P(S1 | set) 89%, 27.8% of S1
- **S1a DEN takes the AFC #1 seed**: P 21.7%; E[book | S1a] -131 (hurt $125); share of bad-world loss 74.6% within GB strata / 66.1% whole book. Hurts: SF-BUF (stake $52.99) -55.5; SB BUF (stake $59.09) -30.6; CHI-BUF (stake $50.18) -17.7; SEA-BUF (stake $44.09) -11.1.
  - W16 DEN beats BUF + W17 DEN beats NE + W18 DEN beats LAC + W16 SF beats KC: P(set) 10.2%, P(S1a | set) 87%, 41.1% of S1a
  - W16 DEN beats BUF + W18 NYJ beats BUF + W17 DEN beats NE + W18 DEN beats LAC: P(set) 4.1%, P(S1a | set) 88%, 16.9% of S1a
- **S1b BUF falls to the #3 seed or lower**: P 9.3%; E[book | S1b] -168 (hurt $162); share of bad-world loss 41.6% within GB strata / 34.6% whole book. Hurts: SF-BUF (stake $52.99) -77.8; SB BUF (stake $59.09) -42.6; CHI-BUF (stake $50.18) -24.1; SEA-BUF (stake $44.09) -15.9.
  - W17 MIA beats BUF + W18 NYJ beats BUF + W16 DEN beats BUF: P(set) 1.3%, P(S1b | set) 90%, 12.8% of S1b
- **S2 GB wins out and still misses (no-fault, M6)**: P 0.9%; E[book | S2] -50 (hurt $45); share of bad-world loss 0.9% within GB strata / 1.2% whole book. Hurts: GB-BUF (stake $60.00) -19.6; SB GB (stake $79.12) -12.2; GB-KC (stake $27.00) -9.5; PLAYOFFS GB (stake $20.00) -7.0.
- **S3 SEA misses the playoffs while GB is out**: P 16.7%; E[book | S3] -86 (hurt $80); share of bad-world loss 20.6% within GB strata / 30.0% whole book. Hurts: SEA-BUF (stake $44.09) -37.3; GB-BUF (stake $60.00) -19.6; SB GB (stake $79.12) -12.2; GB-KC (stake $27.00) -9.5.
  - W16 LAR beats SEA + W18 LAR beats SEA + W16 CHI beats GB: P(set) 11.2%, P(S3 | set) 87%, 58.6% of S3
  - W16 LAR beats SEA + W18 LAR beats SEA + W17 LAR beats TB: P(set) 10.8%, P(S3 | set) 90%, 58.3% of S3
  - S2 defining sets: M6 (44 minimal kill sets, all 8 results; core SEA 4-0 or LAR 4-0 + North non-champions; DET at MIN W15 in 30 of 44).
W15 branches (decided before any W16 ticket):
| W15 branch | P | P(S1) | P(S1) if DEN beats BUF | if BUF beats DEN | P(S1b) if DEN beats BUF |
|---|---|---|---|---|---|
| BUF beats CHI, DEN wins at LV | 39.5% | 25.4% | 62% | 1% | 14% |
| BUF beats CHI, DEN loses at LV | 19.8% | 8.8% | 21% | 1% | 7% |
| BUF loses to CHI, DEN wins at LV | 27.4% | 43.9% | 94% | 10% | 40% |
| BUF loses to CHI, DEN loses at LV | 13.4% | 32.7% | 64% | 12% | 28% |

## 3. Ladder / open-slot design
Rules used: cash tickets <= 4 legs counting OPEN slots; BKR <= 2 open slots, main lines only, fill before kickoff; team-level ML legs only; one side per game across the network in any branch.
- **N1** BKR open-slot ladder "DEN path": DEN ML v BUF 12/25 + 2 OPEN (W17, W18). Legs/fills: fixed W16 DEN; F1 (S1 not yet locked): W17 DEN@NE, W18 DEN v LAC | F2 (P(S1)>=85%): GB alive -> SEA@CAR, SEA@LAR; GB dead -> CAR v SEA, LAR v SEA. Max cost $20.00, max payout $216, P(hit) 12.3%, E net -2.61. 
- **N3** BKR open-slot "BUF slips twice": DEN v BUF 12/25 + OPEN W17 MIA v BUF + OPEN W18 DEN v LAC. Legs/fills: fixed W16 DEN; W17 MIA ML (BUF@MIA); W18 DEN v LAC (re-aim W18 to NYJ v BUF if DEN lost W17). Max cost $4.00, max payout $70, P(hit) 3.5%, E net -0.75. 
- **N4** BKR open-slot CARRIER: CIN ML W16 (CIN@IND) + 2 OPEN, re-aimed after 12/25. Legs/fills: fixed W16 CIN; DEN beat BUF & S1 open -> DEN@NE + DEN v LAC; else GB alive -> SEA@CAR + SEA@LAR; else -> CAR v SEA + LAR v SEA. Max cost $12.00, max payout $67, P(hit) 21.7%, E net -2.46. 
- **N5** Re-aim ladder from the reserve (W17, only if GB is dead after 12/25): CAR ML v SEA + LAR ML v SEA (SEA-out hedge). Legs/fills: W17 CAR v SEA + W18 LAR v SEA (2-leg DKP/BKR open; place before W17 kickoff). Max cost $8.00, max payout $37, P(hit) 12.9%, E net -0.61. 
- **L-731536472** Legacy BKR 731536472 SIDE = DEN ML v BUF 12/25 (total spot later, WC/Div). Legs/fills: side W16 DEN; total before conf weekend (~50%). Max cost $77.01, max payout $178, P(hit) 31.9%, E net -4.98. payout shown before the total; x1.909 at ~50% later
- **L-731062665** Legacy BKR 731062665 SIDE = SEA ML @LAR W18, only if the GB ladder is alive (else hold for playoffs). Legs/fills: side W18 SEA (conditional); total later. Max cost $104.32, max payout $196, P(hit) 2.8%, E net -0.35. replaces M6 two-side pair (rule: one side + one total)
Fill / re-aim rules after 12/25-12/28 (rerun first; "S1 locked" = P(S1 | results) >= 85% from m7_design.py):
- DEN beat BUF, S1 not locked -> N1 and N4: DEN@NE (W17) + DEN v LAC (W18). N3: MIA v BUF (W17) + DEN v LAC (W18); if DEN loses W17 the tickets with a W17 DEN leg are dead, N3 re-aims its W18 slot to NYJ v BUF.
- DEN beat BUF, S1 locked (e.g. BUF also lost to CHI) -> N1 re-aims: GB alive (won W15+W16) -> SEA@CAR + SEA@LAR (same side as the M6 ladder); GB dead -> CAR v SEA + LAR v SEA (S3). N4 does the same.
- BUF beat DEN (S1 mostly dead; N1/N3/legacy side lost) -> N4 carrier: GB alive -> SEA@CAR + SEA@LAR; GB dead -> CAR v SEA + LAR v SEA. If GB is dead, open N5 from the reserve ($8, W17).
- Stop: any lost leg kills its ticket (no re-buy). Never fill the opposite side of a game another live piece holds in the same branch.
Overlap with the M6 GB ladder: shared games W16 GB@CHI (GB), W17 HOU@GB (GB), W18 DET@GB (GB), W17 SEA@CAR and W18 SEA@LAR (SEA while GB is alive; M7 takes CAR/LAR only after GB is dead, when every M6 ladder is already dead), W16 LAR@SEA (M6 only). No M7 piece takes CHI, HOU, DET or MIA against GB.
Legacy assignment: SUPERSEDED 12/16 by m7/LEGACY-PLAN.md (sides only; the one-side+one-total rule was not Andy's). Original 12/15 text:
- 731536472 ($77.01 x2, "most flexible") -> **S1**: side DEN ML v BUF 12/25; total later (WC/Div or a W17-18 model-edge total). Replaces its M6 W18 use.
- 731062665 ($104.32 x2, "one mid-season slot") -> **S2**: side SEA ML @LAR W18 only if the M6 ladder is alive and P(miss | GB+SEA win W18) >= 50% on the rerun; otherwise hold both spots for the playoffs. This replaces M6's GB ML + SEA ML pair, which is two sides (not allowed).
- 730888303 ($312.64 x2) and 730737412 ($238.90 x2) ("postseason only", crown tickets) -> **playoff layer**: S1's tail (if BUF is a #2-#4 seed, hedge its AFC road) and GB-in payout protection. Totals at WC/Div, sides on conference weekend. Not used in W16-W18 (rule). Override option: 730737412 side = MIA ML v BUF W17 in the DEN-won branch (~$1,450 if it hits; S1b).
- 731063264 ($401.68 equity, 1 spot) -> TOTAL only; backs no scenario. Fill with a model-edge total (W16-W18 or WC); max 2 tickets per slate on one game total.
Direct alternatives (comparison only; Kalshi = cash):
| alternative | stake | price | pays if hit | E net | S2 | S1b | S1a | S1c | S3 | fine |
|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi DEN beats BUF 12/25 YES | $20 | 42c | $46 | -1.82 | 40% / -2 | 92% / +22 | 99% / +25 | 44% / +0 | 21% / -11 | 20% / -11 |
| Kalshi BUF #2 seed or better NO (pays if BUF #3 or lower) | $10 | 13c | $73 | -3.25 | 11% / -2 | 100% / +62 | 0% / -10 | 0% / -10 | 0% / -10 | 0% / -10 |
| Kalshi DEN wins AFC West YES | $20 | 66c | $30 | -2.57 | 58% / -3 | 84% / +5 | 100% / +10 | 31% / -11 | 49% / -5 | 49% / -6 |
| Kalshi SEA makes playoffs NO | $10 | 31c | $31 | -0.25 | 29% / -1 | 32% / -0 | 31% / -0 | 33% / +0 | 100% / +21 | 18% / -4 |
| Kalshi GB makes playoffs NO (M6: not recommended) | $20 | 81c | $24 | -0.29 | 100% / +4 | 80% / -0 | 81% / -0 | 79% / -1 | 100% / +4 | 77% / -1 |
| BEO DEN AFC champion +600 (12/15 capture) | $10 | +600 | $70 | -4.46 | 8% / -4 | 15% / +0 | 18% / +2 | 4% / -7 | 5% / -6 | 5% / -6 |
Read: Kalshi DEN 12/25 is the cash twin of the legacy side (same leg). Kalshi BUF "#2 or better" NO is the cleanest S1b hedge but costs ~14c vs ~9% model (buy only at <= 9c). Kalshi SEA NO is near fair for S3 but pays mostly when GB is in (good worlds).

## 4. Sizing and funding
- Budget (Andy 12/15): new stake < $100 incl. M6. Proposed max $62.60: M6 $11.60 (A $2.50 + conditional $2.60/$6.50), N1 $20, N3 $4, N4 $12, reserve $15 (N5 $8 if GB is dead; $7 spare for one W18 re-aim, e.g. NYJ v BUF if BUF's #1 is in play late). Expected new stake $43.08 + reserve.
- Sizing rule: recover the hurt positions' stake first, then protect. S1 hurts BUF-linked tickets with ~$281 of stake (SF-BUF, SB BUF, GB-BUF, CHI-BUF incl. Kalshi, SEA-BUF, LAR-BUF, DET-BUF). In the DEN-wins-out path the network pays about $92 (N1) + $29 (N4) + $178 legacy equity (before its total) = ~$299, about the $281 stake; other S1 paths get the legacy side and N3 only.
  E[book | S1] goes -132 -> -25. S2: M6 ladder ~$340 + legacy 731062665 ~$196 vs GB stake $235 (stake first, then ~$300 of protection). S3: re-aimed slots + N5 (~$37), partial by design (hurt $34 inside the GB-out stratum).
- Funding: BKR open-slot tickets (N1, N3, N4) from BKR BetPoints (off-bankroll; balance last logged 6,899 pts on 9/21, cash value unverified); M6 pieces and N5 from DKP winnings (off-bankroll; check the Saturday-reset weekly limit). Fallback: BKR or BEO cash (counts). Planned split: $62.60 off-bankroll / $0 cash; worst case all cash.

## 5. Weekly playbook
| when | do | price floor (est.) | triggers |
|---|---|---|---|
| W15 (by SEA@PHI Sat 12/19) | M6 Ticket A only ($2.50) | parlay >= +240 | per M6 |
| Mon 12/21 after MNF (fresh chat) | rerun chain (below); read the W15 branch row | - | branch decides the W16 set |
| W16, before the first W16 kickoff (HOU@PHI Thu 12/24 5:15 PM PT; DEN-BUF Fri 12/25 1:30 PM PT) | N1 $20, N3 $4, N4 $12 (BKR), legacy 731536472 side DEN; M6 W16 rolls/opens | DEN +125, CIN -549 | skip N1/N3/legacy if BUF beat CHI and DEN lost at LV; if BUF lost to CHI and DEN won, keep all (P(S1 | DEN beats BUF) 94%) |
| W17 (lines ~12/27; fill before each game) | fill N1/N3/N4 slots per the rules; N5 $8 if GB dead | DEN@NE -174, MIA +466, SEA@CAR -177, CAR +132 | rerun first; re-aim if S1 locked or dead |
| W18 (~1/9-1/10) | fill W18 slots; legacy 731062665 side SEA@LAR if the M6 ladder is alive | DEN v LAC -454, SEA@LAR -120, LAR v SEA -110 | L2 only if P(miss | GB+SEA win) >= 50% |
Rerun (repo root, foreground; background jobs die when a bridge call ends): python3 reports/futures/endgame-2026/scripts/m2_fetch_espn.py && m2_check_schedule.py && m2_probs.py && for s in 1 2 3 4: m2_sim.py 10000 $s 4;
then the M6 chain (STAGE=s1, s2m, s2k, final for m6/m6_nofault.py 36 240 4 -> m6_analyze -> m6_hedge -> m6_report); then m7/m7_fetch_kalshi.py <stamp> -> m7_scenarios.py -> m7_strata.py -> m7_design.py -> m7_report.py.

## 6. Rule conflicts for Andy, and price flags
- RETRACTED 12/16: the "one side + one total" legacy rule was not Andy's. Legacy plan now in m7/LEGACY-PLAN.md.
- Legacy usage rules (open-parlays-2026.json): 730888303/730737412 are postseason-only, so they are not used in W16-W18 even though the 12/15 brief listed them; 731062665's mid-season slot is meant for a "very high-confidence" leg and SEA@LAR is ~51%. The 10-28 plan fills totals first and keeps sides for conference weekend; this plan fills sides first on 731536472/731062665.
- One side per game: the network is branch-consistent, but M6 itself can hold both sides of LAR@SEA in W16 (A2 SEA leg and the LAR ladder) if GB, SEA, DET and LAR all win W15. Keep (mutually exclusive no-fault paths, $5.10) or drop one.
- CHI is the book's W16 hedge side vs GB (delta $66) but is not taken (M6 conflict; GB-loses worlds are unhedged by design).
- Prices: W16 moneylines ESTIMATED from Kalshi mids (12/15 19:35 PT) + 4.5% hold; W17-18 ESTIMATED from the model (no lines); W15 DK prices from M6 (12/15). BEO futures 12/15 18:01Z. Kalshi BUF/SEA/DEN futures quotes 12/15. BetPoints value and DKP balance unverified.
- Model caveats: W15-18 ADJ held from the W15 Tue v0 set; SF is far longer in the model than the market; S1 hurt uses model playoff odds. The sims are pre-W15: every W16 decision waits for the Mon 12/21 rerun.
