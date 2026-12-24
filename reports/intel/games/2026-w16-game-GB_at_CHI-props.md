# GB@CHI: game synthesis, pass PROPS (2026 Week 16)

As of Wed 12/23 evening PT. Kickoff Fri 12/25 10:00 AM PT; inactives due 8:30 AM PT. Packet built 2026-12-24T00:37:52Z. roster_vet: missing; every player below is on the right team in the ESPN roster file (2026-12-24T00:35Z).

## Recommendation box

All rows are Bookmaker, captured 2026-12-23T21:22:59Z (1:22 PM PT Wed).

| # | Player / market | Line | Price | Status | Raw prob | Shrunk prob | No-vig | edge_prob | Core four | Leg OK |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Caleb Williams rush yds | Under 20.5 | +100 | **PLAY** | 62% | 55.1% | 48.2% | +6.9 | no | yes |
| 2 | Jordan Love rush yds | Under 4.5 | -108 | **PLAY** | 61% | 55.5% | 50.0% | +5.5 | no | yes |
| 3 | Kyle Monangai receptions | Under 1.5 | -196 | **PLAY** | 74% | 68.8% | 63.7% | +5.2 | yes | yes |
| 4 | Chris Brooks receptions | Over 1.5 | -122 | LEAN | 60% | 56.5% | 53.0% | +3.5 | yes | no |
| 5 | Savion Williams receptions | Over 2.5 | -195 | LEAN | 70% | 66.8% | 63.7% | +3.2 | yes | no |
| 6 | Caleb Williams pass TDs | Under 1.5 | +112 | LEAN | 51% | 48.2% | 45.4% | +2.8 | yes | no |
| 7 | Luther Burden receptions | Over 4.5 | -109 | LEAN | 53% | 51.6% | 50.2% | +1.4 | yes | no |
| 8 | Savion Williams rec yds | Over 29.5 | -142 | PASS | 60% | 58.2% | 56.5% | +1.8 | no | no |

Raw probabilities are my estimates from game logs and role, not simulator output.

**Anytime TD candidates (7e).** Prices are DraftKings Predictions, 2:20 PM PT, reference only. Bookmaker had no touchdown rows, so none can be marked a PLAY.

| Player | Price | Why |
|---|---|---|
| Josh Jacobs | -138 | All 7 backfield touches inside the 5 in his last four full games; needs to be active |
| Kyle Monangai | +156 | 4 rushing TDs in 5 games since returning; GB has allowed 15 to backs |
| Christian Watson | +127 | TD in four straight games, 11 on the season; needs the quad cleared |

**First TD candidates (8a, promo only):** Christian Watson +900 (scored first in GB Weeks 1, 3 and 5), Kyle Monangai +809 (first in CHI Weeks 4 and 15), Josh Jacobs +525.

## Why each one

**1. Caleb Williams Under 20.5 rushing yards.** He has stayed at 20 or fewer in 8 of 11 games, and in 8 of 9 since coming back in Week 6: 3, 18, 1, 16, 11, 15, -2, 20, 48. Seven of those nine games also included kneel-downs, which cost him yards. Play to 19.5 at even money.

**2. Jordan Love Under 4.5 rushing yards.** He has finished under in 9 of 14 games. The 47 yards against Miami last week is the outlier; he had 7 total over the three games before it. Play to -115.

**3. Kyle Monangai Under 1.5 receptions.** He has 9 catches in 9 games and has been at one or none in 7 of them, including all five since returning. Swift takes the passing downs, running a route on 57.1% of dropbacks to Monangai's 35.2%. Break-even at -196 is 66.2%. Play to -205.

**4. Chris Brooks Over 1.5 receptions.** Catches in his last four games: 4, 1, 3, 3. Volume reason: Kraft is on IR, Green Bay is an underdog, and wind favors short throws. Jacobs ran a season-high 52.8% of routes last week, which caps it. **If Jacobs is out, this moves to a PLAY at -130 or better.**

**5. Savion Williams Over 2.5 receptions.** 3 and 5 catches in two games since Kraft's injury, with target shares of 19.2% and 18.8%. The price already carries most of that.

