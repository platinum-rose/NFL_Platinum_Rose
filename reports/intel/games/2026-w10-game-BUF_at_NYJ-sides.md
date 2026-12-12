# BUF @ NYJ — Week 10 game synthesis, pass `sides`

- As of: Fri 11/13 ~8:50 PM PT (2026-11-14T04:50Z)
- Kickoff: Sun 11/15 10:00 AM PT, MetLife Stadium (outdoors). Inactives about 8:30 AM PT Sunday.
- Packet built: 2026-11-14T04:38:22Z (scratch/w10-game-synthesis-queue-sides.json). roster_vet: **PASS** (roster age 0.9 h, 5 UNVERIFIED league-wide).
- Model baseline: reports/intel/w10-model/fair-lines-w10.json (generated 2026-11-14T04:42:51Z, BKR lines from Fri 7:36 PM PT).

## Recommendation box

| Market | Pick | Tier | Fair | Edge vs BKR | Playable-to |
|---|---|---|---|---|---|
| SPREAD | **PASS** (lean NYJ only at +8.5 -110 or better) | PASS | BUF -7.7 | 0.3 pts NYJ side, below the -117 price | NYJ +8.5 -110 = C; NYJ +8 -117 = pass; BUF only at -7 or better |
| TOTAL | **UNDER 51 -109** (BKR, 7:36 PM PT) | C (capped: weather input missing) | 50.0 | 1.0 pt | to 50.5 -110; pass at 50 |
| MONEYLINE / SU | **PASS** on price; SU winner BUF | PASS | BUF ~77% (≈ -335) | none: BKR -388 is about 77.1% no-vig | n/a |
| SuperContest (BUF -7.5) | Not a candidate. If forced: BUF -7.5 (50.6% in the sim) | C- | BUF -7.7 | 0.2 pts | — |
| Pool | SU **BUF**, confidence **13/16** | — | — | — | — |

Card fit: spread `parlay_leg_ok`: n. Under: `parlay_leg_ok` = y only as a low-weight leg, `standalone_preferred` = n. BUF ML is fine as a straight-up/teaser anchor (BUF -2 teaser through 7 and 3), not as a value bet.

## Game script

