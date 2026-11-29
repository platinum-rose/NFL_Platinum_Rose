# NYJ @ MIA: W12 game synthesis, pass `sides`

- **As of:** Sun 11/29/2026 ~12:55 AM PT (08:55Z) · **Kickoff:** Sun 11/29 10:00 AM PT (18:00Z), Hard Rock Stadium (open-air) · **Inactives:** ~8:30 AM PT
- **Packet built:** 2026-11-29T08:49:01Z (`scratch/w12-game-synthesis-queue-sides.json`) · **roster_vet:** BLOCK (age 0.0 h). All blocking rows belong to other games (Aiyuk SF/WSH, Stoll, Tua, McLaughlin, Mukuamu, Hunter). No NYJ or MIA player is flagged.
- These are proposals for Andy to react to. They are not tickets.

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| **SPREAD** | **MIA +5.5 -104** (BKR 11/28 5:13 PM PT) | **LEAN** | model | MIA +4.5 | 1.0 pt | LEAN MIA to +4.5. It becomes a PLAY only at MIA +6.5 or better (2.0 edge). At +4 or shorter, flip to a LEAN on NYJ. |
| **TOTAL** | **Under 39.5 -107** (BKR). BOL shows 40 -110: take the 40 if it is executable. | **LEAN** | news | 39.0 | 0.5 pt | LEAN Under to 39. At 38.5 or lower, no lean. |
| **MONEYLINE / SU** | MIA +220 / NYJ -256 | **PASS** | model | MIA 31.6% (shrunk) vs 31.25% breakeven | ~0.3 prob pts | — |
| **SuperContest** | Contest line NYJ -3.5. At that number, NYJ is the correct side: raw 52.7%, shrunk ~51%. The edge is only 1.0 pt, so `supercontest_candidate`: **n** (filler only). | | | | | |
| **Pool** | SU: **NYJ** · confidence **7/16** (sim win prob ~67%) | | | | | |

The spread and SuperContest reads point at different teams, and both hold at once. The full-game market number (+5.5) sits 1 pt above my fair line, so it leans MIA. The contest number (3.5) sits 1 pt below my fair line, so it leans NYJ. Neither is a standalone-size edge. `parlay_leg_ok`: n for both (LEANs are never cash parlay legs).

## Game script
Two bottom-five teams meet. NYJ is 3-8 and won 27-24 vs LAC in W11. MIA is 1-9 and lost 26-9 at BUF. [Source: packet power_ratings; availability summaries 11/23-11/25] MIA won the W7 meeting 28-25 at MetLife. [Source: data/generated/team-dossiers/2026-w11/MIA.md game log]

Most likely script: NYJ leans on the run against a gutted MIA interior. DTs Zach Sieler, Jordan Phillips and Zeek Biggers are all on IR. [Source: ESPN MIA injuries page, fetched 11/29] Rich Hribar expects the Jets "could run the ball heavily" now that Kyle McCord is on the other side. [Source: packet article_notes, Sharp Football worksheet 11/25]

MIA's offense is the worst unit on the field: EPA/play -0.111, success rate 36.4%, sack rate 8.7%, QB-caused sack rate 17.2%. [Source: FTN 11-24 export, ftn-stats-iq-weekly-synthesis-context-latest.json] It now has a backup QB facing an edge rusher on a historic pace. David Bailey is the first player with 9.5 sacks and 6 forced fumbles in his first 10 games. [Source: packet news_notes, PFT 11/23]

The median outcome is NYJ by 4-6 in a game in the high 30s. The MIA cover path is the backdoor: a slow, run-heavy NYJ game plan bleeds clock and holds the margin near 3-4.

