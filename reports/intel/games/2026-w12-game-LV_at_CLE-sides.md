# 2026 W12 — LV @ CLE — game synthesis, pass `sides`

As of Sun 11/29 ~01:00 PT · Kickoff **Sun 11/29 5:20 PM PT** (SNF, Huntington Bank Field, open air) · Packet built 2026-11-29T08:49Z · roster_vet **BLOCK** (no LV/CLE rows in the blocking list; the BLOCK is SF/WSH, but every player below is treated as unverified)

## Recommendation box

- **SPREAD: LV +5.5 +101 (BKR 11/28 5:13 PM PT) | LEAN | basis: matchup | fair CLE −5.0 | edge 0.5 pts toward LV | still a LEAN at +6 or +5; flips to a CLE lean if Bowers is inactive (fair −5.75)**
- **TOTAL: Under 38.5 −105 (BKR) | PLAY | basis: news (weather: rain, sustained wind 10–11 mph = 16–18 km/h, gusts to ~37 mph; plus a named QB downgrade, rookie Mendoza) | fair 37.5 | edge 1.0 pt | PLAY down to 38; LEAN at 37.5 or lower**
- **MONEYLINE/SU: PASS** (CLE −277 no-vig 71.2%; my shrunk number 68.1%; LV +236 shows about +2 pts of value, too thin to play) · SU winner **CLE**
- **SuperContest: not a candidate** (CLE −4.5 = my view, no edge; the model sims CLE −4.5 at 53%)
- **Pool: CLE straight up, confidence 9/16**

## Game script
Two bad offenses meet in steady rain. CLE scores 18.8 PPG, 1.54 pts/drive and gives up a 10.5% sack rate [Source: FTN team-offense 11-24 ctx; W11 CLE dossier]. LV has a rookie QB in his third start; Mendoza was sacked 11 times in his first two [Source: Yahoo weather piece 11/29 00:51Z; ESPN 11/23]. Both teams are pass-heavy (dropback rates of 62–64%), and that hurts most in rain. The likely game is a low-scoring CLE win by 3–7, decided by a fumble or a sack-fumble. LV's defense is soft (EPA/play +0.094, 29.7 pts/g allowed, two starting DTs out), and that is the main path to a CLE cover. LV's backdoor depends on Bowers and Jeanty's receiving volume (Jeanty had 5-90-1 receiving in W11).

## QB / availability
- QBs: **Deshaun Watson (CLE)** and **Fernando Mendoza (LV)**. qb_operator_notes is empty, so this comes from the packet availability feed and the ESPN/Yahoo previews. Kirk Cousins (LV W1–9) is now with MIN per the model meta, so LV's season numbers overstate this offense. The model's LV −2.5 ADJ covers that [Source: fair-lines-w12.json meta.adjustments.LV].
- **LV:** TE **Brock Bowers Q (ankle)**. He was limited midweek, and Wednesday reports said the team was optimistic [Rotowire 11/25]. He did not practice Friday and was "not spotted" [ESPN 11/27 22:55Z]. DT Adam Butler is OUT (concussion). ESPN 11/27 says LV is "missing two of its starting defensive tackles and a backup". The feed lists Tonka Hemingway (OUT) and JJ Pegues (Q) under LV, but the team assignments are unverified (the feed has known misclassification bugs). CB Darrell Luter Jr. is OUT. DE Patrick Johnson is Q. CB Chigozie Anusiem is on IR.
- **CLE:** WR **Denzel Boston Q (quad)**: DNP Thursday and absent Friday, so likely limited or out. OT Austin Barber is Q (knee). DE Derek Barnett is OUT. RB Raheim Sanders was activated from IR with no designation. TE Harold Fannin Jr. was full Thursday. Quincy Williams, Isaiah McGuire and Ronnie Hickman carry no designation. CB Damarri Mathis is on IR. CLE is coming off its W11 bye.
- **If Bowers is OUT:** the model ADJ is −3.0 for LV, giving fair −5.9 [fair-lines scenario] and my fair about −5.75. The spread lean then moves to CLE −5.5 at about 0 edge. The Under gets stronger.
- **If Boston is OUT:** CLE loses its deep target (27% of his targets travel 20+ yards; 40.5% air-yard share) [Sharp Football worksheet note]. That helps the Under and LV slightly.
- **Flip news:** inactives at **3:50 PM PT** (90 minutes before kickoff).

