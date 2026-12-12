# 2026 W10 — CAR @ NO — game synthesis, pass `sides`

As of: Fri 11/13 8:50 PM PT (2026-11-14T04:48Z) · Kickoff: Sun 11/15 10:00 AM PT, Caesars Superdome (dome) · Inactives about 8:30 AM PT Sun · Packet built_at 2026-11-14T04:38:22Z · roster_vet: PASS (roster 0.9h old, 5 UNVERIFIED league-wide)

## Recommendation box

| Market | Pick @ BKR | Tier | Fair | Edge | Playable to |
|---|---|---|---|---|---|
| SPREAD | **CAR +2 -107** | B | NO -0.5 | +1.5 pts | +2 -112 is fine; +1.5 -110 or worse = PASS; +2.5/+3 = upgrade |
| TOTAL | **PASS** (lean Over 48.5, no bet) | PASS | 49.0 | +0.5 (Over) | Over only at 47.5 or lower; Under only at 50+ |
| MONEYLINE / SU | **CAR +117** (small) | C | pick'em (CAR about -101) | sim CAR 50.3% (no-tie) vs 46.1% breakeven | Pass under +108 |
| SuperContest | **CAR +2.5** (contest line, NO -2.5) — candidate: YES | B | NO -0.5 | +2.0 pts | — |
| Pool | SU: **CAR** · confidence **4/16** (coin-flip game, low slot) | | | | |

Card fit: `parlay_leg_ok` = yes, best as a **6-pt teaser leg CAR +8** (crosses both 3 and 7; this is how Fezzik, Tucker, VSiN and Lock & Cash all prefer it). A straight CAR +2 leg in long parlays is fine but adds only about 2 points of edge. `standalone_preferred` = no (edge is solid, not large).
Model baseline: `fair-lines-w10.json` (generated 2026-11-14T04:42:51Z, BKR 7:36 PM PT lines) has fair NO +0.8 (CAR -0.8), edge 2.8 pts to CAR, fair total 49.8. My number gives the market more credit than that (see section 5) and adds Friday injuries.

## 1. Game script

Two 3-5 teams playing for first place in the NFC South [Source: packet.news_notes, PFT 11/11; ESPN 11/12]. NO under Shough starts slowly: 3-12-2 SU and 4-13 ATS in first halves. NO is 1-7 against the 1H spread this year, and 6-19 under Kellen Moore [Source: an_primer rows, Evan Abrams 11/11]. The likely script is CAR level or ahead at the half, with NO pulling back in the second half; Shough is 4-2 SU in second halves of division games. That is a classic one-score finish around 0 to 3. NO is missing C Erik McCoy and RT Taliese Fuaga (both OUT), so two of five OL starters are gone in front of a sack-prone offense (sacks allowed 2.5 per game). CAR's pass rush is weak (sack rate 3.5%, pressure rate 26.6% per FTN through W8), so the OL edge is smaller than it looks [Source: NO.md / CAR.md dossiers, FTN stale_1wk]. CAR's run game ranks 13th against NO's run D at 31st, a rushing-lane spot [Source: fair-lines-w10.json intel_notes].

## 2. QB / availability

QBs: **Bryce Young (CAR) vs Tyler Shough (NO)**, both confirmed with no designation [Source: reports/intel/w10-qb-news-check-2026-11-13.md, line 14].
Official Friday report, 2026 W10 [Source: neworleanssaints.com/team/injury-report/week/reg-10, fetched 11/14 04:45Z]:
- **NO OUT:** C Erik McCoy (biceps), RT Taliese Fuaga (knee), DL Christen Miller (knee), RB CJ Donaldson (shoulder). **Q:** CB Martin Emerson (shin, limited), RB Travis Etienne (hamstring, full, possible IR activation). Banks, Edwards, Fant, Kamara, Richards and Riley were full and not listed.
- **CAR OUT:** ILB Bobby Okereke (foot). **Doubtful:** CB Mike Jackson (groin), RB Jonathon Brooks (groin). **Q:** LB Jaelan Phillips (full), CB Will Lee III (limited), OT Brady Christensen (full), WR Xavier Legette (full).
- Scenarios: **If Jackson and Lee are both out**, the CAR boundary corners are thin (Jeremiah/Brooks also cite Jaycee Horn missing; he is not on the report, so his status is unverified). That boosts NO's passing game and is worth about 0.5 pt to NO. If Emerson sits for NO, the gain swings back about 0.3 pt to CAR. Neither scenario flips the side at +2. A late NO OL activation (McCoy/Fuaga ruled out, so this is unlikely) would cut 0.5 from the CAR case.

