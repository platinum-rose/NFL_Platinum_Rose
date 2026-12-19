# NE @ KC — Week 15 game synthesis, pass: sides

As of Fri 2026-12-18 ~6:20 PM PT · Kickoff Mon 12/21 5:15 PM PT (MNF, GEHA Field at Arrowhead, open air) · packet built 2026-12-19T02:13:36Z · roster_vet **PASS** (roster age 1.9 h at build) · Friday gate GREEN

## Recommendation box

- **SPREAD: KC -11 -103 (BKR) | LEAN | basis: model | fair KC -12.5 | edge 1.5 pts | play-to: LEAN at any price while DeVito starts. Becomes a PLAY if Behren Morton is named the starter and KC is still -11.5 or shorter (Morton fair is KC -13.75).**
- **TOTAL: Under 37 -104 (BKR) | PLAY (rule S22: forecast wind 27–38 km/h) | basis: news (weather) | wind-adjusted fair 36.0 | edge 1.0 pt | play-to: PLAY at 37 up to -110. LEAN at 36.5 or lower, or if Monday's forecast falls below 24 km/h sustained wind.**
- **MONEYLINE/SU: PASS on KC -647 (no edge: 83.5% shrunk vs 86.6% implied) | SU winner KC**
- **SuperContest: KC -10.5 = candidate (Y)** · edge 2.0 pts vs the contest line · sim cover 55.8% raw, 52.9% shrunk
- **Pool: SU KC · confidence 15/16** (second-shortest ML on the slate, behind GB -1006)

## Game script

The likely game is KC 24, NE 12 to 13. With sustained wind near 20 mph, Kansas City should lean on Kenneth Walker III and the short passing game: Rashee Rice, Travis Kelce and Josh Downs against a man-heavy NE secondary. The deep shots to Xavier Worthy that the wind takes away are the part of KC's offense that suffers most. NE's offense has scored 1.70 points per drive over its last four games (27th) and turns it over on 15.9% of drives. KC allows a league-low 1.23 points per drive at home and a touchdown on just 13.3% of opponent possessions [Source: packet article_notes market_sentiment]. Steve Spagnuolo's blitz-heavy match-zone [Source: packet secondary_matchups] faces an NE offensive line with Will Campbell, Morgan Moses and Matt Pryor limited and Caleb Lomu DNP [Source: nfl.com/injuries, Fri 12/18 practice report]. That points to sacks, short fields and a KC margin built on field position more than on explosive plays.

## QB / availability

- **NE:** Drake Maye is OUT (fractured fibula). Vrabel said 12/14 he is "a ways away." He was DNP Friday and travels only as a sideline presence [Source: packet news_notes Rotowire 12/14, PFT/ESPN 12/16; nfl.com Fri report]. **Tommy DeVito is QUESTIONABLE (chest/ribs), limited Thu and Fri.** Backup is **Behren Morton**, a 7th-round rookie whose only 2026 snaps were kneeldowns [Source: qb_operator_notes, Andy-confirmed; nbcsportsboston.com 12/13]. DeVito's three starts: W12 35-10 @LAC, W13 26-24 vs BUF, W14 9-10 vs MIN (he was hurt in that game) [Source: NE dossier game log].
  - *If DeVito plays (base case):* KC fair -12.5, LEAN KC.
  - *If DeVito is out and Morton starts:* I take a further 2.5 points off NE. Model KC -16.5, fair -13.75, edge 2.75 → **PLAY KC to -11.5**. That also adds weight to the Under (total adj -1.75).
  - Rhamondre Stevenson (knee) and DeMario Douglas (ankle) were limited. TreVeyon Henderson was designated to return from IR and was limited [Source: nfl.com Fri report; Rotowire 12/15].
- **KC:** Patrick Mahomes (hamstring) was a full participant with no designation [Source: qb_operator_notes; nfl.com Fri]. Expect limited scrambling [Source: packet article_notes injury_or_health]. Jaydn Ott (illness) was DNP. **L'Jarius Sneed is listed as a FULL participant on the nfl.com Friday report, while the packet still carries him as IR.** If he is activated, that is roughly +0.5 for KC. KC carries both Harrison Butker and Justin Tucker [Source: availability 12/16], and kicking matters in this wind.
- **Timing:** For a Monday game, the official game-status designations come with Saturday 12/19's report. The Friday nfl.com report shows practice status only. Inactives come out at **3:45 PM PT Mon 12/21**.