## Market
- AN open (Sun 11/22): CLE −4.5 −109, total 41.5, ML −222/+185. BKR 5:13 PM PT 11/28: CLE −5.5 −117 / LV +5.5 +101, o38.5 −111 / u38.5 −105, ML −277/+236. BetOnline 8:10 PM PT: −6 −110, 39 (o −108 / u −112) [bkr_gamelines raw; betonline-live 04:10Z].
- Movement: about 1.0–1.5 pts toward CLE and **3 pts down on the total**. The market has already priced the weather and the DT injuries; the Under is no longer the 41.5 number.
- The BKR prop-board game rows (01:16:53Z) match the paste (01:13:45Z). No newer BKR number exists.
- BKR team totals: CLE 22.5 (o −115), LV 16.5 (u −111). BKR 1H: CLE −3, total 19.5 (u −112).
- SuperContest locked line: CLE −4.5, a full point better for CLE backers than BKR, but the sim has CLE at only 53% there. The contest file shows a "Sun 1:00 pm ET" kickoff; the game is SNF.
- Splits (context only, S13; not a reason): 30% of spread bets and 29% of money on CLE; 79% of bets and 76% of money on the Over.

## Quantitative
- Power ratings: SRS LV −2.9 (#22) vs CLE −4.8 (#24). Pythag win% is about equal (.399 vs .408). CLE is 6-2 in one-score games, 1.92 wins over expectation (#2 luck), and 4-0 at home. Market-implied win totals: LV 6.8, CLE 10.0 (CLE market z-score delta +1.02, meaning the market rates CLE above the model) [power_ratings; prediction_markets].
- Fair-lines model: model line −5.2, fair −5.6, edge vs BKR +0.1. Components: SRS −1.99, DVOA +2.24 (11-20 export), YPP +5.61, HFA 1.5, LV ADJ −2.5. The model's fair total of 42.6 is a QB-downgrade artifact and is not used.
- FTN (11-24): LV defense EPA/play +0.094, 6.2 YPP; CLE defense −0.029. CLE offensive EPA/dropback under pressure is −0.464 (29.5% success). LV pass rush: 31% pressure, 28% blitz. CLE pass rush: 32% pressure, 7.1% sacks. LV rushing EPA −0.221 and CLE −0.196, both bad.
- Secondary: CLE is man-heavy with an aggressive rush, which boosts the alpha and outside WR (Tre Tucker). LV plays zone with a soft slot and underneath, which boosts Jerry Jeudy. Both are tagged "watch", not "exploit". Coach names in that file are ignored per rule 7.
- **Simulator (selftest PASS):**

| Run | home line / total | margin-adj / total-adj | CLE cover | LV cover | Over | Under | CLE win |
|---|---|---|---|---|---|---|---|
| Baseline | −5.5 / 38.5 | 0 / 0 | .500 | .500 | .500 | .500 | .674 |
| **My view** | −5.5 / 38.5 | −1.0 / −2.0 | .473 | **.527** | .440 | **.560** | .650 |
| SC line | −4.5 / 38.5 | 0 / −2.0 | .500 | .500 | .440 | .560 | .652 |
| Bowers OUT | −5.5 / 38.5 | +0.5 / −2.0 | .514 | .486 | .440 | .560 | .686 |
| BetOnline | −6 / 39 | −1.5 / −2.5 | .447 | .528 (push .025) | .410 | .560 (push .03) | .648 |

Adjustments: margin −1.0, because the rain plus a 38.5 total makes 5.5 worth more to the dog, CLE's offense can't separate (1.54 pts/drive), and CLE's record runs ahead of its underlying numbers. Total −2.0, because of rain all game, 16–18 km/h sustained wind with gusts, two pass-first offenses with high sack rates, and a rookie QB.
- Probabilities (raw → shrunk halfway to no-vig): LV +5.5 .527 → **.504** (no-vig .480; +101 breakeven .4975). Under .560 → **.527** (no-vig .493; −105 breakeven .512). CLE ML .650 → .681 (no-vig .712).

## Expert / article agreement (spread and ML picks are context only under S6; expert totals are flag only)
- LV +4.5: Dave Tuley (VSiN best bet), Matt Youmans (VSiN best bet), Wes Reynolds (VSiN), Andrew Erickson (BettingPros). All were priced at +4.5; BKR is now +5.5, a full point better for LV.
- CLE −4.5: Zachary Cohen's VSiN SNF preview. PFT predicts CLE 30-27 straight up.
- Totals (flag only): a VSiN system lists Under 41.5 in LV-CLE as qualifying. The line has since moved to 38.5.
- Sharp Football worksheet: Watson has three straight 300-yard games but no passing TDs in any of them. Mendoza is a "boom-or-bust QB2".

## Counter-case
- **LV +5.5:** CLE's pass rush against a rookie who took 11 sacks in two starts, in rain, could produce a +2 turnover game that blows the number. LV is 0-6 against teams with winning records [Sharp worksheet]. LV's DT absences let CLE run late and kill the clock. The move to −5.5/−6 is in CLE's direction.
- **Under 38.5:** the market already took 3 points off the total. Sustained wind of only 10–11 mph is marginal; rain without strong wind has a weaker Under record than wind. LV's defense allows 29.7/g, and CLE's 10.5% sack rate is matched by a high-variance, short-field turnover profile. Defensive or return TDs and short fields push wet games Over. Over 79% of tickets means nothing here (S13).
- **ML PASS:** a LV upset needs Bowers plus turnover luck. CLE's 6-2 one-score record says CLE can win close, but that record usually regresses.

## Ambiguity / missing data
- The Action Network primer is missing. The weather file is missing, so the forecast comes from the web: overunderweather.com (44–45°F, 10–11 mph SE/SSW, gusts 13–14, 100% rain, about 4.7 mm; issue time not stated) and Yahoo 11/29 00:51Z (48°F, 99% rain, NWS gusts to 37 mph, 0.25–0.5 in, lightning delay unlikely). The two sources disagree on gusts.
- No W12 team dossiers exist. The W11 dossiers (built 11/20, data through W10) were used.
- The raiders.com W12 injury report page served a stale 2025 table, so final designations come from the packet's ESPN/Rotowire feed (11/27–11/28).
- Tonka Hemingway and JJ Pegues team assignments are unverified.
- No podcasts, YouTube picks or expert_picks_pull rows were available.
- The slate has not been confirmed by Andy.

## Pre-kickoff delta checklist
1. Bowers inactive (3:50 PM PT): the spread lean flips to CLE −5.5 at about 0 edge, and the Under strengthens.
2. Boston inactive: Under slightly stronger, LV slightly stronger.
3. BKR total falls to 37.5 or lower: Under drops to LEAN. At 37 or lower, Under is a LEAN only.
4. BKR LV +6 or better: LEAN holds. LV +4.5: no edge, effectively pass for card purposes.
5. A late forecast with sustained wind of 15+ mph or lightning: Under stronger. A forecast that drops the rain: Under drops to LEAN.
6. Barber (CLE OT) inactive: CLE sack risk rises, which slightly helps LV and the Under.

## Gate notes
- missing_inputs: AN primer. No market here depends on it.
- roster_vet BLOCK (age 0h): no LV/CLE mismatches in the blocking list. All players are still treated as unverified, and no props are in this pass.
- The weather and team dossier files are missing, so web and W11 fallbacks were used.
- Kickoff has not passed. Inactives are at 3:50 PM PT.
- The final-injury-report web search returned stale or undated pages, so the packet feed was used.
- The secondary-matchup coach names (for example "Jim Schwartz") are ignored. The W11 dossier lists the CLE HC as Todd Monken.
- The SuperContest file kickoff label ("Sun 1:00 pm ET") does not match the SNF slot.
