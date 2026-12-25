# CIN @ IND: Week 16 game synthesis, pass `sides`

- As of: Fri 2026-12-25 (generated 2026-12-25T08:29:45Z)
- Kickoff: Sat 12/26 1:30 PM PT, Lucas Oil Stadium (retractable roof; no weather input). Inactives about 12:00 PM PT Saturday.
- Packet built: 2026-12-25T08:25:15.435902+00:00. Bookmaker price: Thu 12/24 9:22 PM PT, after the final injury reports. roster_vet: **MISSING**

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **IND +7.5 -103** | **LEAN**, thin | model | CIN -7.0 | 0.5 pts | LEAN at +7.5 only. No lean at +7. A PLAY needs IND +9 or better. |
| TOTAL | Over/Under 53.5 (-108 each way) | **PASS** | | 50.4 (model only) | | See Total |
| MONEYLINE / SU | CIN -378 / IND +333 | **PASS** | model | IND 24.3% vs 23.1% break-even | +1.2 prob pts | SU winner **CIN** |
| SuperContest | no W16 line in the repo | candidate: **n** | | | | Recheck when the line is captured |
| Pool | SU **CIN** | confidence **16/16** | | | | By Bookmaker moneyline rank |

**Neither the spread nor the moneyline is worth a bet at this price.** After shrinking to the no-vig price, IND +7.5 covers 50.1% against a 50.7% break-even.

## Game script
Cincinnati should score. It is 5th in EPA per play and faces a pass defense missing Sauce Gardner (IR) and Justin Walley (out). Indianapolis is 29th on offense with Anthony Richardson, so the Colts need Taylor and Richardson runs to stay close. Cincinnati gives them a chance: it is 24th on defense and just allowed 45 to Carolina.

## QB and availability
- **Burrow (ribs) plays.** Limited all week, no designation [Cincy Jungle, 12/24]. The packet's "Burrow out" case (fair CIN -4) is now only a pre-game surprise.
- **Chase Brown (ankle) is Questionable** but practiced fully Thursday, and Taylor said he feels good about him [Yardbarker, 12/24]. Perine has no designation.
- CIN out: LB Bozeman, S Dugger, DE Cedric Johnson. Questionable: DT Jonathan Allen, LB Burks, WR Colbie Young.
- IND out: CB Walley. Questionable: LB Davis-Gaither. CB Charvarius Ward shows no clear status in the feed.
- Richardson has three starts this year: 198, 210 and 145 passing yards, and 53, 61 and 46 rushing.

If Burrow is a surprise scratch, the packet makes fair CIN -4 and IND +7.5 becomes a 3.5-point edge.

## Market
Opened CIN -7.5, 53.5 on 12/20 and has not moved. DraftKings (8:59 PM PT) also has CIN -7.5, 53.5. BetOnline was CIN -8. Splits are context only.

## Quantitative
SRS: CIN +3.2, IND -6.0. Net points per game: +4.4 vs -4.9. The model line is CIN -6.5, and fair is the midpoint with DraftKings.

| Simulator | Baseline | Adjusted | After shrink to no-vig |
|---|---|---|---|
| IND +7.5 covers (excl. push) | 50.0% | 51.4% | **50.1%** |
| IND wins | 24.9% | 26.0% | **24.3%** |

## Total
**PASS.** The model's 50.4 looks like an Under, but a model total is not a reason under your rules. There is no wind indoors and no quarterback downgrade, so the Under gate is closed.

## Experts
Context only. Fezzik (Even Money) likes Over 53.5 and teases CIN to about -1, as does Ross Tucker. Ziefel and Kravitz (Action Network) took IND +7.5. Public: 81% of spread bets on CIN.

## Counter-case
Richardson threw for 145 yards at Tennessee and the Colts scored 14. Cincinnati is playing for the division and has won six games by 10 or more. The edge is half a point and all model.

## Pre-kickoff checklist
1. Inactives: Chase Brown and Jonathan Allen.
2. Charvarius Ward's status. If he is also out, drop the IND lean and both Burrow Unders.
3. CIN -7: no lean either way. IND +9: PLAY.

## Gate notes
SuperContest line and roster_vet file are missing. No current Bookmaker recapture after Thursday night. No gate stopped the run.

[Sources: `bookmaker-live-2026-12-24-*`, `reports/intel/w16-model/fair-lines-w16-thu1.json`, `margin-sims-w16.json`, `dk-lines-2026-12-24-2059.json`, team dossiers W15, `reports/bets/2026-w16-matchup-splits.md`, ESPN injury feed 12/24]
