# JAX @ CHI — Week 13 game synthesis, pass: sides

As of Sat 12/05 ~8:55 PM PT (2026-12-06T04:55Z) · Kickoff Sun 12/06 10:00 AM PT, Soldier Field (open air, lakefront) · Packet built 2026-12-06T04:29:56Z · roster_vet PASS (roster 2026-12-05T20:43Z, age 7.8h; 6 UNVERIFIED, 1 INFO) · Inactives out ~8:30 AM PT Sun.

## Recommendation box

- **SPREAD:** JAX +3 -111 (BKR) | **LEAN** | basis: model | fair CHI -2.5 | edge 0.5 pts | LEAN at +3 to -120; at +2.5 the edge is gone, so PASS. It never reaches PLAY (2.0 needed).
- **TOTAL:** Under 43.5 -114 (BKR) | **PLAY** (the wind gate passes: 25.9 km/h sustained, 54.7 km/h gusts, 93% rain) | basis: news (weather) | fair 42.75 | edge 0.75 pts | PLAY to 43 at -115 or better; LEAN at 42.5 or lower, or if game-time sustained wind drops below 15 km/h.
- **MONEYLINE / SU:** **PASS**. JAX +152 shows a small value edge (shrunk 41.2% vs 38.8% no-vig). Straight-up pick: CHI.
- **SuperContest:** JAX +3.5 (contest line CHI -3.5) is a candidate. Sim cover 54.0% raw, 52.0% shrunk. The edge vs the contest line is 1.0 pt, and the hook on 3 is the main reason.
- **Pool:** SU CHI, confidence 5/16 (low).

## Game script

Rain all game and 16 mph wind with 34 mph gusts push both teams toward the run and short passing. JAX arrives without its RB1 (Tuten), a top receiver (P. Washington), its TE1 (Strange), its starting LT (Walker Little, season) and LG Milum (concussion). On offense they are down to Rodriguez Jr. and Abdullah at RB and Meyers, B. Thomas Jr. and rookie Josh Cameron at WR. CHI has extra rest after Thanksgiving, is without Loveland, and has its RT Wright (calf) and nickel CB Gordon (shoulder) questionable. Expect a game in the low 20s for each side that is decided by turnovers, field position and kicking. Margin-simulator mean: CHI by 2.5, total 42.

## QB / availability

- QBs: Lawrence (JAX) and Williams (CHI) both start [an_primer.game; availability CHI]. Ben Johnson said Williams' middle-finger injury "hasn't been an issue" [ESPN injuries API 2026-12-05T00:09Z]. No qb_operator_notes for this game.
- JAX out: Tuten RB, Parker Washington WR, Brenton Strange TE [FantasyPros 2026-12-05T21:09Z; Rotowire 12/04], G Wyatt Milum (concussion) [ESPN 12/05 02:30Z], LT Walker Little (season-ending knee) [NFL Network via article_note 14814; Sharp Worksheet 12/02]. Questionable: G Mekari (activated from IR), S Merriweather, S Ransaw. Meyers has no designation [Rotowire 12/04].
- CHI out: TE Loveland; TE Hayden Large. CB Beanie Bishop Jr. is listed SUSPENSION [FantasyPros 2026-12-06T07:20Z, needs review]. Questionable: RT Darnell Wright (calf), CB Kyler Gordon (shoulder) [ESPN 12/04].
- If Wright is out: JAX's pass rush gets a soft RT, and I move toward JAX (fair about -2). If Gordon and Bishop are both out: the CHI slot is thin against Meyers and Cameron, so JAX moves further. If Mekari is inactive: the JAX interior OL is thinner, so CHI moves.

## Market

