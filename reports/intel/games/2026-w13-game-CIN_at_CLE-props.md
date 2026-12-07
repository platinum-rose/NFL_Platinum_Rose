# CIN @ CLE — Week 13 (2026) game synthesis, pass: PROPS

- As of: Sat 12/05/2026 ~8:57 PM PT (2026-12-06T04:57Z) | Kickoff: Sun 12/06 10:00 AM PT (18:00Z), Cleveland, open-air lakefront
- Packet built_at: 2026-12-06T04:30:01Z (scratch/w13-game-synthesis-queue-props.json) | roster_vet: PASS (roster 2026-12-05T20:43Z, 7.8h; 6 UNVERIFIED, 1 INFO)
- Boards: BKR `data/generated/props/bookmaker-live-2026-12-05-bengals-at-browns.json` capturedAt 2026-12-06T04:00:54Z; BetOnline (BEO) `data/generated/props/betonline-live-2026-12-06-bengals-at-browns.json` capturedAt 2026-12-06T04:10:31Z; DK Predictions (reference only) capturedAt 2026-12-06T04:20:23Z.
- **BKR Sunday ATD/First-TD boards are not posted** (BKR "TD" rows on the capture are game specials, not player scorer props). ATD prices below are BetOnline; First-TD prices are DK Predictions **reference only** (no executable First-TD row captured anywhere).

## Recommendation box

| # | Player | Market | Line | Price | Book | capturedAt | Projection / basis | Status | edge_prob | parlay_leg_ok |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Ja'Marr Chase | Rec yds UNDER | 71.5 | -110 | BEO | 04:10Z | ~64 median; weather + Ward + Higgins back (matchup) | **PLAY** (BEO -110); LEAN at BKR -117 | +4.9 (BEO) / +3.5 (BKR) | y |
| 2 | Joe Burrow | Pass yds UNDER | 230.5 | -114 | BEO | 04:10Z | ~218; wind 18 mph/gusts 38, rain, ankle (news) | LEAN | +3.5 | y |
| 3 | Joe Burrow | Completions UNDER | 22.5 | -114 | BKR | 04:00Z | ~21.5 (news/weather) | LEAN | +2.8 | y |
| 4 | Ja'Marr Chase | Receptions UNDER (core four) | 6.5 | -125 | BEO (BKR -128) | 04:10Z | ~5.8 (matchup) | LEAN | +3.9 | y (core four) |
| 5 | Shedeur Sanders | Pass TD UNDER 0.5 (core four) | 0.5 | +174 | BEO | 04:10Z | P(0 pass TD) ~42% (usage: CLE TT 15.5) | LEAN | +3.9 | y (core four) |
| 6 | Joe Burrow | Pass TD UNDER (core four) | 1.5 | +121 | BKR | 04:00Z | λ≈1.75 pass TD (weather) | LEAN | +1.8 | y (core four) |
| 7 | Harold Fannin Jr. | Receptions UNDER (core four) | 3.5 | +120 | BKR | 04:00Z | ~3.7, concussion return, Sanders volume ~17 cmp (usage) | LEAN | +3.1 | y (core four) |
| 8 | Quinshon Judkins | Rush yds UNDER | 45.5 | -103 | BKR | 04:00Z | ~43; 3.4 ypc, Sampson role growth, trailing script (usage) | LEAN | +2.0 | y; rung: O35.5 -260 BKR |

Edge = shrunk probability (halfway to no-vig) minus no-vig. Raw reads: Chase yds U 59%, Burrow yds U 57%, Burrow cmp U 57%, Chase rec U 60%, Sanders 0 TD 42%, Burrow TD U 47%, Fannin rec U 50%, Judkins U 53%. No calibrated prop model exists; these are judgment reads, not model probabilities.

