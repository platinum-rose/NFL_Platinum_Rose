# Futures portfolio review — BEO capture 10/27 14:56 PT

Analysis only. Every price is a saved BetOnline (BEO) capture labelled with its capture time. A saved price does not mean the line is still up, and nothing here means a bet was placed. Positions come from `data/futures-imports/andy-portfolio-ledger-2026.json` (`as_of` 2026-10-22, **5 days old: tickets placed after 10/22 are not in these tables**).

Formulas: implied probability of +A = 100/(A+100); of −A = A/(A+100). Payout = stake + to-win. Blended American odds of a merged position = 100 × total to-win ÷ total stake. Blended implied = total stake ÷ total payout.

## Captures used

| Label | File | Capture time | Rows | Note |
|---|---|---|---|---|
| 1027 | `betonline-2026-10-27.json` | 10/27 14:56 PT | 324 | current |
| 1021 | `betonline-2026-10-21.json` | 10/21 12:46 PT | 413 | prior, 6 days old |
| 1020 | `betonline-2026-10-20.json` | 10/20 18:58 PT | 409 | prior, 7 days old |
| 1013 | `betonline-2026-10-13.json` | 10/13 21:44 PT | 415 | prior, 14 days old |
| 1002 | `betonline-2026-10-02.json` | 10/02 05:00 PT | 96 | OCR of screenshots; 12:00Z is a date-only placeholder, so clock time unknown; no exacta board |
| 0922 | `betonline-2026-09-22-super-bowl-live.json` | 09/22 11:48 PT | 32 | SB-winner board only |

Everything except 10/27 is more than a day old and is used only as line-movement history.

## 0. Capture check

| Check | Result |
|---|---|
| Raw source | `betonline-futures-2026-10-27_1456.raw.txt`: 50,227 lines, 19 `=== PAGE` blocks (one per URL), page stamps 21:57:27Z–22:02:37Z = 14:57–15:02 PT. File `capturedAt` 21:56:55Z = 14:56 PT. |
| Generated JSON | `betonline-futures-2026-10-27_1456.json`: **673 rows, 126 market labels, 19 URLs**, matching the summary block and the handoff. |
| Normalized import | `betonline-2026-10-27.json`: **324 rows** in 14 `market_type`s (exacta 168, SB 32, AFC 16, NFC 16, 8 divisions × 4, playoffs 29, wins 31). "126 markets" is the generated-file label count; the import has 14 market types. |
| 673 → 324 reconciliation | 324 kept = 168 + 32 + 32 + 32 + 29 + 31. 349 dropped, all by design in `scripts/props/beo-futures-to-imports.mjs`: 84 team Yes/No specials (SB/conf/div), 29 playoffs "No" sides, 31 (62 win-total O/U rows collapsed into 31 rows that keep both prices), 56 seeding / first coach fired / worst record, 143 awards, 6 draft. Sum checks: 84+29+31+56+143+6 = 349. |
| Raw → generated | I re-parsed every selection/odds pair from the raw text (team names, "X vs Y", Over/Under, Yes/No). Every NFL pair is in the generated file at the same price. The only unmatched pairs are a live-soccer sidebar line (Paris Saint-Germain) that BEO renders on every page. **No parse gaps.** |
| Dedicated sub-pages | conference-futures, division-futures, super-bowl-futures and super-bowl-exact-matchup add 0 rows of their own. Their markets are identical to the nfl-futures overview page and were de-duplicated (exacta page: 4 scroll snapshots, 672 pairs, 168 unique, 0 price conflicts). |
| Dropped specials vs. main board | The 42 "Team to win … Yes" prices equal the main board except SF NFC (Yes +285 vs +290), DAL NFC East (+120 vs +115), NYG NFC East (+140 vs +135) and WAS NFC East (+700 vs +850). None of these is a held market. |
| **Board gap: exactas** | 168 pairs posted vs 256 on 10/13, 10/20 and 10/21. Every pair involving ARI, PHI, LAC, MIA, NYJ or TEN is off board (14 × 12 = 168). **Confirmed by Andy 10/27 20:58 PT:** his copy of the live board is the same 168 pairs in the same order (identical after line-ending cleanup). BEO's rule: a pair that isn't listed is priced above the +999999 ceiling. Your PHI–BUF ticket ($5 @ +6700, $340 payout) is still live; it just has no posted price, and BEO now rates that matchup longer than +999999. |
| Board gaps: other | Win totals list 31 teams (no IND posted). Playoffs list 29 (no LAC, MIA, TEN). The most-regular-season-wins page says "no games available". Four exactas sit at +999999, BEO's cap, so treat them as placeholders. |
| Prior-capture caveats | 10/20 18:58 PT and 10/21 12:46 PT exacta boards are **identical on all 256 pairs**, while SB prices moved between them. The 10/21 exacta board may have been carried over rather than re-read, so "since 10/21" exacta deltas equal "since 10/20". 10/02 is an OCR import with a placeholder time and no exactas. |
| Roster gate | Not run. No positions or watch items are player markets, so this review names no players. Per CLAUDE.md, `--fetch` auto-refreshes rosters older than 24h, which may write files in the repo, so I left it alone for this read-only task. Run it before any player market is discussed. |

## 1. Positions marked to market (merged by outcome)

"Now" = BEO as of 10/27 14:56 PT. Δ implied = current implied − blended implied. Positive means the market rates the outcome more likely than when you bought, so the position has gained value.

