# TEN @ JAX — Week 12 game synthesis, pass `sides`

As of Sun 11/29 ~1:00 AM PT · Kickoff Sun 11/29 10:00 AM PT (18:00Z), EverBank Stadium (open-air) · Packet built 2026-11-29T08:49Z · roster_vet **BLOCK** (3 MISMATCH, 4 UNVERIFIED; roster 2026-11-28T21:57Z) · slate drafted by Claude, not yet confirmed by Andy.

## Recommendation box

- **SPREAD:** JAX -14 -108 (BKR) | **LEAN** | basis: model | fair JAX -15.5 | edge +1.5 pts | becomes a PLAY at -13.5 or better; at -14.5 or worse it stays a LEAN, and it is thin at -15
- **TOTAL:** Under 48.5 -117 (BKR) | **LEAN** | basis: matchup | fair 48.0 | edge 0.5 pts | at -117 the price eats the edge. Worth it only at 49+ or Under 48.5 at -110 or better
- **MONEYLINE/SU:** PASS on JAX -876 (sim 87.4% vs no-vig 87.0%) | straight-up winner **JAX**
- **SuperContest:** JAX -14.5 — not a candidate (sim 53.0% raw / 51.5% shrunk). TEN +14.5 is no better
- **Pool:** JAX SU, confidence **16** (largest favorite on the Sun/MNF board)

## Game script

