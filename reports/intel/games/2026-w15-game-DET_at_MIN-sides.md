# DET @ MIN — Week 15 game synthesis, pass `sides`

As of Fri 2026-12-18 ~6:20 PM PT · Kickoff Sun 12/20 5:20 PM PT (SNF, U.S. Bank Stadium, dome) · packet built 2026-12-19T02:13:36Z · roster_vet PASS (roster 1.9 h old at build) · inactives due ~3:50 PM PT Sun.

## Recommendation box

- **SPREAD:** DET +4.5 -108 (BKR) | **LEAN** | basis: model | fair MIN -3.25 | edge 1.25 pts | becomes a PLAY at DET +5.5 or better; still a LEAN at +4 / +3.5 (thin at +3.5, because a 3-point margin lands 14.7% of the time) [Source: data/generated/props/bookmaker-live-2026-12-18-lions-at-vikings.json, capturedAt 2026-12-19T02:09:00Z; reports/intel/w15-model/fair-lines-w15-fri2.json 02:13Z]
- **TOTAL:** Under 45 -114 (BKR) | **LEAN** | basis: matchup | fair 44.5 | edge 0.5 pt | no PLAY path (dome, no QB downgrade). At -114 the price is above our shrunk probability. Best at u45.5, or u45 at -110 or better.
- **MONEYLINE/SU:** **PASS** (DET +182 / MIN -201). Shrunk DET win is 37.2% vs 35.5% break-even, +1.7 pp, too thin. Fair DET about +169.
- **SuperContest:** DET +4.5 at the contest line MIN -4.5 (same as BKR). Candidate = **yes, secondary** (lean-grade edge 1.25).
- **Pool:** SU **MIN**, confidence **5/16** (shrunk MIN win 62.8%).

## Game script

Minnesota's defense is the problem for Detroit this week. It ranks #2 in EPA/play, generates pressure on 37.0% of dropbacks, blitzes on 66.9% and has a 10.7% sack rate [FTN context 2026-12-17, team-defense/pass-rush]. It now faces a Detroit line missing three or four starters. Detroit's passing is elite when clean (EPA/DB +0.432) and poor under pressure (-0.433) [FTN team-offense/pass-protection]. Expect Detroit to lean on Jahmyr Gibbs and quick game early, with fewer explosives than its 28.8 PPG season. Minnesota's offense is #27 in EPA/play (-0.087) and scores 19.5 PPG. Its games average a league-low 35.0 combined points [article_notes, Sharp worksheet 12/17]. The likeliest script is a grinding one-score game decided late. The market's team totals agree: MIN 24.5, DET 19.5 [BKR team_total rows 02:09Z]. Most of the distribution sits at a margin of 3 to 4, which is why the +4.5 hook matters.

## QB / availability

