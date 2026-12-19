# CHI @ BUF — Week 15 game synthesis, pass: sides

As of Fri 2026-12-18 6:20 PM PT · Kickoff Sat 12/19 5:20 PM PT (Highmark Stadium, open-air, turf) · Packet built 2026-12-19T02:13:36Z · roster_vet PASS (roster 1.9 h old; nothing unverified for CHI or BUF) · Inactives Sat 12/19 3:50 PM PT

## Recommendation box

- **SPREAD:** BUF -3 -122 (BKR) | **LEAN** | basis: model | fair BUF -3.6 | edge 0.6 pts | LEAN to -3 -115. At -122 the price roughly cancels the edge (53.2% shrunk vs 54.95% break-even). A PLAY needs fair -5.0, which nothing supports.
- **TOTAL:** Under 56.5 -108 (BKR) | **PLAY** | basis: news (weather) | fair 55.5 | edge 1.0 pts | PLAY at 56.5/56 down to -112; LEAN at 55.5 or lower, or if Saturday's forecast drops sustained wind below 15 km/h.
- **MONEYLINE/SU:** **PASS**. BUF -171 needs 63.1%; my shrunk number is 61.8%. CHI +154 needs 39.4%; I have 38.2%.
- **SuperContest:** BUF -3 is the side at the contest line (-3, same as BKR), but only marginal (51.7% shrunk vs 50%). Not a top-5 candidate.
- **Pool:** SU winner **BUF**, confidence **5/16**.

Card-fit: spread is a LEAN, so it's not a cash parlay leg. Under is a weather PLAY, parlay_leg_ok yes (straight preferred). standalone_preferred: no (edges are small).

## Game script