**6. Caleb Williams Under 1.5 passing TDs.** Chicago has 24 rushing touchdowns to 20 passing, and Green Bay's weakness is run defense. He has still thrown two or more in 7 of 11 games, so this is a plus-money lean only.

**7. Luther Burden Over 4.5 receptions.** Leads Chicago with a 23.2% target share against two-high coverage, and Green Bay plays two-high on 63.5% of snaps. He has reached five catches in 7 of 14 games. Loveland's return would cut into it.

**8. Savion Williams Over 29.5 yards: price check.** Bogman (BettingPros, pending Andy's review) took it at -114, a 53.3% break-even. Bookmaker is -142, which needs 58.7%. My shrunk number is 58.2%, so the value is gone. Playable again at -125 or better.

[Sources: data/nflverse/2026/play_by_play_2026.csv.gz; Sharp Football worksheet 12/22; Bookmaker board]

## Screened and left out

- **Jordan Love passing yards 267.5** (Over +107 / Under -125): he cleared it in 9 of 14 games, but wind takes that back. Tara Roberts (BettingPros, pending) has Over 264.5.
- **Caleb Williams passing yards 234.5:** over in 7 of 11, against a pass defense allowing about 208 a game, in wind. No edge.
- **Jordan Love passing TDs 1.5** (Over -116): two or more in 11 of 14, but Chicago has allowed that in only 6 of 14. Edge 0.6.
- **Monangai rushing yards Over 45.5 (-116):** a good matchup, but he has cleared it in 5 of 9 and splits carries with Swift.
- **Josh Jacobs 17+ carries (-102):** he had 18, 19 and 22 in the last three. One-sided ladder price and an open injury tag. One notch lower is 16+ at -135.
- **Golden, Watson, Odunze, Loveland, Raymond:** no Bookmaker rows, so no picks. The VSiN Golden Over 73.5 is a model lean its author did not bet; Kalshi (reference) has him at 57 cents for 70+.

## Game script and scenarios

Wind of roughly 12-20 mph pushes both teams toward runs and short throws. That fits the receptions leans and works against long passing yardage.

- **Jacobs out:** Brooks Over improves; drop Jacobs from both touchdown lists. Kaleb Johnson would take early-down carries.
- **Watson out:** Savion Williams Over 2.5 receptions improves to about 73% raw. Drop Watson from the touchdown lists.
- **Thieneman or Bryant out:** helps Green Bay's receivers generally, no status change here.
- **Loveland limited or out:** Burden improves slightly.

## Counter-case

- **Caleb rushing Under:** 8 of his 11 games include two or more scrambles. Quarterbacks have run for 25, 49 and 38 yards on Green Bay in the last three weeks, and Parsons' rush could flush him.
- **Love rushing Under:** one scramble beats it. If wind closes the deep throws he may run more.
- **Monangai receptions Under:** two short catches lose a heavy price, and a Swift injury would change his role.
- **Brooks:** one catch in Week 13 with Jacobs active.
- **Savion Williams:** he averaged about two catches a game before Kraft was hurt.
- **Caleb TD Under:** he threw two or more in most games; a shootout loses it.
- **Burden:** exactly half his games lose this.

## Card notes

- Props 1 and 6 both lean on Chicago scoring on the ground through its backs, and Monangai's touchdown fits that story. I have no joint probability for these.
- Love's Under and Caleb's Under share one risk: scrambling under pressure.
- Only one core-four PLAY exists here (Monangai). Its price adds little to a 3-4 leg ticket.

## Ambiguity / missing data

- BetOnline had no player rows. Love's interception prop was unavailable at Bookmaker, so that core-four market is unpriced.
- Savion Williams' new role rests on two games.
- The packet tags this Friday-morning game as "Friday Night Football".

## Pre-kickoff checklist

1. Thursday report: Jacobs, Watson, Loveland, Thieneman, Bryant.
2. Recapture Bookmaker prices, since these are from Wednesday 1:22 PM PT.
3. Look for a Love interception price and Golden, Watson and Odunze rows.
4. Friday morning wind, then inactives at 8:30 AM PT.

## Gate notes

- roster_vet missing: ESPN roster check used instead.
- missing_inputs: BetOnline player board empty.
- Touchdown candidates have reference prices only.