Jacksonville (7-3, SRS #3, net PPG #1) hosts Tennessee (1-9, SRS #32) two weeks after winning 40-23 in Nashville as a 10.5-point favorite [Source: data/archive/2026/season/team-weeks.csv, W10]. Both teams are off ATS losses. JAX lost 23-18 at NYG as a 6-point favorite. ESPN describes the Jaguars as "simplifying the operation" after their worst offensive game in two months [Source: packet news_notes, ESPN 2026-11-27]. TEN lost 51-30 at DAL as a 7.5-point dog. The Titans have allowed 43, 40 and 51 points in their last three games [team-weeks.csv W8, W10, W11].

The likely script: JAX controls time of possession (30:20 TOP, 29.7 sec/play, 50.5% scoring drives) against a TEN offense that goes three-and-out on 23.3% of drives and averages 5.2 yards per play [Source: FTN team-offense tempo/overview, ftn-stats-iq-weekly-synthesis-context-latest.json, generated 2026-11-24]. The main way TEN covers +14 is garbage time: a late backdoor touchdown while a 17-21 point JAX lead runs clock.

## QB / availability

- **QBs:** Cam Ward (TEN) and Trevor Lawrence (JAX) are listed as known starters [packet projected_starters]. `qb_operator_notes` is empty. Ward went 21/30 for 248 yards with 2 passing TDs and 1 rushing TD at DAL, and lost a fumble [packet availability, ESPN 2026-11-22].
- **Final designations** (Fox Sports matchup page, fetched Sun 11/29):
  - JAX OUT: WR Parker Washington (shoulder), RB Bhayshul Tuten (ankle), OL Patrick Mekari (back), DE B.J. Green II (forearm).
  - JAX Questionable: C Robert Hainsey (knee).
  - TEN OUT: CB Cor'Dale Flott (neck), S Terrell Burgess (knee).
  - TEN Questionable: G Fernando Carmona Jr. (ankle), T Dan Moore Jr. (knee).
  - Packet extras: Chris Rodriguez Jr. is slated as JAX's lead back; Jakobi Meyers has no designation; Coen said a bigger WR role for Travis Hunter on short notice is "tough" [packet news_notes/availability, 11-27]. Brian Thomas Jr. and Josh Cameron pick up targets.
- **TEN kicker:** Joey Slye (personal) is uncertain. Matthew Wright was elevated Saturday as cover [packet availability, ESPN 2026-11-28 19:19Z]. A search did not confirm Slye's status. A backup kicker makes extra points and field goals less reliable and nudges TEN's backdoor chances down a little.
- **Scenarios:**
  - If Hainsey is out, JAX plays without two interior OL (Mekari is already out). That trims about 0.5 from my JAX number and pushes the side toward a pure model lean.
  - If Moore Jr. (TEN LT) is out against a press-man, blitz-heavy JAX front, add about +0.5 for JAX.
  - If Slye is out, add a small extra (about +0.25) for JAX on the side and for the Under.
  - Inactives post at about **8:30 AM PT**.

## Market

- **Spread:** AN open JAX -14 (Sun 11/22) → BKR -14 -108 both sides (Sat 5:13 PM PT; prop-board capture 01:15Z matches the paste). BetOnline JAX -14 -105 / TEN +14 -115 at 04:10Z. The SuperContest line is -14.5, 0.5 worse than BKR for JAX.
- **Total:** AN open 47.5 → BKR 48.5 (o +101 / u -117) and BOL 48 (o -113 / u -107). The total rose a point, but BKR's juice is on the Under.
- **Moneyline:** open TEN +705 / JAX -1124 → BKR +644 / -876, slightly toward TEN.
- **Splits** (context only, S13; not a reason): 87% of bets and 85% of money on JAX. 72% of bets on the Over. No sharp flags.
- **BKR derivatives:** JAX team total 30.5 (o -113), TEN team total 16.5. 1H: JAX -7.5, total 24.5. BOL total touchdowns 5.5 (o -125).

## Quantitative

- **Fair-lines model** [reports/intel/w12-model/fair-lines-w12.json, 06:19Z]: SRS 18.85, DVOA 17.76, YPP 11.31 (points, JAX-positive), HFA 1.5, JAX injury adjustment -0.5 (Hunter, Tuten, Washington). That gives a model line of -17.9, fair -16.0 and an edge of **+2.0 vs BKR**, right on the PLAY threshold. Model fair total is 47.4.
- **My adjustment:**
  - The model's -0.5 does not include Mekari (OUT), B.J. Green (OUT) or Hainsey (Q). I take another -0.5, which gives fair **-15.5** (+1.5) and a LEAN, not a PLAY.
  - DVOA is the 11-20 export (through W10), so it misses JAX's W11 dud and TEN's 51-point allowance.
  - margin-adj +1.5, total-adj -0.5. The total reason is matchup: depleted JAX skill and OL plus a slow, run-heavy blowout script. The model total is not the reason.
- **FTN team context** (11-24 export, DVOA column blank):
  - TEN defense: 0.120 EPA/play (weak), 29.0 points per game allowed, 48.5% success allowed.
  - JAX defense: -0.123 EPA/play, 16.7 points per game, 19.8% three-and-out rate, 16 takeaways.
  - JAX offense: 0.127 EPA/play, 28.7 points per game. TEN offense: -0.070 EPA/play, 19.7 points per game.
- **Secondary matchups:**
  - TEN's Flott (starter) and Burgess are out against a JAX passing game that is short Washington. Thomas Jr. gets the outside/deep boost tags.
  - On the other side, JAX's man-heavy, blitz-heavy scheme has Eric Murray (starting SS) on IR. That opens the middle for Helm and Dike.
- **Prediction markets** (context): JAX win-total median 12.42, division 55%.

| Sim run | Home line | Total | margin/total adj | JAX cover (excl push) | Over | JAX win |
|---|---|---|---|---|---|---|
| Baseline | -14 | 48.5 | 0 / 0 | 50.0% | 50.0% | 85.1% |
| Adjusted | -14 | 48.5 | +1.5 / -0.5 | **54.6% raw → 52.3% shrunk** | 48.5% (Under 51.5% raw vs 52.0% no-vig → 51.8%) | 87.4% |
| SuperContest | -14.5 | 48.5 | +1.0 / -0.5 | 53.0% raw → 51.5% | — | 87.3% |
| Play-to check | -13.5 | 48.5 | +2.0 | 56.0% raw → 53.0% | — | 87.5% |

## Expert / article agreement

- **TEN +14 / +14.5:** Andrew Erickson (BettingPros best bet, TEN +14) and Dave Tuley (VSiN best bet, TEN +14.5). Both are context-only under S6 and are not counted.
- **JAX:** PFT's predicted score is JAX 35-20 (margin 15, total 55). That is a moneyline/score pick and also context-only.
- **Total:** VSiN's Thanksgiving-trend system lists Under 47.5 as a qualifier (flag_only; it marks the total as worth a look but does not support the pick). It was priced at 47.5; the market is now 48.5.
- No podcasts or YouTube picks were ingested for W12, and no expert props are in scope for this pass.

## Counter-case

- **JAX -14 LEAN:** Double-digit home favorites are bad bets for spread backers in general, and JAX's offense just put up 18 against NYG with Washington, Tuten and Mekari now out. TEN has covered 3 of 5 as a road dog this year (W4 +11.5, W6, W8 +13.5), and Ward has thrown for multiple TDs in a shootout. A 17-point JAX lead with a soft fourth quarter lands on 14 or less. Respected handicappers (Erickson, Tuley) are on TEN.
- **Under LEAN:** TEN's defense has allowed 44.7 points per game over three weeks and is now without a starting CB and a safety. The W10 meeting went 63 points. JAX's defensive front carries a cluster-injury flag [packet availability cluster_risks]. TEN's 36-, 30- and 23-point outputs show it can score in losing scripts. Over +101 is the better price.

## Ambiguity / missing data

- The Action Network primer and the weather file are missing. Weather comes from the Fox page instead: 60-68°F, wind about 6 mph (about 10 km/h). That is below the 15 km/h Under trigger.
- roster_vet is BLOCK, so player roles are unverified. Slye's status is unconfirmed.
- The SuperContest file says kickoff is "4:05 pm ET", which conflicts with the packet and Fox (18:00Z = 1:00 PM ET). I treat 10:00 AM PT as correct.
- W12 team dossiers (`data/generated/team-dossiers/2026-w12/*.md`) do not exist. HC names come from the W11 dossiers (Saleh TEN, Coen JAX).
- `player-availability` lists "Travis Hunter (CB) OUT" dated 2025-04-03. That is a stale misclassification; Coen's quote shows Hunter as available on offense in some role. The model's -0.5 JAX adjustment includes "Travis Hunter OUT", which may be wrong. If so, the JAX number rises about 0.25.

## Pre-kickoff delta checklist

- JAX at -13.5 or better: the side becomes a **PLAY**. At -15 or worse: the LEAN is very thin.
- Hainsey inactive: drop the JAX lean to about +1.0. Moore Jr. inactive: back to about +2.0 (PLAY threshold at -14).
- Slye inactive with Wright kicking: small extra tilt toward the Under and JAX.
- Total moves to 49+ or the Under is -110 or better: the Under LEAN gains value. At 47.5 or lower: drop to a minimal lean, or flip toward the Over if JAX adds skill players.
- Inactives at about 8:30 AM PT.

## Gate notes

1. Missing inputs: Action Network primer and weather file. Neither market depends on them for a PLAY, but both stay LEANs anyway.
2. Roster BLOCK: player status treated as unverified. No props in this pass.
3. Kickoff not yet passed (about 9 hours out).
4. QB facts come from the packet `projected_starters`. Operator notes are empty.
5. Final designations come from the Fox Sports matchup page. The tennesseetitans.com injury report was not fetched.
6. Coach names come from the W11 dossiers. The `secondary_matchups` coach names (Nielsen, Wilson) were not used.
7. The FTN 11-24 export has a blank DVOA column, so the model uses the 11-20 DVOA.
8. Supabase pull was rebuilt via the connector. No W12 podcasts were ingested.
9. Slate not yet confirmed by Andy.

Sources: [Fox Sports matchup](https://www.foxsports.com/nfl/week-12-tennessee-titans-vs-jacksonville-jaguars-nov-29-2026-game-boxscore-11292?tab=matchupv2) · [CBS Slye page](https://www.cbssports.com/nfl/players/3116871/joey-slye/fantasy) · packet scratch/w12-game-synthesis-queue-sides.json · data/generated/props/bookmaker-live-2026-11-28-titans-at-jaguars.json (01:15Z) · data/generated/props/betonline-live-2026-11-29-titans-at-jaguars.json (04:10Z) · data/generated/props/bookmaker-gamelines-2026-11-28-week12.raw.txt (01:13Z).
