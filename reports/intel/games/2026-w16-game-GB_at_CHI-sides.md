# GB@CHI: game synthesis, pass SIDES (2026 Week 16)

As of Wed 12/23 evening PT. Kickoff Fri 12/25 10:00 AM PT, Soldier Field; inactives due 8:30 AM PT. Packet built 2026-12-24T00:37:49Z. roster_vet: missing (named players checked against the ESPN roster file, 2026-12-24T00:35Z). Prices: Bookmaker 1:22 PM PT Wed; DraftKings 4:33 PM PT.

## Recommendation box

- **SPREAD: GB +3 (+105) Bookmaker | LEAN | model | fair CHI -2.8 | edge 0.2 pts | lean holds at +3 or better.** DraftKings has GB +3.5 (-119).
- **TOTAL: Under 48.5 (-113) Bookmaker | PLAY | news (wind) | fair 47.0 | edge 1.5 pts | PLAY to 48; LEAN at 47.5.** DraftKings is already 47.5 (Under -104), so the 48.5 may be gone.
- **MONEYLINE: PASS** (CHI -170 / GB +155 Bookmaker). **SU winner: CHI**, about 60%.
- **SuperContest:** no line yet; not a candidate.
- **Pool:** CHI straight up, confidence 7 of 16.

## Game script

Chicago's best path is the ground. Green Bay's run defense allows a 57.3% success rate to backs (31st) and 15 rushing touchdowns to backs, and the Bears lead the league in plays per game [Source: Sharp Football worksheet, 12/22]. Opponents ran for 241, 246 and 139 yards on Green Bay in Weeks 12-14 [Source: data/nflverse/2026/play_by_play_2026.csv.gz].

Green Bay's best path is the deep ball. It leads the league with 28 pass plays of 30+ yards and Chicago has allowed 26, tied for most [Source: same worksheet]. In Week 5 Love threw for 367 yards in a 31-7 win, but Chicago used Keenum and Bagent at quarterback, so that score says little about Friday. Wind hits this path harder than it hits Chicago's run game. I expect a one-score game with long Chicago drives.

## QB / availability

Quarterbacks: Jordan Love and Caleb Williams, no designation [Source: packet qb_operator_notes, 4:35 PM PT].

