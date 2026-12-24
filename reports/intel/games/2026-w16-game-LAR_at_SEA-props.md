# LAR @ SEA: Week 16 game synthesis, pass `props`

- As of: Wed 2026-12-23 (generated 2026-12-24T00:47:39Z)
- Kickoff: Fri 12/25 5:15 PM PT, Lumen Field. Inactives about 3:45 PM PT Friday.
- Packet built: 2026-12-24T00:37:52Z (`scratch/w16-game-synthesis-queue-props.json`). roster_vet: **MISSING**; every player below is active on the ESPN roster file (12/24 00:35Z).

## Recommendation box
All prices are Bookmaker, captured 12/23 1:23 PM PT (`data/generated/props/bookmaker-live-2026-12-23-rams-at-seahawks.json`), **before Adams was ruled out**. Recapture before using any of them. "Prob" is my raw read, shrunk halfway to the no-vig price, against that no-vig price. The raw reads are judgment built on simple usage models, not a calibrated prop model.

| Player | Market | Pick | Price | Prob | Basis | Status | Edge (pts) | Parlay leg |
|---|---|---|---|---|---|---|---|---|
| Matthew Stafford | pass yds | **U203.5** | -108 | 61% → 55.5% vs 50.0% | matchup | **PLAY** | +5.5 | y |
| Blake Corum | rush yds | **U77.5** | -111 | 59% → 54.8% vs 50.7% | matchup | **PLAY** | +4.2 | y |
| Cooper Kupp | receptions | **U2.5** | -129 | 60% → 57.1% vs 54.2% | usage | **LEAN** | +2.9 | y (core four) |
| Matthew Stafford | pass TDs | **U1.5** | -230 | 74% → 70.5% vs 67.1% | matchup | **LEAN** | +3.5 | y (core four) |
| Sam Darnold | pass yds | **U223.5** | -108 | 57% → 53.5% vs 50.0% | matchup | **LEAN** | +3.5 | n |
| Rashid Shaheed | receptions | **U1.5** | +108 | 53% → 49.7% vs 46.3% | usage | **LEAN** | +3.3 | y (core four) |
| Matthew Stafford | completions | **U19.5** | -114 | 57% → 54.2% vs 51.3% | matchup | **LEAN** | +2.8 | n |

**Passed:** Smith-Njigba yards 95.5 (over it in 10 of 14 games, but LAR has allowed one 100-yard receiver), Smith-Njigba 6.5 catches, Barner 2.5 catches, both Kyren Williams lines, Corum 17.5 carries. No edge near 4 points. No QB interception or tackle props were captured.

**If you only take one:** Stafford under 203.5. Corum's edge clears the bar by 0.2 points and disappears at DraftKings' lower number.

**Rushing rungs for the card stage (Corum, Overs only):** 78+ -114, one notch down 68+ -185, then 58+ -321. These run against my Under.

## Anytime TD candidates (for the 7-leg)
No Bookmaker or BetOnline player-TD price was captured. DraftKings Predictions (2:20 PM PT) and Kalshi with fee (2:30 PM PT) are **reference only**, so these are candidates, not picks.

| Player | DKP | Kalshi | My est. | Why |
|---|---|---|---|---|
| Jaxon Smith-Njigba | +100 | -107 | 50% | scored in 10 of 14 games; 15 receiving TDs |
| Emanuel Wilson | -108 | +101 | 46% | likely lead back; scored in 3 of 4 games as the lead in W4-7. Void this view if Charbonnet plays |
| Blake Corum | +104 | +114 | 44% | scored in 8 of 14; 15 carries inside the 10 since W10 |
| AJ Barner | +203 | +189 | 26% | 4 TDs from short runs, but scored in only 3 of 14 games |
| Cooper Kupp | +355 | +398 | 25% | scored in 6 of 14, 5 of the last 7; 3 targets inside the 10 since W10 |
| Kyren Williams | +300 | +280 | 23% | 8 of 14 on the season, but under 10 touches in three straight |
| Konata Mumpfield | +355 | +331 | 21% | top wideout by snaps (85%+); 2 TDs |

Kupp is the one price that looks long against his scoring rate, but he sits above the +350 cash cutoff at both references. Ignore the DKP Davante Adams rows; he is out.

## First TD candidates (8a, promo only)

