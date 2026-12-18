# CFB bets — proposals for 12/18–12/19 (Claude Team 2) — built 2026-12-17 ~18:30 PT
Proposals only. Andy places every ticket. Unit = $10 (Andy 12/17 18:05 PT). Sides + totals only.
Books: BKR / BEO / DK / Kalshi count against the official bankroll; DKP / FDP do not (Andy 12/17 "depends on book", read as his NFL rules — confirm).
Lines below are DK via ESPN API, captured 2026-12-17 18:04 PT (data/pickem/odds/monitor/espn-api-20261217-1804pt.json). S14 prices vs BKR: check BKR before placing; each play lists the worst number that still clears its gate.

## Sources (fact -> source -> read time PT)
- DK lines open/now: ESPN public scoreboard API via scripts/pickem/cfb-bowl-line-monitor.mjs, 12/17 18:04.
- FPI fair margins: ESPN predictor API (teamPredPtDiff, incl. HFA), lastModified 12/17 04:00 PT, read 18:10.
- Massey fair margins/totals: masseyratings.com/cf/fbs/games + matchup tool (Iowa-Tenn), read ~18:10 -> data/cfb-bets/massey-20261217.json.
- Composite table: scripts/cfb-bets/cfb-fair-lines.mjs -> data/cfb-bets/fair-20261217.json.
- Opt-outs/injuries: sportsbettingdime 2026 bowl opt-out tracker, "Updated Dec 17, 6:36 pm EST", read 18:08 (CFP availability reports of 12/16; final reports due 90 min pre-kick).
- TTU QB: Field Level Media 12/15 3:41 pm CT; Deseret 12/15; SBD 12/17 (CFP 12/16: Castellanos cannot play unless eligibility restored). Miami opened -6.5, -9.5 after ruling (ClutchPoints/DK).
- TENN QB: Brandon out (knee, Vanderbilt 11/28; WSMV 11/30). MacIntyre starts (Times Free Press 12/14); he started most of the year after Brandon was benched 10/3.
- IU: Hoover hurt throwing shoulder vs Ohio State, benched in stretches (AP via KUTV); OL Brunner, Lynch out (SBD/CFP report 12/16).
- ALA: OC Grubb gone; RB Crowell, RT James, LG Sanders out; LB Woodson opted out; DeBoer: "10-12 starter-type guys" out (On3 via SBD). CIN: interim HC Nic Cardwell; WR Henry out.
- FAU: interim HC Brett Dewhurst (Kittley to UTSA) (SBD). UConn: no updates.
- Weather (NWS point forecasts read via firecrawl 18:08 PT): Boca Fri NE 13-15 mph G24, 30% showers after 4 pm (issued 3:17 pm EST) · Tampa Fri NNE 5-8 · Provo Fri night light E, low 35 · Knoxville Sat calm, 45 · Austin Sat calm-SSE 5 · Miami Gardens Sat NW 11-16 G28 by day, N ~10 G21 at night (issued 3:17 pm EST).

## Fair lines (home margin; + = home favored)
| Game (PT kick) | DK spread open>now | DK total open>now | FPI | Massey | Comp | Edge | Model gate |
|---|---|---|---|---|---|---|---|
| UConn @ FAU (Fri 8:00) | FAU +3 > +1.5 | 65.5 > 69.5 | +2.5 | -1 | +0.7 | 2.2 FAU | pass |
| Cincinnati v Alabama, Tampa (Fri 11:30) | ALA -11.5 > -16.5 | 54.5 > 54.5 | +17.8 | +21 | +19.4 | 2.9 ALA | pass |
| Indiana @ BYU (Fri 17:00) | BYU +2.5 > +1.5 | 43.5 | +0.6 | -4 | -1.7 | 0.2 IU | lean |
| Iowa @ Tennessee (Sat 9:00) | TENN -6 > -4 | 37.5 > 36.5 | +3.9 | +3.9 | +3.9 | 0.1 IOWA | lean |
| Boise St @ Texas (Sat 12:30) | TEX -21 > -18.5 | 50.5 > 51.5 | +15.8 | +21 | +18.4 | 0.1 BOIS | lean |
| Texas Tech @ Miami (Sat 16:30) | MIA -6.5 > -8.5 | 64.5 > 61.5 | +8.5 | +3 | +5.7 | 2.8 TTU | pass* |
*Ratings were built with Castellanos at QB.

## PLAYS (1u = $10 straight, flat)
1. **Boca Raton: UConn/FAU UNDER 69.5** — PLAY 1u. Gate S22: wind 21-24 km/h sustained (NE 13-15 mph, G24) at an open-air stadium. Take 69 or higher. Honest note: no model edge (Massey 69); total rose 4 pts since open, so this is a wind-gate play only. Re-check NWS at ~7 AM PT; drop it if sustained wind falls under 10 mph (16 km/h).