## QB / availability
- **MIA QB: Kyle McCord starts.** Malik Willis went on IR 11/23 (groin/core; Jeff Hafley said surgery is "not foreseen"). [Source: ESPN MIA injuries page; packet availability (FantasyPros IR 11/29 07:20Z); packet projected_starters MIA known = McCord] The fair-lines meta prices this as McCord's third start, at -0.363 EPA/db on 71 dropbacks (regressed to -0.185). MIA gets -1.5 pts in total, which includes Achane IR. [Source: reports/intel/w12-model/fair-lines-w12.json meta.adjustments.MIA]
- **NYJ QB: Geno Smith.** He went 17/21 for 176 yards and 3 TDs vs LAC. [Source: packet projected_starters; availability 11/23]
- **MIA Out:** P Bradley Pinion (groin), WR Jared Wayne (quad), CB JuJu Brents (neck/shoulder). **Questionable:** LB Ronnie Harrison Jr. K Daniel Carlson was elevated from the practice squad on Saturday, so the specialist situation is unsettled. [Source: ESPN MIA injuries page, Nov 27-28; packet availability]
- **NYJ:** WR Omar Cooper Jr. is OUT per FantasyPros 11/28. That flag needs review, and ESPN still showed him as Q on 11/23. DT Harrison Phillips (ankle) and DT T'Vondre Sweat (knee) are questionable. ESPN still lists Sweat on IR, so a designated-to-return activation is pending. RB Isaiah Davis is Q. WR Isaiah Williams practiced fully on Thursday. [Source: packet availability; ESPN NYJ injuries page, last updated 11/23]
- **Gate:** I could not retrieve the official Jets Friday report. The team-site search returned only 2020 pages. Treat NYJ statuses as unverified until inactives post.
- **Scenarios:**
  - If Phillips and Sweat are both inactive, NYJ's run defense thins, which helps the MIA +5.5 lean slightly.
  - If Cooper does play, it adds little; Garrett Wilson is the alpha either way.
  - No QB scenario swings this game short of a surprise McCord scratch. That would mean a third-string QB: +1.5 toward NYJ, and the lean flips to NYJ at -5.5.

## Market
- **AN open (Sun 11/22 5:00 PM PT):** NYJ -3.5 (-107 home), total 41.5, ML NYJ -209 / MIA +169. [Source: packet market.an_opener]
- **BKR now (11/28 5:13 PM PT; per-game board 01:15Z):** NYJ -5.5 -112 / MIA +5.5 -104, o/u 39.5 (-109/-107), ML -256/+220. Board and paste match. [Source: bookmaker-gamelines-2026-11-28-week12.raw.txt; bookmaker-live-2026-11-28-jets-at-dolphins.json]
- **Movement:** 2.0 pts toward NYJ and 2.0 pts down on the total. Both moves are the Willis-to-McCord switch (IR 11/23) being priced.
- **BOL (11/28 8:10 PM PT):** MIA +5.5 -107, total 40 -110. [Source: fair-lines-w12.json market_prices]
- **BKR vs contest:** the SuperContest locked NYJ -3.5, so BKR is 2.0 pts past the contest line. [Source: data/supercontest/week-12-lines.json, 11/28]
- **BKR team totals:** NYJ 22.5 (o -117), MIA 16.5 (o -115). 1H: NYJ -3, 20.
- **Splits (context only, S13):** spread bets 49% / money 44% on MIA; over 70% / 74%; ML MIA 12% / 15%. These are not used as a reason.

