# Exacta price check — Kalshi + Polymarket, 2026-12-04 ~4 PM PT (nothing placed)
Raw: m4/raw/kalshi-sboutcome-2026-12-04.json (512 KXNFLSBOUTCOME markets). Model = m4/bracket-sim.json.

## Kalshi KXNFLSBOUTCOME (ordered: "X beats Y"; pairing = both orders). Cents bid/ask (last)
| contract | bid/ask (last) | OI | model P | at the ask |
|---|---|---|---|---|
| SF beats KC | 3.2/8.2 (8.2) | 33.5k | 5.1% | too rich |
| KC beats SF | 2.5/9.7 (12.0) | 21.6k | 6.0% | too rich |
| SF beats JAX | 2.8/6.5 (8.0) | 15.1k | 4.8% | too rich |
| JAX beats SF | 0.1/3.1 (3.1) | 6.6k | 5.0% | ONLY +EV ask by model |
| SF beats CIN | 2.9/6.2 (6.4) | 19.3k | 3.1% | too rich |
| CIN beats SF | 0.1/3.1 (2.1) | 16.9k | 2.5% | slightly rich |
| SF beats BUF / BUF beats SF | 8.2/9.9, 8.0/9.8 | 62k/44k | (covered already) | - |
Model P(SF wins SB vs): KC 46%, JAX 49%, CIN 56% (power ratings, neutral).

## Conference winner (cents bid/ask)
- Kalshi NFC: SF 35/36, CHI 19/20, DET 9/10, MIN 8/10, SEA 6/7, GB 2/3. AFC: BUF 32/33, KC 16/17, JAX 15/16, CIN 15/16.
- Polymarket NFC: SF 35/37 (last 37), DET 7.7/8.8, MIN 7.7/8.4, SEA 6/8. Polymarket has NO Super Bowl matchup market (searched).
- Model vs market: SF 44.4 vs 35.5; CHI 11 vs 19.5; KC 25 vs 16.5; JAX 22 vs 15.5; CIN 13 vs 15.5; BUF 34 vs 32.5.
  Market-implied pairings: SF-KC ~5.9%, SF-JAX ~5.5%, SF-CIN ~5.5% (model 11.2 / 9.8 / 5.6). The holes are about half as big by the market.

## Read
- Lifting the asks costs ~18c (SF-KC), ~9.6c (SF-JAX), ~9.3c (SF-CIN) per pairing: above model fair on KC and CIN, at fair on JAX, and well above market.
- Spreads are 3-7c wide: post resting limit bids instead. Model-fair caps: SFKC <=5, KCSF <=6, SFJAC <=4.5, JACSF take 3.1, SFCIN <=3, CINSF <=2.5.
- Simplest cover: SF wins NFC at 36c (Kalshi) / 37c (Poly). Covers all three holes + SF-BUF; ~fair by market, +8c by model.
  $150 -> ~417 contracts: every SF-NFC world +$267, every other world -$150 (model EV ~+$35).