## 3. Market

- **AN open** (Sun 11/8 5 PM PT): **CAR -1.5**, ML CAR -123, total 48.0 → **BKR now NO -2 -109 / CAR +2 -107, 48.5 (o-113/u-103), ML NO -133 / CAR +117** (paste and live board both captured 2026-11-14T03:36:41Z) [Source: packet.market; bookmaker-live-2026-11-13-panthers-at-saints.json]. That is a **3.5-pt flip toward NO** through 0, 1 and 2, stopping short of 3. The total is +0.5.
- **SuperContest:** NO -2.5 (captured 11/12 19:22Z), which gives CAR 0.5 more than BKR.
- **Splits** (AN, 11/12 23:23Z): spread CAR 70% of bets / 69% of money (no gap). **ML: CAR 54% of bets / 76% of money, a 22-pt gap, so sharp-money flag on the CAR ML.** The later primer snapshot is similar (ML CAR 52% bets / 73% money) [Source: packet.splits; an_primer.game.public]. BetMGM has 65% of money on CAR +2.5 (public) [Source: news_notes, 11/13 15:15Z].
- **Reverse line movement:** about 70% of tickets are on CAR, yet the line moved 3.5 pts toward NO. That is the main case against the pick. Fawkes reports sharp action on **both** "Saints -1" and "Panthers +2.5" [Source: news_notes, BFawkes22 11/13 16:08Z]. My read is that sharps bought NO early at the opener and are now backing CAR at +2.5, which points to a settled number of about -2. At +2, CAR is half a point below the sharp buy number. The contest line +2.5 matches it.

## 4. Quantitative