Also LEAN (not in top 8): Sanders pass yds U179.5 -115 BEO (~170; Ammirante had U201.5, line moved 22 yds); Chase Brown rush yds U38.5 -114 BEO (3.6 ypc, -0.77 aYDOE; Perine out-carried him 14-12 last week); Burrow rush yds U8.5 -102 BKR (ankle). PASS: Higgins (hamstring, Q — U50.5 -120 only a weak lean, void risk), Concepcion, Gesicki, Fannin yds, Perine.

**ATD candidates (7e 7-leg list; BEO executable; cash-eligible only under +350):** Ja'Marr Chase +110; Quinshon Judkins +160; Chase Brown +160 (BEO) / DKP +178 ref; Harold Fannin Jr. +300; Mike Gesicki +325 (6 TD on 36 targets — red-zone role, best price/role fit); Tee Higgins DKP +170 **ref only, no BEO row, Q**; Samaje Perine DKP +245 **ref only, no executable row**. None is a PLAY: in this weather the rush TD share rises, but Brown has 1 rushing TD all season [FTN]. Over +350 (promo only): Sanders +450, Burrow +500, Jeudy +500 (BEO); TAN Pod had Sanders +650 and Endries +700.

**First-TD candidates (8a, promo-only, DKP reference prices, no executable row):** Chase +567 (Burke VSiN FTD +500), Higgins +614 (if active), Chase Brown +669, Judkins +900, Perine +1150, Gesicki +1567 (Burke +1300). Long shot: Colbie Young (Burke +3000; DKP +4900).

## Game script
BKR CIN -7 -109 / total 40.5 (o-102/u-114), team totals CIN 23.5, CLE 15.5 [BKR board 04:00Z]. AN opened CIN -5.5 / 45.5 (11/29); the total has fallen 5 points on the forecast: wind 18 mph, gusts 38 mph, rain 100% (9.4 mm), 60F [packet weather, Open-Meteo]. Expect a run-heavier, shorter-pass game from both sides, with Cincinnati leading and Cleveland's backup-level QB (Sanders) forced to throw late. The sides-pass simulator at BKR -7/40.5 with my weather view (total adj -2.0) gives Under 56% / Over 44% — context for the prop environment only.

