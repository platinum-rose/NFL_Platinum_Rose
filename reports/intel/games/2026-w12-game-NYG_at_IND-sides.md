# NYG @ IND — Week 12 game synthesis, pass `sides`

As of Sun 11/29 ~1:00 AM PT · Kickoff Sun 11/29 10:00 AM PT (Lucas Oil Stadium, roof; weather moot) · packet built 2026-11-29T08:49Z · roster_vet **BLOCK** (3 MISMATCH / 4 UNVERIFIED; players outside the official injury report treated as unverified) · inactives expected ~8:30 AM PT.

## Recommendation box

- **SPREAD: IND +5.5 -107 (BKR 11/28 5:14 PM PT) | LEAN | basis: model | fair NYG -5.1 | edge 0.4 pts | LEAN holds to IND +5; PLAY only at IND +7.5 or better (fair-line edge 2.0+).** Not a parlay leg.
- **TOTAL: Under 42 -108 (BKR) | LEAN | basis: matchup | my view 41.0 (model fair 43.4, not a reason) | edge 1.0 pt | LEAN to 41.5; drop to neutral at 40.5.** No Under PLAY: dome (no wind), and Richardson-for-Jones is a lateral QB change, not a named downgrade.
- **MONEYLINE/SU: PASS** (NYG -255 / IND +219; shrunk IND win 31.3% vs 30.4% no-vig, inside the vig). Straight-up winner **NYG**.
- **SuperContest: IND +7 — candidate (y).** Fair -5.1 vs the contest's -7 = 1.9 pts, sim IND cover 55.8% excl. push (raw), 52.9% shrunk; 5.6% push on 7.
- **Pool: NYG SU, confidence 10/16.**

## Game script

The Colts bring the league's worst offense: last in total offensive EPA (-98.1), a league-low 1.27 points per drive over their past seven games, turning it over on 16% of possessions [Source: packet article_notes / Sharp Football Worksheet W12, 2026-11-25]. They come off a 26-3 loss at HOU on Thu 11/19 [Source: packet availability IND]. Anthony Richardson makes his first start of the season after Daniel Jones was cut [Source: packet availability IND / Jonathan Taylor note, ESPN 2026-11-25; news_notes PFF 2026-11-26]. Most likely script: the Giants' pass rush (Abdul Carter, NFC Defensive Player of the Week after Week 11 [Source: news_notes PFT 2026-11-25]) controls a run-first IND offense. The Giants offense isn't built to pull away. McCarthy went 18/38 for 173 yards vs JAX and ranks QB23 in passing points per dropback; NYG converts 32.4% on third down since Week 6 (30th) [Source: packet availability NYG; article_notes Worksheet]. That points to a 20-13 / 24-14 range: a Giants win, but by a margin that often lands on or under 7. The tail that hurts IND +5.5 is Richardson turnovers on short fields. IND allows a league-high 13 TDs from outside the red zone [Source: Worksheet note].

## QB / availability

- **NYG QB: J.J. McCarthy** (started W11; Jaxson Dart on IR) [Source: packet availability NYG, FantasyPros 2026-11-29T07:20Z; giants.com 2026-09-24 article transaction tracker: McCarthy acquired from MIN 9/28]. No NYG QB change this week.
- **IND QB: Anthony Richardson** (first 2026 start), Riley Leonard and Shane Buechele behind him [Source: news_notes PFT 2026-11-24]. The fair-lines ADJ for IND (-0.5) covers OL/CB injuries only, not the QB change [Source: reports/intel/w12-model/fair-lines-w12.json meta.adjustments.IND]. The season numbers were built on Jones (EPA/dropback -0.219, CPOE -5.19 through W10 [Source: data/generated/team-dossiers/2026-w11/IND.md]). I score the swap at -0.3 (rust, sack/turnover variance, offset by rushing upside). The market already had it: the AN opener (11/22) came after the cut (11/20).
- **Official final report (nfl.com/injuries/league/2026/REG12, fetched 11/29 ~1 AM PT):**
  - NYG: DT Shelby Harris **OUT** (illness). Abdul Carter and CB Andru (Dru) Phillips were limited with no designation; Holland, Likely, Mooney and Reese were full. CB Greg Newsome is on IR [Source: news_notes PFT 2026-11-24].
  - IND: CB Charvarius Ward **OUT**, OT Jalen Travis **OUT**, DT Jerry Tillery **OUT**, TE Will Mallory **OUT** and RB Seth McGowan **OUT**. TE Andrew (Drew) Ogletree is **Q** (DNP all week); CB Cam Taylor-Britt is **Q** (activated from IR, full). Gardner, Raimann and Stewart were full. Alec Pierce is on IR.
