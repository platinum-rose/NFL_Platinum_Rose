# WAS @ TEN: Week 13 (2026) game synthesis, PROPS pass

- As of: Sat 12/05 20:56 PT (2026-12-06T04:56Z) | Kickoff: Sun 12/06 10:00 PT (18:00Z), Nissan Stadium, open air
- Packet built_at: 2026-12-06T04:30:01Z (scratch/w13-game-synthesis-queue-props.json) | roster_vet: PASS (roster 2026-12-05T20:43Z, age 7.8h; 6 UNVERIFIED league-wide)
- Books: BKR board capturedAt 2026-12-06T04:03:07Z (207 rows; **no BKR ATD/First-TD board posted**); BetOnline (BEO) capturedAt 2026-12-06T04:10:34Z (ATD + Props Builder rows); DK Predictions 2026-12-06T04:20:23Z (**reference only**).
- Probability rule used: stated prob = raw read shrunk halfway to no-vig; PLAY needs the *shrunk* number to beat no-vig by 4+ pts (conservative reading).

## Recommendation box

| # | Player | Market | Line | Price | Book | capturedAt | Projection / basis | Status | edge_prob (raw / shrunk) | Parlay leg |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Tony Pollard (TEN) | Rush yds UNDER | 80.5 | +100 | BKR | 04:03Z | ~75 median (19 car x ~4.0); 3 TEN OL starters out (Moore, Slater, Zavala) + Carmona Q; trailing script / matchup | **PLAY** | 59 vs 48.2 nv: +10.8 / +5.4 | Yes (non-core); no BKR ladder rung captured |
| 2 | Jayden Daniels (WAS) | Pass TD UNDER | 1.5 | -150 | BKR | 04:03Z | lambda ~1.05 (10 TD/9 GP; rain, wind 14 mph g38; JCM 4-for-4 inside 5) / model | **PLAY** core_four | 70 vs 57.8 nv: +12.2 / +6.1 | Yes, core-four anchor |
| 3 | Tony Pollard (TEN) | Carries UNDER | 20.5 | -118 | BKR | 04:03Z | ~19 (16.6/g season, 69.8% share) / usage | LEAN | 60 vs 52.1: +7.9 / +3.9 | Correlated with #1: pick one |
| 4 | Jayden Daniels (WAS) | Pass yds UNDER | 189.5 | -107 | BKR | 04:03Z | ~182 (216/g season, weather haircut) / matchup | LEAN | 55 vs 49.8: +5.2 / +2.6 | Yes |
| 5 | Cam Ward (TEN) | Pass yds UNDER | 178.5 | +103 | BKR | 04:03Z | ~176 (202/g, weather + depleted OL vs trailing volume) / matchup | LEAN | 51.5 vs 47.5: +4.0 / +2.0 | Yes |
| 6 | Stefon Diggs (WAS) | Receptions OVER | 4.5 | +106 | BKR | 04:03Z | 4.7 rec/g, 21% tgt share; McCaffrey + A. Williams OUT; short-area role in rain / usage | LEAN core_four | 52 vs 46.7: +5.3 / +2.7 | Yes, core-four |
| 7 | Gunnar Helm (TEN) | Receptions OVER | 2.5 | -110 | BEO (builder) | 04:10Z | 2.4 rec/g season, ~5 tgt/g last 5 (Wilcox); Dike to IR / usage | LEAN core_four | 53 vs 49.2: +3.8 / +1.9 | Yes, core-four |
| 8 | Carnell Tate (TEN) | Rec yds UNDER | 51.5 | -115 | BEO (builder) | 04:10Z | ~49: 12.0 aDOT into 14 mph wind/rain; Q shoulder/neck, limited all week / news | LEAN (if active) | 53 vs 50.3: +2.7 / +1.4 | Only if active; no BKR row |