## QB / availability
- **Joe Burrow — Questionable (ankle)**; limited Wed, full Thu, Taylor "feels good" [news_notes ESPN/PFT 12/02–12/04]. Sean Clifford elevated from the practice squad Saturday [ESPN injuries 12/05 21:59Z] — standard insurance, but **if Burrow is out, every CIN prop above is void or wrong**; re-run. If in, the ankle supports the passing/rushing Unders.
- **Tee Higgins — Questionable (hamstring)**, full Friday; inactive last week partly because of weather [Rotowire 11/30, 12/04]. If active, he takes targets from Chase (supports #1 and #4); if out, Chase's volume rises — downgrade #1 and #4 to PASS.
- **Shedeur Sanders** is CLE's starter (Watson on IR, season over) [Rotowire 11/30, PFT 12/01]. Harold Fannin cleared concussion protocol, no designation [PFT/Rotowire 12/05 18:19Z] (the FantasyPros feed still shows Q — a known misclassification). Denzel Boston Q (quad); Malachi Corley OUT; KC Concepcion and Jerry Jeudy no designation [Rotowire 12/04].
- CIN LB Demetrius Knight Jr. OUT (knee) [ESPN 12/05] — slight help to Judkins (a counter to #8).

## Market
BKR vs BEO: Burrow yds 233.5 (U-138) vs 230.5 (U-114) — BEO is the better Under; Chase yds U71.5 -117 BKR vs -110 BEO; Chase rec U6.5 -128 BKR vs -125 BEO; Sanders pass yds only an alt ladder at BKR (O179.5 -113), the main line at BEO 179.5. Analyst leads priced earlier: Ammirante Burrow U257.5 (now 230.5, moved 27 yds) and Sanders U201.5 (now 179.5); Koerner/Whitchurch Chase U74.5 (now 71.5) [props_intel_articles]. Splits are context only (S13): 65% of tickets on the Over.

## Quantitative
FTN (weekly): Burrow 293/399, 3,236 yds, 30 TD in 11 games (26.6 cmp, 294 yds/g), aDOT 7.3, 25.7% pressured rate. Chase 101 tgt/70 rec/924 yds (9.2 tgt, 84 yds/g), 26% target share. Higgins 86.7 yds/g, aDOT 12.8 (deep — most wind-exposed). Fannin 69 tgt/50 rec (4.5/g), 19.5% share. Judkins 138-465 (3.4 ypc, 13.8 att/g). Chase Brown 3.6 ypc, -101 rushing yards over expected [FTN context 2026-12-06T00:56Z]. Browns pass D: 3rd in success rate vs the pass (61.9%) [article_notes, Sharp Football worksheet]. The market already removes ~60 yds from Burrow's average and ~4 completions; my Unders rely on the gusts and the ankle sitting on top of that.

## Experts
For the Unders: Fezzik/Warren Sharp Burrow U23.5 completions (weather) [VSiN YouTube, approved]; Koerner and Whitchurch Chase U74.5; Ammirante Burrow U257.5 and Sanders U201.5; Carty Gesicki U1.5 receptions; Evan Abrams trend: Burrow 7-0 to the Under vs CLE [AN primer]. Against: Burke (VSiN) Sampson O38.5 rush+rec and Chase FTD +500; TAN Pod Sanders and Endries ATD. Expert totals (VSiN U42.5) are flag-only.

## Counter-cases
1/4 Chase: Higgins inactive or limited means 11+ targets, and short work beats wind; one catch-and-run clears 71.5. 2/3 Burrow: a Browns lead or a CLE score early forces CIN to throw; Burrow had 30 TD in 11 games and the market has already priced the weather. 5 Sanders: trailing all game produces garbage-time passing volume; one short red-zone throw cashes the Over. 6: CIN team total 23.5 still implies ~2.7 TDs. 7 Fannin: Corley out and Boston limited make him the safe target in wind. 8 Judkins: weather plus Knight out means 18+ carries.

## Ambiguity / missing data
No executable ATD at BKR, no First-TD row anywhere executable; BEO Chase targets line parses as "10" (possibly rounded 9.5); Higgins has no BEO ATD row; secondary_matchups summaries empty; Kalshi props file is from Week 10 (0 rows); Sanders' career sample is thin (one prior start, vs NO).

## Pre-kickoff delta checklist (inactives ~8:30 AM PT)
- Burrow inactive or limited: void/re-run all CIN props. Higgins OUT: #1 and #4 to PASS, Chase ATD up. Boston OUT: #7 Fannin Under to PASS.
- Forecast wind drops below 15 mph sustained: #2, #3 to PASS; #1 to LEAN.
- Price: #1 PLAY to U71.5 -115 (LEAN at 69.5 or -120); #2 LEAN to 228.5; #5 PLAY if U0.5 +190 or better; #8 PASS below 43.5.
- BKR posts ATD/FTD Sunday: reprice the ATD list against BKR (BKR is preferred) before the card stage.

## Gate notes
1. missing_inputs: none. 2. roster_vet PASS (7.8h); qb_operator_notes empty, so QB facts come from the availability feed and news (Burrow Q, Sanders starter). 3. Kickoff not passed. 4. Final injury report: one web search returned no 2026 official page (teamrankings/older pages only); used the packet's Friday Rotowire/PFT/ESPN designations. 5. BKR ATD/FTD unposted: BEO ATD and DKP reference used, as instructed. 6. FantasyPros feed lists Fannin Q and duplicates "KC Concepcion Jr." — superseded by the 12/05 clearance news. 7. BEO game line shows CIN -8 +109 / CLE +8 -129 vs BKR -7; noted, not used for props. 8. Correlation: #1–#4 share the weather thesis; the card stage should not treat them as independent legs.