These are two top offenses: BUF EPA/play +0.125 (#3), CHI +0.037 (#10). CHI has the better defense: -0.048 (#7) vs -0.006 (#13). [Source: team dossiers, nflverse through W14] Expect BUF to work the middle of the field. CHI is without slot CB Cam Lewis and CB Clark Phillips III, and S Coby Bryant is questionable off IR. The secondary-matchup file rates this BUF-offense side "high" vulnerability (severity 5.7), with Shakir/Kincaid inside routes as the boosted archetypes. [Source: packet secondary_matchups] CHI's attack is thinner at TE (Loveland, Carlson out; Large IR) and at OT (Ozzy Trapilo out), but D'Andre Swift returns with no designation. [Source: packet availability, ESPN 12/17]

Weather is the swing factor. Forecast is 27°F, max sustained wind 18.3 km/h and gusts to 47 km/h over the kickoff+3h window, rated "moderate". [Source: data/research-intel/review/2026-w15-weather-venue.json, Open-Meteo 2026-12-19T01:53Z] Gusts at that level hurt deep shots and kicking. That cuts against a 56.5 total, which is close to the highest Bears total in 50 years. [Source: packet an_primer, Abrams trend] Most likely script: BUF leads by a field goal to a touchdown, with Allen's legs and Cook carrying more of the load than usual.

## QB / availability

- **QBs:** Caleb Williams (CHI) and Josh Allen (BUF) both start. Andy's notes list neither team as a change ("all others = normal starters"). [Source: scratch/w15-qb-confirmations-1218.md, 12/18 3:28 PM PT; packet projected_starters; AN primer]
- **Final injury report** (Saturday game, so the final report was Thursday 12/17):
  - CHI OUT: TE Colston Loveland (knee), CB Cam Lewis (ankle), CB Clark Phillips III (knee), OT Ozzy Trapilo (foot).
  - CHI QUESTIONABLE: S Coby Bryant (knee; IR-DTR, must be activated) and DE Austin Booker (oblique; HC Ben Johnson calls him a game-time decision).
  - BUF OUT: TE Keleki Latu (thumb).
  - BUF QUESTIONABLE: DE Greg Rousseau (knee; limited).
  - No Doubtfuls. [Source: DK Network injury page, updated Thu 12/17 7:15 PM ET (web, retrieved 12/18); packet availability ESPN 12/17]
- **If/then:**
  - Rousseau OUT: about 0.3 pts toward CHI (more time for Williams to throw). Lean unchanged.
  - Bryant not activated, or Booker OUT: about 0.3 pts more toward BUF. The BUF lean firms but still won't reach PLAY.
  - Inactives post Sat 3:50 PM PT.

## Market

- **Opener → current:** AN open BUF -2.5 / 52.5 (Sun 12/13 5:00 PM PT) → BKR -2.5 -116 / 56.5 (Tue 12/15 8:56 PM PT) → BKR -3 -108 / 56.5 (Thu 12/17 10:11 AM PT) → **BKR -3 -122 / o56.5 -108 / u56.5 -108; ML CHI +154 / BUF -171** (Fri 12/18 6:02 PM PT). [Source: packet market.an_opener; bookmaker-live-2026-12-15/12-17/12-18-bears-at-bills.json; bookmaker-gamelines-2026-12-18-week15.raw.txt]
- **Spread:** moved half a point and about 14 cents toward BUF through the key number 3.
- **Total:** up 4 points by Tuesday, then flat all week as the cold, windy forecast firmed. The market is carrying a number well above the model base.
- **SuperContest:** locked line BUF -3, the same as BKR. No gap.
- **Splits (context only, S13; not a reason):** AN 12/17 had BUF spread 35% of bets / 47% of money and Over 58% / 80%. The AN primer showed Over 66% / 75%.

## Quantitative

- **Power ratings:** SRS BUF 8.28 (#2) vs CHI 7.23 (#5). Net PPG 8.4 vs 7.2. Model rank #3 vs #6. Both teams are about 2 wins above Pythagorean (CHI 8.73 expected wins, 6-1 in one-score games; BUF 8.91). [Source: packet power_ratings; dossiers]
- **Yards per play:** BUF 5.99 on offense / 5.17 allowed vs CHI 5.49 / 5.71. This is the strongest BUF component in the model (ypp_pts 6.88).
- **Fair-lines run (Fri 2):** model BUF -3.9, fair -3.7, edge vs BKR 0.7. Base total 49.7, fair total 53.1. [Source: reports/intel/w15-model/fair-lines-w15-fri2.json]
- **FTN** (stale, through W12): CHI defense pressure 31.4%, blitz 34.4%. CHI offense rush success 40.6%.
- **Prediction markets** (context only): SB 16% BUF / 10% CHI.

**My view:** BUF -4.2 = model -3.9 plus about 0.3 net injuries (two CHI CBs and an OT out vs BUF TE Latu). On the total, view 54.5 = market minus 2.0: about -1.5 for wind/gusts and cold, about -1.0 because the model base is far lower, and +0.5 for CHI's depleted secondary.

| Run | Home cover (excl. push) | Push | Under | BUF win (excl. tie) | Mean margin / total |
|---|---|---|---|---|---|
| --home-line -3 --total 56.5 (baseline) | 50.0% | 8.3% | 50.0% | 59.0% | 3.3 / 56.5 |
| --home-line -3 --total 56.5 --margin-adj 1.2 --total-adj -2.0 | 53.4% | 8.2% | 56.1% | 62.0% | 4.4 / 54.5 |
| --home-line -3.5 --margin-adj 0.7 --total-adj -2.0 (price check) | 51.9% | 0 | 56.1% | 64.7% | — |

The SuperContest line equals the BKR line, so the -3 run serves both.

**Shrunk probabilities** (halfway to no-vig):
- BUF -3: 53.2% (no-vig 53.0%)
- Under: 53.0% (no-vig 50%)
- BUF ML: 61.8% (no-vig 61.6%)

## Expert / podcast / article agreement

All of these are context only for sides under S6. The podcast files are pending Andy's review and are treated as unapproved.

- **BUF:** Zachary Cohen (VSiN) Bills -3 -105. Sharp or Square (Chad Millman and Simon Hunter) BUF -2.5/-3; Hunter calls it a large position but notes he rates CHI higher. Steve Fezzik BUF -2.5 (Splash; dislikes -3). John Jastremski BUF -2.5. Fair-lines expert tally BUF 4, CHI 1.
- **CHI:** PFT predicts Bears 30-27 SU. Dave Tuley (VSiN) and Ross Tucker both have Bears +8.5 teasers.
- **Total (flag only):** PFT's 30-27 implies 57. Abrams notes Williams is 11-2-1 to the Over on the road. These flag the Over and do not move the pick.
- **Trends (context):** BUF is off a 14+ point comeback on short rest (31-40 ATS since 2020). Ben Johnson is 9-3 ATS as an underdog with Williams. Allen is 20-4 SU in freezing games.

## Counter-case

- **Spread (CHI +3):** CHI is 11-2 with the #7 defense and Johnson's underdog/night ATS record. The -3 juice already prices BUF's edge: at -122 the bet is about break-even, and 8% of outcomes push. BUF has also given the ball away more (TO margin -6). If Booker plays and Rousseau sits, CHI's pass rush (8.1% sack rate) can blow up Allen's dropbacks.
- **Total (Over):**
  - Both offenses are top-10.
  - CHI's secondary is down two CBs.
  - BUF just scored 40 at Green Bay.
  - Williams' road games have gone Over.
  - The market held 56.5 all week while the weather forecast firmed, so books may judge the wind non-material.
  - Gusts are forecast, not observed, and the 18.3 km/h is a window max, not the average.
- **ML:** BUF is a fair price but not a bargain. CHI wins about 38% of the time.

## Ambiguity / missing data

- The availability feed shows "Beanie Bishop Jr. SUSPENSION" (CHI) with a future FantasyPros timestamp (2026-12-19T07:20Z). It's unverified and not used. If confirmed, it adds about 0.2 to BUF.
- Bryant's activation is unknown.
- The AN total open differs by source: 52.5 in the packet, 51.5 in the AN primer.
- FTN data is stale (through W12).
- The fair-lines file's market_home_line of -3.5 -101 comes from a non-BKR source. BKR -3 -122 was used for pricing.

## Pre-kickoff delta checklist

1. Sat 3:50 PM PT inactives: Rousseau, Booker, Bryant (activation), Bishop.
2. Sat midday forecast: sustained wind below 15 km/h with gusts below 30 → Under drops to LEAN. Wind 25+ or snow → Under strengthens.
3. Total moves to 55.5 or lower → Under LEAN. 57.5 or higher → Under value improves.
4. BUF -3 at -115 or better, or -2.5 anywhere → LEAN firms (still not a PLAY). -3.5 → BUF edge about 0; nominal lean stays BUF.
5. BUF ML at -160 or better → re-check (break-even 61.5%).

## Gate notes

- missing_inputs: none.
- roster_vet: PASS (1.9 h). The 3 UNVERIFIED entries are other games.
- Kickoff is in the future.
- QBs come from Andy-confirmed notes.
- Final designations: the game is Saturday, so the final report was Thursday's. Checked with one web search (DK Network, Thu 12/17 7:15 PM ET) plus ESPN entries in the packet.
- The packet field `youtube_picks_approved` holds podcast picks the coordinator says are pending Andy's review. Treated as unapproved context.
- The secondary_matchups coverage note names a stale CHI DC ("Eberflus"). Name ignored. The dossier also marks the secondary context as prior-week.
- FantasyPros availability timestamps in the feed are in the future (06:50Z/07:20Z 12/19). Treated as unreliable.
- Weather wind is the max over the kickoff+3h window, not the mean.
