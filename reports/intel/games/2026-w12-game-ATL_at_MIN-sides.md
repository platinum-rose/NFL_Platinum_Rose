# 2026 Week 12 — ATL @ MIN — game synthesis, pass `sides`

- As of: Sun 11/29 ~12:55 AM PT (2026-11-29T08:55Z) · Kickoff: Sun 11/29 10:00 AM PT (18:00Z), U.S. Bank Stadium (fixed roof)
- Packet built: 2026-11-29T08:49:01Z (`scratch/w12-game-synthesis-queue-sides.json`) · roster_vet: **BLOCK** (3 MISMATCH, 4 UNVERIFIED, roster 2026-11-28T21:57Z)
- Inactives due ~8:30 AM PT Sunday.

## Recommendation box

| Market | Pick | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **ATL +7 -115** (BKR 11/28 5:13 PM PT) | **LEAN** | model | MIN -5.9 | 1.1 pts | PLAY only at ATL +8 or better; LEAN at +7 at any price to -120; at +6.5 it is a thin LEAN (edge 0.6) |
| TOTAL | **Under 41.5 -108** (BKR) | **LEAN** | matchup | 40.8 (synthesis view 40.5) | 0.7–1.0 pts | No PLAY path: dome, no wind, no named QB downgrade. LEAN to 40.5; at 40 or lower it is a coin flip |
| MONEYLINE / SU | MIN to win SU; ML **PASS** (MIN -336 / ATL +283) | PASS | model | MIN ~71–72% | MIN no-vig 74.7% is above the shrunk 71.6% | — |
| SuperContest | ATL +7 (contest line MIN -7) sims 54.4% ex-push raw, 53.0% shrunk | **not a candidate** (marginal; fill only) | model | — | 1.1 pts | — |
| Pool | SU **MIN**, confidence **10/16** | — | model | — | — | — |

Parlay legs: none (both side and total are LEANs; a LEAN is never a cash parlay leg). `standalone_preferred`: n.

## Game script

Two below-average offenses meet a top-tier defense. FTN (11-24 capture) has MIN's offense at -0.145 EPA/play (37.1% success) and ATL's at -0.083, with MIN's defense at -0.117 EPA/play, 16.7 pts/game, 11.3% sack rate and a 72.1% blitz rate [Source: `data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json`, team-offense/team-defense rows, 2026-11-24T19:39Z]. Hribar (Sharp) has Atlanta converting a league-low 27.4% of third downs since Week 6, scoring on 31.6% of possessions (30th), and MIN allowing a league-low 1.40 points per drive [Source: packet `article_notes` 14176, Sharp worksheet 11/25]. The likely shape: MIN leads by a score late. The blitz-heavy MIN front against an ATL line missing G Matthew Bergeron forces Penix into quick throws to Drake London and Kyle Pitts. ATL has said it will lean on Bijan Robinson ("Give him the ball") [Source: packet `news_notes`, ESPN 11/28]. That shortens the game and helps both ATL +7 and the Under. ATL is off a bye (last game the 35-13 loss to KC on 11/15) and MIN is on a normal week after SNF in Mexico City (35-10 loss to SF), so ATL has the rest and travel edge [Source: packet `availability` game notes; `article_notes` 14176].

## QB / availability

