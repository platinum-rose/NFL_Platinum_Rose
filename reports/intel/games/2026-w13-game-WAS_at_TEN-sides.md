# WAS @ TEN — Week 13 game synthesis, pass `sides`

- As of: Sat 2026-12-05 ~8:50 PM PT (2026-12-06T04:50Z) · Kickoff: Sun 12/06 10:00 AM PT (18:00Z), Nissan Stadium (open air, grass)
- Packet: `scratch/w13-game-synthesis-queue-sides.json` built 2026-12-06T04:29:56Z · roster_vet: **PASS** (roster source 2026-12-05T20:43Z, 7.8 h; 6 UNVERIFIED, 1 INFO, queue-wide)
- Inactives due ~8:30 AM PT Sunday (90 min before kickoff).

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair line | Edge | Play-to / sensitivity |
|---|---|---|---|---|---|---|
| SPREAD | **WAS -3.5 -108** | **LEAN** | model | WAS -4.75 | 1.25 pts | LEAN through -3.5; at -4 it is ~0.75 pts (thin); it only becomes a PLAY if the market falls to WAS -2.5 or lower (edge >= 2.0) |
| TOTAL | **Over 42.5 -108** | **LEAN** | news (updated weather) | 43.5 | +1.0 pt | LEAN at 42.5 or lower (BetOnline 41.5 -113 is the better number); no lean above 44 |
| MONEYLINE / SU | WAS -194 | **PASS** | model | WAS ~-215 (68.2% raw excl. ties) | stated 66.0% vs 66.0% break-even at -194 (no-vig 63.9%): ~0 | PASS at -194; a look only at -175 or better |
| SuperContest | WAS -4.5 (contest line) | no candidate | model | -4.75 | 0.25 pts | No usable edge either side at -4.5 |
| Pool | **WAS straight up**, confidence **11/16** | | | | | |

Sim (margin-simulator, calibration era 2018-2025): baseline at TEN +3.5 / 42.5 gives 50/50 cover and 50/50 total. Adjusted (margin-adj -1.25 toward WAS, total-adj +1.0) gives **WAS cover 53.3% raw → 51.7% stated**, **Over 53.0% raw → 51.5% stated**, WAS win 68.2% excluding ties (TEN 32.9%, tie 2.2%). At the contest line +4.5 with the same view: WAS 50.7% raw → 50.3% stated.

## Game script

WAS holds a large efficiency gap over a 1-10 Titans team with the league's 31st EPA defense. The expected script: Washington leans on the run early on a wet field (rain front clears around kickoff), takes the lead and makes Tennessee chase. Tennessee's no-huddle has scored (2.51 pts/drive last five, 6th) and its defense hands out touchdowns (44.4% of opponent drives, league high), so both teams should score once the rain stops. The risk is a sloppy, turnover-driven first half with gusts over 40 km/h hurting kicks, which keeps the dog close. [Source: Sharp Football Worksheet via packet `article_notes` 15057, 2026-12-03; dossiers WAS/TEN 2026-12-01]

## QB / availability

- QBs: **Jayden Daniels (WAS)** and **Cam Ward (TEN)** start; no backup flags. [Source: packet `an_primer.game`, `projected_starters`, 2026-12-05]
- Final Friday reports (web, Commanders.com / Titans Wire, 2026-12-04):
  - **WAS Out:** LB Ale Kaho, WR Luke McCaffrey, CB Amik Robertson, WR Antonio Williams. **Q:** C Lucas Patrick (full Friday). **WR Dyami Brown** was activated from IR Saturday and his designation removed [packet availability, ESPN 2026-12-05T21:28Z]. Brandon Aiyuk will not be elevated [ESPN/Schefter 2026-12-05].
  - **TEN Out:** T Dan Moore Jr., G Chandler Zavala, WR Chimere Dike (season, shoulder), G Jackson Slater. **Q:** WR Carnell Tate (full Friday, "optimistic side"), CB Alontae Taylor, DT John Franklin-Myers, S Terrell Burgess, G Fernando Carmona Jr. Safeties Kendell Brooks and James Williams Sr. are on IR [packet secondary_matchups].