Practice report through Wednesday, final designations due Thursday [Source: [packers.com](https://www.packers.com/news/packers-bears-injury-report-dec-23-2026)]:

| Team | Did not practice | Limited | Full |
|---|---|---|---|
| GB | CB Cisse, CB Hadden | RB Jacobs, WR Watson, DE Van Ness, DT Brinson (IR) | DE Parsons, G Banks |
| CHI | CB Gordon, S Hicks, CB Phillips, LB Johnson | none | S Thieneman, S Bryant (IR), CB Lewis, TE Loveland, DE Booker, G Jackson |

The Chicago secondary is healthier than the shows assumed. Thieneman still has to clear the concussion protocol, and Bryant has to be activated [Source: [Bleacher Nation](https://bleachernation.com/bears/2026/12/23/bears-packers-christmas-2)].

Scenarios (judgment, not in the numbers above):

- **Watson out:** about 1 point to CHI. Fair moves to about CHI -3.8 and the lean flips to CHI -3. The Under gets stronger.
- **Jacobs out:** about 0.5 to CHI. Fair about CHI -3.3; the side becomes a coin flip with a slight CHI lean at -3.
- **Thieneman and Bryant both out:** about 1 point to GB. Fair about CHI -1.8, edge 1.2 on GB +3, still a LEAN. The Under loses support.
- **Watson and Jacobs both in, Thieneman and Bryant both in:** numbers stand.

## Market

| | Open (AN) | Bookmaker 1:22 PM | DraftKings 4:33 PM |
|---|---|---|---|
| Spread | CHI -3.5 | CHI -3 (-121) / GB +3 (+105) | CHI -3.5 (-101) / GB +3.5 (-119) |
| Total | 48.5 | 48.5 (o-103 / u-113) | 47.5 (o-115 / u-104) |
| Moneyline | CHI -220 / GB +175 | CHI -170 / GB +155 | CHI -174 / GB +146 |

[Source: packet market, fair_line_model, dk-lines-2026-12-23-1633.json]. BetOnline is 3.5 and 48. Bookmaker is the only one of these books at 3. Splits (context only): CHI has 59% of spread bets and 60% of money; the Over has 77% and 73%. Not used.

## Quantitative

- **Fair line:** model CHI -2.0, halfway to the market gives CHI -2.8. SRS favors Chicago by 4.3 points, EPA is even, and yards per play favors Green Bay by 6.1 points before weighting. No injury adjustment is in the model for either team [Source: fair_lines_w16.py, ADJ].
- **Extra side adjustment: 0.** Parsons (51.4% team pressure rate with him, 35.8% without) helps Green Bay. Chicago's season numbers include three games started by backups. I treat those as offsetting, along with the cornerback losses on both sides.
- **Power:** CHI SRS 7.3 (4th), GB 3.1 (12th). Koerner's rating line is CHI -3.2 (context). The luck score shows no lean.
- **FTN:** GB offense explodes on 18.4% of dropbacks; CHI allows 15.2%. GB runs at -0.198 EPA per attempt.

| Simulator run | CHI cover | GB cover | Push | Over | Under | CHI win |
|---|---|---|---|---|---|---|
| Baseline -3 / 48.5 | 45.9% | 45.9% | 8.3% | 50.0% | 50.0% | 60.1% |
| Adjusted -0.2 margin, -1.5 total | 45.3% | 46.4% | 8.3% | 45.5% | 54.5% | 59.6% |

Shrunk halfway to no-vig: GB +3 48.9% excluding pushes against a 48.8% break-even; Under 52.8% against a 53.1% break-even.

**The Under passes the wind gate, but the price math is about even.** Treat it as a rule-based PLAY, not a large edge.

**Wind:** the packet has 24.7 km/h (15 mph) with 53 km/h gusts, taken as a maximum over the game window. Other forecasts give [11-13 mph, gusts 26-28](https://www.nflweather.com/games/2026/week-16/packers-at-bears) and [20 mph, gusts 29](https://mysportsweather.com/nfl). All clear the 15 km/h gate. No rain or snow is expected.

**History check** (outdoor games 2015-2025, result against closing total) [Source: data/vault-seed/nflverse/games-full-1999-2026.csv]:

| Wind | All totals | Totals 46+ |
|---|---|---|
| 12-14 mph | 141-91 Under, -2.1 pts | 47-28 Under, -3.4 pts |
| 15-17 mph | 81-61 Under, -3.0 pts | 27-22 Under, -2.4 pts |
| 18+ mph | 46-37 Under, -0.1 pts | 10-15 (Over), +2.8 pts |

The top band is small and points the other way.

**Fair total:** scoring base 47.6, less 2.0 for wind, is 45.6. Halfway to DraftKings' 47.5 is 46.6; halfway to Bookmaker's 48.5 is 47.0, which is the figure used. The model total alone is not a reason.

## Expert view (context only, zero weight)

- **GB:** Zachary Cohen (VSiN) +3.5; Ross Tucker +3.5; Jensen (VSiN) +4.5 and moneyline; Brandon Kravitz +4.5; Sandy Plashkes +3.5. The YouTube picks are pending Andy's review.
- **CHI:** VSiN's survivor column takes the Bears to win.
- **Total:** Jensen took Over 48.5. No named Under.

Most GB cases rest on the depleted Bears secondary, which Wednesday's report weakened. Bookmaker is now half a point worse than the +3.5 most took.

## Counter-case

- **Against GB +3:** Chicago is 6-1 at home, allows 1.23 points per drive there (2nd), and can run on this front. The edge is only 0.2 points and Bookmaker is off the consensus 3.5, so +3 gives up the hook.
- **Against Under 48.5:** these are the top two offenses in 20+ yard plays. Bears games reached 74 and 62 points in the past four weeks, and Green Bay-Buffalo reached 77. If the wind is nearer 11 mph, the reason shrinks.
- **Against CHI straight up:** Green Bay has won the season's only meeting and needs the game for its playoff race.

## Ambiguity / missing data

- SuperContest line and roster_vet are missing.
- Forecasts disagree by up to 9 mph.
- The packet's secondary_matchups notes still show Thieneman and Lewis as hurt and name old coordinators. I used the Wednesday report and ignored the names.
- The primer lists a 47.5 opening total; the opener file says 48.5.
- FantasyPros lists Cisse as Questionable; the operator notes say Doubtful.

## Pre-kickoff checklist

1. Thursday final report: Watson, Jacobs, Thieneman, Bryant activation, Gordon.
2. Recheck the Bookmaker total. PLAY at 48 or higher, LEAN at 47.5 or lower.
3. Friday morning wind. Below 15 km/h (9 mph) sustained, the Under drops to a LEAN.
4. If Bookmaker moves to GB +3.5, the lean improves; price it against DraftKings -119.
5. Inactives at 8:30 AM PT.

## Gate notes

- missing_inputs is empty for this pass. roster_vet and the SuperContest file are missing.
- Final designations are not out, so the side stays a LEAN regardless.
- The Bookmaker capture is over three hours older than DraftKings and the total has moved a point.