- Spread: AN open CHI -3.5 (-113) Sun 11/29 → BKR CHI -3 -105 / JAX +3 -111 (paste 2026-12-06T04:00:54Z; BKR board 04:02:01Z, same number). That is half a point toward JAX, and some books show -2.5 (Sharp or Square YouTube). The SuperContest line of -3.5 is 0.5 worse for CHI than BKR.
- Total: AN open 49.5 (primer open 48.5) → 43.5. That 6-point drop is the weather move. BKR 1H: CHI -1, 21.5. Team totals: CHI 22.5 (o -119), JAX 20.5 (u -118).
- Splits [AN, context only, S13]: spread bets 54% CHI / money 51% JAX; ML 83% of bets on CHI; total 78% of bets on the Over. Not a reason for any pick.

## Quantitative

- Power [team-power-ratings-2026.json]: JAX SRS 8.18 (#3), net PPG +12.5 (#1), model rank #1. CHI SRS 6.30 (#6), net +6.3, model #6.
- Efficiency [team dossiers, through W12]: JAX EPA/play off #3 / def #2, TO margin +8. CHI off #10 / def #11, Pythag 7.15 expected wins vs 9 actual (+1.85, rank 4), 5-1 in one-score games, TO margin -4. CHI generates sacks at 0.089 vs JAX's 0.050 allowed; JAX's OL cluster risk is flagged.
- FTN (weekly) [ftn-stats-iq ... latest, 2026-12-06T00:56Z]: Lawrence 8.4 Y/A, 22 TD / 7 INT, pressured EPA -0.257 vs 0.424 clean. Williams 7.9 Y/A, pressured EPA -0.090, 6.6% sack rate. Rodriguez Jr. has 45.3% rush success on 75 att.
- Secondary [secondary-matchup w13]: JAX passing vs CHI is tier HIGH (Bryant IR, Gordon/Stevenson limited). CHI passing vs JAX is tier MEDIUM (Murray and J. Jones IR). Coach names in the coverage notes are stale and ignored.
- My view: JAX is about 2 points better by ratings. CHI gets about 1.5 for home field and 0.5 for rest. JAX injuries are worth about -2 (RB1, WR, TE1, LT, LG). Net view CHI -2.0, so margin-adj is -1.0 vs -3. Total: the team-average baseline is about 47.5, minus about 4 for weather and 1.5 for JAX skill and OL losses, gives 42.0, so total-adj is -1.5.

| Run | Home line | Total | m-adj | t-adj | JAX cover (excl push) | Push | Under | CHI win (excl tie) |
|---|---|---|---|---|---|---|---|---|
| Baseline BKR | -3 | 43.5 | 0 | 0 | 50.0% | 8.3% | 50.0% | — |
| Adjusted BKR | -3 | 43.5 | -1.0 | -1.5 | 52.9% | 8.3% | 54.5% | 56.4% |
| Baseline contest | -3.5 | 43.5 | 0 | 0 | 50.0% | 0 | 50.0% | — |
| Adjusted contest | -3.5 | 43.5 | -1.5 | -1.5 | 54.0% | 0 | 54.5% | — |

Shrunk probabilities (halfway to no-vig): JAX +3 52.9% → 51.8% (no-vig 50.7%). Under 54.5% → 52.9% (no-vig 51.3%). JAX ML 43.6% → 41.2% (no-vig 38.8%). JAX +3.5 (contest) 54.0% → 52.0%. The 2+ edges in the W3-10 backtest went 24-16, which is not yet proven, and this edge is model-only and small.

## Expert / podcast / article agreement

Spread and ML picks are context only (S6) and are not counted. The JAX side has Ross Tucker (+3.5, 2u), VSiN "Jaguars +3" (pool note: 60/40 JAX in ATS contests) and a second VSiN guest at +3. The CHI side has Andrew Erickson (BettingPros, -3), Josh Shepardson (Sharp, -3), the ESPN panel (-3 -111 and Swagu), the VSiN best bet (-3), Action Network (-3.5 in contest, -3), Sharp Football Analysis YouTube, Sharp or Square (-2.5) and PFT (Bears 17-13). The expert count favors CHI. The Total is flag_only: Unders came from Ross Tucker/Steve (u47.5 weather), Fezzik (u49.5, early weather read), VSiN (u44), Lock & Cash (1H under 24.5 / 23.5) and PFT (implied 30). Only Rich Hribar's Worksheet noted that the "5-1 Over" recent trend runs the other way. AN trends (Kemp favorites 31-12-1, JAX 1-16 SU vs NFC North, Coen 4-0 Dec ATS) are context only. Prior-week JAX-TEN pieces in article_selections were dropped.

## Counter-case

- JAX +3: JAX loses three of its top four scrimmage producers plus its LT and LG and faces the NFC defensive player of the month (Simmons) and a 0.089 sack-rate front in the rain. CHI has rest and home field, and the expert consensus sits on CHI. A 3-point CHI win (15.8% of sim outcomes are exactly 3) pushes. Most likely failure: Lawrence under pressure (-0.257 EPA) loses the turnover battle.
- Under 43.5: the market has already taken 6 points off. Both offenses are explosive, and JAX leads the league in 20+ yard plays differential. Recent CHI and JAX games are 5-1 to the Over. Wet conditions also create short fields and defensive or special-teams TDs. If the storm arrives late or the wind stays below 15 mph, 43.5 is roughly fair.

## Ambiguity / missing data

- missing_inputs[] is empty. projected_starters lacks second-source depth-chart reconciliation.
- Availability feed issues: "Travis Hunter (CB) OUT" is dated 2025-04-03, but FTN lists Hunter with GP 11, so the record is stale and ignored. Quinn Ewers, Dickerson, Gardeck and Striggow have UNKNOWN status. Bishop's "SUSPENSION" (07:20Z, future-dated vs now) is unverified.
- Jessie Bates III (JAX) and Jeffery Simmons (CHI) are named only from the packet (ESPN and Rotowire news items). They are not material to the picks.
- The weather is an Open-Meteo forecast built 2026-12-05T21:57Z, so gusts and timing can shift.
- The one web search for the final injury report returned headlines only ([NBC Chicago](https://www.nbcchicago.com/news/local/chicago-bears-injury-report-includes-caleb-williams-kyler-gordon/4023939/), [Sun-Times](https://chicago.suntimes.com/bears/2026/12/02/bears-injury-report-kyler-gordon-colston-loveland-jaguars-nfl), [Jaguars.com](https://www.jaguars.com/news/quick-thoughts-before-jaguars-week-13-vs-bears-depth-attained), [TSN](https://www.tsn.ca/nfl/article/mounting-injuries-leave-jaguars-turning-to-backups-as-they-try-to-close-out-afc-south/)). Designations above rely on packet ESPN/Rotowire Friday items.

## Pre-kickoff delta checklist

1. 8:30 AM PT inactives: Wright, Gordon, Mekari, Merriweather/Ransaw. If Wright and Gordon are both OUT, JAX fair is about -1.5, which is still a LEAN. If Mekari is out, trim the JAX lean.
2. Spread: if BKR moves to CHI -2.5, PASS the side. At JAX +3.5, the lean improves (edge about 1.0).
3. Total: PLAY holds at 43.5 and 43. At 42.5 or lower it becomes a LEAN. If the game-morning forecast's sustained wind is below 15 km/h, or the rain shifts out of the 10 AM-2 PM PT window, downgrade to LEAN.
4. Williams finger: any in-game or pregame report of a grip issue strengthens the Under and JAX.

## Gate notes

- Missing inputs: none. Roster: PASS, 7.8h old (6 UNVERIFIED, not named in picks). Kickoff not yet passed (about 13h out).
- No qb_operator_notes; both QBs are confirmed through the packet.
- The availability feed has known misclassifications (Hunter, Bishop), handled as above.
- Friday-designation web check: headlines only, no report text. Packet ESPN/Rotowire Friday items used.
- Secondary-matchup coverage notes carry stale coach names, which were ignored. FTN is weekly-only and was not refreshed.
- Source policy applied: expert spreads/ML, AN trends and splits are context only; expert totals are flag only.
