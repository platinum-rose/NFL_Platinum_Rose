# Week 14 post-mortem, 2026-12-15

Built with `reports/bets/season-recap/scripts/postmortem.py --week 14 --fetch` (15 final ESPN box scores; grader cross-check: 0 blocking, 2 warnings), plus the AI record `data/official-picks/ai-proposals/2026-w14.json` (64 proposals) graded as paper in `work/w14/w14paper.json`. Paper stakes are as proposed; DKP proposals with no stake are graded at $10. Page: `reports/bets/season-recap/week14-post-mortem.html` (its recap text is still an AUTO DRAFT).

## 1. Money
| Basis | Tickets | Net | Staked |
|---|---|---|---|
| Ledger, all tickets (cash) | 25 settled, 3 won | **+659.48** | $441.32 |
| Andy's share (AJ splits 50/50) | 25 | **+669.48** | $431.32 |
| Official bankroll (20 counted tickets) | 20 | **+719.45** | |
| DKP (bankroll-exempt, 5 tickets) | 0 won | -49.97 | $49.97 |
| Without BEO 1023837232 (+900.00) | | -240.52 ledger | |

- Winners: BEO 1023837232 SNF SGP $25 -> $925 (8 legs, solo); BKR 743122719 4-team 6-pt teaser GB/CIN/NYJ/TB $30 -> $100.50; BKR 743035812 TNF MIN ML/U41 $30 -> $75.30.
- MNF PIT@JAX: 0 for 3, -$80. 743218185 missed Metcalf 4+ rec, Metcalf TD, Lawrence 202+; 743220112 missed Strange 3+, Lawrence TD, Warren TD; 743220270 hit U37.5 but lost PIT +6.5 (9-27).
- Seven tickets were one leg short ($129.99 staked): BKR 743036021 (MIN -3, won by 1), BKR 743036757 (CMC ATD), DKP X1 and BEO ATD4 (both Jeanty ATD), DKP H1 (IND@PHI O42.5, total 27), BEO 1023924667 (Love 1+ INT), BKR 743220270 (PIT +6.5).
- Season, cash basis (scorecard table): **+336.09** through W14 (W13 -541.04, W14 +659.48). Official bankroll season -286.82; exempt Andy share season +737.04.
- AJ: both splits lost (25a, 25b, $5 each of AJ's money).

## 2. What happened on the field
- Overs 10-5 against the ESPN/DK line. Four games went 15+ over: NO@CAR 87 vs 45.5, BUF@GB 77 vs 51.5, TB@BAL 65 vs 43.5, LAC@LV 59 vs 43.5. The biggest Under was MIN@NE, 19 vs 39.5.
- Underdogs won outright in 5 of 15 (WSH in OT, IND 27-0 at PHI, TB, CIN, LAC). Favorites covered 6 of 15.
- Placed legs: 85-56 using stored grades (83-56 graded by both graders; 2 DKP alt-total legs only the ledger grades, both won). By market: **anytime TD 21-29 (42%)**, first TD 0-3, receptions 11-4, ML 8-2, QB INT thrown 7-2, totals 7-1, dog spreads 6-3, favorite spreads 2-3, carries 0-2.
- Unplaced AI legs (94 unique): receptions 13-10, rec yds 6-5, ATD 5-6, **rushing yds 1-8**, QB volume 3-4.

## 3. Our proposals against the results
60 of 64 graded (4 not gradable as tickets: two candidate pools, two dog-ML round robins). Cash paper: 55 proposals, $485, 7 cashed, ~$815 back (+~$330). The proposals overlap (alternatives for the same slot), so the sum is not a bankroll you could have played. Promo paper: 5, none cashed.

| Family | Proposals | Cashed | Legs | Notes |
|---|---|---|---|---|
| Island ladders (TNF T1-T3, SNF BEO A-C) | 6 | 0 | 6-20 | TNF Stevenson volume thesis failed (13 carries, 0 TD); SNF A-C were the Under/defense side of a game that went 77 |
| DKP lane (A-I, R, S, T, U, W, X, H, MNF F) | 34 (5 superseded) | 3 | | **W1 6-0** (~$173 on $10), **H4 6-0** (~$309 on $10), **MNF F 3-0** (JAX ML / U39.5 / Lawrence U32.5 att, $10 -> $50.80) |
| Sun AM late ATD stacks (S1-S6 + Evans variants) | 9 | 3 | 20-8 | **S1 3-0** (+539), **S1b 3-0** (+1050), **S4 3-0** (+3385; Hampton / Likely / Shakir), $5 each: $263.70 back on the three |
| ATD 6 / ATD 8 | 2 | 0 | 2-12 | ATD8 was placed as proposed (BEO 1023735267, 1-7) |
| AJ BEO stacks (A, B, 25a, 25b) | 4 | 0 | 9-10 | 25a and 25b placed as AJ splits |
| Wong teasers | 1 (+ pool) | 1 | 2-0 | All five pool legs covered (TB +8, IND +8.5, NYJ, CIN, GB +8.5); Andy's 4-team teaser came from this pool |
| Boost hybrids / BEO boost 2-leg | 3 | 0 | 3-9 | |
| SC parlay open-fill (BUF@GB U51 + SF ML) | 1 | 0 | 1-1 | Under 51 lost by 26 |
| Dog ML RR A / B (by hand) | 2 | | | TB and WAS won; NYG, PIT/ATL, NYJ lost. 1 of 10 combos alive in each, roughly $15 back on $30 at near-close prices (est.) |

Hit rate by position (scorecard section 4):
| | AI-backed (placed) | Andy-only | Unplaced AI |
|---|---|---|---|
| Player props | 30/48, 62% | 17/34, 50% | 33/76, 43% |
| Sides & totals | 14/21, 67% | 7/9, 78% | 9/18, 50% |

## 4. Where Andy's tickets diverged
| Builder | Tickets | Won | Staked | Net |
|---|---|---|---|---|
| AI-built (every leg in the AI record) | 9 | 1 | $144.92 | -44.42 |
| Mixed | 13 | 1 | $237.53 | +687.47 |
| Andy-built (no AI legs) | 3 | 1 | $58.87 | +16.43 |

- **The week was one Mixed ticket.** BEO 1023837232 (8/8: Allen ATD, Allen INT, Love 2+ TD, Cook 85+ rush, Watson ATD, Bernard 6+ tackles, Jacobs 46+, GB +6.5) was the Over/shootout read in a game the AI SNF ladders (A-C) treated as an Under. The sister ticket 1023924667 lost only on Love 1+ INT.
- **DKP: the placed versions lost where the proposed ones won.** The 9-pick placed was W2 (W1 plus Charbonnet 70+, M. Taylor 2+, Diggs 30+) and died on Charbonnet (65). W1 itself was 6-0. H4 (6-0) was not placed; H1 and X1 were placed as proposed and each lost one leg.
- **Sunday ATD:** S1, S1b and S4 went 3-0 unplaced. The placed BEO ATD4 (Kittle / Cook / Jeanty / Likely, $20) lost on Jeanty, and the placed first-TD 3-leg (Bijan / JCM / Walker) went 0-3.
- **MNF:** the AI MNF DKP F (JAX ML, Under) won on paper. Andy's 2-leg took PIT +6.5 with the Under and lost. $80 of single-game cash on PIT@JAX is over the R11-1 $60 cap.
- **Teaser:** the Wong pool was 5 for 5; the placed 4-team teaser was the only AI-built winner.

## 5. What the numbers support (and don't)
- As in W6 and W12, the profit was one long ticket. Without it W14 is about -240, and all three rule breaks (S1, R12-1, R12-3) "paid" only because of that ticket: compliant tickets netted -25.52 / -185.52 / -152.97.
- Short AI tickets did better than the long placed ones: the three 3-0 ATD stacks, the two 6-0 DKP combos and MNF F would have returned about $797 on $45 of paper. That is one week, and S1/S1b/S4 share Hampton and JSN, so they are not three independent results.
- ATD is still the weak placed market (21-29 this week; 8-24 in W6). First TD went 0-3. Unplaced AI rushing-yard Overs went 1-8.
- Andy-only sides went 7-2; Andy-only props went 50%, below AI-backed props (62%).
- Island ladders are 0 for 6 this week, after the big SNF win came from Andy's own build. One week of six tickets says little about the ladder template.

## 6. Rules check
- S1 (max 4 legs cash; 5-6 DKP only): broken on 14 cash tickets; 1 won; +685.00 vs compliant -25.52.
- R12-1 (at most two 7+ leg cash tickets, $10 max): broken on 6; +845.00 vs -185.52.
- R12-3 (at most 2 tickets per player or total per slate): broken on 9; +812.45 vs -152.97.
- R12-2 followed (before the rule these tickets were 52 for 1, -373.55). C4 followed.
- By hand: R11-1 broken on MNF ($80 vs $60, -$80). R13-3 not followed: 47 of 141 placed legs were Andy-only. S14 and R13-1 had no Platinum Rose / fair-line play this week (no fair-line projection was built).

### Candidate rules for W15 (max 3; Andy accepts with `rules.py accept --id ...`)
1. R14-1: place AI DKP combos as proposed; any added leg makes a separate paper ticket (W1 6-0 vs placed W2 lost on the added leg).
2. R14-2: cash ATD exposure is 2-3 leg stacks only (no 4+ ATD-only legs); first-TD on paper.
3. R14-3: MNF/island single-game cash stays inside R11-1's $60, checked before the third ticket.

## 7. Gaps
- 4 proposals are not gradable as tickets (dog RRs graded above by hand, est. prices).
- `w14legs.json` shows the two DKP alt-total legs as L although both won (TEN@DET 55 > 48.5; KC@CIN 50 < 54.5); the ledger and cross-check have them as WON (backlog: alt-total decode).
- No fair-line projection and no CLV for W14. placed_at times for the Sat/Sun/Mon tickets are approximate.
- Only 3 placed tickets carry an AI proposal id in the ledger (X1, H1, SC fill); ATD8, AJ 25a/25b and the Wong teaser were matched by legs.
- `postmortem.py` failed on Windows (relpath across C:/E:); fixed 2026-12-15 (backup `.bak-claude-20261215-windrive`).