| Outcome | Tickets | Total stake | of which promo | Blended odds | Blended implied | Total payout | BEO 10/13 21:44 PT | BEO 10/21 12:46 PT | BEO now | Implied now | Δ implied | Now vs blended | Payout × implied now† |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SB winner: GB | 3 | $69.12 | $9.12 | +4227 | 2.31% | $2,991.04 | +6600 | +4000 | +4500 | 2.17% | -0.14 pts | **longer** | $65.02 |
| SB winner: BUF | 2 | $59.09 | $0.00 | +992 | 9.15% | $645.45 | +800 | +700 | +750 | 11.76% | +2.61 pts | shorter | $75.94 |
| SB exacta GB–BUF | 2 | $60.00 | $0.00 | +10250 | 0.97% | $6,210.00 | +15100 | +7900 | +9800 | 1.01% | +0.04 pts | shorter | $62.73 |
| SB exacta GB–PIT | 2 | $7.00 | $0.00 | +66671 | 0.15% | $4,674.00 | +147800 | +86600 | +71300 | 0.14% | -0.01 pts | **longer** | $6.55 |
| SB exacta GB–KC | 4 | $27.00 | $0.00 | +16059 | 0.62% | $4,363.00 | +15800 | +9200 | +10400 | 0.95% | +0.33 pts | shorter | $41.55 |
| SB exacta GB–BAL | 2 | $20.00 | $0.00 | +14420 | 0.69% | $2,904.00 | +15500 | +10900 | +16700 | 0.60% | -0.09 pts | **longer** | $17.29 |
| SB exacta GB–DEN | 1 | $5.00 | $0.00 | +39500 | 0.25% | $1,980.00 | +31800 | +18600 | +20900 | 0.48% | +0.22 pts | shorter | $9.43 |
| SB exacta GB–CIN | 2 | $10.00 | $0.00 | +17820 | 0.56% | $1,792.00 | +37600 | +20300 | +21900 | 0.45% | -0.10 pts | **longer** | $8.15 |
| SB exacta CHI–KC | 1 | $20.00 | $0.00 | +5500 | 1.79% | $1,120.00 | +5900 | +4800 | +4000 | 2.44% | +0.65 pts | shorter | $27.32 |
| SB exacta CHI–BUF | 1 | $20.00 | $0.00 | +5400 | 1.82% | $1,100.00 | +5600 | +4100 | +3800 | 2.56% | +0.75 pts | shorter | $28.21 |
| SB exacta SEA–BUF | 2 | $25.00 | $0.00 | +3975 | 2.45% | $1,018.72 | +3500 | +3700 | +3400 | 2.86% | +0.40 pts | shorter | $29.11 |
| SB exacta SF–BUF | 1 | $38.54 | $38.54 | +2200 | 4.35% | $886.42 | +2200 | +1600 | +1600 | 5.88% | +1.53 pts | shorter | $52.14 |
| SB exacta SEA–KC | 1 | $10.00 | $0.00 | +4300 | 2.27% | $440.00 | +3700 | +4300 | +3600 | 2.70% | +0.43 pts | shorter | $11.89 |
| SB exacta LAR–KC | 1 | $10.00 | $0.00 | +4100 | 2.38% | $420.00 | +2650 | +4100 | +3900 | 2.50% | +0.12 pts | shorter | $10.50 |
| SB exacta DET–BUF | 1 | $5.00 | $0.00 | +7700 | 1.28% | $390.00 | +6700 | +5100 | +4800 | 2.04% | +0.76 pts | shorter | $7.96 |
| SB exacta LAR–BUF | 1 | $10.00 | $0.00 | +3500 | 2.78% | $360.00 | +2500 | +3500 | +3700 | 2.63% | -0.15 pts | **longer** | $9.47 |
| SB exacta PHI–BUF | 1 | $5.00 | $0.00 | +6700 | 1.47% | $340.00 | +11900 | +47800 | off board (> +999999) | < 0.01% | ≈ −1.47 pts | off board | ≈ $0 |
| BUF reg-season wins O10.5 | 1 | $20.00 | $0.00 | -135 | 57.45% | $34.81 | O12.5 +130 | O12.5 -110 | O12.5 -120 | n/a | n/a | BEO line is 12.5, two wins above your 10.5; not directly comparable | n/a |
| GB make playoffs — Yes | 1 | $20.00 | $0.00 | -120 | 54.54% | $36.67 | +180 | -135 | +120 | 45.45% | -9.09 pts | **longer** | $16.67 |

†Payout × BEO's vigged implied probability: a rough mark, not a cash-out quote. Totals: 30 tickets → 19 merged outcomes. Total stake $440.75: SB-winner + exacta book $400.75 ($353.09 cash, $47.66 promo/free money), wins + playoffs $40.00. The BUF SB ticket #996987591 ($9.09) is shown at full stake; the ledger tracks its $8.70 promo offset separately as winnings.

### Blended-odds math (merged positions)