## CONDITIONALS — Texas Tech @ Miami (decide at the final CFP availability report, ~3:00 PM PT Sat; C4: no total before it)
- If Castellanos is cleared and listed available: **TEXAS TECH +8.5 or better** PLAY 1u (comp MIA -5.7 -> edge 2.8 at +8.5; FPI alone is MIA -8.5, so at +8 or shorter the two ratings split and it drops to LEAN). Expect the line to snap back toward the -6.5 open if he is cleared, which kills the play. Total: LEAN Over.
- If Castellanos is out (Hammond starts): **UNDER 61.5** PLAY 1u (named QB downgrade + NW/N wind 16-26 km/h); take 60.5 or higher. Side LEAN Miami -8.5 (no rating prices Hammond; no side play).

## LEANS (every game: side + total)
| Game | Side lean | Why | Total lean | Why |
|---|---|---|---|---|
| UConn @ FAU | FAU +1.5 (LEAN, not PLAY) | model gate passes (2.2) but FAU lost HC/play-caller Kittley to UTSA; news cuts against the model | UNDER 69.5 | PLAY above |
| Cincinnati v Alabama | CIN +16.5 | ratings say ALA by 19.4, but ALA is without its OC, 2 OL starters, RB1 and an opted-out LB ("10-12 starter-type guys"); market already moved 5 pts to ALA | UNDER 54.5 | ALA offense shorthanded, light wind |
| Indiana @ BYU | BYU +1.5 | no rating edge (comp IU -1.7); Hoover shoulder + 2 IU OL out; BYU home | UNDER 43.5 | cold night (~35F), two sub-19 ppg defenses |
| Iowa @ Tennessee | IOWA +4 | comp = market; TENN 2 OL + RBs out, line drifted -6 > -4 | OVER 36.5 | Massey 43.4, calm/dry (model only; Brandon was not the starter, so no QB-downgrade Under gate) |
| Boise St @ Texas | BOISE +18.5 | FPI 15.8; comp ~fair | OVER 51.5 | Massey 55, calm (model only) |
| Texas Tech @ Miami | see conditionals | QB eligibility unresolved | see conditionals | C4 |

## Checks
- Exposure: 1 play now ($10) + at most 1 conditional ($10) — far inside R11-1 ($60/game).
- Bowl Mania (other lane, not touched): monitor 12/17 18:04 flags #6 BYU now 48.3% and the re-run card picks Indiana — the 8 PM check-in owns that call.
- Not logged to claude/recommendation-ledger-2026.md (needs Andy's OK).

## Expert / podcast context (added 2026-12-17 ~19:10 PT; S6: context only, no lean or play changed)
Source: Big Bets On Campus (Action Network: Stuckey, Collin Wilson, Calabrese, Nunn), Bowl Preview Part 1 (12/10: Boca, Gasparilla) and Part 2 (12/17: four CFP games), via Omny's published transcripts -> reports/cfb-bets/podcast-intel-20261217.md (speaker labels are generic; machine-picked lines). Sweep: SGP Boca pick-of-the-day (12/12) and SI/Clutch/therx previews checked too.
| Game | What the experts said | vs our lean |
|---|---|---|
| UConn @ FAU | Split: one lays UConn (and a UConn RB over 100 rush yds), one likes UConn partly on FAU QB doubt, one takes FAU at home (unbeaten there). QB doubt is stale: Veltkamp "will play" per the 12/11 sweep and Fox player notes; SBD 12/17 lists only FAU's interim HC. | FAU +1.5 lean = 1 of 3; no total stance heard (our Under is a wind play) |
| Cincinnati v Alabama | Split: one makes it ALA −20 at full strength and backs ALA; one likes running dogs with motivation edges / CIN ML. Opt-outs (Coleman-Williams, Z. Brown) discussed 12/10, before the later OL/RB news. | CIN lean = 1 of 2 |
| Indiana @ BYU | Two hosts lean Under (plus first-half Under); two back BYU to win outright; Hoover/IU OL injuries cited. | Agrees: BYU +1.5, Under 43.5 |
| Iowa @ Tennessee | Hosts love the Under / 1H Under (field position, FGs); one plays Iowa ML, one leans Iowa +points. | Side agrees (Iowa). **Total flag: experts Under vs our model-only Over 36.5 lean** (S6: expert totals are a flag; lean stays a no-bet LEAN) |
| Boise St @ Texas | One plays Texas 1H; one passes on Boise; Boise RB health (exited two games injured) raised. | Our Boise +18.5 lean is against the only stated side |
| Texas Tech @ Miami | One played Miami −6.5 pre-ruling ("Miami wins big"); one held TTU tickets from before the ruling; one picks TTU outright *assuming Castellanos plays*. Hosts disagree on the Castellanos-vs-Hammond spread gap. | Conditionals unchanged |
