# CAR @ TB — Week 12 game synthesis, pass `sides`

- **As of:** Sun 11/29/2026 ~1:00 AM PT (generated 2026-11-29 ~09:00Z)
- **Kickoff:** Mon 11/30 5:15 PM PT (MNF), Raymond James Stadium (outdoors, grass). Inactives ~3:45 PM PT Mon.
- **Packet built_at:** 2026-11-29T08:49:01Z (`scratch/w12-game-synthesis-queue-sides.json`)
- **roster_vet:** BLOCK (blocking rows are Aiyuk/SEA@SF and other games; no CAR or TB player is flagged) [Source: data/generated/master-intel/w12-roster-vet.json]

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to / sensitivity |
|---|---|---|---|---|---|---|
| **SPREAD** | **TB -3 -113** | LEAN | model | TB -3.8 | +0.8 pts | LEAN TB to -3 -120. Never a PLAY at a realistic number (PLAY needs fair edge 2.0, i.e. TB -1.5 or better). At -3.5 it is a no-edge coin flip; lean CAR +3.5 only if the price is -110 or better |
| **TOTAL** | **Under 44 -111** | LEAN | matchup | 43.0 | -1.0 pts | LEAN to 43.5. At 43 or lower the lean is gone. Becomes a PLAY only with wind 15+ km/h at kickoff or a QB downgrade (Mayfield or Young inactive) |
| **MONEYLINE / SU** | PASS (TB -164) | PASS | model | TB -154 | ~0.5 pt prob | Straight-up winner TB |
| **SuperContest** | TB -3 (contest line = BKR) | not a candidate | model | -3.8 | +0.8 | Use only as a filler if you need a fifth play |
| **Pool** | SU: **TB** | confidence 6/16 | | | | ~61% win prob |

Model numbers (shrunk halfway to no-vig): TB cover 51.7% (raw 52.3%, no-vig 51.1%, pushes excluded); Under 51.9% (raw 53.1%, no-vig 50.7%); TB win 60.6% (raw 61.0%, no-vig 60.1%).

## Game script

This is Tampa Bay's elite defense against an average Carolina offense on the road. Tampa Bay ranks #1 in defensive EPA through W10 (−0.163) and FTN has it at −0.124 EPA/play with 19 takeaways and 16 INTs in 10 games [Source: data/generated/team-dossiers/2026-w11/TB.md; FTN team-defense efficiency/overview, ftn-stats-iq-weekly-synthesis-context-latest.json, generated 2026-11-24]. Tampa Bay's offense is poor: −0.096 EPA/play, −0.157 EPA/dropback, 9.2% sack rate and 46% rush rate [Source: FTN team-offense, same file]. Expect a run-leaning, low-tempo home game (TB plays at 29.8 sec/play) that turns on turnovers. **Tampa Bay won the W7 meeting 43-13 at Carolina** (+4 turnovers, 5 sacks) [Source: TB.md W11 dossier game log]. Hribar: Tampa Bay scores 1.38 points per drive at home (31st) and allows 1.32 at home (2nd). Carolina allows 1.44 on the road (3rd) against 3.07 at home [Source: packet article_notes, Sharp Football worksheet, 2026-11-27]. Tampa Bay's five home games through W9 finished 42, 39, 31, 45 and 16 total points. Carolina has the higher-variance offense (52.3 combined PPG in its games), but Young on the road is 56.2% completions and 6.5 Y/A.

## QB / availability