- What matters: TEN loses two interior/edge OL starters (Moore, Zavala, plus Slater). If Carmona sits too, a WAS pass rush on a wet field gets easier, which supports WAS -3.5. WAS's CB depth is thinner without Robertson; if Tate plays, the Titans' best rookie target is there.
- **If Tate is out:** TEN's passing game drops to Calvin Ridley / Elic Ayomanor (Dike is out). That modestly supports WAS and the Under. **If Patrick is out:** a small downgrade to the WAS interior OL; no change.

## Market

- **AN open (Sun 11/29 5 PM PT, look-ahead):** WAS -6 / 49, ML WAS -288. The AN primer shows a later total open of 45.5. **BKR now (cron capture 2026-12-06T04:00:54Z; per-game board 04:03:07Z, the same numbers):** WAS -3.5 -108 / o-u 42.5 -108 / ML -194 / +168. BKR team totals: WAS 23.5, TEN 19.5. 1H WAS -2.5 -117, 1H total 21.
- Movement: **2.5 points toward TEN on the spread** despite WAS winning and TEN losing by 17 in Week 12; **total down 6.5 (3 from the primer open)**, mostly weather. BetOnline (04:10Z): WAS -3.5 -110, total **41.5** (o -113 / u -107), ML -208/+179.
- BKR vs contest line: the contest locked **WAS -4.5**, one point worse for WAS than BKR. The contest's +4.5 for TEN is the more valuable side of that gap, but my fair line (-4.75) sits on it.
- Splits (context only, S13, never a reason): public 79% of bets / 68% of money on WAS; ML 95/94 WAS; Over 70% bets / 60% money.

## Quantitative