**Anytime TD candidates (7e, 7-leg pool; cash-eligible only under +350, P6):** BEO prices, DKP ref in brackets.
1. Jacory Croskey-Merritt (WAS) Yes -115 BEO [DKP 51%]: LEAN, my 52% vs 50% nv. 4-for-4 inside the 5; TEN 18 rush TDs allowed (PFF Fortgang).
2. Jayden Daniels (WAS) Yes +250 BEO [DKP 26%]: LEAN, 29% vs 27.2% nv (Erickson/Minion/TAN cite QB rush-TD leak).
3. Tony Pollard (TEN) Yes -130 BEO [DKP 51%]: candidate only, my 48% vs 53.1% nv (OL out, trailing). PASS for cash.
4. Stefon Diggs (WAS) Yes +170 BEO [DKP 35%]: candidate, 34% vs 35.3% nv (Hansen +185, entertainment).
5. Carnell Tate (TEN) Yes +240 BEO [DKP 28%]: candidate if active; 24% (weather, deep role).
6. Chig Okonkwo (WAS) Yes +240 BEO [DKP 28%]: 0 TD in 9 GP (FTN); 20%. Weakest. Listed per Andy.
7. Gunnar Helm (TEN) [DKP +525 ref only, TAN +400]: no executable row captured: promo or reference only.
- Cam Ward Yes +500 BEO: above +350, promo only.

**First-TD candidates (8a, promo only; no BKR/BEO first-TD row captured, so DKP is reference only):** JCM +488 (17%), Pollard +567 (15%), Diggs +1011, Daniels +1329 (Erickson cites ~18-1 elsewhere), Okonkwo +1150. Order: JCM > Daniels (price) > Pollard.

## Game script
WAS -3.5 / 42.5 (BKR) after opening WAS -6 / 49 (AN open, Sun 11/29). The 6.5-pt total drop is mostly weather: 100% rain (4.7 mm), wind 14 mph with gusts to 38 mph, 70F [packet.weather, Open-Meteo]. Team totals WAS 23.5 / TEN 19.5 (BKR). Simulator at -3.5/42.5: WAS wins ~65%; with total_adj -2.0 (weather), under 56% [scripts/intel/margin-simulator.mjs]. Expect a run-leaning, short-passing game: WAS leads, TEN chases behind a line missing three starters. That favors passing-yard and passing-TD Unders and short-area target Overs (Diggs, Helm) over deep-target Overs (Tate).

## QB and availability
Final report (Titans site, updated 12/04): TEN OUT Dike (WR, then IR), Dan Moore Jr. (T), Jackson Slater (G), Chandler Zavala (G); Q Carnell Tate (shoulder/neck), Carmona (G), Franklin-Myers (DL), Burgess (S), Alontae Taylor (CB). WAS OUT McCaffrey, Antonio Williams, Robertson (CB), Kaho (LB); Dyami Brown activated from IR with designation removed Saturday; Lucas Patrick (C) Q. Pollard and Diggs had rest days only. Brandon Aiyuk will not be elevated [news_notes 12/05]. Both QBs are clear.
- **If Tate is OUT:** void #8 and the Tate ATD; Ridley, Ayomanor, Restrepo and Helm targets rise, which helps the Helm Over (#7) and hurts the Ward Under (#5) a little. **If Tate plays limited snaps:** the Under strengthens.
- Packet misclassifies Ayomanor as "ir"; the short summary refers to Dike's IR move. Ayomanor is not on the injury report.

## Market
Prop prices are close to consensus: BKR and BEO match on Pollard 80.5, Daniels 189.5, Ward 178.5, Diggs 4.5. BEO game total 41.5 vs BKR 42.5. Expert leads priced earlier: Ammirante Daniels u208.5 and Ward u198.5 are now 19-20 yds lower; Erickson Burks o22.5 is now 24.5; Welsh Tate o51.5 unchanged. Splits: 79% of bets on WAS and 70% on the Over (context only, S13).