## Market

| | AN open (Sun 12/13 5:00 PM PT) | BKR now (6:02 PM PT paste / 6:09 PM PT board, identical) | Move |
|---|---|---|---|
| Spread | KC -10.5 (-111) | KC -11 -103 / NE +11 -113 | 0.5 toward KC |
| Total | 39.0 | 37 (o -112 / u -104) | -2.0 |
| ML | KC -600 / NE +425 | KC -647 / NE +502 | toward KC |

- The AN primer also shows a "total_open 45.5", most likely the pre-injury lookahead (no timestamp; see Ambiguity).
- **Contest line KC -10.5** [Source: data/supercontest/week-15-lines.json, 12/17 3:31 PM PT]. That is 0.5 points better for KC than BKR.
- BKR derivatives: 1H KC -6.5 -113, 1H total 18.5. Team totals: KC 24.5 (u -124), NE 13.5 (u -119) [Source: bookmaker-live-2026-12-18-patriots-at-chiefs.json 02:09:21Z].
- No-vig: KC spread 48.9%, Under 49.1%, KC ML 83.9%.
- Splits are context only (S13) and not a reason: AN 12/17 shows 82% of bets / 73% of money on the Over and 52/55 on KC spread. The primer shows 63% of spread bets on NE. No sharp flag is used.

## Quantitative