- **QBs:** Bryce Young (foot) and Baker Mayfield (foot/right thumb) were both full participants Thu and Fri, with no designation. Both are expected to start [Source: buccaneers.com/team/injury-report/week/REG-12 (fetched 11/29); packet projected_starters].
- **CAR OUT:** LB Bobby Okereke (foot, DNP/DNP) and OLB Patrick Jones II (ankle) [Source: packet availability, ESPN 2026-11-28T17:37Z; ESPN news 18:57Z]. **CAR Q:** OLB Jaelan Phillips (ankle, LP/LP), OLB Thomas Incoom (calf, LP/LP), LB Jackson Kuwatch (illness, DNP/DNP), TE Feleipe Franks (wrist) [Source: packet availability; FantasyPros/ESPN 11-27/28]. The packet flags a **defensive-front cluster risk** for CAR (4 events, 2 worsening). If Phillips also sits, Carolina's edge group is thin, which supports TB moving the ball on the ground and a slightly bigger TB margin. **No designation:** WR Tetairoa McMillan (foot, DNP to LP), TEs Waller, Tremble and Mitchell Evans [Source: packet availability, Panthers site via ESPN 11-28].
- **TB OUT:** S Antoine Winfield Jr. (ankle, DNP/DNP) [Source: packet availability, ESPN 2026-11-28T17:13Z]. The model carries −0.3 for him. **TB Q:** WR Tez Johnson (illness, DNP Fri), LB SirVocea Dennis (back), DL Elijah Simmons (concussion). **CB Benjamin Morrison** (hamstring/back, DNP/DNP) is on the team report but is not in the packet feed; his game status is unverified.
- **If-out scenarios:** if McMillan is inactive, CAR's passing ceiling drops, which strengthens the Under and nudges TB (~+0.5). If Phillips is out, add ~+0.3 to TB. If either QB is inactive, re-run the game: that is the only thing that makes the Under a PLAY.

## Market

- **AN open** (Sun 11/22 5:00 PM PT): TB −2.5 (−117), total 44, ML TB −145 / CAR +125 [Source: packet market.an_opener].
- **BKR** Sat 11/28 5:13 PM PT paste: TB −3 −113 / CAR +3 −103, o44 −105 / u44 −111, ML TB −164 / CAR +142. The BKR prop board at 5:17 PM PT (2026-11-29T01:17Z) shows the same lines, so it is the newest Bookmaker number [Source: data/generated/props/bookmaker-gamelines-2026-11-28-week12.raw.txt; bookmaker-live-2026-11-28-panthers-at-buccaneers.json]. BKR team totals: TB 23.5 (o −111), CAR 20.5 (u −115). 1H: TB −1.5, 21.5.
- **BetOnline** Sat 8:10 PM PT: TB −3 −113, 43.5 (o −108 / u −112), ML −165/+145 [Source: betonline-live-2026-11-29-panthers-at-buccaneers.json].
- **Movement:** the spread went from TB −2.5 to −3 at a heavier price (the move was toward TB through the key number). The total is flat at 44 (BOL 43.5). **SuperContest:** TB −3, the same as BKR, so there is no contest gap.
- **Splits (context only, S13):** spread 40% bets / 43% money on TB; Over 82% / 81%; ML TB 67% / 59% [Source: packet splits, AN 2026-11-28T03:07Z]. None of this feeds either pick.

## Quantitative