- **If/then:** if Richardson is a surprise inactive or gets pulled early (Leonard starts), take another -1.5 off IND and the spread lean flips to NYG -5.5. If Abdul Carter is inactive (limited, no designation), add +1.0 to IND. Both are unlikely.

## Market

- AN open (Sun 11/22 5:00 PM PT): NYG -7 / total 41.5 / ML NYG -325. BKR (Sat 11/28 5:14 PM PT, prop-board file, same as the 5:13 paste): **NYG -5.5 -109 / IND +5.5 -107, o/u 42 -108, ML -255/+219** [Source: data/generated/props/bookmaker-live-2026-11-28-giants-at-colts.json capturedAt 2026-11-29T01:14:53Z]. That is **1.5 pts of movement toward IND** through the key number 7, with the total up 0.5. BetOnline (Sat 8:10 PM PT): NYG -5.5 -105 / IND +5.5 -115, 42 -110 both ways, ML -268/+221 [Source: betonline-live-2026-11-29-giants-at-colts.json]. BetOnline charges more for IND +5.5, so BKR is the better IND price.
- **SuperContest line NYG -7 (IND +7)**: 1.5 pts better than BKR for IND, and on the 7 key number (5.6% push).
- BKR team totals: NYG 23.5 / IND 17.5 (sum 41). 1H NYG -3, 21. BetOnline game TD total 4.5 (Under -140); IND TD total 1.5 (Over -140).
- Splits (context only, S13): 17% of bets and 16% of money on IND, 75% of bets on the Over [Source: packet splits, 2026-11-28T03:07Z]. Not a reason for either pick. I'll note that the line moved toward IND despite one-sided tickets, but it carries no weight.

## Quantitative

