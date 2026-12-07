# CAR @ MIN: Week 13 game synthesis, pass `sides`
As of Sat 2026-12-05 20:54 PT · Kickoff Sun 12/06 13:25 PT (21:25 UTC), U.S. Bank Stadium (dome) · packet built 2026-12-06T04:29:56Z · roster_vet PASS (roster 2026-12-05T20:43Z, 7.8h; 6 UNVERIFIED, 1 INFO)

## Recommendation box
- **SPREAD:** CAR +7 -109 (BKR) | **LEAN** | basis: model | fair MIN -6.25 | edge 0.75 pts | becomes a PLAY only at CAR +8.5 or better. Keep the LEAN at +6.5 too, but it is close to a coin flip there.
- **TOTAL:** Under 45 -108 (BKR) | **LEAN** | basis: matchup | fair 43.75 | edge 1.25 pts | no PLAY trigger (dome, no wind, no named QB downgrade). Keep the lean to 44; neutral at 43.5 or lower.
- **MONEYLINE/SU:** PASS (MIN -294 / CAR +249). Model has MIN at 68.4% raw / 70.3% shrunk vs 72.3% no-vig; CAR +249 is a 1-point overlay, too thin to bet.
- **SuperContest:** CAR +6.5 is a lean only (edge 0.5 pts vs contest line), so `supercontest_candidate = n`. Use it only as a filler.
- **Pool (SU / confidence):** MIN straight up · confidence 11 of 16.

## Game script
Minnesota is a defense-first team. It scores 19.5 PPG and allows 15.9 [Source: data/generated/team-dossiers/2026-w13/MIN.md, ESPN log through W12]. Its offense ranks #28 in EPA/play (-0.109) and its defense ranks #3 (-0.106). Carolina is the opposite: it scores 26.5 and allows 26.3, with offense #11 (+0.042) and defense #18 [Source: CAR.md]. The likely script is a grind-it-out Vikings game. The blitz-heavy MIN front (SK% 11.3%, pressure 38.9% [Source: MIN.md FTN team-defense/pass-rush]) tests a CAR line with both tackles questionable. Carolina has to run Chuba Hubbard (aYDOE +0.638, YDOE +136 [Source: FTN context 2026-12-06T00:56Z]) to stay ahead of the chains. Carolina is 5-0 when leading or tied at the half and 1-5 when trailing [Source: packet article_notes, Sharp Worksheet (Hribar)]. A slow MIN start keeps the dog live. If MIN gets up two scores, Bryce Young's pressured EPA/DB of -0.427 makes a comeback unlikely. The modal outcome is MIN by 4-7 in a low-40s game.

## QB / availability
- **MIN QB:** Kirk Cousins started and won 28-14 over ATL in W12. Kyler Murray "didn't play," returned from a hamstring injury, and has said he understands the decision to bring Cousins back [Source: packet availability, ESPN 2026-12-03]. Neither QB is on the final report. The AN primer lists Cousins as home QB with a backup flag. The Sharp Worksheet treats Cousins as the starter. **Working case: Cousins starts.** If Murray starts instead, his FTN line is EPA/DB -0.048 and sacks 8.1% vs Cousins at +0.075 and 3.7%. That is a mild downgrade: shade the MIN margin down about 0.5 and keep both leans. I would not count it as a named QB downgrade that turns the Under into a PLAY.
- **MIN final report (Fri):** LB Blake Cashman OUT (back) and CB Isaiah Rodgers OUT (thigh). WR Jordan Addison (thumb), WR/KR Myles Price (groin) and LT Christian Darrisaw (shoulder) are QUESTIONABLE [Source: vikings.com final injury report via Firecrawl summary, cached 2026-12-05T23:12Z; packet availability]. S Jamal Adams is on IR.
- **CAR (Fri):** OT Rasheed Walker (groin), OT Monroe Freeling (knee), LB Bobby Okereke (foot) and TE Feleipe Franks are QUESTIONABLE. RB Jonathon Brooks was activated from IR and WR Xavier Legette went on IR. TEs Tommy Tremble and Darren Waller have no designation [Source: packet availability ESPN 2026-12-02..05]. CB Jaycee Horn is on IR [Source: secondary_matchups].
- Inactives come out at **11:55 AM PT** (90 minutes before kickoff).

## Market
- AN open MIN -6 / 43.5 (Sun 11/29). BKR now MIN -7 -107 / CAR +7 -109, o/u 45 -108/-108, ML -294/+249 [Source: bookmaker-gamelines-2026-12-05-week13.raw.txt 04:00:54Z, confirmed by the BKR board 2026-12-06T04:04:34Z]. That is **1 point of movement toward MIN through the 7** and **1.5 points of movement toward the Over** (AN primer shows the total opening at 41.5).
- SuperContest line is MIN -6.5 (captured 12/03), so BKR is 0.5 pts worse for CAR backers than the contest.
- BetOnline: CAR +7 -105 (best dog price) and 44.5 [Source: betonline-live 04:10Z]. BKR team totals are CAR 18.5 and MIN 26.5. DK Predictions (reference only) shows MIN -6.5 54% and 45.5 Under 53%.
- Splits (context only, S13): spread bets 58% / money 57% on MIN, ML bets 94% on MIN, Over 67%. No sharp flag. Not a reason for any pick.