- **Power ratings:** SRS TB +2.27 (#12) vs CAR −2.08 (#20). Composite model rank TB 13, CAR 19 [Source: packet power_ratings]. TB is 3-7 against a 0.538 Pythag and 1-6 in one-score games (W10 dossier), so its record understates the team. CAR is 5-5 on a −1.5 net PPG.
- **Fair-lines model (W12):** SRS 4.35, DVOA 4.61, YPP −3.41 → model TB −4.1, fair −3.6, edge +0.6, base total 47.6, fair total 45.5 [Source: reports/intel/w12-model/fair-lines-w12.json, 2026-11-29T06:19Z]. DVOA comes from the 11-20 FTN export (through W10).
- **My adjustment:** +0.5 TB on top of the model for Carolina's front-seven losses, which are not in the ADJ table (CAR adj = 0): Okereke and Jones OUT, Phillips Q. That gives a view of −4.6 and a fair line of −3.8, so the simulator margin-adj is **+0.8**. On the total I go **−1.0** against the model's +2.0. The fair-total edge is excluded by rule (11-23 backtest). My lean comes from the venue split instead: TB home points per drive (31st off, 2nd def), TB's five sub-46 home totals, and CAR's road defense being 3rd. The YPP component (−3.41) argues CAR is closer than SRS/DVOA say, which caps my confidence.
- **Secondary:** with CB Jaycee Horn and CB Akayleb Evans on IR (both elite or starter outside CBs), CAR's boundary coverage is open to TB alpha/outside receivers. TB runs a blitz-heavy two-high zone that boosts slot and underneath work for CAR [Source: packet secondary_matchups, 2026-11-27]. The CAR WR names in that block are default roles and need verification.

| Sim run | home_line | total | margin_adj | total_adj | TB cover (excl push) | push | Under (excl push) | TB win |
|---|---|---|---|---|---|---|---|---|
| Baseline | −3 | 44 | 0 | 0 | 50.0% | 8.3% | 50.0% | 60.1% |
| Adjusted (BKR = SC line) | −3 | 44 | +0.8 | −1.0 | 52.3% | 8.2% | 53.1% | 62.2% (61.0% excl tie) |

The SuperContest line equals BKR, so the same run applies. `margin-simulator.mjs --selftest` passed.

## Expert / article agreement

- **TB side** (context only, S6): VSiN "Buccaneers −3" (11/28); Action Network "make this TB −5 or −6, grab −2.5" (11/29); PFT predicted score TB 27-20.
- **CAR side** (context only): BettingPros/Andrew Erickson CAR +3 (11/27); Dave Tuley (VSiN) CAR +9 teaser leg.
- **Totals** (flag only): VSiN Thanksgiving system Under 43.5 (11/24); Tuley Under 49.5 teaser leg. PFT's 27-20 implies 47. None of these support the Under; they only flag the game.
- No podcasts or YouTube picks were ingested for W12. The AN primer is missing.

## Counter-case

- **TB −3 lean:** TB's offense (−0.157 EPA/db, 9.2% sack rate) can't separate, and its 1-6 one-score record may not be all luck. A 3-point TB win pushes (8.3%), and the YPP component makes CAR the better yardage team (+3.4). CAR has won close games behind Young's late drives. The line already moved through 3 toward TB.
- **Under 44 lean:** CAR games average 52.3 points. CAR's red-zone defense allows a league-high 75.9% TD rate. Winfield is out of the TB secondary. Mayfield's TB offense hit 43 in the first meeting. The model's base total is 47.6.
- **ML PASS:** a TB win at 60-62% only matches the −164 price (60.1% no-vig).

## Ambiguity / missing data

- **Weather file is missing** (no Open-Meteo access). The game is outdoors in Tampa. I could not get a dated forecast, so wind is unknown and the Under can't reach PLAY status on weather.
- The W12 team dossiers (`data/generated/team-dossiers/2026-w12/*.md`) **do not exist**, so I used the W11 dossiers (data through W10). Coaching names come from the dossiers: Canales and Bowles.
- The AN primer, expert_picks_pull, YouTube and podcast inputs are all empty. The slate file is not operator-confirmed. The Supabase pull was rebuilt via the connector.
- Benjamin Morrison's game status is not in the packet. Saturday designations for Phillips, Incoom and Kuwatch come from FantasyPros/ESPN feeds (`needs_human_review`), and the official team pages still showed "UNSPECIFIED" when fetched.
- FTN DVOA is through W10 (the 11-24 export had a blank DVOA column).

## Pre-kickoff delta checklist

- [ ] **Monday's injury report is not out yet.** Check Monday's final designations and the 3:45 PM PT inactives: McMillan, Phillips, Incoom, Tez Johnson, Morrison, Dennis.
- [ ] Either QB inactive or limited → re-run. The Under becomes a PLAY candidate and the spread moves toward the healthy QB's side.
- [ ] Wind at kickoff 15+ km/h → the Under can be upgraded to PLAY.
- [ ] Spread to TB −3.5 → drop the TB lean (coin flip); lean CAR +3.5 only at −110 or better. TB −2.5 → the TB lean firms (still a LEAN).
- [ ] Total to 43 or lower → the Under lean is gone (no edge). 45+ → the Under lean strengthens.
- [ ] ML TB −150 or better → re-check (fair −154).

## Gate notes

1. missing_inputs: Action Network primer, so all markets stay LEAN-capable only. The weather file and W12 dossiers are also missing (not listed in the packet).
2. roster_vet BLOCK. No CAR or TB player is affected. Player names here come from the packet feeds and the team injury pages.
3. Kickoff has not passed. This is a forward pick.
4. qb_operator_notes are empty. Both QBs come from the official practice reports (FP/FP).
5. Final designations: the official team pages (fetched 11/29) still showed UNSPECIFIED. Statuses come from packet ESPN feeds of 11-28. Monday's report is not yet out.
6. W12 dossiers are missing; I used W11 (data through W10). Coaching names in secondary_matchups are ignored.