- Power: CAR SRS -1.5 (#18), net -2.5 PPG, Pythag .444. NO SRS -4.2 (#23), net -3.9, Pythag .409 [Source: packet.power_ratings]. EPA/play: CAR off +0.031 (#13), def 0.046 (#21). NO off -0.021 (#19), def 0.059 (#24) [Source: dossiers, nflverse W9]. Defensive DVOA: CAR 6.0%, NO 13.2% (worse) [FTN W8].
- Model components (home-positive): SRS -2.63, DVOA -6.38, YPP -7.55, HFA +1.5. Model line 3.6, shrunk fair +0.8 [Source: fair-lines-w10.json games[7]].
- Prediction markets: NO median 7.1 wins. Division odds CAR 27% / NO 20%, which also has CAR as the slightly better team [Source: packet.prediction_markets].
- **My adjustments:** I start from the model (CAR -0.8) and blend 60% toward the market (NO -2) because the opener-to-close move is informed. That gives about NO -1.0. Friday injuries net: NO's OL losses (-0.5 NO) are bigger than CAR's LB/CB losses (+0.25 NO), so **fair NO -0.5**. `margin_adj` = -1.5 at -2 and -2.0 at the -2.5 contest line. Total: model 49.8, Over and Under signals roughly cancel, and the Shawn Smith officiating trend leans Over, so `total_adj` = +0.5 (fair 49.0).

Simulator (`margin-simulator.mjs`, selftest PASS; it re-centres on the line passed):

| Run | home line | adj (m / t) | CAR cover | NO cover | push | Over | CAR win (no tie) |
|---|---|---|---|---|---|---|---|
| BKR baseline | -2 | 0 / 0 | 48.8% | 48.8% | 2.4% | 50.0% | 46.3% |
| BKR adjusted | -2 | -1.5 / +0.5 | **52.7%** (54.0% excl push) | 44.9% | 2.4% | 51.5% | **50.3%** |
| SC baseline | -2.5 | 0 / 0 | 50.0% | 50.0% | 0 | — | — |
| SC adjusted | -2.5 | -2.0 / +0.5 | **55.2%** | 44.8% | 0 | 51.5% | 50.4% |

Breakeven at -107 is 51.7% excl push, so the BKR spread has thin but real value. At +117 the ML breakeven is 46.1%, so the ML value is similar in percentage terms but carries more variance. Over 51.5% at -113 (breakeven 53.1%) is below breakeven, so the total is a pass. The model's own sim at its fair number has CAR at 57.5% to cover [fair-lines-w10.json].

## 5. Experts / podcasts / articles (all checked as W10 and this matchup)

- **CAR side:** Steve Makinen (VSiN, CAR +2.5 best bet); Even Money/Fezzik (CAR +2.5, "healthier relative to NO"); BettingPros (CAR, written at -1.5 when CAR was favored, so it is now 3.5 pts better); PFF (data-backed CAR bet, 11/13); one of Jeremiah/Brooks (CAR ML upset). **Teasers** (not the same as the full-game number): Fezzik and Ross Tucker (CAR +7.5, Ross Tucker show), VSiN (+8.5 teaser), Lock & Cash ("pass; if on NO -2.5 would tease CAR"; one opinion across X and YouTube).
- **NO side:** Zachary Cohen (VSiN, Saints ML -130, 1.5u); PFT predicted score NO 27-20; one of Jeremiah/Brooks (NO ML, CAR CB injuries).
- **Total:** Over from Josh Shepardson (Sharp Football, O48.5) and the Shawn Smith officiating trend (27-16 Over). Under from BettingPros hosts (Young 4-0 to the Under on road; one opinion across audio and YouTube) and the AN trend (Young road 16-10 Under, 16.9 PPG). PFT's score implies 47. The two sides cancel.
- Brandon Anderson is excluded season-wide; none of his picks are in the packet. Trend support: Canales/Young are 16-5 ATS off a SU loss and 8-0 ATS vs the NFC South off a SU loss. NO is 0-4 ATS at home and 5-17 ATS the week before a road game [an_primer, Abrams].

## 6. Counter-case

- **Spread/ML:** The 3.5-pt move against 70% of tickets is real information. CAR has lost three straight. Its defense has given up 43, 27 and 26 in that stretch and now loses its MLB plus up to two corners against a NO team coming off a win. Dome conditions suit Shough's passing game (Sharp/Shepardson has Shough over 248.5). If the market is right at -2, my 1.5-pt edge is just model noise. Also, Young is 6-20 SU on the road.
- **Total pass:** The Over case is two bad defenses (CAR 2.33 pts/drive allowed, 27th), a dome and an over-friendly referee. The Under case is NO's makeshift OL stalling drives and Young's road-under profile. Neither side is strong enough to bet.

## 7. Ambiguity / missing data

- Jaycee Horn status is not on the official report and is cited by Jeremiah/Brooks. It is unverified.
- `an_primer.game.total_open` = "42" conflicts with the AN openers file (48.0). I used 48.0.
- Weather file missing (dome, so moot). FTN is stale by one week (through W8). Dossier roster_gate "failed", so player names come only from the availability feed and the official report.
- The `secondary_matchups` coverage note names Dennis Allen, Lattimore and Mathieu. These are stale staff/roster names and were ignored.
- The availability feed has a garbled row ("Fant Donaldson"). The packet shows Fuaga OUT with a "limited Thursday" summary; the official report confirms OUT.
- The reason for the line flip (CAR CB injuries vs NO's W9 win) is not sourced.

## 8. Pre-kickoff delta checklist

- [ ] BKR moves to **CAR +1.5**: spread goes to PASS (keep ML at +108 or better). Moves to **+2.5/+3**: upgrade toward A-.
- [ ] Inactives (about 8:30 AM PT Sun): CB Mike Jackson **and** Will Lee III both inactive, cut fair by 0.3. If Horn is also confirmed out, drop the spread to C.
- [ ] NO activates Travis Etienne: minor, no change. Emerson inactive: small boost for CAR.
- [ ] Total moves to 47.5 or lower: consider Over C. Moves to 50 or higher: consider Under C.
- [ ] ML falls below +108: pass the ML.

## 9. Gate notes

- missing_inputs[]: none. The weather source is flagged missing, but the game is in a dome, so no cap applies.
- roster_vet PASS (0.9h). Dossier roster_gate=failed, so player names came from availability and official sources only.
- Kickoff not passed. qb_operator_notes is empty; QBs were confirmed in the Andy-confirmed QB file.
- Friday injury designations came from one web search (official neworleanssaints.com W10 report).
- Housekeeping: I accidentally created the empty directory `scratch/carno-sim`. Deleting is disabled, so it is still there; it is harmless and can be removed.