| Player | DKP | Kalshi | My est. |
|---|---|---|---|
| Jaxon Smith-Njigba | +456 | +490 | 15% |
| Blake Corum | +488 | +625 | 13% |
| Emanuel Wilson | +567 | +574 | 13% |
| AJ Barner | +900 | +841 | 8% |
| Kyren Williams | +900 | +1241 | 7% |
| Cooper Kupp | +1150 | +1775 | 6% |
| Konata Mumpfield | +1567 | +1464 | 5% |
| Colby Parkinson | +1567 | +1464 | 5% |

These are ordered by my estimate. None is an edge against the reference prices.

## Game script
Two slow, run-heavy offenses with the lowest dropback rates in the league since Week 10 [Source: Sharp Football, 12/22]. The most likely script is Seattle ahead by a score. That helps the Corum Under and hurts the Stafford Under, so the two PLAYs partly hedge each other. Wind of 17 km/h with 36 km/h gusts is a small help to the passing Unders [Source: 2026-w16-weather-venue.json].

## Availability that moves these props
- **Charbonnet** (concussion) missed both practices and is trending out [Source: Yahoo Sports, 12/23]. **If out:** Wilson leads, and Joe Mixon (practice squad) could be elevated; Macdonald said "There are chances" [Source: Heavy, 12/21]. No Wilson yardage line was captured. **If in:** drop Wilson from both TD lists.
- **Garrett** (knee) Questionable; I assume he plays limited snaps. **If out:** drop the Darnold Under and lean toward Smith-Njigba's Overs.
- **Nelson** (knee) limited. **If out:** the Darnold Under gets stronger.
- **Jobe** (knee) trending out. **If out:** Trevon Diggs likely plays outside, which trims the Stafford Under by about 2 points of probability and takes it close to a LEAN.
- **Adams** out is confirmed and supports both Stafford Unders.

## Matchup notes
- Statyx (written before Adams was ruled out): Smith-Njigba gains 4.75 yards per route against zone and 3.05 against man; LAR has allowed 9.00 yards per attempt in Cover 6 and 5.77 in Cover 4. That is why I pass on his Under.
- Corum has 57 carries to Kyren Williams' 16 over three games. His volume is not the doubt; yards per carry is.

## Experts
- **Corum rushing yards is split.** Under 75.5: Zachary Cohen (VSiN). Over 75.5: Tara Roberts (BettingPros, pending Andy's review), who cites 93+ yards in every game since Week 10. Bookmaker's 77.5 is two yards better for the Under than either quote.
- Kupp anytime TD +425: Gilles Gallant (Action Network, context only).
- The packet's Ian Undery "over 1.5 passing TDs and 249.5 yards" is **not this game**. The article is about Caleb Williams in GB@CHI.

## Counter-case
- **Matthew Stafford pass yds Under 203.5:** If the Rams trail he throws more: 236 yards on 34 attempts at SF. Jobe out weakens the outside corner spot.
- **Blake Corum rush yds Under 77.5:** He has 93 or more in five straight games, including KC (107) and SF (93), and Quessenberry's first start produced 149. Edge clears the 4-point bar by 0.2.
- **Cooper Kupp receptions Under 2.5:** Six catches on seven targets last week, against his former team, and more throws are likely if the Rams stop the run.
- **Matthew Stafford pass TDs Under 1.5:** Two TDs last week, and 22 on the season.
- **Sam Darnold pass yds Under 223.5:** 9.2 yards per attempt since Week 12; the Rams defend the run well and Charbonnet may sit, which means more throws. Garrett out would hurt this Under.
- **Rashid Shaheed receptions Under 1.5:** He caught two in two of the last four and plays about 60% of snaps. LAR is without CB Jaylen Watson.
- **Matthew Stafford completions Under 19.5:** Short passing: 24 of 28 last week, 69% completions since Week 12.

## Ambiguity / missing data
BetOnline has no player props for this game. Seattle's backfield split is unknown until Thursday. Rams edge Byron Young's (thigh) Wednesday status was not found.

## Pre-kickoff delta checklist
1. Recapture Bookmaker. Stafford at 199.5 or lower is a LEAN; Corum at 76.5 or lower is a LEAN.
2. Thursday designations: Charbonnet, Garrett, Nelson, Jobe.
3. Get an executable anytime-TD board before building the 7-leg.
4. Friday wind: 25+ km/h strengthens the passing Unders.

## Gate notes
roster_vet missing. BetOnline prop board has 0 rows. TD prices are reference only. Bookmaker props predate the Adams ruling. Final designations are not out.