Buffalo (7-1, SRS #4, EPA/play off #3) plays at 2-7 New York on five days' rest after a physical 23-6 MNF win at Minnesota where Brady leaned on 31 Cook carries [Source: news_notes, ESPN 2026-11-10T04:43Z; BUF dossier game log]. Expect a similar script: Buffalo controls the game with the run game and Allen efficiency against a Jets pass defense that is bad by FTN (pass DVOA 19.8%, EPA/DB 0.161) [Source: NYJ dossier FTN through W9]. Buffalo should lead by 7–14 in the second half, which raises backdoor risk for -8. That risk is bigger because Buffalo is on short rest, its right tackle is probably out, and teams off the Vikings defense on short rest lose second halves by 3.5 PPG (11 teams) [Source: an_primer W10 Abrams]. New York's offense (20.2 PPG, sack rate 8.9%) needs Garrett Wilson back to threaten the BUF corners, who are thin with Strong on IR and Benford questionable [Source: secondary_matchups NYJ-off].

## QB / availability

- QBs: Josh Allen (BUF) and Geno Smith (NYJ) are the projected starters, confirmed in Andy's QB check [Source: reports/intel/w10-qb-news-check-2026-11-13.md, row 15; packet projected_starters]. No backup-QB scenario. `qb_operator_notes` is empty for this game.
- BUF: **OT Spencer Brown DOUBTFUL** (ESPN, 2026-11-13T22:37Z). CB Christian Benford, CB Jordan Hancock and LB Sam Franklin Jr. are QUESTIONABLE (FantasyPros, 11/13 08:00Z; this may reflect earlier practice data). CB Dorian Strong is on IR. TE Kincaid (ankle) has no designation. S Amani Hooker (trade from TEN) will play per Brady [Source: availability.BUF, ESPN 2026-11-13T23:11Z].
- NYJ: **WR Garrett Wilson QUESTIONABLE** (concussion, one step left; Glenn expects him cleared) [Rotowire/NY Post 2026-11-13T16:11Z]. WR Omar Cooper Jr. and WR Adonai Mitchell are Q but practiced fully Friday. CB Jarvis Brownlee Jr. is Q. **LB Trevin Wallace OUT.** DT Harrison Phillips, DE Joseph Ossai, CB Nahshon Wright and S VJ Payne are Q (FantasyPros). The feed flags a defensive-front cluster risk (9 events, 4 worsening) [Source: availability.NYJ.summary].
- If Wilson is **out**: NYJ pass offense loses its alpha (secondary-matchup opportunity score 7.5). Lean firms to Under, and BUF -8 becomes closer to a fair bet (about -0.5 pt NYJ). If Wilson is **in** at full role: no change.
- If Brown **plays** (upgrade): about +0.3 pt to BUF. That is not enough to bet BUF -8.

## Market

- AN open (Sun 11/8): BUF -8.5 (NYJ -111), total 51.5, ML BUF -522 [Source: data/odds/actionnetwork-openers-2026-w10.json]. BKR Fri 7:36 PM PT: **BUF -8 +101 / NYJ +8 -117, o/u 51 (-107/-109), ML -388/+323** [Source: bookmaker-gamelines-2026-11-13-week10.raw.txt and bookmaker-live-2026-11-13-bills-at-jets.json, capturedAt 2026-11-14T03:36:23Z; same capture, nothing newer]. The spread moved 0.5 toward NYJ, and the -117 shade says BKR is close to -7.5. ML went from -522 to -388, a large move toward NYJ. The total dropped 0.5.
- SuperContest line BUF -7.5 is 0.5 better than BKR for BUF backers [Source: data/supercontest/week-10-lines.json, 2026-11-12T19:22Z].
- Splits: AN primer shows 92% of bets / 87% of money on BUF. Packet splits (11/12 23:23Z) show NYJ 8% bets / 15% money, a 7-pt gap toward NYJ (below the 10-pt sharp flag). Total: 56% bets / 60% money on the Under. BetMGM: 68% of money on Bills -7.5 [news_notes 11/13 15:15Z].
- **Sharp reports:** Jets +8.5 are named as respected money at Caesars (11/12 17:01Z) and at the books in the Yahoo betting-buzz post (11/13). That money has already been taken: the 8.5 is gone.
- Prediction markets: context only, and the ladders are coherent (BUF win-total median 13.9, NYJ 5.2).
- Data conflict: the AN primer `total_open` shows 45.5, but the openers file shows 51.5 and the model shows 50.5. The primer value looks like a lookahead or stale field. Not used.

## Quantitative

- Power: BUF SRS 7.92 vs NYJ -4.51 (12.4 pts neutral). Model components: SRS -12.43, DVOA -10.68, YPP -5.02, HFA 1.5. **Model fair NYJ +8.4, edge -0.4 (BUF side); fair total 50.6** [Source: fair-lines-w10.json]. Intel projection +9.4 (BUF pass O #4 vs NYJ pass D #30; BUF explosives #1).
- FTN: BUF off DVOA 22.1%, pass 46.5%, but pass protection under pressure is -54.1% DVOA with a 6.1% sack rate, which matters with Brown out. NYJ sack rate generated is 7.1% (FTN stale_1wk for BUF).
- My adjustments on top of the model (home-positive): **margin +0.3** (BUF on five days' rest on the road; Brown doubtful; NYJ has the rest edge, and rest-advantage teams are 31-13-1 ATS this season [news_notes 11/13 23:12Z]; offset by the Jets' 0-17 SU / 4-12-1 ATS record as 7+ dogs since 2023 and the Torbert trend). **Total -1.0** (trade-deadline-week unders 37-18 over four seasons; BUF defense allowed 2.9 and 3.9 YPP the last two weeks; Hooker adds safety depth; Brown's absence and the short week argue for a run-heavy BUF; Under money 60%).

| Sim run | Home cover (excl push) | Away cover | Push | Over / Under (excl push) | NYJ win |
|---|---|---|---|---|---|
| Baseline BKR +8 / 51 | 50.0% | 50.0% | 2.5% | 50.0 / 50.0 | 23.0% |
| Adjusted (+0.3, -1.0) | 50.9% | 49.1% | 2.5% | 46.9 / **53.1** | 23.7% |
| SC baseline +7.5 | 50.0% | 50.0% | 0 | — | 24.0% |
| SC adjusted (-0.2 vs 7.5) | 49.4% | **50.6% BUF** | 0 | — | 23.6% |

Break-evens: NYJ +8 -117 needs 53.9% (sim 50.9%, a pass). BUF -8 +101 needs 49.8% (sim 49.1%, a pass). Under 51 -109 needs 52.2% (sim 53.1%, a thin edge).

## Expert / podcast / article agreement

- **NYJ +8.5:** Lock & Cash / Jeff Anabi (third best bet; X and YouTube count as one opinion; he lines it just under 7) [data/twitter/twitter-video-picks-2026-w10.json]. Steve Makinen, VSiN best bet. Tuley says "Jets 55/45 in ATS contests on principle" but passes.
- **BUF -8.5:** BettingPros (article plus the YouTube early-picks show, one opinion: "double-digit blowout"). PFT score prediction BUF 30-17 (margin 13, total 47).
- **BUF teaser legs** (not comparable to the full-game spread): Ross Tucker (-2.5, 2u; the Even Money pull is the same pick, one opinion), Sharp or Square (-1.5), Tuley (-1.5 teaser).
- **BUF ML:** Zachary Cohen (VSiN, ML parlay with GB). Survivor: ESPN Kraemer says use the Bills this week.
- **Total:** BettingPros Over 51. No Under pick from experts. Fezzik NYJ 4Q +2.5 is not comparable.
- Repricing: the +8.5 picks are now +8 -117 at BKR, half a point worse plus juice. The BettingPros -8.5 is now -8 +101, better for BUF backers.
- Dropped: the Bills-Vikings W9 pieces in pick_signals (prior week, including the excluded Brandon Anderson piece) and the Cohen "Over 43.5" (that was the W9 game).

## Counter-case

- **Spread PASS → BUF -8:** Jets are 0-17 SU as 7+ dogs since 2023 and 2-11 ATS off 20+ losses. Home dogs with Torbert officiating are 21-44 ATS, and the Jets are 0-7 ATS at home with Torbert. NYJ pass D is #30. The model's fair line is -8.4, so BUF has 0.4 pts of value at +101.
- **Spread PASS → NYJ:** The sharp money and the short-rest road favorite are real. Road favorites over 8.5 are 29-48-1 ATS since 2020. Big favorites were 6-20-3 ATS in Weeks 1-8.
- **Under:** The Jets are 11-3 to the Over in division games. BUF games average 55 points. BUF's corners are thin, and NYJ just scored 25 and 33 at home. Kincaid and Shakir are flagged for middle-of-field boosts. If Wilson plays and the BUF secondary is short, 51 is fair or low.
- **ML pass:** BUF is a 77% favorite, and the price matches it.

## Ambiguity / missing data

- **Weather missing** (`2026-w10-weather-venue.json` absent). This is an outdoor November game in New Jersey, so wind could matter. The total is capped at C.
- My one Friday injury-report web search returned only 2021, 2023 and 2025 pages (newyorkjets.com Friday 2021, Rotowire Friday W10 2025). The official 2026 Friday report was **not verified**, so designations come from the packet's ESPN/Rotowire Friday 11/13 feed. The FantasyPros "Q" entries timestamped 08:00Z may be stale estimates.
- The AN primer total_open of 45.5 conflicts with the 51.5 in the openers file.
- The `secondary_matchups` coverage notes name stale coaches and players (Saleh, McDermott, Gardner/Reed). Ignored, per the dossiers (HC Brady / Glenn).
- The team dossiers show `roster_gate: failed` with availability missing, but the queue's roster_vet is PASS (built later). Availability is taken from the packet.

## Pre-kickoff delta checklist

1. Garrett Wilson inactive → Under to B-, BUF -8 to C.
2. Spencer Brown active → no action. If any other BUF OL is ruled out → NYJ +8 moves toward playable.
3. Benford active/inactive: if he is out with Strong on IR, take the Under down to a pass.
4. NYJ +8.5 -110 reappears at BKR → NYJ +8.5 C.
5. BUF -7 or better → BUF C. A total of 50 or lower → Under is a pass. A total of 52 or higher → Under to B-.
6. Wind forecast of 15+ mph sustained → Under to B-.

## Gate notes

- missing_inputs[]: empty. The `weather` source is missing in the queue, so the total is capped at C.
- roster_vet: PASS, 0.9 h old.
- Kickoff has not passed, so this is a forward pick.
- The required Friday injury search did not surface the 2026 report, so the packet feed was used.
- Coach names in the coverage notes are stale and were ignored.
- Brandon Anderson is excluded; his only item was the W9 BUF@MIN piece, and it was dropped.
