# BUF @ NE — Week 13 2026 — pass: sides

As-of: Sat 12/05 20:54 PT (2026-12-06T04:54Z) · Kickoff: Sun 12/06 13:25 PT (21:25Z), Gillette Stadium, open air · Packet built_at 2026-12-06T04:29:56Z · roster_vet PASS (roster 2026-12-05T20:43Z, 7.8 h old)

## Recommendation box

- **SPREAD:** BUF -9.5 -107 (BKR) | **LEAN** | basis: model | fair BUF -10.0 | edge 0.5 pts | lean holds to -10; at -10.5 view = market; at -11 or worse flip the lean to NE
- **TOTAL:** Under 44 -103 (BKR) | **LEAN** | basis: matchup | fair 43.5 | edge 0.5 pts | lean holds to 43.5; at 43 neutral; at 42.5 or lower flip the lean to Over
- **MONEYLINE / SU:** BUF -438 | **PASS** (fair about -405; shrunk win prob 80.2% vs 81.4% break-even) | SU winner BUF
- **SuperContest:** contest line BUF -9.5 (same as BKR) | candidate: **n** (0.5-pt edge, LEAN only)
- **Pool:** SU BUF · confidence 15 of 16 (top tier; final rank at card stage) · parlay_leg_ok: n for the spread (LEAN), y for BUF ML as a low-price SU anchor only

## Game script

Buffalo comes in on 10 days' rest after a 13-10 Thanksgiving win over KC. New England is on normal rest after a cross-country trip (35-10 at LAC). Josh Allen (BUF) has had a poor November (10/21, 81 yds, 2 INT vs KC). Even so, Buffalo's offense averages 29.6 PPG, and the Patriots' pass defense is missing CB Carlton Davis III. The secondary model rates NE's coverage vulnerability as medium (4.05) with an outside/deep boost for DJ Moore. Tommy DeVito (NE) is making his second start. Expect New England to lean on Rhamondre Stevenson (AFC Offensive Player of the Week after 4 TDs) and short passes to the slot and TE against Buffalo's zone. Buffalo's defense allowed 9, 10, 12 and 6 points in four of its last five games, and opponents converted 23.9% of third downs over the last six. The likely shape is a Buffalo lead built in the second half while the clock runs down, which caps the total. [Source: team dossiers 2026-w13 BUF.md/NE.md; packet news_notes 2026-11-30..12-05; secondary_matchups; article_notes]

## QB / availability

- **NE QB Drake Maye OUT (fractured fibula). Tommy DeVito starts** [Source: patriots.com Friday report 12/04; packet availability 2026-12-05T21:11Z; article_notes]. No qb_operator_notes were in the packet. DeVito's start is confirmed by the official report and PFT.
- **NE Friday report:** OUT: DT Christian Barmore (knee), CB Carlton Davis III (knee), QB Drake Maye. QUESTIONABLE: LB Christian Elliss (foot, LP), T Will Campbell (ankle, LP), G Alijah Vera-Tucker (hamstring, LP), C Jared Wilson (elbow, LP), CB Charles Woods (ankle, LP), WR Romeo Doubs (shoulder, FP; activated from IR Saturday). [Source: patriots.com Week 13 injury report, Fri 12/04/2026]
- **BUF Friday report:** QUESTIONABLE: CB Christian Benford (groin, LP), DL T.J. Sanders (shoulder, LP). James Cook (illness) practiced fully and has no designation. Bernard, Oliver, Chubb and Rousseau sat out for rest only.
- **Scenarios.** If 2 or more of Campbell, Vera-Tucker and Wilson are inactive, NE's line is short-handed against Buffalo's rush: the BUF lean firms and the Under lean holds. If all three play, there's no change. If Benford is out, NE's slot and boundary passing gets a small bump and the BUF edge drops to about 0. Inactives are due **11:55 AM PT Sunday** (90 min before kickoff).

## Market