## Quantitative
- **Power ratings:** NYJ SRS -5.46 (#25), net PPG -5.18, Pythag .367. MIA SRS -6.34 (#27), net PPG -9.30 (#30), Pythag .249 (#31). [Source: packet power_ratings]
- **Fair-lines model:** SRS -0.88, DVOA -3.12 (11-20 export), YPP -5.97, HFA +1.5, ADJ -1.5. That gives a model line of MIA +2.8 and a fair line of +4.1, an edge of 1.4 on MIA. Fair total is 41.1, which is not a reason under the rules. [Source: fair-lines-w12.json]
  - I trim the edge to 1.0. The -1.5 ADJ looks light against three IR DTs plus the punter out, and against McCord's raw -0.363.
- **FTN (11-24 export, DVOA blank):**

| Unit | NYJ | MIA |
|---|---|---|
| Offense EPA/play | +0.008 | -0.111 |
| Defense EPA/play allowed | 0.057 | 0.042 |
| Pass defense EPA/db allowed | 0.155 | 0.162 |

- **Hribar points per drive allowed:** NYJ 2.44 (27th), MIA 2.45 (28th).
- **Secondary:** MIA's pass defense rates "watch", severity 1.8 (Brents out), which boosts Garrett Wilson as the alpha. NYJ's pass defense rates "low". The coach names in these notes (Weaver, Saleh) are stale; the dossiers list Hafley and Glenn.

**Simulator** (`margin-simulator.mjs`, selftest PASS):

| Run | MIA cover | NYJ cover | Over | Under | MIA win |
|---|---|---|---|---|---|
| Baseline +5.5 / 39.5 | 50.0% | 50.0% | 50.0% | 50.0% | 31.5% |
| Adjusted (margin +1.0 MIA, total -0.5) | **52.7%** (shrunk 50.9%) | 47.3% | 48.5% | **51.5%** (shrunk 50.7%) | 33.9% (32.8% excl. tie) |
| SC baseline +3.5 | 50.0% | 50.0% | — | — | 35.9% |
| SC adjusted (-1.0 vs the 3.5) | 47.3% | **52.7%** | — | — | 33.5% |

**Adjustment reasons:**
- **Margin +1.0 MIA:** the model's +1.4, minus 0.4 because the McCord and pass-rush mismatch may be under-priced.
- **Total -0.5:** a backup QB, a run-heavy NYJ script, and a 39.5 market already down from 41.5. I keep the shift small because both defenses rank 27th-28th in points per drive.

**No-vig prices:** BKR MIA 49.1%, Under 49.8%, MIA ML 30.3%.

## Expert / article agreement
- **MIA side (all context_only under S6, so not counted):**
  - Dave Tuley (VSiN): MIA +3.5, a best bet, 11/25. He took 3.5; the current 5.5 is 2 pts better for MIA.
  - Andrew Erickson (BettingPros): MIA +6, a best bet, 11/27 and re-posted 11/29. BKR now has 5.5, 0.5 worse than his number.
  - PFT: MIA SU, 23-13.
- **NYJ side:** no named expert in the packet. VSiN notes pool percentages of 67/33 for MIA in ATS contests and 67/33 for NYJ in SU pools.
- **Totals (flag_only):** PFT's 23-13 implies 36, which flags the Under. It does not support it.
- No podcasts or YouTube picks were ingested for W12.

## Counter-cases
- **MIA +5.5:** NYJ's run game against three missing MIA DTs, plus Bailey against a 17%-QB-sack-rate offense, is how a 9-14-pt NYJ win happens. McCord's 71-dropback sample may be his true level, not noise. The market's 2-pt move may be right or even short.
- **Under 39.5:** both defenses allow QB1 games (NYJ allowed one six weeks running, including Willis's 26 pts) and rank 27th-28th in points per drive. MIA's specialist chaos (punter out) can create short fields. Totals in the high 30s also sit on 37/41 key numbers in both directions.
- **NYJ SC -3.5:** MIA won the first meeting and is at home. A 3-pt NYJ win loses at -3.5, and the simulator puts the exact-3 margin at 14.8%.

## Ambiguity / missing data
- The Action Network primer is missing, and so is the weather file. Open-Meteo blocked the fetch and search found no W12 forecast. Late-November Miami weather is rarely a factor, but wind is unverified, so the Under cannot meet the wind gate.
- The W12 team dossiers do not exist (`data/generated/team-dossiers/2026-w12/` is absent). I used the W11 dossiers for identity and coaches only.
- The official NYJ Friday report was not retrieved. Cooper OUT and the Sweat activation are unconfirmed.
- The w12 slate is drafted and not confirmed by Andy (`operator_confirmed: false`). The Supabase pull was rebuilt through the connector.
- FTN DVOA is from 11-20; the 11-24 column is blank.

## Pre-kickoff delta checklist
1. **Inactives (8:30 AM PT):** check Phillips and Sweat (NYJ DT), Cooper, and Davis. Also confirm McCord is active and who kicks and punts for MIA.
2. **MIA spread number:**
   - +6.5 or better: upgrade the spread to PLAY (2.0 edge).
   - +4.5: no edge.
   - +4 or shorter: flip the lean to NYJ.
3. **Total:** 40 or higher strengthens the Under LEAN. At 38.5 or lower, drop the lean.
4. **Weather:** a gametime wind forecast of 15+ km/h converts the Under to a PLAY-eligible case.
5. **MIA ML:** stays a PASS unless the price reaches +250 or better (breakeven 28.6% vs 31.6% shrunk).

## Gate notes
- `missing_inputs`: Action Network primer missing, so no market depends on it. Weather is missing, so the total stays a LEAN.
- roster_vet is BLOCK, but no row touches NYJ or MIA, and no props are in this pass.
- Kickoff has not passed (about 9 h out).
- Player statuses come from the packet and the ESPN pages, not from memory. The `latest.json` misclassification caveat applies: Sweat is tagged ACTIVE_NEWS but is on IR per ESPN.
- I made one web search for the final injury reports. It returned 2020 pages for NYJ; the ESPN team pages were used instead.
- The stale coach names in `secondary_matchups` were ignored.
- No wagers, no Supabase, no git, no paid APIs.