- Power: WAS SRS -1.6 (#20), net -1.4 PPG; TEN SRS -10.3 (#32), net -10.0 PPG (#30). The SRS gap of 8.7 pts minus about 1.5 for home field gives **~WAS -7** neutral-weather. [team-power-ratings-2026.json, 2026-12-01]
- EPA/play (nflverse through W12): WAS off -0.005 / def 0.026; TEN off -0.042 / def 0.117 (#31). That is ~0.128 net per play, about 6.5 pts with home field. YPP: WAS 5.25 vs 5.39 allowed; TEN 4.98 vs 6.00.
- Regression flag: WAS's **+12 turnover margin** (20 takeaways, 6 at ARI) and 5-5-1 record with a -15 point differential overstate WAS. I shade the model to **WAS -6.0** (also a mild compression for the wet first half). Fair = halfway to the market = **-4.75**.
- Total: season scoring blends to ~46-47 neutral. TEN games have gone Over 6 straight, and the TEN defense allows 35+ in four straight games. Weather takes off ~2.5-3 → view **44.5**, fair **43.5**. (Per S20 the model total is not the reason; the reason is below.)
- FTN (stale, W9/W10): WAS def SUCC% 45.2%, pass-rush PRESS% 27.5%. Context only. Secondary matchups: TEN shows boundary/deep/seam weakness tags; Stefon Diggs is the top WAS target (coverage-note coach names ignored per gate 7).
- Weather: packet forecast (Open-Meteo, Sat 2 PM PT) = wind 21.9 km/h, gusts 60.8, rain 100% / 4.7 mm (high materiality). **Refresh at 04:49Z (Open-Meteo, device curl):** heaviest rain 16-17Z (before kickoff), then 1.1 mm at kickoff, 0.7 mm at 19Z and dry from 20Z. Wind 15.5-19.6 km/h in the first half, 12.9-14.1 km/h after. Gusts 41-45 km/h. **Conditions are clearly better than the forecast the total dropped on.**

## Expert / podcast agreement (source policy applied)

- Spread/ML picks are **context_only**. For TEN: Wes Reynolds and Dave Tuley (VSiN), Steve Fezzik (+4.5), Sharp or Square (+3.5, and the ML), Action Network hosts (+4.5, ML), Pat Fitzmaurice (+5.5), The Favorites (+5.5, ML). For WAS: Andrew Erickson (-3.5), Gil Alexander (-4), PFT predicted score 30-21. Read as information only. Note that TEN-side analysts at +4.5/+5.5 are now 1-2 pts worse at +3.5.
- Totals are **flag_only**. Overs: Erickson 44.5, Todd Wishnev 45, Matt Perrault 49 (an early number) — all were priced above 42.5. Evan (AN) likes the TEN team total Over. They flag the game; they don't support the lean.
- Props context: Warren Sharp has Pollard Over 17.5 carries "in the muck." Fezzik has the 1Q passing-yards Unders for both QBs, which is consistent with a wet start.

## Counter-case

- **Spread (TEN +3.5):** the market moved 2.5 pts against the public, winning team. WAS's turnover luck is extreme. Daniels threw for 160 yards with 0 TD last week (offense at 3.8 YPP at ARI). The Titans' offense is in a groove (Ward has four straight QB1 weeks). Bad weather and +3.5 favor the dog. AN trends: Hochuli dogs of 3+ are 14-6 ATS.
- **Total (Under):** gusts of 40+ km/h all game hurt FGs and the deep ball. The field will be soaked from the 16-17Z downpour. Run-heavy scripts shorten the game. WAS's defense has allowed 1.54 pts/drive since the bye (8th).
- **ML (TEN +168):** TEN has not led at halftime all season. Only a turnover-heavy game flips it, which is the realistic dog path.

## Ambiguity / missing data

- Packet `missing_inputs[]` is empty; `expert_picks_pull` is empty.
- The AN "open" of WAS -6 / 49 is a look-ahead posted before Week 12 finished; the primer shows a 45.5 total open. Movement numbers are therefore inflated as "news".
- FTN tables are stale (W9/W10). Dossier availability says "missing" (roster_gate not_run at build); the final reports above replace it.
- The packet weather (Sat 2 PM PT) and my 04:49Z refresh differ materially. The lean depends on the refresh holding.

## Pre-kickoff delta checklist

1. **Weather at ~8 AM PT:** if sustained wind is forecast above 25 km/h through 20Z, or rain persists past 19Z, **flip the total to an Under LEAN**. If wind is under 15 km/h at kickoff, the Over lean firms up (still a LEAN unless 41.5 or lower appears with a non-model reason).
2. **Spread:** WAS -2.5 or lower → re-evaluate for PLAY (edge 2.0+). WAS -4.5 or higher → the lean evaporates; take no side.
3. **Inactives (8:30 AM PT):** Carnell Tate out → small WAS/Under nudge. Carmona out as well (third TEN OL starter) → strengthens WAS. Any Daniels limitation → flip to a TEN LEAN.
4. **Total:** 44+ → drop the Over lean (no edge); 41.5 at BKR → still LEAN Over.

## Gate notes

- missing_inputs: none. roster_vet PASS (7.8 h old). Kickoff is in the future, so a forward pick is valid.
- No `qb_operator_notes` for this game; QBs taken from the AN primer and projected_starters.
- The final injury report came from a web search (Commanders.com, SI, Titans Wire, NBC/Rotoworld). Dyami Brown was activated Saturday (packet/ESPN), which supersedes Friday's Q.
- The availability feed carries known misclassification bugs; it was used only where corroborated by the official report.
- `secondary_matchups` coverage notes name a non-current DC; ignored per gate 7.
- Weather was refreshed live (Open-Meteo, 04:49Z); it differs from the packet forecast — see the delta checklist.
- The S20 Under-PLAY gate (wind 15+ km/h) is technically met in the first half, but the improving forecast and a market already down 3-6.5 pts make the Under the wrong side; the total is graded LEAN Over (no qualifying non-model Over reason strong enough for a PLAY).
- Sim adjustments are expressed at the fair line (half the model edge), so stated probabilities are conservative.
