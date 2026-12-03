# Week 12 futures portfolio review (Wed 12/2, ~9:50 PM PT)

Research only; nothing placed. Ledger: `data/futures-imports/andy-portfolio-ledger-2026.json` (last entry 11/19: CHI/JAX exacta). Prices: BetOnline futures board 12/1 10:00 AM PT, vig removed (`data/futures-imports/betonline-2026-12-01.json`, converted from `data/generated/futures/betonline-futures-2026-12-01_1000.json`). Matrix: `reports/bets/futures_matrix_w12.py` -> `futures-matrix-w12-2026-12-02.json`. Records from nflverse games 12/2; team strength from the W12 matchup post-mortem season ratings.

## Where the portfolio stands
- **$474.71 staked** (unchanged since 11/19): BUF SB (2 tickets, $59.09), GB SB (3 tickets, $69.12), 27 Super Bowl matchup tickets, plus BUF Over 10.5 wins and GB playoffs Yes.
- **Expected value at today's prices: +$17.59** (W10 +$186, W11 +$47.93). Pays something in 33.7% of Super Bowls (W11 30.1%).
- **Why EV fell:** Green Bay. GB went 6-3 -> 6-5 (lost W11, lost 13-26 at LAR in W12); its NFC price is now +5000 (1.8% to reach the SB). The GB branch is still the best cell if it happens (+$4,885), but it is now nearly dead weight.
- **Side bets:** BUF is 10-1, so Over 10.5 needs 1 win in 6 games: effectively won. GB playoffs Yes ($20 at -120) is now about 25% (BEO Yes +275): likely a loss.
- **Available:** $17.39 BUF-only credit (from the 11/7 free-bet win). Nothing else.

## Branch view (given the team reaches the Super Bowl)
| Team | Record | Reach SB (BEO, no vig) | Our rating rank | Expected net if it gets there | Chance that SB loses money |
|---|---|---:|---:|---:|---:|
| San Francisco | 10-1 | 33.8% | 2 | -$113 | 69% |
| **Buffalo** | 10-1 | 31.0% | 1 | **+$687** | 18% |
| Chicago | 9-2 | 17.7% | 9 | +$292 | 36% |
| **Jacksonville** | 8-3 | 16.9% | **3** | **-$272** | 80% |
| Kansas City | 8-3 | 16.2% | - | -$87 | 80% |
| Cincinnati | 8-3 | 16.2% | - | -$335 | 91% |
| LA Rams | 7-4 | 10.9% | 4 | -$200 | 85% |
| Denver | 8-3 | 10.3% | 11 | -$399 | 98% |
| Minnesota | 8-3 | 8.8% | 12 | -$366 | 83% |
| Detroit | 8-3 | 8.8% | - | -$227 | 80% |
| Seattle | 6-5 | 7.1% | 8 | +$401 | 53% |
| Green Bay | 6-5 | 1.8% | - | +$4,885 | 3% |

Most likely Super Bowls: BUF-SF (10.5% combined; +$412 if SF wins, +$1,057 if BUF wins). The biggest losing cells are SF beating JAX, CIN or KC (-$474.71 each, 3.2-3.7% apiece).

**Where our numbers disagree with the market:**
- **JAX:** our #3 team (net +11.9) but only 7.5% to win the SB at BEO (+1100), and the portfolio's worst likely hole. This is the same gap the W10 review flagged.
- **CHI:** priced as the NFC #2 (9.0% SB) but rated 9th (run D rk 28). The portfolio is long CHI (+$292), so the overpricing works against us.
- **LAR:** rated 4th, with the best last-4 net (+20.1) and the #1 defense. But **Nacua and Adams both went on IR in the 12/2 roster pull**, so the rating overstates them going forward. No case for an add.

## Options (no action without Andy's OK)
At market prices each $20 add costs about $1.30-2.80 of EV, so adds only make sense where our numbers disagree with the market.
1. **JAX Super Bowl $20 @ +1100 (BEO)**: moves the JAX branch from -$272 to -$190 at an EV cost of $2.74 vs market. Our ratings say the market underprices JAX. **Recommended if you want one add.**
2. **SF/JAX matchup** if anyone posts it: fair **+1653**; worth it only at or above that. It patches the two worst likely cells at once.
3. **$17.39 BUF credit: hold.** BUF is already the best branch (+$687), and BUF at +450 is a worse price than both existing tickets (+1000, +950). Use it only if the BUF price drifts back out (e.g. after a loss) or once the bracket is set.
4. **GB: do nothing.** A GB SB at +8000 or a playoffs-Yes hedge costs more than it saves.

## Open parlays (hedge resource)
Six tickets with 11 open slots, $162.50 risked, $3,327 potential (expire ~March 2027). They are still the main hedge resource for the SF-vs-AFC cells. Fill decisions belong at the conference round.

## Data gaps
- Ledger last updated 11/19. If any futures were placed after that, the numbers above miss them.
- Super Bowl matchup ("exacta") prices aren't on the BEO board scrape; fair prices only.
- The SB-winner split between two finalists is derived from their outright prices (same method as W10/W11).

## Addendum Thu 12/3 8:00 AM PT: Kalshi Super Bowl matchup market (KXNFLMATCHUP-27SB)
Snapshot: `data/futures-imports/kalshi/kxnflmatchup-27sb-2026-12-03-0800.json` (public API, 256 matchups, whole-cent ticks). Fair = BEO 12/1 no-vig AFC x NFC.
| Matchup | Fair | Fair price | Bid / Ask | At 5c | At the 6c ask |
|---|---:|---:|---|---|---|
| JAX/SF | 5.71% | +1653 | 5c / 6c | +1900, **+14% EV** | +1567, -11% (fee incl.) |
| CIN/SF | 5.46% | +1732 | 5c / 6c | +1900, **+9% EV** | -15% |
| KC/SF | 5.46% | +1732 | 7c / 8c | n/a | -36% |
| DEN/SF | 3.49% | +2765 | 3c / 4c | n/a | -18% |
- **Proposal: resting limit BUY Yes at 5c, $20 each (400 contracts) on JAX/SF and CIN/SF.** Don't lift the 6c ask. If both fill: portfolio EV +$17.59 -> +$22.24; SF branch -$113 -> -$21; JAX -$272 -> -$177; CIN -$335 -> -$239. JAX/SF alone: EV +$20.41, JAX branch -$157. Our ratings rate JAX above the market, which makes JAX/SF the stronger of the two.
- Book depth at 5c: JAX/SF ~2.9k contracts and CIN/SF ~14.7k already bid ahead of us, so fills need the price to come to us (a SF or JAX/CIN wobble).
- The 1c longshots that screen +EV (JAX/SEA, KC/SEA, CIN/SEA, DEN/LAR) are tick-size noise on BEO tail prices; skip them.
- Andy places on Kalshi; nothing entered by Claude. Log any fill in the ledger (market superbowl_matchup, book kalshi).
