# DET @ MIN — Week 15 game synthesis, pass `props`

As of Fri 2026-12-18 ~7:05 PM PT · Kickoff Sun 12/20 5:20 PM PT (SNF, U.S. Bank Stadium, dome) · packet built 2026-12-19T02:13:40Z · roster_vet PASS (1.9 h old) · inactives ~3:50 PM PT Sun.

## Recommendation box

No PLAYs. Every player prop is a **LEAN**: no read beats the no-vig price by 4+ points. Probabilities are shrunk halfway to no-vig (raw shown). All priced on Bookmaker rows, BKR capturedAt 2026-12-19T02:09:00Z [bookmaker-live-2026-12-18-lions-at-vikings.json].

| Player | Market | Line / price | Book | Basis | Raw / shrunk | Edge | Status | Core-4 | Parlay leg |
|---|---|---|---|---|---|---|---|---|---|
| Jahmyr Gibbs | Rush yds | **Under 89.5 -108** | BKR | news (ankle, first game back), matchup | 55% / 52.5% | +2.5 | LEAN (to -115) | no | n, standalone only |
| Sam LaPorta | Rec yds | **Under 38.5 -117** | BKR | expert (Josh Shepardson, Sharp Football) + usage | 56% / 54.0% | +2.0 | LEAN (to -125) | no | y |
| Jared Goff | Pass yds | **Under 236.5 +104** | BKR | matchup | 51% / 49.1% | +1.9 | LEAN (to +100) | no | n |
| Jared Goff | Pass TD | **Under 1.5 -171** | BKR | matchup | 64% / 62.3% | +1.7 | LEAN (to -160; break-even 63.1%) | yes | y, price-sensitive |
| Amon-Ra St. Brown | Receptions | **Over 6.5 -154** | BKR | usage | 62% / 60.2% | +1.9 | LEAN (to -145; break-even 60.6%) | yes | y, price-sensitive |

Price-sensitivity: nothing here reaches PLAY at any listed price; Goff Under yds is the only +money leg. Gibbs alt rungs (if Over is ever forced): 79+ -178, 70+ -291, 90+ -114; Under is the recommendation.

Passed: Mason rush/carries/rec (no volume reason for an Over; Under has no edge), Cousins pass yds/comps/TD (MIN offense #27 EPA but DET defense #23 EPA, no edge), Addison rec/rec yds (Over only if Hockenson is out), Williams rec yds/rec, Gibbs carries/rec, Aaron Jones receiving (no BKR row; podcast Over 12.5 is unapproved context).

### Anytime TD candidates (for 7e 7-leg) — DK Predictions, REFERENCE ONLY, no BKR/BetOnline scorer rows
Cash-eligible only under +350. Suggested 7: Gibbs -156, Jefferson -127, St. Brown +138, Aaron Jones +163, Mason +203, Addison +245, Williams +270. Alternates: Hockenson +178 (Questionable, drop if out), LaPorta +335. [draftkings-predictions-live-2026-12-18-lions-at-vikings.json, 2026-12-19T01:48:28Z]
### First-TD candidates (for 8a) — reference only, promo-only
Gibbs +376, Jefferson +525, St. Brown / Jones / Hockenson (Q) / Mason ~+1011, Addison +1329, Williams +1567.

## Game script
MIN's defense (#2 EPA, 37.0% pressure, 66.9% blitz [FTN 2026-12-17]) meets a DET line missing Miller, Cochran and Manu. Detroit's passing is poor under pressure (EPA/DB -0.433). Market team totals: DET 19.5, MIN 24.5; game total 45 [BKR]. Expect a grind: short, hot-read passing to St. Brown, a limited TE, and a Gibbs who is back from ankle and may not hit full volume. Passing-volume Unders (Goff) and Gibbs Under fit that script; the St. Brown reception Over is the exception because blitz-beaters go to the slot.

## QB / availability
Goff (DET) and Cousins (MIN) both start, no designation [sides file; qb confirmations 12/18]. The AN primer flags Cousins `home_qb_backup=true`; Murray was active but did not play. Final Friday report (vikings.com 12/18): DET Out Cochran, Lacy, Miller, Vaki, Pacheco, Harper, Manu; Questionable Rakestraw, Carter; no designation Gibbs, McLaughlin. MIN Questionable Hockenson. If Gibbs is inactive: drop his props; Small/Saylors usage rises, no BKR rows for them. If Hockenson is out: Addison/Jefferson/Jones targets up, drop his ATD.

## Market
Game lines BKR: MIN -4.5 -108, total 45 (-102/-114), ML -201/+182 (02:09Z). BetOnline MIN -4.5 -105, 45 (-108/-112) (01:49Z). AN open MIN -3, 46.5. Splits are context only. The sides pass is LEAN DET +4.5 and LEAN Under 45 [sides file].

## Expert / podcast agreement
Counted: Josh Shepardson (Sharp Football) LaPorta Under 38.5 (supports the LaPorta Under). **Unapproved podcast context** (not counted): BettingPros podcast SNF: Aaron Jones Over 12.5 rec yds, Jameson Williams longest reception Over 21.5 -125; Action Network TD Show: St. Brown, Addison +200, Jones +170 ATD. No expert source opposes the Gibbs/Goff Unders; none found for Cousins.

## Counter-case
Per row in the table above and in the JSON (`counter_case`). Main one: Detroit's offense is #4 EPA and Gibbs/Goff can hit explosives; any MIN lead forces Detroit's passing volume up.

## Ambiguity / missing data
- BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR; the Bookmaker boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin. For this game BKR has 289 rows; BetOnline has 22 (game lines/specials, no player props).
- No BKR rows for Jefferson, Hockenson or any TD-scorer markets; ATD/First-TD pricing is DK Predictions reference only.
- Kalshi/DK Predictions not used for any pick.

## Pre-kickoff delta checklist
Inactives ~3:50 PM PT Sun. Gibbs status; Hockenson status; Goff Under TD needs -160 or better; St. Brown Over needs -145 or better; LaPorta Under to -125.

## Gate notes
Roster PASS; kickoff not passed; missing_inputs: betonline player-prop board thin (22 rows), so BetOnline cross-check unavailable; `youtube_picks_approved` is mislabeled and treated as unapproved context. No PLAY: edge threshold 4+ points not met. Rushing-milestone lower rung given above.