- AN open (Sun 11/29 ~7 PM PT, after Maye's injury was known): BUF -10.5, total 44.5, ML -600/+449. BKR now (paste 2026-12-06T04:00:54Z, prop board 04:04:13Z, both the same): BUF -9.5 -107 / NE +9.5 -109, o44 -113 / u44 -103, ML -438/+358. Movement: 1 point toward NE on the spread and -0.5 on the total. During the week the line dipped to -8.5 (ESPN quoted -8.5 -113 on 12/04, VSiN -8.5 on 12/03), then rebounded to -9.5 at BKR. BetOnline (04:10Z) has -9 -105 and 44. DK Predictions (reference only) has -8.5, 45.5 and BUF 80%.
- The SuperContest line is BUF -9.5, so there's no gap with BKR.
- BKR team totals: BUF 27.5 (o -101), NE 16.5 (u +103). BKR 1H: BUF -6 -113, 22.
- Splits (context only, S13): 71% of bets and 82% of money on BUF; 79% of bets on the Over. Not used as a reason.

## Quantitative

- Power: BUF SRS 9.16 (#2), net +9.8 PPG; NE SRS 1.54 (#14), net +0.4. Raw SRS gives BUF about -6 at NE, but nearly all of NE's games came with Maye at QB.
- Judgment adjustments vs the -9.5 market (home-positive): **margin_adj -1.0**, made of +0.5 BUF for rest/travel (10 days vs a West Coast return), +0.5 BUF for NE's missing DT and CB plus three questionable OL, and 0 for the QB downgrade (the 11/29 opener already priced it). Allen's November form makes me cap the total at 1.0. **total_adj -1.0**: Buffalo's defense has held recent opponents low, DeVito is limited, and a likely clock-killing second half.
- FTN (weekly, generated 2026-12-06T00:56Z): Allen 8.1 YPA, 3.4% INT, -0.169 EPA/DB under pressure. Cook 4.9 YPC with 13.3% explosive runs. Stevenson 4.1 YPC with 14.3% stuffed.
- Simulator (`margin-simulator.mjs`, selftest PASS, home line +9.5, total 44; the contest line is the same, so one run):

| Run | BUF cover | NE cover | Over | Under | NE win (ex-tie) | mean margin / total |
|---|---|---|---|---|---|---|
| Baseline | 50.0% | 50.0% | 50.0% | 50.0% | 20.4% | BUF -10.6 / 44.0 |
| Adj (-1.0 / -1.0) | 52.9% | 47.1% | 46.9% | 53.1% | 18.5% | BUF -11.6 / 43.0 |

Shrunk halfway to no-vig: BUF cover 51.3% (raw 52.9%, no-vig 49.8%). Under 51.0% (raw 53.1%, no-vig 48.9%). BUF win 80.2% (raw 81.5%, no-vig 78.9%).

## Expert / podcast / article agreement

- Spreads are context only (S6), listed for information. **For BUF:** BettingPros hosts BUF -9.5 (best bet), Kendra Middleton (Action Network) BUF -10.5, VSiN BUF -8.5 (12/03), ESPN BUF -8.5 (12/04), PFT predicted score BUF 34-20. **For NE:** Ross Tucker NE +9.5, Matt Youmans (VSiN) NE +8.5 best bet (12/05). Some analysts took -8.5 before the move back to -9.5, so those picks are now 1 point worse.
- Totals are flag-only: Seth Wilcox (BettingPros) Over 43 best bet, Andrew Erickson Over 43.5, and PFT's 54 implied total all lean Over against my Under lean. This flags the total as contested. It doesn't move the pick.
- Prior-week items in article_selections (Patriots -3/-2.5 vs LAC, Stevenson vs LAC) were dropped.

## Counter-case

- **Spread (NE +9.5):** Allen's November slump is real (14 TD / 11 INT on the season). NE beat BUF 29-26 in Buffalo in Week 4. Mike Vrabel's record as an underdog of 3+ points is strong, and NE just beat LAC by 25 with DeVito. Benford is questionable. A 9.5-point line lets a late NE score cover. Buffalo's defense can win games while the offense stalls, as the 13-10 win over KC showed.
- **Total (Over 44):** Buffalo scores 29.6 PPG, NE's pass defense is worse since Week 4 and missing Davis, and Doubs returns. NE scored 35 last week. Blowout favorites can push a total over 44 on their own (27.5 + 16.5). Expert totals lean Over.
- **ML pass:** -438 is close to fair. A NE upset would need turnovers, and Allen has thrown 11 INTs.

## Ambiguity / missing data

- missing_inputs[] is empty. The AN primer shows total_open 49.5 and current spread 8.5, but the AN opener file says 44.5 and 10.5. I used the opener file and flagged the primer as a likely look-ahead value or a different book.
- secondary_matchups coverage notes name former coaches (Mayo, McDermott). Those coach names are ignored; Vrabel and Brady per the dossiers.
- The availability feed carries misattributed text ("Sanders ... against the Bills"). The official Friday report was used instead.
- Connor McGovern (BUF) is withheld from projected starters pending confirmation. Roster has 6 UNVERIFIED entries league-wide; none affects a sides pick.
- The dossier's FTN team tables are stale (through W10). I used the weekly FTN file (12-06).

## Pre-kickoff delta checklist

1. Inactives, 11:55 AM PT: NE OL (Campbell, Vera-Tucker, Wilson). If 2 or more are out, BUF firms (consider -10). Benford out cuts the BUF edge to about 0.
2. BKR spread at -8.5: the BUF lean improves (edge about 1.0, still LEAN). At -10.5, no edge. At -11, flip the lean to NE.
3. Total at 45 or higher: the Under lean firms. At 42.5 or lower, flip the lean to Over.
4. Wind: gusts of 29.5 km/h in the forecast. If sustained wind reaches 15 km/h or more, re-check whether the Under qualifies as a PLAY.
5. Any surprise NE QB change (e.g., Maye activated, which is very unlikely): re-run everything.

## Gate notes

- missing_inputs: none.
- roster_vet: PASS, 7.8 h old. No props in this pass.
- Kickoff not yet passed (forward pick).
- Final injury designations came from patriots.com (Friday 12/04 report, both teams). WebFetch hit a usage limit, so the page was retrieved via Firecrawl scrape.
- No qb_operator_notes. DeVito's start is confirmed by the official report and news.
- Under PLAY trigger: wind 10 km/h sustained (below 15). The named QB downgrade (Maye) was already priced in the 11/29 opener, so it isn't counted as new information. Total stays LEAN.