## Quantitative
- Power: MIN SRS +4.82 (#9) vs CAR -0.36 (#17). That gap of 5.2 plus about 1.5 for home field gives MIN -6.7 [Source: packet power_ratings]. Prediction markets give CAR 81% to win the division and MIN 94% to make the playoffs, both coherent [Source: packet prediction_markets].
- Secondary: CAR offense vs MIN rates "medium" (sev 4.8; Adams, Rodgers and Smith flagged). MIN offense vs CAR rates "high" (sev 6.08; Horn and Evans out). Both are manual_review / stale-W12 keyed and not a pick input.
- My adjustments vs BKR: **margin -1.5** (home-positive), for these reasons: (1) the MIN offense (#28 EPA) has topped 23 points only twice in 11 games; (2) Cashman and Rodgers are out, which thins the MIN back seven; (3) the power rating is already only -6.7. They are partly offset by Carolina's short week (MNF Monday, then a second straight road game) and its OL questionables. **Total -2.5**, for these reasons: MIN games are 9-2 to the Under [Source: Sharp Worksheet], MIN plays at a slow, defense-led pace, and the total has moved 1.5-3.5 points up from open with no injury reason.

| Run | MIN cover / CAR cover (excl push) | Push | Over / Under (excl push) | MIN win |
|---|---|---|---|---|
| BKR -7 / 45 baseline | 50.0 / 50.0 | 5.6% | 50.0 / 50.0 | 71.9% |
| BKR -7 / 45, adj -1.5 / -2.5 | 45.6 / **54.4** | 5.6% | 42.2 / **57.8** | 68.4% |
| SC -6.5, adj -1.0 | 47.3 / **52.7** | 0 | (n/a) | 67.2% |

Stated probabilities, shrunk halfway to no-vig: **CAR +7 52.3%** (raw 54.4, no-vig 50.2) · **Under 45 53.9%** (raw 57.8, no-vig 50.0) · MIN ML 70.3% (raw 68.4, no-vig 72.3). The edges are model-only. W3-10 2+ edges went 24-16, which is not proven, and fair-total edges are not a reason under the 11-23 backtest.

## Expert / podcast / article agreement (all spread/ML picks context_only under S6)
- **CAR +7:** Wes Reynolds and Dave Tuley (VSiN; Tuley best bet, notes CAR is the 67/33 ATS-contest side), Andrew Erickson (BettingPros), Evan Abrams (Action Network), Lock & Cash, and Simon Hunter (Sharp or Square; +7.5 and a small CAR ML).
- **MIN:** Steve Fezzik (Ross Tucker show) at MIN -6.5, PFT predicting MIN 24-16, ESPN early bet at MIN -5.5 (the line has since moved 1.5 against it), and Todd Wishnev with a MIN teaser leg.
- **Totals (flag_only):** PFT's 24-16 implies 40. A "MIN Under 42.5" BettingPros item was dropped as a probable W12 ATL@MIN piece.
- Primer trends (context): O'Connell is 8-1 ATS in December, MIN is 7-0 to the Under off a win, and Torbert home teams are 64-91-1 ATS.
- Dropped prior-week items: TB/CAR MNF picks (Stuckey, Janvrin, Servodidio) and ATL@MIN Lanfranca.

## Counter-case
- **Spread (against CAR +7):** MIN is 4-0 SU as a home favorite. The MIN pressure (11.3% sack rate) meets a CAR line with both tackles questionable, and Young collapses under pressure. A strong MIN turnover margin (+9; 43-6 SU when not losing the TO battle under KOC) turns 7 into 10+. Hubbard handled 25 carries on Monday and is now on a short week.
- **Total (against Under 45):** CAR games average 52.8 combined points. MIN is down Cashman and Rodgers, and CAR has scored 32+ in three of its last five. The dome removes any weather help, and games with totals of 47+ are trending Over league-wide.
- **SU MIN:** Carolina is 5-0 when leading or tied at the half, and the MIN offense ranks #28.

## Ambiguity / missing data
- MIN starting QB is not confirmed by an official source (Cousins assumed). The vikings.com page was read only through a Firecrawl summary because WebFetch was blocked. The page lists no QB injury.
- The packet's `missing_inputs[]` is empty, but `expert_picks_pull` is empty and the Kalshi file is from W10 (0 rows for this game). The dossier availability section is marked missing (roster_gate not_run), so the packet availability feed was used instead.

## Pre-kickoff delta checklist
1. **11:55 AM PT inactives.** If Murray starts, keep both leans. If both Walker and Freeling are out, cut the CAR lean to a minimal lean. If Darrisaw and Addison are both out, the Under and CAR leans strengthen.
2. **Spread.** CAR +7.5 or +8 means the lean strengthens. At +8.5, re-run the sim; it may become a PLAY. At +6.5, the lean holds but is near 50/50.
3. **Total.** At 46 or higher, the Under lean strengthens. At 43.5 or lower, it is neutral; take the lean only at 44 or higher.
4. **ML.** Look at CAR only at +270 or higher. Otherwise PASS.

## Gate notes
- roster_vet PASS (7.8h). 6 UNVERIFIED players are not relevant to the sides.
- Packet `missing_inputs[]` is empty, so no market is capped.
- WebFetch hit a usage limit. The final injury report came from a Firecrawl summary of vikings.com, so detailed CAR designations rely on the packet's ESPN feed.
- `qb_operator_notes` is empty, so the MIN QB is inferred from W12 start, primer and worksheet.
- Secondary matchups are manual_review and stale-W12 keyed. The dossier coaching data is historical_context_only.
- Not kicked off at run time, so the forward pick stands.