## Quantitative (FTN, as of 12/06 00:56Z)
Daniels 278 att, 7.0 Y/A, 10 TD / 3 INT in 9 GP. Ward 353 att, 6.3 Y/A, 11 TD / 6 INT, aDOT 6.7. Pollard 183 att, 4.4 YPC, 69.8% rush share. JCM 92 att, 3.3 YPC, 5 TD in 7 GP. Diggs 72 tgt (21.0%), 47 rec in 10 GP. Okonkwo 51 tgt, 35 rec, 0 TD. Tate 65 tgt (19.5%), 9.4 YD/TGT, aDOT 12.0, 2.17 YPRR. Helm 37 tgt, 26 rec, 6.0 YD/TGT. TEN D: allowed 35+ in four straight games and allows the most plays and yards per drive [news 12/01, AN primer].

## Experts (this matchup, Week 13, checked)
- With these picks: Sharp, via Gil, expects heavy Pollard rushing volume (against the carries Under). Ammirante has Daniels u208.5 and Ward u198.5 (with the Unders). Burke (VSiN) weather lean on Ward INTs (no INT row captured). Action Pod G. Helm o2.5 rec and Wilcox Helm o19.5 rec yds (with #7). Hansen Diggs ATD +185. Fortgang JCM ATD. Erickson, Minion and TAN Daniels ATD/FTD.
- Against these picks: Minion Ward o179.5 and Action Pod Ward o177.5 (against #5). Welsh Tate o51.5 (against #8). Giffen and Whitchurch Pollard u16.5 longest rush is with #1 in spirit.

## Counter-cases
1. Pollard U80.5: rain-game volume (Sharp). TEN's no-huddle has worked lately, and WAS's defensive front shows a cluster flag. A 22-carry game at 4 YPC clears.
2. Daniels U1.5 TD: TEN allowed 18 pass TDs and 35+ points in four straight. A blowout through the air beats it.
3. Pollard U20.5 car: weather could push TEN to run despite trailing.
4. Daniels U189.5: if TEN's pass rush is depleted (Franklin-Myers Q), Daniels has time to throw, and WAS must throw to keep pace.
5. Ward U178.5: chasing all game means 35+ attempts (BEO att 30.5).
6. Diggs O4.5 rec: wet ball and drops, and a run-heavy WAS lead caps attempts (Daniels att 27.5).
7. Helm O2.5: his season rate is 2.4 rec/g. Bellinger and a healthy Tate absorb targets.
8. Tate U51.5: WR1s went over against WAS in 9 of 10 (Welsh), and Dike's absence concentrates targets.

## Ambiguity / missing data
- BKR posted no ATD/FTD board, and no BKR row for Tate, Helm, JCM rush or Ekeler. Those use BEO or DKP (DKP is reference only).
- No BKR/BEO rush-yard ladder for Pollard, so the one-notch-lower rung cannot be priced.
- No captured INT row for either QB, so Burke's Ward INT lean cannot be priced.
- The Wilcox Helm last-5 stat (5 tgt, 32.5 yd) is not independently verified in the packet.
- Okonkwo U36.5 rec yds (BKR -107) is a viable alternate Under (40 yd/g season, weather) but was cut for space.

## Pre-kickoff delta checklist (inactives ~08:30 PT Sun)
- Tate inactive: drop #8, upgrade #7, re-check Ridley and Ayomanor.
- Wind forecast below 10 mph sustained: downgrade #2, #4 and #5 to LEAN/PASS.
- Pollard 80.5 moves to 76.5 or lower, or the Under goes to -120 or worse: #1 becomes a LEAN (PLAY to 78.5 at +100 / 80.5 to -115).
- Daniels pass TD Under worse than -165: #2 becomes a LEAN.
- TEN OL: if Carmona (G) is also out, strengthen #1.

## Gate notes
- missing_inputs[]: empty. expert_picks_pull: empty.
- roster_vet PASS (7.8h). No player stated from memory: teams come from book labels, the packet and the Titans' injury report.
- Availability feed: Ayomanor "ir" is a misclassification (it was Dike); Helm and Ridley "setback" are notes, not injuries.
- Final injury reports pulled from the Titans site (updated 12/04) plus the packet (Dyami Brown activated 12/05).
- BKR ATD/FTD unposted, as expected; BEO ATD and DKP reference used, as instructed.
- Kickoff not passed. No OddsRelay rows used.
