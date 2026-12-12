# MIN @ GB — Week 10 game synthesis, pass `sides`

As of Fri 11/13 ~8:50 PM PT (2026-11-14 04:50 UTC) · Kickoff Sun 11/15 10:00 AM PT, Lambeau Field (outdoors, grass) · packet built_at 2026-11-14T04:38:22Z · roster_vet PASS (roster age 0.9 h; 5 UNVERIFIED league-wide)

## Recommendation box

- **SPREAD: PASS** (lean GB -2.5 -115, BKR 7:36 PM PT) | tier PASS | fair GB -3.25 | edge 0.75 pt to GB | playable at GB -2.5 -105 or better; pass at -2.5 -110 or worse and at -3. Sim cover 52.0% vs 53.5% break-even at -115.
- **TOTAL: PASS** (lean Under 42 -107) | tier PASS | fair 41.25 | edge 0.75 pt to Under | playable Under 43 or better; pass at 42 and below.
- **MONEYLINE/SU: PASS** (GB -145) | fair GB about -137 to -140 (win 58.0%) | -145 needs 59.2%. Playable GB -130 or better.
- **SuperContest (GB -3.5): MIN +3.5 if this game is needed; not a top-5 candidate.** Sim MIN 50.7% at +3.5 (a pass at 52%+ thresholds).
- **Pool:** straight-up GB, confidence 5/16 (low). BUK BUK: GB.

## Game script