- **SB winner: GB**: $40.00 @ +2500 (#994610591, to win $1000.00) + $20.00 @ +6600 (#1002306799, to win $1320.00) + $9.12 @ +6600 (#1006468476, to win $601.92, promo_cash_free_money). Stake $69.12, to-win $2921.92, payout $2991.04. Blended = 100 × 2921.92 / 69.12 = **+4227**; implied = 69.12 / 2991.04 = 2.31%.
- **SB winner: BUF**: $50.00 @ +1000 (#994540980, to win $500.00) + $9.09 @ +950 (#996987591, to win $86.36). Stake $59.09, to-win $586.36, payout $645.45. Blended = 100 × 586.36 / 59.09 = **+992**; implied = 59.09 / 645.45 = 9.15%.
- **SB exacta GB–BUF**: $45.00 @ +8300 (#994540980, to win $3735.00) + $15.00 @ +16100 (#1000995399, to win $2415.00). Stake $60.00, to-win $6150.00, payout $6210.00. Blended = 100 × 6150.00 / 60.00 = **+10250**; implied = 60.00 / 6210.00 = 0.97%.
- **SB exacta GB–PIT**: $6.00 @ +53200 (#994658662, to win $3192.00) + $1.00 @ +147500 (#1000995587, to win $1475.00). Stake $7.00, to-win $4667.00, payout $4674.00. Blended = 100 × 4667.00 / 7.00 = **+66671**; implied = 7.00 / 4674.00 = 0.15%.
- **SB exacta GB–KC**: $11.00 @ +10300 (#994658662, to win $1133.00) + $1.00 @ +23300 (#1000995658, to win $233.00) + $8.00 @ +23300 (#1000995399, to win $1864.00) + $7.00 @ +15800 (#1005659723, to win $1106.00). Stake $27.00, to-win $4336.00, payout $4363.00. Blended = 100 × 4336.00 / 27.00 = **+16059**; implied = 27.00 / 4363.00 = 0.62%.
- **SB exacta GB–BAL**: $12.00 @ +10300 (#994658662, to win $1236.00) + $8.00 @ +20600 (#1000995399, to win $1648.00). Stake $20.00, to-win $2884.00, payout $2904.00. Blended = 100 × 2884.00 / 20.00 = **+14420**; implied = 20.00 / 2904.00 = 0.69%.
- **SB exacta GB–CIN**: $8.00 @ +14200 (#994658662, to win $1136.00) + $2.00 @ +32300 (#1000995399, to win $646.00). Stake $10.00, to-win $1782.00, payout $1792.00. Blended = 100 × 1782.00 / 10.00 = **+17820**; implied = 10.00 / 1792.00 = 0.56%.
- **SB exacta SEA–BUF**: $7.42 @ +5100 (#994659710, to win $378.42) + $17.58 @ +3500 (#1005664263, to win $615.30). Stake $25.00, to-win $993.72, payout $1018.72. Blended = 100 × 993.72 / 25.00 = **+3975**; implied = 25.00 / 1018.72 = 2.45%.
- GB SB cash-only (excluding the $9.12 free-reload ticket): 100 × 2320.00 / 60.00 = +3867, which matches the ledger's cash-only `blended_price` of 3867.
- Every ticket's to-win was rechecked as stake × price / 100; all match the ledger to the cent.

## 2. Line movement: held outcomes and price-watch list

Implied probability in parentheses. Δ columns are implied-probability points (current − prior).

| Market | BEO 10/13 21:44 PT | BEO 10/20 18:58 PT | BEO 10/21 12:46 PT | BEO 10/27 14:56 PT | Δ since 10/21 | Δ since 10/13 |
|---|---|---|---|---|---|---|
| **Held: SB winner** | | | | | | |
| SB BUF | +800 (11.11%) | +750 (11.76%) | +700 (12.50%) | +750 (11.76%) | -0.74 | +0.65 |
| SB GB | +6600 (1.49%) | +4000 (2.44%) | +4000 (2.44%) | +4500 (2.17%) | -0.27 | +0.68 |
| **Held: SB exacta** | | | | | | |
| SB exacta GB–BUF | +15100 (0.66%) | +7900 (1.25%) | +7900 (1.25%) | +9800 (1.01%) | -0.24 | +0.35 |
| SB exacta GB–PIT | +147800 (0.07%) | +86600 (0.12%) | +86600 (0.12%) | +71300 (0.14%) | +0.02 | +0.07 |
| SB exacta GB–KC | +15800 (0.63%) | +9200 (1.08%) | +9200 (1.08%) | +10400 (0.95%) | -0.12 | +0.32 |
| SB exacta GB–BAL | +15500 (0.64%) | +10900 (0.91%) | +10900 (0.91%) | +16700 (0.60%) | -0.31 | -0.05 |
| SB exacta GB–DEN | +31800 (0.31%) | +18600 (0.53%) | +18600 (0.53%) | +20900 (0.48%) | -0.06 | +0.16 |
| SB exacta GB–CIN | +37600 (0.27%) | +20300 (0.49%) | +20300 (0.49%) | +21900 (0.45%) | -0.04 | +0.19 |
| SB exacta CHI–KC | +5900 (1.67%) | +4800 (2.04%) | +4800 (2.04%) | +4000 (2.44%) | +0.40 | +0.77 |
| SB exacta CHI–BUF | +5600 (1.75%) | +4100 (2.38%) | +4100 (2.38%) | +3800 (2.56%) | +0.18 | +0.81 |
| SB exacta SEA–BUF | +3500 (2.78%) | +3700 (2.63%) | +3700 (2.63%) | +3400 (2.86%) | +0.23 | +0.08 |
| SB exacta SF–BUF | +2200 (4.35%) | +1600 (5.88%) | +1600 (5.88%) | +1600 (5.88%) | +0.00 | +1.53 |
| SB exacta SEA–KC | +3700 (2.63%) | +4300 (2.27%) | +4300 (2.27%) | +3600 (2.70%) | +0.43 | +0.07 |
| SB exacta LAR–KC | +2650 (3.64%) | +4100 (2.38%) | +4100 (2.38%) | +3900 (2.50%) | +0.12 | -1.14 |
| SB exacta DET–BUF | +6700 (1.47%) | +5100 (1.92%) | +5100 (1.92%) | +4800 (2.04%) | +0.12 | +0.57 |
| SB exacta LAR–BUF | +2500 (3.85%) | +3500 (2.78%) | +3500 (2.78%) | +3700 (2.63%) | -0.15 | -1.21 |
| SB exacta PHI–BUF | +11900 (0.83%) | +47800 (0.21%) | +47800 (0.21%) | not on board | — | — |
| **Held: wins / playoffs** | | | | | | |
| BUF wins (line, over / under) | 12.5 o+130 / u-160 | 12.5 o-110 / u-120 | 12.5 o-110 / u-120 | 12.5 o-120 / u-110 | over +2.16 | over +11.07 |
| GB playoffs Yes | +180 (35.71%) | -135 (57.45%) | -135 (57.45%) | +120 (45.45%) | -11.99 | +9.74 |
| **Watch list: SB winner** | | | | | | |
| SB BUF (held) | +800 (11.11%) | +750 (11.76%) | +700 (12.50%) | +750 (11.76%) | -0.74 | +0.65 |
| SB CHI | +2200 (4.35%) | +1600 (5.88%) | +1600 (5.88%) | +1400 (6.67%) | +0.78 | +2.32 |
| SB SF | +725 (12.12%) | +600 (14.29%) | +600 (14.29%) | +600 (14.29%) | +0.00 | +2.16 |
| SB LAR | +750 (11.76%) | +1200 (7.69%) | +1200 (7.69%) | +1200 (7.69%) | +0.00 | -4.07 |
| SB BAL | +900 (10.00%) | +1100 (8.33%) | +1200 (7.69%) | +1400 (6.67%) | -1.03 | -3.33 |
| SB SEA | +1200 (7.69%) | +1600 (5.88%) | +1600 (5.88%) | +1200 (7.69%) | +1.81 | +0.00 |

### Price-watch dip check (threshold: implied probability down ≥ 25%)

The watch list (updated 10/15) measures a dip from the price when watching began. There is no BEO capture on 9/18 or 10/15, so the nearest saved captures stand in as baselines: 10/13 21:44 PT for the 10/15 additions, and both 9/22 11:48 PT and 10/13 for BUF and CHI (watching since 9/18).

| Team | Watching since | Baseline SB price (capture) | Now 10/27 14:56 PT | Implied change | Dip ≥ 25%? |
|---|---|---|---|---|---|
| BUF | 2026-09-18 | +750 (09/22 11:48 PT) | +750 | +0.0% | no |
| BUF | 2026-09-18 | +800 (10/13 21:44 PT) | +750 | +5.9% | no |
| CHI | 2026-09-18 | +3300 (09/22 11:48 PT) | +1400 | +126.7% | no |
| CHI | 2026-09-18 | +2200 (10/13 21:44 PT) | +1400 | +53.3% | no |
| SF | 2026-10-15 | +725 (10/13 21:44 PT) | +600 | +17.9% | no |
| LAR | 2026-10-15 | +750 (10/13 21:44 PT) | +1200 | -34.6% | **yes** |
| BAL | 2026-10-15 | +900 (10/13 21:44 PT) | +1400 | -33.3% | **yes** |
| SEA | 2026-10-15 | +1200 (10/13 21:44 PT) | +1200 | +0.0% | no |

Watch-list exacta pairings whose implied probability fell ≥ 25% between 10/13 21:44 PT and 10/27 14:56 PT (all watch pairings are in the appendix):

| Pairing | 10/13 21:44 PT | 10/27 14:56 PT | Implied change | Held? |
|---|---|---|---|---|
| LAR–IND | +25400 | +100700 | -74.7% | no |
| LAR–LV | +20400 | +64700 | -68.4% | no |
| SEA–IND | +35600 | +94400 | -62.2% | no |
| LAR–BAL | +2600 | +6300 | -57.8% | no |
| SEA–LV | +28600 | +60600 | -52.7% | no |
| SF–IND | +22300 | +47100 | -52.5% | no |
| WAS–BAL | +40900 | +80700 | -49.3% | no |
| CHI–IND | +56000 | +103800 | -46.0% | no |
| NO–BAL | +54400 | +100700 | -45.9% | no |
| SF–LV | +17900 | +30200 | -40.6% | no |
| DAL–BAL | +10100 | +16700 | -39.3% | no |
| SEA–BAL | +3600 | +5900 | -38.3% | no |
| LAR–JAX | +3400 | +5500 | -37.5% | no |
| CHI–LV | +45000 | +66700 | -32.5% | no |
| LAR–NE | +6400 | +9500 | -32.3% | no |
| LAR–BUF | +2500 | +3700 | -31.6% | yes |
| LAR–KC | +2650 | +3900 | -31.2% | yes |
| LAR–DEN | +5400 | +7900 | -31.2% | no |
| ATL–BAL | +19300 | +27100 | -28.7% | no |
| MIN–BAL | +5000 | +6700 | -25.0% | no |

## 3. Exposure

SB-linked stake: $400.75 ($353.09 cash + $47.66 promo/free money). Net = payout − $400.75. An exacta pays if the two teams meet in the Super Bowl, whoever wins. Probabilities come from the BEO 10/27 14:56 PT exacta board, de-vigged by normalising the 168 posted pairs (raw sum 115.4%). They are the market's view, not a model.

### 3a. Super Bowl winner

| SB winner | Direct SB payout | Exacta payouts live if this team plays in the SB | Opponents with $0 exacta | BEO SB now (no-vig) | Expected payout if this team wins* | Best payout / net | Worst payout / net |
|---|---|---|---|---|---|---|---|
| SF | $0.00 | BUF $886 | 11 of 12 (80% of SF's matchup prob.) | +600 (12.88%) | $179 | $886 / +486 | $0 / -401 |
| BUF | $645.45 | GB $6,210, CHI $1,100, SEA $1,019, SF $886, DET $390, LAR $360, PHI $340 | 8 of 15 (26% of BUF's matchup prob.) | +750 (10.61%) | $1,474 | $6,855 / +6,455 | $645 / +245 |
| KC | $0.00 | GB $4,363, CHI $1,120, SEA $440, LAR $420 | 10 of 14 (60% of KC's matchup prob.) | +850 (9.49%) | $421 | $4,363 / +3,962 | $0 / -401 |
| LAR | $0.00 | KC $420, BUF $360 | 10 of 12 (62% of LAR's matchup prob.) | +1200 (6.94%) | $149 | $420 / +19 | $0 / -401 |
| SEA | $0.00 | BUF $1,019, KC $440 | 10 of 12 (61% of SEA's matchup prob.) | +1200 (6.94%) | $285 | $1,019 / +618 | $0 / -401 |
| CHI | $0.00 | KC $1,120, BUF $1,100 | 10 of 12 (62% of CHI's matchup prob.) | +1400 (6.01%) | $425 | $1,120 / +719 | $0 / -401 |
| BAL | $0.00 | GB $2,904 | 13 of 14 (96% of BAL's matchup prob.) | +1400 (6.01%) | $130 | $2,904 / +2,503 | $0 / -401 |
| CIN | $0.00 | GB $1,792 | 13 of 14 (96% of CIN's matchup prob.) | +2000 (4.29%) | $80 | $1,792 / +1,391 | $0 / -401 |
| DEN | $0.00 | GB $1,980 | 13 of 14 (96% of DEN's matchup prob.) | +2000 (4.29%) | $88 | $1,980 / +1,579 | $0 / -401 |
| DET | $0.00 | BUF $390 | 11 of 12 (80% of DET's matchup prob.) | +2200 (3.92%) | $77 | $390 / -11 | $0 / -401 |
| GB | $2,991.04 | BUF $6,210, PIT $4,674, KC $4,363, BAL $2,904, DEN $1,980, CIN $1,792 | 6 of 12 (29% of GB's matchup prob.) | +4500 (1.96%) | $5,841 | $9,201 / +8,800 | $2,991 / +2,590 |
| PIT | $0.00 | GB $4,674 | 13 of 14 (96% of PIT's matchup prob.) | +8000 (1.11%) | $208 | $4,674 / +4,273 | $0 / -401 |
| PHI | $0.00 | BUF $340 | 0 of 1 (0% of PHI's matchup prob.) | +30000 (0.30%) | $0 | $340 / -61 | $340 / -61 |

*Direct SB payout + Σ(exacta payout × P(matchup)) ÷ Σ P(matchup) over that team's posted pairings. This assumes the game winner is independent of the opponent, which is an approximation.

**Coverage (BEO no-vig, 10/27 14:56 PT):** exacta tickets cover 23.6% of matchup probability. Another 6.4% pays only through the BUF or GB SB-winner tickets, and only if that team wins the game. **70.0% of matchup probability pays $0 whichever team wins.**

Largest matchups that pay $0 either way (BEO 10/27 14:56 PT):

| Matchup | BEO now | No-vig prob | Cumulative |
|---|---|---|---|
| SF–KC | +1700 | 4.82% | 4.82% |
| SF–JAX | +2500 | 3.33% | 8.15% |
| SF–BAL | +2900 | 2.89% | 11.04% |
| SF–DEN | +3600 | 2.34% | 13.38% |
| SF–CIN | +3800 | 2.22% | 15.60% |
| MIN–KC | +4100 | 2.06% | 17.67% |
| SF–NE | +4400 | 1.93% | 19.59% |
| DET–KC | +5100 | 1.67% | 21.26% |
| SEA–JAX | +5100 | 1.67% | 22.93% |
| LAR–JAX | +5500 | 1.55% | 24.48% |
| CHI–JAX | +5600 | 1.52% | 26.00% |
| MIN–JAX | +5800 | 1.47% | 27.47% |
| SEA–BAL | +5900 | 1.44% | 28.91% |
| LAR–BAL | +6300 | 1.35% | 30.26% |
| CHI–BAL | +6500 | 1.31% | 31.58% |

### 3b. Matchup payout grid (every matchup with an exacta, plus BUF/GB matchups ≥ 0.4% no-vig)

| Matchup | BEO now | No-vig prob | Exacta payout | If NFC team wins: payout / net | If AFC team wins: payout / net |
|---|---|---|---|---|---|
| SF–BUF | +1600 | 5.10% | $886 | $886 / +486 | $1,532 / +1,131 |
| SEA–BUF | +3400 | 2.48% | $1,019 | $1,019 / +618 | $1,664 / +1,263 |
| SEA–KC | +3600 | 2.34% | $440 | $440 / +39 | $440 / +39 |
| LAR–BUF | +3700 | 2.28% | $360 | $360 / -41 | $1,005 / +605 |
| CHI–BUF | +3800 | 2.22% | $1,100 | $1,100 / +699 | $1,745 / +1,345 |
| LAR–KC | +3900 | 2.17% | $420 | $420 / +19 | $420 / +19 |
| MIN–BUF | +3900 | 2.17% | $0 | $0 / -401 | $645 / +245 |
| CHI–KC | +4000 | 2.11% | $1,120 | $1,120 / +719 | $1,120 / +719 |
| DET–BUF | +4800 | 1.77% | $390 | $390 / -11 | $1,035 / +635 |
| DAL–BUF | +9800 | 0.88% | $0 | $0 / -401 | $645 / +245 |
| GB–BUF | +9800 | 0.88% | $6,210 | $9,201 / +8,800 | $6,855 / +6,455 |
| GB–KC | +10400 | 0.83% | $4,363 | $7,354 / +6,953 | $4,363 / +3,962 |
| GB–JAX | +14600 | 0.59% | $0 | $2,991 / +2,590 | $0 / -401 |
| ATL–BUF | +16000 | 0.54% | $0 | $0 / -401 | $645 / +245 |
| CAR–BUF | +16000 | 0.54% | $0 | $0 / -401 | $645 / +245 |
| GB–BAL | +16700 | 0.52% | $2,904 | $5,895 / +5,494 | $2,904 / +2,503 |
| GB–DEN | +20900 | 0.41% | $1,980 | $4,971 / +4,570 | $1,980 / +1,579 |
| GB–CIN | +21900 | 0.39% | $1,792 | $4,783 / +4,382 | $1,792 / +1,391 |
| GB–PIT | +71300 | 0.12% | $4,674 | $7,665 / +7,264 | $4,674 / +4,273 |
| PHI–BUF | off board | — | $340 | $340 / -61 | $985 / +585 |

### 3c. Conference winners

No conference-winner tickets are held. A conference title pays the book only through SB-winner and exacta tickets:

| Conference champ | BEO conf now (implied) | Exacta payout range vs opponents | Opponents with an exacta | Direct SB ticket |
|---|---|---|---|---|
| BUF (AFC) | +375 (21.05%) | $0–$6,210 | 7 of 15 | yes, $645.45 |
| KC (AFC) | +400 (20.00%) | $0–$4,363 | 4 of 14 | none |
| JAX (AFC) | +600 (14.29%) | $0–$0 | 0 of 14 | none |
| BAL (AFC) | +700 (12.50%) | $0–$2,904 | 1 of 14 | none |
| DEN (AFC) | +900 (10.00%) | $0–$1,980 | 1 of 14 | none |
| CIN (AFC) | +950 (9.52%) | $0–$1,792 | 1 of 14 | none |
| NE (AFC) | +1100 (8.33%) | $0–$0 | 0 of 14 | none |
| HOU (AFC) | +1800 (5.26%) | $0–$0 | 0 of 14 | none |
| SF (NFC) | +290 (25.64%) | $0–$886 | 1 of 12 | none |
| SEA (NFC) | +650 (13.33%) | $0–$1,019 | 2 of 12 | none |
| LAR (NFC) | +675 (12.90%) | $0–$420 | 2 of 12 | none |
| CHI (NFC) | +700 (12.50%) | $0–$1,120 | 2 of 12 | none |
| MIN (NFC) | +750 (11.76%) | $0–$0 | 0 of 12 | none |
| DET (NFC) | +950 (9.52%) | $0–$390 | 1 of 12 | none |
| GB (NFC) | +2000 (4.76%) | $0–$6,210 | 6 of 12 | yes, $2991.04 |
| DAL (NFC) | +2000 (4.76%) | $0–$0 | 0 of 12 | none |

### 3d. Division winners

No division tickets are held, so exposure is $0 in all eight divisions. Anchor-team prices for reference:

| Division | Team | 10/13 21:44 PT | 10/21 12:46 PT | 10/27 14:56 PT |
|---|---|---|---|---|
| AFC EAST | BUF | -220 | -225 | -325 |
| NFC NORTH | GB | +850 | +575 | +1200 |

### 3e. Playoffs and win totals

| Position | Stake | Payout if it wins | Net win / loss | BEO now (10/27 14:56 PT) |
|---|---|---|---|---|
| GB make playoffs — Yes @ -120 | $20.00 | $36.67 | +$16.67 / −$20.00 | Yes +120 (45.45%) |
| BUF reg-season wins O10.5 @ -135 | $20.00 | $34.81 | +$14.81 / −$20.00 | line 12.5, o-120 / u-110 |

Those are the only playoff and win-total tickets. GB playoffs Yes moves with the whole GB block, since GB has to make the playoffs for any GB SB or exacta ticket to pay.

## 4. Opportunities: current BEO price vs your positions

Strategy filter: build at the best regular-season prices and leave gaps for late-season or playoff hedges. "Better than blended" means adding at today's price would lengthen the position's average. "Best sampled" compares with every saved BEO capture of that market (9/22 SB-only, 10/02 OCR, 10/13, 10/20, 10/21). Prices are as of 10/27 14:56 PT and may have moved. This flags prices; it does not size bets.

| Outcome | Your blended | BEO now | Better than blended? | Best sampled BEO price (capture) | Now is best sampled? |
|---|---|---|---|---|---|
| SB winner: GB | +4227 | +4500 | **yes** | +6600 (10/13 21:44 PT) | no |
| SB winner: BUF | +992 | +750 | no | +800 (10/13 21:44 PT) | no |
| SB exacta GB–BUF | +10250 | +9800 | no | +15100 (10/13 21:44 PT) | no |
| SB exacta GB–PIT | +66671 | +71300 | **yes** | +147800 (10/13 21:44 PT) | no |
| SB exacta GB–KC | +16059 | +10400 | no | +15800 (10/13 21:44 PT) | no |
| SB exacta GB–BAL | +14420 | +16700 | **yes** | +16700 (10/27 14:56 PT) | **yes** |
| SB exacta GB–DEN | +39500 | +20900 | no | +31800 (10/13 21:44 PT) | no |
| SB exacta GB–CIN | +17820 | +21900 | **yes** | +37600 (10/13 21:44 PT) | no |
| SB exacta CHI–KC | +5500 | +4000 | no | +5900 (10/13 21:44 PT) | no |
| SB exacta CHI–BUF | +5400 | +3800 | no | +5600 (10/13 21:44 PT) | no |
| SB exacta SEA–BUF | +3975 | +3400 | no | +3700 (10/21 12:46 PT) | no |
| SB exacta SF–BUF | +2200 | +1600 | no | +2200 (10/13 21:44 PT) | no |
| SB exacta SEA–KC | +4300 | +3600 | no | +4300 (10/21 12:46 PT) | no |
| SB exacta LAR–KC | +4100 | +3900 | no | +4100 (10/21 12:46 PT) | no |
| SB exacta DET–BUF | +7700 | +4800 | no | +6700 (10/13 21:44 PT) | no |
| SB exacta LAR–BUF | +3500 | +3700 | **yes** | +3700 (10/27 14:56 PT) | **yes** |
| SB exacta PHI–BUF | +6700 | — | off board | +47800 (10/21 12:46 PT) | no |
| BUF reg-season wins O10.5 | -135 at 10.5 | 12.5 o-120 | n/a, different line | n/a | n/a |
| GB make playoffs — Yes | -120 | +120 | **yes** | +180 (10/13 21:44 PT) | no |

Cap context from the ledger `limits` (cash only, promo excluded): BUF SB $59.09 of $200 ($140.91 room). GB SB $60.00 of $200 ($140.00 room). All futures cash $393.09 vs `primary_planned_cap_usd` $500 ($106.91 room), assuming that cap covers the whole futures book.

### Super Bowl exactas on the board

- **BetOnline**: 168 pairs posted as of 10/27 14:56 PT (raw overround 115.4%). Every one of your exacta tickets is at BEO, so BEO is treated as an exacta venue here alongside the three you listed.
- **Circa**: the only Circa file is `circa-2026-10-16.json`, conference winners only, ~17:00 PT 10/16, **11 days old**. `exacta-comparison-circa-vs-beo-2026-10-16.json` says Circa does not post exactas and builds a 'Circa-derived' price by multiplying the two conference prices, i.e. a parlay. If you can bet a straight exacta at Circa, the repo has no capture of it.
- **BetUS**: latest capture `betus-2026-10-07.json`, **20 days old**. No current price.
- **Kalshi**: no Kalshi capture in `data/futures-imports/`. No current price.
- **Bookmaker**: no exacta boards, as you said.

So the only current exacta prices on file are BEO's. Comparing against Circa, BetUS or Kalshi needs fresh captures from those venues.

## 5. Promo check (from `data/sportsbooks/promotions-2026.json`, updated 10/23, plus the ledger)

| Promo | Status on file | Futures-eligible? |
|---|---|---|
| BEO Reloads (cash, no strings) | Logged reloads of $2.85 (wk of 9/14) and $4.83 (10/05) went into the $38.54 SF–BUF ticket on 10/15. The $9.12 free reload (10/17) went into the GB SB ticket #1006468476. **No unspent reload is logged.** | Yes, straight cash. Any reload since 10/23 isn't recorded. |
| BEO promo-win futures credit ($9.09, logged 10/23) | Active, balance $9.09, "usable on futures bets that do not count against the bankroll". Not applied to any ledger position (ledger as of 10/22). | **Yes.** This is the one futures-eligible balance on file. |
| BEO Bills-win credits / $20 free-bet balance | Week 5 credit "received_unused". A $20 balance logged 10/23, "usable only on -110 sides or totals". | **No**, sides/totals at about -110 only. |
| BEO SB Futures Special ($10 per Bills win) | Claimed by the BUF SB ticket. Credits feed the line above. | No, credits are sides/totals only. |

Credits for Bills games after 10/23 are not logged, so I haven't estimated them.

## Appendix A. Watch-list exacta pairings, all posted (BEO)

| Pairing | 10/13 21:44 PT | 10/21 12:46 PT* | 10/27 14:56 PT | Implied now | Implied change since 10/13 | Held payout |
|---|---|---|---|---|---|---|
| SF–BUF | +2200 | +1600 | +1600 | 5.88% | +35.3% | $886 |
| SF–KC | +2300 | +1900 | +1700 | 5.56% | +33.3% | — |
| SF–JAX | +2900 | +2800 | +2500 | 3.85% | +15.4% | — |
| SF–BAL | +2250 | +2200 | +2900 | 3.33% | -21.7% | — |
| SEA–BUF | +3500 | +3700 | +3400 | 2.86% | +2.9% | $1019 |
| SF–DEN | +4700 | +3900 | +3600 | 2.70% | +29.7% | — |
| SEA–KC | +3700 | +4300 | +3600 | 2.70% | +2.7% | $440 |
| LAR–BUF | +2500 | +3500 | +3700 | 2.63% | -31.6% | $360 |
| CHI–BUF | +5600 | +4100 | +3800 | 2.56% | +46.2% | $1100 |
| SF–CIN | +5600 | +4200 | +3800 | 2.56% | +46.2% | — |
| LAR–KC | +2650 | +4100 | +3900 | 2.50% | -31.2% | $420 |
| MIN–BUF | +4800 | +4400 | +3900 | 2.50% | +22.5% | — |
| CHI–KC | +5900 | +4800 | +4000 | 2.44% | +46.3% | $1120 |
| SF–NE | +5600 | +3300 | +4400 | 2.22% | +26.7% | — |
| DET–BUF | +6700 | +5100 | +4800 | 2.04% | +38.8% | $390 |
| SEA–JAX | +4800 | +6300 | +5100 | 1.92% | -5.8% | — |
| LAR–JAX | +3400 | +6100 | +5500 | 1.79% | -37.5% | — |
| CHI–JAX | +7600 | +7100 | +5600 | 1.75% | +35.1% | — |
| SEA–BAL | +3600 | +5100 | +5900 | 1.67% | -38.3% | — |
| LAR–BAL | +2600 | +4900 | +6300 | 1.56% | -57.8% | — |
| CHI–BAL | +5800 | +5700 | +6500 | 1.52% | -10.6% | — |
| MIN–BAL | +5000 | +6000 | +6700 | 1.47% | -25.0% | — |
| SF–HOU | +10000 | +6100 | +7000 | 1.41% | +42.3% | — |
| SEA–DEN | +7600 | +8700 | +7400 | 1.33% | +2.7% | — |
| SEA–CIN | +9000 | +9500 | +7700 | 1.28% | +16.7% | — |
| LAR–DEN | +5400 | +8400 | +7900 | 1.25% | -31.2% | — |
| CHI–DEN | +12000 | +9800 | +8100 | 1.22% | +47.6% | — |
| DET–BAL | +6900 | +7000 | +8300 | 1.19% | -16.7% | — |
| LAR–CIN | +6400 | +9200 | +8300 | 1.19% | -22.6% | — |
| CHI–CIN | +14200 | +10700 | +8500 | 1.16% | +66.3% | — |
| SEA–NE | +9000 | +7500 | +8900 | 1.11% | +1.1% | — |
| LAR–NE | +6400 | +7200 | +9500 | 1.04% | -32.3% | — |
| CHI–NE | +14200 | +8400 | +9800 | 1.01% | +44.4% | — |
| DAL–BUF | +9800 | +8900 | +9800 | 1.01% | +0.0% | — |
| GB–BUF | +15100 | +7900 | +9800 | 1.01% | +53.5% | $6210 |
| SF–PIT | +22300 | +18500 | +12600 | 0.79% | +76.4% | — |
| SEA–HOU | +16000 | +13500 | +14100 | 0.70% | +13.4% | — |
| LAR–HOU | +11400 | +13000 | +15100 | 0.66% | -24.3% | — |
| CHI–HOU | +25200 | +15200 | +15500 | 0.64% | +62.2% | — |
| ATL–BUF | +18800 | +21700 | +16000 | 0.62% | +17.4% | — |
| CAR–BUF | +21400 | +10800 | +16000 | 0.62% | +33.5% | — |
| DAL–BAL | +10100 | +12200 | +16700 | 0.60% | -39.3% | — |
| GB–BAL | +15500 | +10900 | +16700 | 0.60% | -7.1% | $2904 |
| NYG–BUF | +35000 | +26500 | +21700 | 0.46% | +61.0% | — |
| SEA–PIT | +35600 | +40700 | +25400 | 0.39% | +40.0% | — |
| ATL–BAL | +19300 | +29800 | +27100 | 0.37% | -28.7% | — |
| CAR–BAL | +22000 | +14800 | +27100 | 0.37% | -18.8% | — |
| LAR–PIT | +25400 | +39400 | +27100 | 0.37% | -6.2% | — |
| CHI–PIT | +56000 | +45800 | +27900 | 0.36% | +100.4% | — |
| SF–CLE | +55300 | +36700 | +30200 | 0.33% | +82.8% | — |
| SF–LV | +17900 | +22100 | +30200 | 0.33% | -40.6% | — |
| TB–BUF | +42400 | +38300 | +31700 | 0.31% | +33.6% | — |
| NYG–BAL | +36000 | +36300 | +36700 | 0.27% | -1.9% | — |
| SF–IND | +22300 | +29400 | +47100 | 0.21% | -52.5% | — |
| WAS–BUF | +39800 | +36000 | +47800 | 0.21% | -16.7% | — |
| TB–BAL | +43600 | +52500 | +53500 | 0.19% | -18.5% | — |
| NO–BUF | +52900 | +47800 | +59700 | 0.17% | -11.4% | — |
| SEA–CLE | +88100 | +80700 | +60600 | 0.16% | +45.3% | — |
| SEA–LV | +28600 | +48700 | +60600 | 0.16% | -52.7% | — |
| LAR–CLE | +62900 | +78100 | +64700 | 0.15% | -2.8% | — |
| LAR–LV | +20400 | +47100 | +64700 | 0.15% | -68.4% | — |
| CHI–CLE | +138500 | +90800 | +66700 | 0.15% | +107.5% | — |
| CHI–LV | +45000 | +54800 | +66700 | 0.15% | -32.5% | — |
| WAS–BAL | +40900 | +49300 | +80700 | 0.12% | -49.3% | — |
| SEA–IND | +35600 | +64700 | +94400 | 0.11% | -62.2% | — |
| LAR–IND | +25400 | +62600 | +100700 | 0.10% | -74.7% | — |
| NO–BAL | +54400 | +65500 | +100700 | 0.10% | -45.9% | — |
| CHI–IND | +56000 | +72800 | +103800 | 0.10% | -46.0% | — |

*10/21 exacta board is identical to 10/20 (see section 0).

## Appendix B. Ticket list (from ledger, as of 10/22)

| Outcome | Ticket | Accepted | Stake | Price | To win | Funding |
|---|---|---|---|---|---|---|
| SB winner: GB | 994610591 | 2026-09-09 | $40.00 | +2500 | $1000.00 | cash |
| SB winner: GB | 1002306799 | 2026-10-04 | $20.00 | +6600 | $1320.00 | cash |
| SB winner: GB | 1006468476 | 2026-10-18 | $9.12 | +6600 | $601.92 | promo_cash_free_money |
| SB winner: BUF | 994540980 | 2026-09-09 | $50.00 | +1000 | $500.00 | cash |
| SB winner: BUF | 996987591 | 2026-09-17 | $9.09 | +950 | $86.36 | cash |
| SB exacta GB–BUF | 994540980 | 2026-09-09 | $45.00 | +8300 | $3735.00 | cash |
| SB exacta GB–BUF | 1000995399 | 2026-09-30 | $15.00 | +16100 | $2415.00 | cash |
| SB exacta GB–PIT | 994658662 | 2026-09-09 | $6.00 | +53200 | $3192.00 | cash |
| SB exacta GB–PIT | 1000995587 | 2026-09-30 | $1.00 | +147500 | $1475.00 | cash |
| SB exacta GB–KC | 994658662 | 2026-09-09 | $11.00 | +10300 | $1133.00 | cash |
| SB exacta GB–KC | 1000995658 | 2026-09-30 | $1.00 | +23300 | $233.00 | cash |
| SB exacta GB–KC | 1000995399 | 2026-09-30 | $8.00 | +23300 | $1864.00 | cash |
| SB exacta GB–KC | 1005659723 | 2026-10-15 | $7.00 | +15800 | $1106.00 | cash |
| SB exacta GB–BAL | 994658662 | 2026-09-09 | $12.00 | +10300 | $1236.00 | cash |
| SB exacta GB–BAL | 1000995399 | 2026-09-30 | $8.00 | +20600 | $1648.00 | cash |
| SB exacta GB–DEN | 1000995399 | 2026-09-30 | $5.00 | +39500 | $1975.00 | cash |
| SB exacta GB–CIN | 994658662 | 2026-09-09 | $8.00 | +14200 | $1136.00 | cash |
| SB exacta GB–CIN | 1000995399 | 2026-09-30 | $2.00 | +32300 | $646.00 | cash |
| SB exacta CHI–KC | 1003471850 | 2026-10-08 | $20.00 | +5500 | $1100.00 | cash |
| SB exacta CHI–BUF | 1003471850 | 2026-10-08 | $20.00 | +5400 | $1080.00 | cash |
| SB exacta SEA–BUF | 994659710 | 2026-09-09 | $7.42 | +5100 | $378.42 | cash |
| SB exacta SEA–BUF | 1005664263 | 2026-10-15 | $17.58 | +3500 | $615.30 | cash |
| SB exacta SF–BUF | 1005664263 | 2026-10-15 | $38.54 | +2200 | $847.88 | free_money |
| SB exacta SEA–KC | 1007917596 | 2026-10-22 | $10.00 | +4300 | $430.00 | cash |
| SB exacta LAR–KC | 1007917596 | 2026-10-22 | $10.00 | +4100 | $410.00 | cash |
| SB exacta DET–BUF | 994659710 | 2026-09-09 | $5.00 | +7700 | $385.00 | cash |
| SB exacta LAR–BUF | 1007917596 | 2026-10-22 | $10.00 | +3500 | $350.00 | cash |
| SB exacta PHI–BUF | 994659710 | 2026-09-09 | $5.00 | +6700 | $335.00 | cash |
| BUF reg-season wins O10.5 | 995676044 | 2026-09-13 | $20.00 | -135 | $14.81 | cash |
| GB make playoffs — Yes | 995676044 | 2026-09-13 | $20.00 | -120 | $16.67 | cash |
