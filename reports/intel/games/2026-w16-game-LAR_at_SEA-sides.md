# LAR @ SEA: Week 16 game synthesis, pass `sides`

- As of: Wed 2026-12-23, about 4:46 PM PT (generated 2026-12-24T00:46:04Z)
- Kickoff: Fri 12/25 5:15 PM PT, Lumen Field (open-air). Inactives are due about 3:45 PM PT Friday; designations come out Thursday 12/24.
- Packet built: 2026-12-24T00:37:49Z (`scratch/w16-game-synthesis-queue-sides.json`). roster_vet: **MISSING**
- QBs (`qb_operator_notes`): LAR Matthew Stafford, SEA Sam Darnold

## Recommendation box

| Market | Pick @ BKR (1:23 PM PT) | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **SEA -4 +100** | **LEAN** | model | SEA -4.6 | 0.6 pts | LEAN to -4. No lean at -4.5. A PLAY needs SEA -2.5. |
| TOTAL | **Under 40 -103** | **LEAN** (wind gate met, held back; see Total) | news | 39.3 | 0.7 pts | Becomes a PLAY at u40.5 -105 or better if a fresh forecast still shows 15+ km/h |
| MONEYLINE / SU | SEA -178 | **PASS** | model | 64.1% (about -179) | +0.1 prob pts vs break-even | Nothing playable; LAR +162 is not playable either |
| SuperContest | no line yet | candidate: **n** | | | | Recheck when the contest line posts |
| Pool | SU **SEA** | confidence **10/16** | | | | |

**DraftKings at 4:33 PM PT differs:** SEA -3.5 -106 / LAR +3.5 -113, total 40.5 (o -107, u -112), ML SEA -201 / LAR +168. Against DK the SEA edge is 1.1 points, still a LEAN. In the simulator the two SEA prices are worth about the same, because Bookmaker's +100 pays for the half point. [Source: data/generated/props/bookmaker-live-2026-12-23-rams-at-seahawks.json; reports/intel/w16-model/dk-lines-2026-12-23-1633.json]

**The Bookmaker price is older than the Adams news.** It was captured at 1:23 PM PT; ESPN reported Adams out at 2:44 PM PT. DK's spread and total were the same before (1:28 PM) and after (4:33 PM); only its moneyline moved, SEA -193 to -201. [Source: ESPN story 50869338; dk-lines 1328 and 1633]

## Game script
Two run-first, slow teams. Since Week 10 they have the two lowest dropback rates in the league (SEA 45.2%, LAR 45.6%) and rank 29th and 25th in pace [Source: Sharp Football worksheet, 12/22]. The Rams have no Nacua or Adams, so they play heavy personnel and run Corum into a front allowing 3.3 yards per running-back carry [Source: nflverse play-by-play through W15]. Seattle leans on Smith-Njigba and quick throws. A one-score Seattle win near 21-17 is the central case. A margin of exactly 3 comes up 14.7% of the time in the simulator, and it loses for SEA at both -3.5 and -4.

## QB and availability
- **LAR out:** WR Nacua and WR Adams (IR), RT McClendon (IR). LB Speights is Doubtful on ESPN, though McVay said Tuesday he had a chance to play [Source: SI Rams, 12/23].
- **McClendon is not new information.** He tore his triceps on 12/13 and David Quessenberry has replaced him; Quessenberry played all 67 snaps in Week 15 [Source: therams.com, 12/14; snap_counts_2026.csv]. The model's extra -0.5 is defensible because 13 of 14 games in the team numbers include McClendon, but the opener already knew it.
- **LAR questionable:** DE Myles Garrett (knee) missed practice Tuesday and Wednesday [Source: CBS Sports injury page, 12/23]. He followed the same pattern before Week 15: two missed days, limited Friday, Questionable, then 31 snaps [Source: therams.com W15 report; snap counts]. I assume he plays on a limited count.
- **LAR watch:** edge Byron Young (thigh) missed Tuesday's estimated practice. He is not in the operator notes, and I found no Wednesday status.
- **SEA:** RB Charbonnet (concussion) and CB Jobe (knee) missed Tuesday and Wednesday and are trending out. G Nelson (knee) was limited Wednesday. CBs Pritchett and Neal practiced fully; Neal still has to be activated from IR [Source: Yahoo Sports, 12/23].

**Scenarios.** These are my judgment and are *not* in the -4.6 fair line. A model point moves the fair line by half a point.

| Scenario | Model pts | SEA fair | Edge vs -4 | Result |
|---|---|---|---|---|
| Garrett OUT | +1.0 SEA | -5.1 | 1.1 | SEA LEAN, stronger |
| Charbonnet and Jobe OUT, Garrett and Nelson IN (most likely) | -0.6 | -4.3 | 0.3 | SEA LEAN, thin |
| Those two plus Nelson OUT, Garrett IN | -1.6 | -3.8 | -0.2 | **Flips to LAR +4** |

Nelson matters because Darnold's pressure rate fell from 40.1% to 30.3% after he returned in Week 13 [Source: ESPN, 12/23].