Green Bay has the better offense (EPA/play +0.041, #11; pass DVOA +25.3%) and is at home on full rest after a Sunday win. Minnesota is on a short week after a Monday night loss in which its defense was on the field for 79 plays and 42 minutes [Source: pick_signals, nflrefstats X post, 11/14 03:55 UTC]. Kirk Cousins makes his first start of his second Vikings stint after joining on Tuesday, without TE Hockenson or WR Jennings. The likely script is a field-position game. Brian Flores blitzes more than any defense (BLZ% 72.8%, sack rate 10.7%) and GB's run game is broken (rush DVOA -33.0%, and Jacobs is OUT), so GB's offense has to beat the blitz through the air. The most likely final margin is GB by 3. Week 1 was MIN 39-22, but with different QBs.

## QB / availability

- QBs: **Kirk Cousins** (named Fri 11/13; Murray OUT) vs **Jordan Love** [Source: reports/intel/w10-qb-news-check-2026-11-13.md, Andy-confirmed]. Packet `qb_operator_notes` is empty. Projected-starters lists Wentz as known and Cousins as estimated, which is stale; the QB check overrides it.
- **Final Friday report** [Source: vikings.com "Packers injury report week 10 2026", Fri 11/13 3:00 PM]:
  - MIN OUT: QB Murray, TE Hockenson, WR Jennings, LB Cashman (concussion), DL Ingram-Dawkins. MIN Q: WR Addison (thumb, limited), OLB Van Noy (calf), S Metellus (shoulder). Wentz was full Friday and is QB2.
  - GB OUT: EDGE Parsons (knee/illness), RB Jacobs, C/G Rhyan, TE Whyle. GB DOUBTFUL: LB Franklin. GB Q: S McKinney (foot), G Zeitler (ankle, DNP Friday), G/T Glover (knee), EDGE Van Ness, S Bullard, RB Brooks, WR Moore.
- **If/then:**
  - Zeitler, Glover or both OUT with Rhyan already out puts GB's interior OL in trouble against a 72.8% blitz. That is worth about 0.5 pt to MIN and kills the GB lean.
  - Addison OUT leaves Cousins with Jefferson and depth WRs only. That is about -0.5 to MIN and -0.5 to the total, and it would make Under 42 a C-tier play.
  - McKinney OUT (elite FS; the secondary file tags deep_pass_boost) would be about +0.5 to MIN and to the total.
  - Inactives post at **8:30 AM PT Sunday**.
- The model applies MIN -1.0 (Cousins install plus Hockenson/Jennings) and GB -0.5 (Jacobs, Reed) [Source: reports/intel/w10-model/fair-lines-w10.json meta.adjustments, 04:42 UTC].

## Market

- **AN open GB -3 (-118), total 42.5** (Sun 11/8) [Source: data/odds/actionnetwork-openers-2026-w10.json]. The opener of record is -3. The older -5.5 was a lookahead line before the Cousins trade, and VSiN shows +6 moving to +3.5 on the trade [Source: news_notes, VSiN 11/11].
- **BKR now: GB -2.5 -115 / MIN +2.5 +100, o/u 42 (-109/-107), ML GB -145 / MIN +127** [Source: bookmaker-gamelines raw, 7:36 PM PT]. The prop board at 7:37 PM PT shows the same numbers, plus team totals GB 21.5 (o -112) and MIN 19.5 (o -121), and 1H GB -1 / 21 [Source: data/generated/props/bookmaker-live-2026-11-13-vikings-at-packers.json, 03:37:56Z].
- Movement from the opener: the spread went from -3 to -2.5 with the juice rising to -115, so the market is hanging on to 3. The total went from 42.5 to 42. **BKR -2.5 vs SuperContest -3.5 is a full-point gap**, and it straddles the 3.
- **Splits** [Source: packet splits, AN 11/12 23:23 UTC]:
  - Spread: GB 59% of bets / 62% of money, no flag. ML: GB 86% of bets / 77% of money, so MIN holds a 9-pt money edge, just under the flag threshold. Total: Over 53/51, no flag.
  - The AN primer's later snapshot has Over 53% of bets vs **66% of money, a 13-pt sharp flag on the Over**, and ML MIN 16% of bets vs 24% of money [Source: an_primer.game.public].
  - BetMGM: 75% of money on GB -2.5 [Source: news_notes, @johnewing 11/13].
  - Brady Fawkes reports **sharp action on Vikings +3.5** [Source: news_notes, @BFawkes22 11/13 16:08 UTC].
  - Read: public money is on GB and the line moved slightly the other way, toward MIN. Sharps bought MIN at +3.5, not at +2.5.

## Quantitative

- Power: MIN SRS 5.17 (#6) and model rank #7; GB SRS 4.46 (#8) and model rank #11. Market win totals are about equal (11.17 vs 11.22) [Source: power_ratings]. Prediction markets show no divergence (max_divergence 0).
- FTN: MIN offense DVOA -23.2% (through W8, one week stale; mostly Murray and Wentz) and defense -19.4%; GB offense -4.6% (pass +25.3%) and defense -16.6% [Source: team dossiers / FTN context 11/13 23:00 UTC].
- Key gap: MIN's season QB play was Murray -0.18 EPA/db and Wentz -0.26, against Cousins at LV -0.02. On a full install he is an upgrade over the season numbers. The model nets MIN at -1.0 anyway because of the short week and the two OUT pass-catchers. **My adjustment: MIN -0.25, not -1.0.** I add back the QB upgrade and charge 0.5 for the short week and the 79-play MNF defense (rest-advantage favorites are 21-5-1 ATS this season [Source: an_primer]).
- Model baseline: model line GB -4.4, **fair GB -3.5, fair total 40.0** (base total 38.1), sim at the market 52.5% GB / 43.9% Over [Source: fair-lines-w10.json]. With my QB correction the fair line is **GB -3.25**. The total gets +1.25 because the model's points-for inputs use Murray/Wentz-era MIN offense, so the fair total is **41.25**.

| Run | home line | total | margin_adj | total_adj | GB cover | MIN cover | Over (excl push) | Under (excl push) | GB win |
|---|---|---|---|---|---|---|---|---|---|
| Baseline BKR | -2.5 | 42 | 0 | 0 | 50.0% | 50.0% | 50.0% | 50.0% | 56.1% |
| Model view | -2.5 | 42 | +1.0 | -2.0 | 52.6% | 47.4% | 43.8% | 56.2% | 58.7% |
| **My view** | -2.5 | 42 | +0.75 | -0.75 | **52.0%** | 48.0% | 47.7% | **52.3%** | **58.0%** |
| SC baseline | -3.5 | 42 | 0 | 0 | 50.0% | 50.0% | — | — | 64.1% |
| **SC my view** | -3.5 | 42 | -0.25 | -0.75 | 49.3% | **50.7%** | — | — | — |

(Simulator self-test passed. Exact-3 frequency is 15.9%, which is why -2.5 vs -3.5 matters.)

## Expert / podcast / article agreement

- **GB -3 / -2.5:**
  - Simon Hunter (Sharp or Square; best bet, contest)
  - Josh Shepardson (Sharp Football; best bet)
  - Steve Makinen (VSiN; best bet)
  - Adam Burke (VSiN)
  - BettingPros
  - nflrefstats (rest and the MNF snap count)
  - Lock & Cash (lean: "GB at -2.5, MIN at +3.5, nothing at 3"; one opinion across X and YouTube) [Source: data/twitter/twitter-video-picks-2026-w10.json leans]
  - Zachary Cohen (VSiN) has a Packers ML in a two-team pairing.
- **MIN +3 / +3.5:**
  - Dave Tuley (VSiN; best bet MIN +3 or better, plus teaser to +9)
  - Steve Fezzik (Ross Tucker; contest MIN +3.5)
  - Even Money Steve (+3.5)
  - PFT straight-up MIN 24-20
  - DJ/Bucky split on the ML
  - Sharp money (Fawkes) at +3.5
- **Pattern:** GB backers took -3 or less and MIN backers took +3.5. At BKR -2.5 the GB group has its number. At the contest's -3.5 the MIN group has its number. No one strongly prefers the side at the wrong side of 3. Brandon Anderson is excluded season-wide; his only appearance in the packet is a W9 MNF item, which was dropped.
- **Total:** nflrefstats Over 42. AN trends: Cousins 9-1 to the Over as a 3+ dog and 5-0 to the Over outdoors; MIN 12-3 to the Over on short rest; but MIN 4-0 to the Under on the road this season [Source: an_primer rows]. Hribar notes MIN games average 32.8 combined points [Source: news_notes, Sharp Football worksheet].

## Counter-case

- **Spread (against the GB lean):** MIN's defense ranks #2 in EPA, MIN is +5 in turnovers, and MIN is 41-6 straight up under O'Connell when not losing the turnover battle. Cousins knows the system, and LaFleur called the price "shocking." Sharps took MIN, and the line ticked down against 62-75% public money on GB. If Cousins is functional, a +2.5 dog in a low total is live.
- **Total (against the Under):** Cousins is an upgrade on the offense that produced MIN's low-scoring games. Several QB trends point Over. GB scored 45 last week, and McKinney is questionable, which leaves the deep middle open. The primer shows sharp money on the Over (66% of money vs 53% of bets).
- **ML:** GB's offense is too good to fade at home, so -145 may be fair or cheap.

## Ambiguity / missing data

- **Weather:** the input is missing (`2026-w10-weather-venue.json` absent), and this is November at Lambeau, outdoors. Wind or cold would push the Under. Not checked (one web search allowed).
- AN primer `total_open` 44.5 vs openers file 42.5. I used the file. If 44.5 is right, the total has dropped 2.5 points, which supports the Under.
- The splits sources conflict on the total (AN table shows no flag; primer shows a 13-pt Over flag).
- Packet availability says Parsons "withheld pending confirmation" in projected starters. The final report confirms he is OUT.
- The `secondary_matchups` coverage note names Jeff Hafley as the GB coordinator. Article notes say Hafley is now Miami's head coach, so I ignored that name (gate rule 7).
- Murray's injury is listed as calf in the vikings.com text and hamstring in its table. He is OUT either way.

## Pre-kickoff delta checklist

1. GB -2.5 at -105 or better → upgrade the spread to C GB. GB -3 or higher → stays PASS. MIN +3.5 anywhere → C MIN, matching the contest side.
2. Zeitler or Glover OUT at the 8:30 AM PT inactives → drop the GB lean to neutral.
3. Addison OUT → Under 42 becomes a C play. McKinney OUT → drop the Under lean.
4. Total 43 or higher → C Under. Total 41 or lower → PASS firm.
5. A Saturday wind forecast of 15+ mph → Under to C at 42.
6. GB ML -130 or better → C GB ML.

## Gate notes

- missing_inputs[]: empty. The weather source is flagged missing in the queue sources, so the total is capped at C (it is a PASS anyway).
- roster_vet PASS, 0.9 h old. The team dossiers both say "roster_gate: failed" and "availability missing", which is a dossier build state that conflicts with the queue's PASS. I named players only from the packet's availability and QB-check files plus the official Friday report.
- Kickoff has not passed, so the picks are forward-looking.
- The model's opener (-5.5) is stale per Andy's QB check; I used AN -3.
- No props, tickets or stakes, and no files touched other than the three outputs.
