# HOU @ PHI: Week 16 game synthesis, pass PROPS

As of Wed 12/23 16:46 PT · Kickoff Thu 12/24 17:15 PT · packet built 2026-12-24T00:37:49.372153+00:00 · roster_vet: MISSING (players checked by hand in the ESPN roster file, 2026-12-24T00:35Z) · proposals only, no stakes

## 1. Recommendation box
**No prop clears the 4-point PLAY gate. Six LEANs.** All prices: Bookmaker, captured 12/23 1:22 PM PT, after the Barkley news.

| Player | Market | Price | No-vig | My raw / shrunk | Edge | Basis | Status | Core four | Parlay leg OK |
|---|---|---|---|---|---|---|---|---|---|
| Woody Marks | receptions Under 2.5 | -144 | 56.7% | 64% / 60.4% | +3.6 | usage | LEAN | yes | yes |
| Woody Marks | carries Over 11.5 | +109 | 46.0% | 53.5% / 49.8% | +3.7 | usage | LEAN | no | no |
| Tanner McKee | passing TDs Over 0.5 | -137 | 55.6% | 61% / 58.3% | +2.7 | usage | LEAN | yes | yes |
| C.J. Stroud | passing yards Under 219.5 | -108 | 50.0% | 54% / 52.0% | +2.0 | matchup | LEAN | no | no |
| C.J. Stroud | passing TDs Over 1.5 | +125 | 42.8% | 46% / 44.4% | +1.6 | usage | LEAN | yes | no |
| Dallas Goedert | receptions Over 3.5 | +114 | 44.9% | 48% / 46.5% | +1.5 | usage | LEAN | yes | no |

My probabilities are hand estimates from usage and base rates, not simulator output. Edge is the shrunk number minus no-vig. Stroud TDs, Stroud yards and Goedert are at or near break-even at the posted price.

**The one to watch: Marks Over 11.5 carries +109.** It becomes a PLAY if Houston does not sign Jawhar Jordan before the game (see section 3).

**Touchdown candidates.** No sportsbook touchdown row was captured. Prices below are DraftKings Predictions, 12/23 2:20 PM PT, **reference only and not bettable as shown**. Status LEAN with no measured edge.

| Type | Player | Reference price | Contract |
|---|---|---|---|
| Anytime | Nico Collins | +178 | 36% |
| Anytime | Tank Bigsby | +178 | 36% |
| Anytime | Woody Marks | +194 | 34% |
| Anytime | DeVonta Smith | +270 | 27% |
| First | Nico Collins | +669 | 13% |
| First | Woody Marks | +733 | 12% |
| First | Tank Bigsby | +900 | 10% |
| First | DeVonta Smith | +1011 | 9% |

First pick for a 7-leg anytime ticket: Nico Collins, then Tank Bigsby. First pick for first TD: Collins. First TD is promo-only; anytime TD is cash-eligible only under +350, and all four are.

## 2. Game script
Houston leads by one score in rain and wind, and runs more than its last two games allowed. Philadelphia trails, throws short to DeVonta Smith, Lemon and the tight ends, and leans on Bigsby early. That favors Marks carries over Marks catches, and trims Stroud's yardage. A close or trailing game flips it: Stroud threw 50 and 45 times in the last two losses. [Source: data/nflverse/2026 play_by_play]

