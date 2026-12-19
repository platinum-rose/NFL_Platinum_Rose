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

## 12/19 DECISION UPDATE — 2026-12-17 ~22:10 PT (Antigravity intel + new capture tools; proposals only)
New inputs: reports/cfb-bowls/antigravity-cfb-intel-20261218.md (generated 21:20 PT) · CFP availability report "Update 1" posted 12/17 7:10 PM CT (scripts/cfb-bets/cfb-availability.mjs -> reports/cfb-bets/availability-20261217.md) · DK via ESPN 21:54 PT · CFBD SP+/Elo (fair-20261217-2154.json, gate4) · Kalshi 21:57 PT (kalshi-latest.md) · NWS hourly 21:54 PT (weather-latest.md) · expert registry (expert-registry-latest.md).

### Texas Tech @ Miami (Sat 16:30 PT) — CFB-2 conditional
- **News:** Lubbock County Judge John Grace granted Castellanos a TRO Thursday night 12/17 (AP via CBS Texas 9:46 PM CST; ESPN), clearing him to play. The CFP "Update 1" (7:10 PM CT, before the ruling) still lists him **Questionable** — expect Friday/Saturday updates to move him; the conditional is still decided at the final report (~3:00 PM PT Sat).
- **Market moved first:** DK MIA -8.5 / 61.5 (18:04) -> **-7 / 63.5** (21:54). Kalshi TTU +7.5 = 54c (-126 net of fee); Bovada -7 / 64.
- **Castellanos-in branch:** "TTU +8.5 or better" is not available (DK +7, Kalshi +7.5). At -7 the 2-rating edge is 1.26 (FPI -8.5 sits on Miami's side) -> **LEAN only, no side play** unless BKR shows +8.5 at check time. Experts split (Calabrese, Dant, McIntyre, Tuley on TTU; Stuckey, Sullivan on Miami) — context only.
- **Castellanos-out branch (UNDER 61.5):** effectively off — the TRO makes an "out" listing unlikely, and the total has moved to 63.5 anyway. Kept only as a fallback if the final report lists him out (then Under 63.5 or 62.5+, named QB downgrade).
- **Total (C4 — still no total before the final report):** QB-in branch = LEAN Over (Sullivan Over 52-31; Antigravity notes sharp Over money). **Conflict:** NWS hourly shows N wind 16 km/h at kick — technically over the S22 15 km/h Under gate (borderline; the 18:08 read was N ~10 mph G21 at night). My proposal: **no total bet** unless the 3:00 PM NWS/availability picture is one-sided (wind ≥ 15 km/h holding AND a QB problem -> Under; wind dropping AND Castellanos available -> stays a LEAN Over, not a play).

### Iowa @ Tennessee (Sat 09:00 PT)
- **News:** CFP report: Tennessee QB Faizon Brandon OUT (knee surgery), but George MacIntyre stays QB1 -> still **no S22 QB-downgrade gate** (Brandon's wildcat/rush package is lost). Also out for TENN: OL Moe Jr., OL Moore, TE Davis, WR Matthews, RB Morris, DL Weathersby (RB Baker Q). Iowa out: RB Moulton, WR Parker, DB Brown (WR Schaffer Q).
- **Side:** IOWA +4 LEAN unchanged. Gate4 (FPI/Massey/SP+/Elo): comp4 TENN -3.5, edge 0.5 IOWA -> LEAN. Best number DK +4 (Kalshi Iowa +4.5 = 54c, -126 net; +3.5 = 49c).
- **Total: OVER 36.5 lean -> withdrawn to NO LEAN (conflicted).** Model-only Over (Massey 43.4) now faces (a) a unanimous expert Under (Wilson, Nunn, Stuckey lean, Dant, Chewning #1 CFP bet, Sullivan/McIntyre 17-10/23-10, Burke 21-13) — S6 flag — and (b) CFBD pace: est. 117.6 plays, slowest game in the window. No total bet either way (an Under has no S22 gate: calm, 0% precip, MacIntyre starts).

### Boise St @ Texas (Sat 12:30 PT)
- **News:** Texas out LT Goosby, S Black, RB Smothers, TE Townsend, OL Seymore III, DT Kanu. Boise out S Alanis, DL Edward, OL Rasmussen (CB Freeney probable); BBOC: Boise RB Dylan Riley exited two games injured (watch the final report).
- **Side:** BOISE +18.5 LEAN unchanged. Gate4: SP+ TEX +10.8, Elo TEX +15.7, comp4 TEX -15.8 -> edge 2.7 Boise, but Massey TEX -21 sits on Texas's side -> fails same-side -> LEAN (no play). Best number DK +18.5 (Bovada +17.5; Kalshi +17.5 = 51c). Experts: everyone on Texas except Dant (his least-confident play) — context only.
- **Total:** OVER 51.5 LEAN unchanged (Massey 55; CFBD est. 127 plays, fastest in window; Nunn on Texas team-total Over; calm, sunny).

### Friday carry-over (tools only, no change to calls)
- Boca UNDER 69.5 (CFB-1): NWS hourly 21:54 PT = NE 24 km/h (15 mph) at kick, 25% showers -> wind gate still holds; still re-check ~7 AM PT. Best Under number DK 69.5 (Kalshi Under 69.5 = 51c, -112 net). CFBD Boca est. 123.8 plays.
- Gate4 agrees with the 2-rating gate on all six games.

### Exposure / status
- Unchanged: 1 play live (Boca Under, $10). TTU conditional now most likely resolves to NO side play. Iowa-Tenn total lean withdrawn. Nothing placed or logged by Claude.

## CFB-2 RESOLVED — Sat 12/19 ~3:10 PM PT (final CFP "Game Day" report, posted 5:00 PM CT)
- Castellanos: **available** (dropped off the report; WR Simmons also off). TTU still out WR Jones, WR Lee Jr., LB Ash, OL Zambrano; Miami out WR Moore, RB Brown, DB Frederique Jr.
- Prices: DK MIA -7.5 / 61.5. Kalshi TTU +9.5 = 52c (-116 net), +7.5 = 50c; Under 62.5 53c. BKR not readable (capture Chrome on 9222 closed); BKR was TTU +8 at 18:14 Fri.
- **SIDE: PLAY 1u TEXAS TECH +9.5 (Kalshi, -116)** — or any book at +8.5 or better. At +9.5 both ratings sit on TTU's side (FPI MIA -8.5, Massey MIA -3; comp MIA -5.7 -> edge 3.8). Below +8.5: LEAN only. Note: same side as TTU +9.5 already inside Andy's BKR 743353593; combined exposure far inside R11-1 ($60).
- **TOTAL: no bet.** Wind now N 14 km/h (under the S22 15 km/h gate), no QB downgrade; QB-in Over stays a model-only LEAN (Massey 63 vs 61.5); market moved 64.5 -> 61.5 toward the Under.