## Market
- Spread: AN open SEA -4.5 (-110), then BKR SEA -4 -103 on 12/21, now SEA -4 +100. BKR's moneyline drifted from SEA -194 to -178. The move has been toward the Rams.
- Total: AN open 40.5; BKR 40 on both captures, with juice moving to the Over (-108 to -113). The primer's 46.5 "open" is a much earlier number.
- BetOnline (2:10 PM PT): SEA -3.5 -107, total 40.5. Bookmaker is alone at -4.
- Contest gap: not available.
- Splits (context only, not a reason): LAR has 47% of spread bets and 62% of the money; the Over has 82% of bets and 84% of the money.

## Quantitative
- Power ratings: SEA SRS 6.66 (#5), LAR 3.46 (#9). Net points per game 7.6 vs 4.2.
- Model line SEA -5.8: SRS +3.2, FTN efficiency 0.0 (the teams are level at 0.125 net EPA per play), yards per play +5.0, before weighting; home field +1.5; Rams injuries +2.0. Fair is halfway to DK's -3.5.
- Defense: SEA allows 4.22 yards per play and pressures 36.4% of dropbacks. LAR allows 5.06.
- Recent form splits the teams. Seattle's offense is at +0.21 EPA per play in Weeks 13-15 against weak defenses; the Rams' defense allowed +0.15 in the same weeks [Source: nflverse play-by-play].
- External context: Koerner's power rating makes it SEA -4. The luck score shows no lean.

| Simulator (BKR -4 / 40) | Baseline | Adjusted (margin +0.6, total -0.7) | After shrink to no-vig |
|---|---|---|---|
| SEA cover (excl. push) | 50.0% | 51.6% | **50.0%** |
| Under (excl. push) | 50.0% | 52.2% | **50.5%** |
| SEA win (excl. tie) | 64.1% | 65.5% | **64.1%** |

## Total: why this is a LEAN when the gate passes
The kickoff forecast is 17.1 km/h wind with gusts to 36 km/h, 43°F, 14% rain [Source: 2026-w16-weather-venue.json, 12/24 00:35Z]. That clears the 15 km/h Under gate by 2 km/h, two days out, and the file rates it "low" materiality. My case is wind, pace, and no Nacua or Adams, worth 0.7 points. After the shrink, the Under is 50.5% against a 50.7% break-even at -103, so I can't call it a bet at this price. **Andy's call:** a literal reading of the gate would make it a PLAY. The model's fair total (40.4) is not used.

## Experts (information only; none of this supports a pick)
YouTube picks are pending Andy's review.
- **LAR +3.5:** Ross Tucker, Jensen (VSiN, also the moneyline), Tara Roberts (BettingPros). Brandon Kravitz (Action) took +5, a number that is gone.
- **SEA -3.5:** Scott Bogman (BettingPros), Zachary Cohen (VSiN, written after Adams was ruled out). VSiN's survivor article only compares SEA and CHI; it is not a bet.
- **Under 40.5:** Roberts, Bogman, Ryan Wormeli, Andrew Erickson. No Over pick in the packet.
- The model disagrees with three of the four YouTube side votes (dissent flag on). Tucker's case assumes rain, which the current forecast does not support.

## Counter-case
- **SEA -4:** The edge is model-only and small. Three-point games lose. Seattle's three-game run came against DAL, NYG and PHI. Charbonnet and Jobe look unlikely, and the line has moved against Seattle. W3-10 model edges of 2+ went 24-16; this one is far below that.
- **Under 40:** Seattle has scored 25 or more in three straight, and the Rams' last game reached 53. Garrett missing or limited helps Seattle's passing game. The wind may fade.
- **SEA to win:** The Rams have the better rushing efficiency and Stafford, and must win to stay alive.

## Ambiguity / missing data
- Byron Young's (LAR) Wednesday status; Garrett's real workload.
- I could not get a second current forecast. An NWS table issued 12/19 had 70-80% rain for Friday, which conflicts with the packet's 14%.
- `secondary_matchups` lists S Okada as out; the availability feed has him practicing fully Tuesday.
- The LAR dossier lists Melbourne Cricket Ground as the home venue. No effect here.

## Pre-kickoff delta checklist
1. Thursday designations: Garrett OUT strengthens SEA; Nelson OUT with Charbonnet and Jobe also out flips to LAR +4.
2. Recapture Bookmaker; every price here predates the Adams ruling.
3. SEA -3 or better: edge 1.6, still a LEAN. SEA -2.5: PLAY. SEA -4.5: no lean.
4. Refresh weather Friday morning. Under 15 km/h closes the Under gate; steady rain or 25+ km/h strengthens it.
5. Inactives at 3:45 PM PT Friday.

## Gate notes
roster_vet file missing (names checked against `espn-full-rosters-latest.json`, 12/24 00:35Z). SuperContest line missing. Bookmaker price is 3.5 hours old. Final designations are not out. No gate stopped the run.