- **MIN QB: Kirk Cousins starts**, his second start back and his home debut. Kyler Murray (hamstring) has no designation and is "likely to be the backup", with Carson Wentz No. 3, per Kevin O'Connell on Friday [Source: packet `article_notes` 14464, PFT 11/27 20:22Z; `news_notes` ESPN 11/26]. `qb_operator_notes` is empty, so this is not Andy-confirmed. If Murray starts instead, that is a small negative for MIN (the model credits Cousins +1.0) and pushes further toward ATL +7.
- **ATL QB: Michael Penix Jr.** is presumed to start. The Falcons waived Tua Tagovailoa on 11/28 [Source: packet `news_notes`, ESPN/Rotowire 11/28 18:30Z]. Not operator-confirmed.
- **Final injury report (NFL.com, Week 12, fetched 11/29):** ATL OUT: G Matthew Bergeron (back), CB Billy Bowman Jr. (hamstring), WR Zachariah Branch (hamstring), WR Jahan Dotson (hamstring), S DeMarcco Hellams (foot); no Questionables. MIN OUT: WR Jordan Addison (thumb), LT Christian Darrisaw (shoulder), CB Isaiah Rodgers (thigh). MIN QUESTIONABLE: S Harrison Smith (thigh, limited). Murray, Felton, Price and Redmond have no designation [Source: https://www.nfl.com/injuries/league/2026/reg12, fetched 2026-11-29 ~08:53Z].
- The packet ESPN feed also tags LB Blake Cashman QUESTIONABLE (11/28 18:06Z), but he is not on the NFL.com report, so this is unverified; see Ambiguity. If Smith **and** Cashman sit, MIN's middle of the field softens (more for Pitts), which is mildly pro-ATL +7 and mildly pro-Over.
- Model ADJ: MIN -0.5 net (Cousins +1.0; Darrisaw, Addison and Rodgers -1.5) and ATL +0.5 net (Penix +1.0; Dotson, Branch and Bergeron -0.5) [Source: `reports/intel/w12-model/fair-lines-w12.json` meta.adjustments, 2026-11-29T06:19Z].

## Market

- AN open (Sun 11/22 5 PM PT): MIN -7 (-105), total 42.5, ML MIN -325 / ATL +260 [Source: packet `market.an_opener`].
- BKR (11/28 5:13 PM PT, 01:13Z): ATL +7 -115 / MIN -7 -101, o/u 41.5 -108/-108, ML ATL +283 / MIN -336 [Source: `data/generated/props/bookmaker-gamelines-2026-11-28-week12.raw.txt`; per-game board `bookmaker-live-2026-11-28-falcons-at-vikings.json` capturedAt 2026-11-29T01:13:45Z, same timestamp, so nothing newer]. BetOnline (11/29 04:10Z): ATL +7 -117 / MIN -7 -103, 41.5 -110/-110, ML +267/-330.
- Movement: the spread held at 7 but the juice moved about 6 cents toward ATL (MIN -105 → -101; ATL now -115). The total dropped 1 point (42.5 → 41.5). The BKR line equals the SuperContest line (MIN -7, captured 11/28 20:49Z), so there is no gap.
- BKR team totals: ATL 16.5 (o -121 / u +106), MIN 24.5 (o -101 / u -113). 1H: MIN -4, total 20.5.
- Splits (AN, 11/28 03:07Z): 81% of bets and money on MIN, 66% on the Over, 97% on the MIN ML. Context only (S6/S13), not a reason.

## Quantitative

- Power: MIN 7-3, SRS 4.5 (rank 10), net +2.5/g; ATL 3-7, SRS -2.8 (rank 21), net -5.7/g, model rank 24 [Source: packet `power_ratings`]. Prediction markets: MIN make-playoffs 85%; ATL 10% (context only).
- Fair-lines model: SRS 7.32 + DVOA 3.02 + YPP 0.74 components, HFA 1.5. Model line MIN -4.8, fair -5.9 (halfway to market), edge 1.1 to ATL. Base total 40.0, fair 40.8 [Source: `fair-lines-w12.json` row `ATL@MIN`]. DVOA comes from the 11-20 FTN export.
- Secondary matchups: the MIN secondary is rated "high" vulnerability (Rodgers OUT at outside CB1, Smith Q). London is the top beneficiary (opportunity 6.0), then Pitts (4.8). The ATL secondary is "medium" (Hellams and Bowman OUT), which favors T.J. Hockenson and Jauan Jennings [Source: packet `secondary_matchups`]. Coach names in those notes are ignored per gate 7.

**Simulator** (`margin-simulator.mjs`, selftest PASS; calibration 2018-2025, sdMargin 12.77):

| Run | home-line | total | margin-adj | total-adj | ATL cover (ex-push) | push | Over (ex-push) | MIN win |
|---|---|---|---|---|---|---|---|---|
| Baseline | -7 | 41.5 | 0 | 0 | 50.0% | 5.6% | 50.0% | 71.9% |
| Adjusted | -7 | 41.5 | -1.5 | -1.0 | **54.4%** | 5.6% | 47.0% (Under 53.0%) | 68.4% |
| SC (same line) | -7 | — | -1.5 | — | 54.4% | 5.6% | — | — |

Adjustment reasons: margin -1.5, slightly under the model's -2.2 because the market already shaded juice to ATL. The reasons are ATL's bye against MIN's Mexico City trip, the MIN offense at -0.145 EPA/play with LT Darrisaw OUT against a big home number, and London's matchup with Rodgers OUT. Total -1.0: both offenses rank bottom-10 by EPA, MIN's defense allows a league-low 1.40 pts/drive, ATL is depleted at WR, and ATL plans a run-first script.

No-vig and shrink: ATL +7 no-vig 51.6% → stated **53.0%** (raw 54.4%). Break-even at -115 is 53.5% ex-push, so this is a LEAN for price as well as for edge. Under no-vig 50.0% → stated **51.5%** (raw 53.0%) against a 51.9% break-even at -108. MIN ML no-vig 74.7% vs stated 71.6% → PASS.

## Expert / article agreement

- Spread: VSiN's Steve Makinen has MIN -7 and VSiN's Matt Youmans has ATL +7. PFT predicts MIN 27-13. All three are context_only (S6) and do not count. The SC intel note calls MIN -7 the "best non-value pick" [Source: `w12-fair-lines-summary.md`].
- Total: Andrew Erickson (BettingPros) has Under 42.5 as a best bet, and Josh Shepardson (Sharp) has ATL team total Under 17.5. Both are flag_only (expert totals). They flag the game as worth a look and give no support. Erickson's number has since moved a full point, 42.5 → 41.5. No expert Over found.
- No W12 podcasts or approved YouTube picks for this game.

## Counter-case

- **ATL +7 is wrong if:** MIN's defense does to Penix what it did before SF (1.40 pts/drive allowed; Penix is QB22 with a 3% INT rate over his last six games). ATL's 27.4% third-down rate produces three-and-outs and a short field, Cousins at home with Jefferson and Hockenson against a secondary missing Hellams and Bowman goes 27-13 as PFT predicts, and the key number 7 (8.7% exact) turns a backdoor push into a loss at -115.
- **Under is wrong if:** turnovers set up short fields (ATL has 12 INTs, MIN's defense 15 takeaways), Cousins' pass game finds the soft ATL pass defense (Hribar has it 29th in passing points allowed, 17.1/g), and the dome removes any weather help.

## Ambiguity / missing data

- Action Network primer missing; weather file missing (moot, fixed-roof dome).
- Packet `team_dossiers` paths (`data/generated/team-dossiers/2026-w12/*.md`) do not exist, so there are no W12 dossiers. Head coaches are named only from news: Kevin Stefanski (ATL), Kevin O'Connell (MIN).
- roster_vet BLOCK: all player roles here come from packet feeds plus NFL.com and are unverified against a passing roster gate. The W12 slate is Claude-drafted and not Andy-confirmed. The Supabase pull was rebuilt via the connector.
- Cashman's Questionable tag is ESPN-only; Smith is Questionable.
- The FTN DVOA column was blank in the 11-24 export (11-20 export used); the model QB ADJ is Claude judgment.

## Pre-kickoff delta checklist

1. Inactives (~8:30 AM PT): **Harrison Smith** and **Blake Cashman** both OUT → ATL +7 firmer, Under softer. Murray active as QB2 is expected; a Murray start (Cousins scratch) → ATL +7 firmer.
2. Spread: ATL +7.5 or better → still a LEAN (PLAY at +8). ATL juice past -120, or the line at +6.5 → thin LEAN; flag it to the card stage.
3. Total: a drop to 40.5 → LEAN holds; 40 or lower → no edge left (keep the Under as the direction). A move back to 42.5 → Under LEAN improves.
4. Any ATL OL addition (Jake Matthews was limited) → ATL downgrade.

## Gate notes

- missing_inputs: Action Network primer → side and total capped at LEAN (both already LEAN).
- roster_vet BLOCK → affected players unverified; no props in this pass.
- Kickoff not passed (as-of 08:55Z vs 18:00Z) → forward picks issued.
- QB facts from the packet and PFT/ESPN (operator notes empty), not from memory.
- Final injury report fetched from NFL.com (Week 12 2026 page).
- Coach names in `secondary_matchups` ignored; W12 dossiers missing.
- Weather file missing, irrelevant (dome).