- Power ratings: NYG 6-3-1, SRS -0.7 (#18), model rank 17; IND 3-8, SRS -6.8 (#28), model rank 28 [Source: packet power_ratings]. NYG is overpriced vs its own efficiency. The market's 9.76 implied wins ranks NYG 11th vs model 17th (delta +0.18).
- FTN 11-20 export (EPA only; the DVOA column is blank): NYG off -0.016 / def -0.041 EPA/play; IND off -0.152 / def +0.022 [Source: ftn-stats-iq-weekly-synthesis-context-latest.json team-*/efficiency].
- Fair-lines model: SRS -6.11, DVOA -3.86, YPP -8.9, HFA +1.5, ADJ IND -0.5 → **model NYG -4.8, fair -5.1, edge +0.4 to IND**. Base total 44.8, fair 43.4 [Source: fair-lines-w12.json row NYG@IND].
- Secondary matchups: IND secondary tier **high** (Ward out, elite outside CB1; Mitchell IR) → Malik Nabers boost. NYG secondary also **high** (Newsome IR) [Source: packet secondary_matchups]. These are props/total context: they pull toward scoring, against my Under lean.
- My adjustments (home-positive): model base +0.7 vs market (4.8 vs 5.5); IND QB change -0.3; IND rest edge +0.3 (10 days vs 7: Thu 11/19 → Sun); NYG Newsome IR and Harris out, not in the ADJ, +0.3 → **margin_adj +0.8 (view NYG -4.7)**. Total: IND offense 1.27 pts/drive over seven games and NYG third downs 30th vs the dome and two depleted secondaries → **total_adj -1.0 (view 41.0)**.

| Sim run | IND cover | NYG cover | push | Under | Over | IND win |
|---|---|---|---|---|---|---|
| BKR +5.5/42 baseline | 50.0 | 50.0 | 0 | 50.0* | 50.0* | 30.4* |
| BKR +5.5/42, adj +0.8/-1.0 | **52.2** | 47.8 | 0 | **53.1*** | 46.9* | 32.3* |
| Contest +7 baseline | 47.2 | 47.2 | 5.6 | — | — | — |
| Contest +7, adj +2.0 (capped from 2.3)/-1.0 | **52.7 (55.8 excl. push)** | 41.7 | 5.6 | — | — | — |

\*excl. push/tie. Shrunk to no-vig: IND +5.5 52.2 → **51.0** (no-vig 49.8); Under 53.1 → **51.6**; IND ML 32.3 → **31.3** (no-vig 30.4); SC IND +7 55.8 → **52.9**.

## Expert / article agreement (spread/ML picks are context only, S6)

- IND side: Steve Makinen (VSiN best bet, IND +6.5), Zachary Cohen (VSiN, +12.5, a different number from an alt or teaser; not comparable), Wes Reynolds (VSiN, IND +6, rest-advantage angle), Brandon Anderson (Action Network, IND +6.5). ESPN's predictions piece teases "upset over the Giants for the Colts?" (headline only, unverified as a pick).
- NYG side: Andrew Erickson (BettingPros, NYG -5.5), PFT (NYG 24-9 SU; implies a 33 total, consistent with the Under but it's a score prediction), VSiN survivor (NYG).
- Analysts who took IND +6.5/+6 earlier have lost 0.5-1 pt. None of this counts toward the pick.

## Counter-case

- **Spread (IND +5.5):** NYG's defense (Carter, front, takeaways) against a first-start QB behind a line missing OT Travis is the one matchup that produces a 24-6 blowout. IND turnovers run 16% of possessions, and short fields plus pick-sixes drive margin. PFT's 24-9 is that game.
- **Total (Under 42):** dome, an IND secondary without its CB1 (Nabers deep), IND allowing a league-high 13 TDs from outside the red zone, and Richardson's legs extending drives. Richardson turnovers can also *add* NYG points. The model's fair total is 43.4.
- **SC (IND +7):** same as the spread. A 7-point NYG win is the most common single outcome near this number (push 5.6%).

## Ambiguity / missing data

- Action Network primer missing; weather file missing (moot indoors); no W12 podcasts or YouTube; W12 team dossiers not built (used W11 dossiers through W10); w12 slate not yet confirmed by Andy (operator_confirmed false).
- FTN DVOA blank in the 11-24 export; the model uses the 11-20 DVOA.
- Richardson's 2026 sample is tiny. My -0.3 is judgment only.
- The "Daniel Jones cut Friday" (11/20) and "cleared waivers" (11/23) timelines are consistent, but the AN opener timing relative to the market's full QB adjustment isn't verified.
- roster_vet BLOCK: Ogletree/Taylor-Britt status and the Phillips naming (Andru = Dru) are taken from the nfl.com report.

## Pre-kickoff delta checklist

1. Inactives ~8:30 AM PT: Richardson active and starting (if not → flip spread lean to NYG); Abdul Carter active; Ogletree and Taylor-Britt status.
2. BKR price: IND +6 or better keeps the LEAN (+7.5 makes it a PLAY); IND +5 or worse goes neutral, so drop the lean.
3. Total: 41.5 still LEAN Under; 40.5 or lower, neutral. Any roof-open announcement is irrelevant (no wind).
4. SC: contest line locked at 7. Nothing changes it.

## Gate notes

1. missing_inputs: AN primer missing, so the total and spread stay LEAN (no primer cross-check).
2. Roster BLOCK, roster_age 0.0h: no props in this pass. Availability cross-checked against the official nfl.com REG12 report.
3. Kickoff not passed (built ~1 AM PT, kickoff 10 AM PT).
4. Player teams/roles from the packet plus the nfl.com report; McCarthy's NYG status confirmed via giants.com.
5. QB scenarios given above (Richardson in/out).
6. Final injury report: nfl.com/injuries/league/2026/REG12 (fetched).
7. Coaching: HC Harbaugh (NYG), Steichen (IND) per dossiers. Ignored "Gus Bradley" and "Shane Bowen" in the secondary_matchups notes (possibly stale).