- **Power ratings:** KC SRS 6.83 (#6), net PPG +7.8, model rank #5. NE SRS 2.71 (#12), model rank #14. The SRS includes three DeVito games [Source: team-power-ratings-2026.json].
- **FTN (12/17, context only):** KC off EPA/play 0.110 vs NE def 0.010. NE off -0.003 vs KC def -0.099. Plays per game: KC 61.9, NE 60.6. There are no DeVito or Morton QB rows.
- **Fair-lines fri2:** model KC -14.0 (NE carries -4.5 for Maye out), base total 40.0, fair total 38.8 (Over, which is not a reason under S22). Its Mahomes-OUT scenario is stale.
- **Secondary matchups:** NE runs man-heavy coverage, and slot and alpha WR boosts favor Rice and Downs. KC's coverage absences (Sneed, Melvin Smith Jr.) carry an alpha/boundary-WR boost for NE, but Sneed may now be back.

**Simulator** (`margin-simulator.mjs`, self-test PASS; cover and Under figures exclude pushes)

| Run | Line / total | margin-adj / total-adj | KC cover | Under | KC win |
|---|---|---|---|---|---|
| Baseline | -11 / 37 | 0 / 0 | 50.0% | 50.0% | 80.4% |
| DeVito view | -11 / 37 | +1.5 / -1.0 | **54.5%** (shrunk 51.7%) | **53.1%** (shrunk 51.1%) | 83.2% |
| SuperContest | -10.5 / 37 | +2.0 / -1.0 | **55.8%** (shrunk 52.9%) | 53.1% | 84.0% |
| Morton view | -11 / 37 | +2.75 / -1.75 | 58.2% (shrunk 53.5%) | 55.4% (shrunk 52.3%) | 85.3% |

Reasons for the adjustments:
- **Margin +1.5:** fair -12.5 is halfway between BKR -11 and the model's -14.0.
- **Total -1.0:** wind takes about 3–3.5 points off the model's 40, and I add a small Morton-risk weight. The result is a 36.0 view against 37.

**Weather, verified:** I pulled Open-Meteo myself at ~6:30 PM PT 12/18 (the device curl was blocked, so this came through a web fetch). Arrowhead at 01Z 12/22: best_match/GFS 37.7 km/h sustained, gusts 71 km/h. ECMWF 27.4 km/h, gusts 55. S wind (~187°), 57°F, 0% precipitation. That matches the packet's 37.7/73.4. Both models clear the 15 km/h Under gate by a wide margin. This is a forecast three days out.

## Expert / podcast / article agreement

All side picks are context only (S6). They are listed here and do not count.
- **KC side:** Andrew Erickson (BettingPros primer) KC -10.5; Wes Reynolds (VSiN) KC -10.5; PFT predicts 24-10 KC; Simon Hunter (Sharp or Square) KC -10.5. Hunter's pick is in the YouTube file, which is unapproved, and his rationale says DeVito has an "injured hand," which conflicts with the chest/ribs listing.
- **NE side:** Dave Tuley (VSiN) NE +10.5 best bet; Steve Fezzik (Ross Tucker show, unapproved) NE +10.5, a 4Q NE +2.5 leg, and a KC -0.5 teaser leg (not comparable to the full-game number).
- **Totals:** no in-week expert total. The VSiN "Over 39.5" item is Vikings-Patriots (W14) and was dropped.
- All analyst leads were priced at -10.5. BKR has since moved 0.5 toward KC.

## Counter-case

- **KC -11:**
  - NE went 2-1 with DeVito, including a win over BUF, and is 4-0 in its division.
  - In a wind-suppressed game with a 37 total, 11 points is a huge share of the scoring, which helps the dog.
  - Mahomes cannot scramble freely.
  - Kicker uncertainty in high wind (Butker was a healthy scratch for two weeks; Tucker was just signed).
  - AN trends (context only): KC is 3-9 ATS as a 7+ favorite after allowing 30+, and Mahomes has 38 career "win but no cover" games.
- **Under 37:**
  - KC is 5-0 at home, averaging 31.0 points, with game totals of 41, 63, 28, 47 and 41.
  - NE turnovers create short fields and possible defensive scores, so a 31-10 KC blowout beats this number.
  - It is 57°F, not cold. The ECMWF wind is lower, and the forecast can weaken.
  - My shrunk Under probability (51.1%) only just clears the -104 break-even (51.0%). The PLAY rests on the wind gate, not on a fat edge.
- **ML PASS:** an upset needs KC turnovers in the wind plus an NE defense game. About 17% is fair, and +502 implies 16.6%, so there is no value on either side.

## Ambiguity / missing data

- `missing_inputs` is empty.
- The packet's projected starters list "Drake Maye QB" as known. That is wrong: he is OUT, and I overrode it with the operator notes.
- The availability feed lists Maye as QUESTIONABLE, a known misclassification.
- Sneed's status (IR vs full practice) is unresolved.
- The AN primer's total_open of 45.5 has no timestamp.
- FTN has no QB rows for DeVito or Morton, so the Morton -2.5 is my judgment.
- The fair-lines availability input label is dated 12/02, although the NE adjustment is from 12/15.

## Pre-kickoff delta checklist

1. **Sat 12/19 final report:** if DeVito is Out or Doubtful (Morton starts), the spread becomes a PLAY to -11.5 and the Under holds. If KC is already -12 or longer, the spread stays a LEAN.
2. If DeVito carries no designation, nothing changes (LEAN KC, Under PLAY).
3. **Monday-morning forecast:** sustained wind of 24 km/h or more keeps the Under a PLAY. Below 15 km/h drops it to a LEAN.
4. If the total moves to 36.5 or lower, the Under becomes a LEAN.
5. If Sneed is activated, add about +0.5 KC. If any Mahomes limitation is reported, the KC LEAN weakens. Mahomes OUT moves fair to about -9.2, which flips the side to an NE LEAN.
6. Inactives at 3:45 PM PT Monday: Stevenson, Henderson, Douglas, and the NE OL (Campbell, Moses, Pryor).

## Gate notes

- Roster check PASS. Kickoff has not passed. Nothing is missing from the packet.
- The Friday nfl.com report is a practice report only. The Monday game's designations come Saturday.
- The YouTube and publisher podcast files are pending Andy's review. Following the coordinator's note, I treated them as unapproved context, even though the packet field is labeled "approved."
- The NE secondary-matchup note names a stale coach (Jerod Mayo). I ignored it; the HC is Mike Vrabel per the dossier.
- The KC dossier lists Mahomes as Q (12/15). That is superseded by full practice.
- A garbled Tuley selection ("+4.5 it)") was dropped.
