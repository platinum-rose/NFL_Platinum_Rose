# WAS @ MIN: Week 16 game synthesis, pass `sides`

- As of: Fri 2026-12-25 (generated 2026-12-25T08:29:45Z)
- Kickoff: Sat 12/26 5:00 PM PT, U.S. Bank Stadium (dome). Inactives about 3:30 PM PT Saturday.
- Packet built: 2026-12-25T08:25:15.435902+00:00. Bookmaker price: Thu 12/24 9:23 PM PT, after the final injury reports. roster_vet: **MISSING**

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **WAS +7 -104** | **LEAN**, thin | model | MIN -6.5 | 0.5 pts | LEAN at +7 only. No lean at +6.5. A PLAY needs WAS +8.5 or better. |
| TOTAL | Over/Under 43 (o -113 / u -103) | **PASS** | | 41.5 (model only) | | See Total |
| MONEYLINE / SU | MIN -305 / WAS +272 | **PASS** | model | WAS 27.3% vs 26.9% break-even | +0.4 prob pts | SU winner **MIN** |
| SuperContest | no W16 line in the repo | candidate: **n** | | | | Recheck when the line is captured |
| Pool | SU **MIN** | confidence **15/16** | | | | By Bookmaker moneyline rank |

**Neither the spread nor the moneyline is worth a bet at this price.** After shrinking to the no-vig price, WAS +7 covers 50.3% against a 51.0% break-even.

## Game script
Minnesota wins with defense: 2nd in EPA per play allowed, a 10.3% sack rate and the league's highest blitz rate. Its offense is 28th, so big margins are not automatic. Washington has Daniels but few receivers left. The central case is a Vikings win by 4 to 8 with Washington in the high teens.

## QB and availability
- **Daniels plays.** He was a full participant (left elbow, right finger).
- **Washington's receivers are thin.** Burks (quad) is out; McLaurin and Dyami Brown are on IR. Diggs (knee) and Antonio Williams (knee) have no designation.
- WAS out on defense: S Quan Martin, DE Omenihu. LB Luvu is Questionable.
- **Cousins starts for Minnesota.** Wentz is the emergency third quarterback and Murray is the backup [Yahoo Sports, 12/22].
- MIN out: edge Van Noy, TE Oliver. CB Pierre is Questionable after a full Thursday practice. Aaron Jones and Hockenson are cleared [NBC Sports; A to Z Sports, 12/24].

## Market
Opened MIN -6.5, 42.5. Now MIN -7 at BKR and DraftKings; the total is 43 at BKR and 42.5 at DraftKings. Splits are context only.

## Quantitative
SRS favors MIN by 8.8 points, but FTN efficiency has it at 1.2 and yards per play is level. That split is why the model line is only MIN -6. Fair is the midpoint with DraftKings.

| Simulator | Baseline | Adjusted | After shrink to no-vig |
|---|---|---|---|
| WAS +7 covers (excl. push) | 50.0% | 51.5% | **50.3%** |
| WAS wins | 27.1% | 28.2% | **27.3%** |

## Total
**PASS.** Fair is 41.5, but that is the model alone. Dome, both expected quarterbacks playing, so the Under gate is closed.

## Experts
Context only. Erickson and Wormeli like Under 43; Wormeli also has MIN -6.5. Brandon Anderson (Action Network) took MIN team total Under 25.5. Ziefel has Over 42.5. Public: 73% of spread bets on MIN.

## Counter-case
Minnesota is 5-2 at home and Washington gives up sacks on 6.3% of dropbacks against one of the best pass rushes in the league. Two of its top three receivers are missing. A 7-point Vikings win is a push, and the edge is half a point.

## Pre-kickoff checklist
1. Inactives: Pierre and Luvu; confirm Diggs and Williams are active.
2. WAS +7.5: edge 1.0, still a LEAN. MIN -6.5: no lean.
3. If Daniels is a surprise scratch, drop the WAS lean and the Diggs Over.

## Gate notes
SuperContest line and roster_vet file are missing. No current Bookmaker recapture after Thursday night. No gate stopped the run.

[Sources: `bookmaker-live-2026-12-24-*`, `reports/intel/w16-model/fair-lines-w16-thu1.json`, `margin-sims-w16.json`, `dk-lines-2026-12-24-2059.json`, team dossiers W15, `reports/bets/2026-w16-matchup-splits.md`, ESPN injury feed 12/24]
