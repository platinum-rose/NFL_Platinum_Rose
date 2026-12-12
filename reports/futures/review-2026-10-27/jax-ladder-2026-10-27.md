# JAX futures ladder — draft, prices BEO 10/27 14:56 PT

Analysis only. Nothing placed and the ledger is untouched. Prices are about 6 hours old when written; recheck every rung before betting. Stakes are illustrative and sized to fit the ledger caps. They are not advice.

## Inputs
- JAX 4-2 (W CLE, L @DEN, W NE, W @CIN, W PHI, L HOU; bye Wk 7), from `public/schedule.json`. 11 games left: IND, @BAL, @TEN, @NYG, TEN, @CHI, PIT, @HOU, @DAL, WAS, @IND.
- Sharp remaining-opponent efficiency: JAX #1 easiest, set well apart from #2 on the chart. Rival HOU is #3 and already beat JAX; the rematch is Wk 15.
- Cap room: $500 primary cap − $393.09 futures cash = $106.91, plus the $9.09 futures-only BEO promo credit (logged 10/23). Ledger as of 10/22.

## Every JAX price on the board (BEO 10/27 14:56 PT)
| Market | Price | Implied | Per $20 payout | Note |
|---|---|---|---|---|
| Make playoffs — Yes | −800 | 88.9% | $22.50 | |
| AFC South | −350 | 77.8% | $25.71 | HOU +400 |
| Over 11.5 wins (needs 8-3) | +110 | 47.6% | $42.00 | Was −140 at the same line on 10/13 |
| AFC 1 seed | +600 | 14.3% | $140 | Not in the normalized import (seeding is dropped by design); raw file only |
| AFC champion | +600 | 14.3% | $140 | Unchanged since 10/13 |
| Super Bowl | +1400 | 6.7% | $300 | |
| Exacta vs SF / SEA / LAR / CHI / MIN / DET | +2500 / +5100 / +5500 / +5600 / +5800 / +7200 | 3.8% / 1.9% / 1.8% / 1.7% / 1.7% / 1.4% | $520 … $1,460 | All 14 JAX exactas currently pay you $0 |

**Row check:** the 14 JAX exactas sum to 15.3% implied, against 14.3% for the AFC ticket. The AFC ticket is the cheaper way to cover every JAX matchup at once; exactas only make sense for specific opponents.

**Parlay check:** JAX AFC × SF NFC at BEO's own prices = (1+6.00)×(1+2.90)−1 → **+2630**, vs the SF–JAX exacta at +2500. That's only useful if BEO accepts futures parlays, which I haven't verified.

## Proposed ladder (cash $80 + $9.09 promo = $89.09)
| Rung | Bet | Stake | Price | Payout | What it rewards |
|---|---|---|---|---|---|
| 1 Base | Over 11.5 wins | $30 | +110 | $63.00 | Easy schedule converting to wins (the most direct schedule bet) |
| 2 | AFC 1 seed | $20 | +600 | $140.00 | Regular-season seeding, where schedule matters most |
| 3 | AFC champion | $20 | +600 | $140.00 | Playoff run; covers the whole JAX row of SB matchups |
| 4 Top | Super Bowl | $10 | +1400 | $150.00 | Leverage |
| Promo | SF–JAX exacta ($9.09 futures credit) | $9.09 | +2500 | $236.34 | Largest single JAX gap (and #2 overall) |

Leaves $26.91 of cap room for later hedges, per the strategy of leaving gaps.

## Ladder P&L by scenario (ladder only; stake $89.09)
| Scenario | Rungs that pay | Payout | Net |
|---|---|---|---|
| ≤11 wins, no 1 seed, no AFC title | none | $0 | −$89.09 |
| 12+ wins, not 1 seed, out before SB | 1 | $63.00 | −$26.09 |
| 12+ wins + 1 seed, out before SB | 1, 2 | $203.00 | +$113.91 |
| 1 seed + AFC champ, lose SB (opp ≠ SF) | 1, 2, 3 | $343.00 | +$253.91 |
| same, opp = SF | 1, 2, 3, promo | $579.34 | +$490.25 |
| 1 seed + win SB (opp ≠ SF / = SF) | 1–4 (+promo) | $493.00 / $729.34 | +$403.91 / +$640.25 |
| Wild-card path: ≤11 wins, AFC champ, lose SB (opp ≠ SF / = SF) | 3 (+promo) | $140.00 / $376.34 | +$50.91 / +$287.25 |

**Why it fits the book:** if JAX wins the AFC today, every exacta and the BUF SB ticket you hold is dead. The only live payout is the GB SB ticket ($2,991), and only if GB is the opponent and wins. Rungs 3–4 are the first money you'd have in that world.

## Rungs deliberately left out
- Make playoffs −800 and AFC South −350: they pay $22.50 and $25.71 per $20, which is expensive insurance on outcomes the market already prices at 78–89%, and HOU (schedule #3) splits the division.
- Remaining JAX exactas: leave for later. Once the NFC picture sharpens, a targeted exacta or a conference parlay is a better hedge than buying the row now.

## Timing
JAX hosts IND (schedule #8, playoffs +1400) on Sun 11/1, then plays @BAL (#32) on 11/6. A win Sunday will probably shorten rungs 2–3. That's the case for acting before Sunday if you want this position, and the risk is that @BAL is the next test.
