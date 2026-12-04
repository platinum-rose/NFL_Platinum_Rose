# M4 step 1 — SB-matchup (exacta) gaps and SF-wins-NFC exposure (2026-12-04 PM PT). Analysis only, nothing placed.
Source: scripts/m4_bracket.py -> m4/bracket-sim.json. 40,400 M2 seasons (pre-W13 Sunday) + a seeded playoff bracket
(1 bye; WC 2v7/3v6/4v5; reseed; higher seed hosts; SB neutral), power ratings/HFA from m2/game-probs.json.
Portfolio = ledger SB-winner + SB-matchup tickets incl. Kalshi DET (stake $554.89, promo stakes counted). Excludes BUF O10.5,
GB make-playoffs Yes, and the open-spot parlays (no fills).

## Headline
- EV +$18; P(profit) 42%. In 46.8% of worlds Andy loses the full $554.89 whoever wins the SB (no ticket on the pairing).
- Model NFC champ: SF 44.4%, DET 15.1, CHI 11.0, MIN 6.9, LAR 6.0, CAR 5.7, NYG 5.0, SEA 3.2, GB 1.6.
  CHECK vs market before acting: 44% SF is the model's view (Purdy limited 12/3; W13 ADJ -3.0 held).
- SF wins NFC: EV -$140, P(profit) 34%. SF misses: EV +$144.

## Biggest uncovered pairings (fair price = 1/p)
| pairing | P | net now | fair exacta price |
|---|---|---|---|
| SF-KC | 11.2% | -554.89 either winner | ~+795 |
| SF-JAX | 9.8% | -554.89 | ~+920 |
| SF-CIN | 5.6% | -554.89 | ~+1690 |
| MIN-KC / CAR-KC / CHI-CIN / MIN-JAX / CAR-JAX / LAR-JAX | 1.3-1.8% each | -554.89 | +5400 to +7800 |
Covered and fine: SF-BUF (+332/+977), DET-BUF, CHI-BUF/KC/JAX. DET-KC/JAX/CIN pay only if DET wins.

## DKP $400 — Andy's idea (12/4 2:43 PM): build exacta payouts on the favorites the portfolio lacks
- Fits the data: SF-KC + SF-JAX + SF-CIN = 26.5% of worlds, all currently total losses.
- Break-even sizing (each of those worlds nets ~$0): ~$79 SF-KC @+800, ~$70 SF-JAX @+900, ~$40 SF-CIN @+1700 (~$190 total).
- At fair prices this adds ~0 EV: it moves money from the already-paid worlds into the empty ones (raises P(profit)).
  Only buy at or longer than the fair prices above. Re-run m4_bracket.py after MNF before sizing.
- Alternative if DKP has no matchup markets: an "SF wins NFC" contract covers all three at once (also pays in SF-BUF).
- GB-miss hedge then stays with house money (legacy open spots #1/#2 + Kalshi bonus); keep the rest of DKP for January.