## 3. Availability
- **Jordan is the swing.** He used his third and final practice-squad elevation in Week 15 and [reverted to the practice squad](https://www.cbssports.com/nfl/players/3121704/jawhar-jordan) on Monday. The ESPN roster file still listed him there at 4:35 PM PT Wednesday. He can only play if Houston signs him to the 53. I found no report of a signing.
- **If Jordan is not signed:** Marks had 19, 18 and 12 carries in the three games without Montgomery and Jordan. Over 11.5 becomes a PLAY; drop Marks Under 2.5 catches.
- **If Jordan is signed:** they split 13-12 and 4-5. The Over is a coin flip and falls to PASS below +109.
- I assumed about a 15% chance that he is not signed. That is a judgment, and the edge is sensitive to it.
- **Tank Dell questionable:** no prop offered. If out, Hutchinson and Harrison gain targets.
- **PHI:** Barkley, Milton, Shipley and Cooper are out. Goedert and Smith carry no designation. [Source: qb_operator_notes]

## 4. Market
- BetOnline has no rows for this game, and it pulled Philadelphia player props after the Barkley news, so there is no second sportsbook to compare. Bookmaker had none for Bigsby, Smith, Lemon or Stowers either, so no pick on them.
- Kalshi (12/23 2:30 PM PT, reference only) is close to Bookmaker: Marks 12+ carries 47-48 cents, Marks 3+ catches 42-44, McKee 1+ TD pass 55-57, Stroud 2+ TD passes 41-42, Goedert 4+ catches 42-44. Kalshi supports the no-vig prices, not my edges.
- Rushing-yard milestone for tickets: Marks 37+ is -111; one notch lower, **27+ is -240**.
- Bookmaker's interception row for Stroud was marked unavailable. He has a pick in six of his last seven games, so check it if it reopens.

## 5. Quantitative notes
- **Marks catches:** two or fewer in 8 of 13 games. Last two: three each on five targets.
- **McKee TD:** he threw one in two of his three starts. Houston allowed at least one in 9 of 14 games.
- **Stroud yards:** Philadelphia allows 0.163 EPA per dropback, which argues against the Under; the script and weather argue for it.
- **Stroud TDs:** Houston's scoring is unusually pass-heavy (27 passing, 6 rushing). Regression to the ground is likely in this weather.
- **Hutchinson catches Over 2.5 (-155): PASS.** He has cleared it in 11 of 14 games and works the slot, but at lower volume I get about 60% against a 60.8% break-even.
- **Harrison and Collins catches: PASS.** Both within two points of the no-vig price.

## 6. Expert agreement
- **With:** Zachary Cohen (VSiN), Stroud Under 225.5, a lean, written before the Barkley news.
- **Against:** Scott Bogman (BettingPros, pending Andy's review), Stroud Over 33.5 attempts. Bookmaker has no attempts row.
- **Alt rungs:** Cody Brown's algorithm likes Collins 40+ and Stroud 175+, at heavy prices with no book named.
- **Context only (Action Network feed):** Kyle Murray on Marks Under 9.5 longest catch; samuelsfarley on McKee Under 0.5 TD at +150, Harrison Over 2.5 catches and Stowers Over 1.5 catches; Neiffer and Gallant on a Harrison touchdown.

## 7. Counter-case per pick
- **Marks Under 2.5 catches:** two straight games with three catches, and no trusted third-down back behind him.
- **Marks Over carries:** a Jordan signing or an early deficit.
- **McKee Over 0.5 TD:** 13.5 implied points, rain, and a defense with 144 pressures.
- **Stroud Under yards:** he has cleared 219.5 in four straight against thinner volume lines.
- **Stroud Over TDs:** three straight games with one, and it conflicts with the Under.
- **Goedert Over:** snap limits and Stowers.

Correlation: the Under 35.5 fights both TD Overs. Marks catches and Marks carries pull apart if Jordan is not signed. Do not pair those.

## 8. Ambiguity and missing data
- No BetOnline board, no roster vet, no sportsbook TD prices.
- Bookmaker props are about three hours old and may have moved.
- DraftKings Predictions still lists Marlin Klein, who is out.
- The base rates are team totals, so they include backup and trick-play throws.

## 9. Pre-kickoff delta checklist
1. Houston transactions: is Jordan on the 53? Then inactives at 3:45 PM PT.
2. Dell, Jones, Ringo and Carter status.
3. Reprice every Philadelphia prop.
4. Wind under 15 km/h: Stroud Under becomes PASS.
5. Capture sportsbook TD prices before using any TD candidate.

## 10. Gate notes
- roster_vet missing and BetOnline board missing: markets held at LEAN.
- Every priced prop matches a captured Bookmaker row.
- No gate stopped the run.