- QBs: Jared Goff (DET) and Kirk Cousins (MIN), no designations [dossiers 2026-w15; scratch/w15-qb-confirmations-1218.md "all others = normal starters"]. The fair-lines file carries MIN +0.5 for "Cousins starts".
- **Official Friday report** (vikings.com, 12/18 1:10 PM) ([source](https://www.vikings.com/news/lions-injury-report-week-15-2026-nfl-season)):
  - DET Out: OL Devin Cochran, RT Blake Miller, DL Tyler Lacy, RB Sione Vaki, RB Isiah Pacheco (ankle), S Thomas Harper, OL Gio Manu.
  - DET Questionable: CB Ennis Rakestraw Jr., WR DeAndre Carter.
  - DET no designation: Gibbs (LP all week) and C Seth McLaughlin (FP Friday).
  - MIN Questionable: TE T.J. Hockenson (chest/illness; DNP/LP/LP). Myles Price and Isaiah Rodgers have no designation.
- DET also: S Chuck Clark is suspended (upheld 12/16) [news_notes ESPN]; Penei Sewell is on IR [DET dossier]; C Cade Mays is out per the Sharp worksheet (not on the Friday report, presumably IR; unverified). Backups Larry Borom, Kelvin Beachum and Chris Hubbard are in line at tackle [article_notes].
- **If Gibbs is a surprise inactive:** DET -1.0, fair MIN -3.75, edge 0.75, still a DET LEAN, total lean firms. **If Hockenson is out:** MIN -0.5, fair MIN -3.0, edge 1.5.

## Market

- AN open (Sun 12/13 5 PM PT): MIN -3 (-110), total 46.5, ML DET +138 / MIN -163.
- BKR now: MIN -4.5 -108, o/u 45 (-102/-114), ML -201/+182, 1H MIN -3 +102 / 22.5.
- Movement: 1.5 points toward MIN, total down 1.5, DET ML +138 to +182. Most of the move followed Miller's injury (Mon 12/14).
- SC line MIN -4.5 (captured 12/17 23:31Z): 0-point gap to BKR. DK is MIN -4.5 / 44.5 [fair-lines market 01:50Z].
- Splits (AN, 12/17 05:19Z): DET 76% of bets / 78% of money on the spread, Over 64% / 57%. The line moved against the betting side, which is **context only (S6/S13), not a reason**.

## Quantitative

- Power: SRS MIN 5.31 (#8) vs DET 5.02 (#9). Net PPG DET 6.1 vs MIN 4.1. Pythag even (.637/.635). Market win totals MIN 13.03 vs DET 12.37 [power_ratings, prediction_markets].
- Efficiency: DET off EPA #4 / def #23. MIN off #27 / def #2 [dossiers, nflverse thru W14].
- Fair-lines script (fri2): components SRS +0.29 MIN, DVOA -4.04, YPP -5.96, HFA +1.5, adj MIN +0.5 / DET -1.0 (Sewell, Cochran, Miller). That gives a model line of MIN -0.3, fair MIN -2.4 and a 2.1 edge to DET. Fair total 43.6, not used as a reason.
- **My adjustments** to the model view (home-positive), with a combined view of MIN -2.0:
  - **+1.0 MIN:** offensive line against this blitz. C Mays is out on top of the -1.0 already carried, and Detroit plays three backups against 37% pressure. Detroit's EPA/DB swing under pressure is extreme.
  - **+0.5 MIN:** rest. MIN played TNF W14, so it has 10 days vs DET's 7.
  - **+0.25 MIN:** Detroit's thinned secondary (Clark, Harper, Maddox IR, Rakestraw Q).
  - Gibbs back: 0, since the model already dropped the Gibbs penalty.
- **Fair spread MIN -3.25** (halfway between -4.5 and -2.0), edge **1.25 to DET**, under the 2.0 PLAY bar.
- Fair total 44.5: view 44, with DET scoring suppressed partly offset by DET's secondary and Gibbs.

| Sim run (`margin-simulator.mjs`) | DET cover | MIN cover | Over (ex-push) | Under (ex-push) | MIN win (ex-tie) |
|---|---|---|---|---|---|
| Baseline -4.5 / 45 | 50.0% | 50.0% | 50.0% | 50.0% | 65.2% |
| Adjusted: margin -2.0 (raw view -2.5, soft-capped), total -1.0 | **55.3%** | 44.7% | 46.9% | **53.1%** | 60.2% |
| Fair-line version: margin -1.25, total -0.5 | 53.4% | 46.6% | 48.4% | 51.6% | 62.1% |

Probabilities shrunk halfway to the no-vig price:

| Market | Raw | No-vig | Stated (shrunk) | Break-even |
|---|---|---|---|---|
| DET +4.5 | 55.3% | 50.0% | **52.7%** | 51.9% at -108 |
| Under 45 | 53.1% | 51.3% | **52.2%** | 53.3% at -114 |
| DET ML | 39.8% | 34.7% | **37.2%** | 35.5% at +182 |

The SuperContest run is identical, because the contest line is also -4.5. The 2-point fair-edge backtest (W3-10, 24-16) is unproven, and this edge is model-led.

## Expert / podcast / article agreement

All of these are context_only (S6). The podcast and YouTube picks files are still pending Andy's review, so they are treated as unapproved.

- **MIN side:** Sharp or Square (Simon; Discord group at -4.5; MIN ML in a favorites round robin), The Action Network "The Favorites" (MIN -3.5), BettingPros primer (MIN -4.5 -105), Zachary Cohen/VSiN (MIN -4.5), ESPN early (MIN -3.5), PFT (MIN 31-21).
- **DET side:** Steve Makinen/VSiN (DET +4.5 best bet), Dave Tuley/VSiN (DET +4.5), Wes Reynolds/VSiN (DET teaser to +10.5), BettingPros early (DET +3.5, now 1 point worse), Ross Tucker (DET +3.5, then "regret it" over the injury report).
- The fair-lines expert vote is 3-3 (dissent flag).
- **Totals (flag only):** Andrew Erickson (BettingPros) and VSiN Reynolds Under 45.5, priced at 45.5 vs BKR 45 now. No Over voices for this game.
- **AN primer trends (context):** Goff 9-2 ATS vs MIN with Campbell; Goff 5-2 SU/ATS vs this blitz scheme; Campbell/Goff as +3.5-or-more dogs 18-7 ATS, but 1-5 SU/ATS in their last six as underdogs; MIN 17-5 1H Under at home; Lions games with O/U ≤ 46 4-0 Under.

## Counter-case

- **Spread (MIN -4.5 right):** Detroit's line is the worst it has been all year, against the league's most aggressive pressure defense with extra prep time. Sacks and turnovers can turn a 3-point game into a 10-point one (PFT's 31-21 script). Minnesota is 8-0 SU as a favorite, and the market moved 1.5 points against 78% of the money.
- **Total (Over right):** Detroit's secondary is depleted. Gibbs returns. Detroit games average 51.5 points. Pressure-driven turnovers produce short fields, and Myles Price (NFL's top returner) is back.
- **ML (DET right):** if Goff beats the blitz as he has (5-2), DET +182 is under fair. We are not playing it because the shrunk edge is under 2 pp.

## Ambiguity / missing data

- Cade Mays' status comes from one article note, not the Friday report.
- The packet's youtube_picks_approved field conflicts with the operator note "pending review"; treated as unapproved.
- Splits are from 12/17 05:19Z (stale; context only).
- `secondary_matchups` names "Aaron Glenn" as DET coverage caller; this is a stale coach name and was ignored (rule 7).
- Dossier FTN tables are thru W12/W13; the W14 context file (12/17) was used for the pressure splits.

## Pre-kickoff delta checklist

- **Gibbs inactive (3:50 PM PT Sun):** spread stays a DET LEAN at reduced edge; total lean firms.
- **Hockenson out:** DET lean edge rises to 1.5.
- **DET +5.5 appears:** upgrade to **PLAY**. **DET +3.5 or worse:** marginal LEAN, avoid in the SC if alternatives exist.
- **Total:** u45.5 or u45 at -110 improves the lean. 46+ makes it close to a standalone look, but still a LEAN by rule.
- **OL:** a fourth DET OL scratch (McLaughlin back) means re-shading toward MIN (edge to about 0.75).

## Gate notes

1. missing_inputs: none.
2. Roster vet PASS (1.9 h). Players named here come from the packet, dossiers and the official report.
3. Kickoff not passed.
4. QBs confirmed via dossier and operator note. `an_primer` home_qb_backup=true refers to Cousins as the promoted starter; no change.
5. Friday designations: one web search plus the official report on vikings.com.
6. availability/latest.json quirks: Manu tagged OUT alongside return-to-practice text; Pacheco listed "concussion" in one blurb vs ankle on the official report.
7. BKR total 45 vs DK 44.5 in the fair-lines market; priced on BKR (02:02Z raw, 02:09Z board; identical).
