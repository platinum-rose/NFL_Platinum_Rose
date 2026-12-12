# Week 11 post-mortem (settled Tue 2026-11-24, Claude)

Sources: `reports/bets/season-recap/work/w11/scorecard_w11.md`, `rules_w11.md`, `crosscheck_w11.md` (1 adjudication: Bonitto 0.5 sack = WON), `reports/analysis/season/claude/out/week-11-teams-summary.md` (lines = ESPN/DK near-close), nflverse PBP through W11 incl. MNF.

## Money
- **Cash (week-tagged 11):** 33 cash tickets, 1 won (Nico Collins ATD single, TNF). Staked $434.61, returned $20.01, **net −$414.60**. Legs hit 83/178 (47%). Plus the cross-week DKP 10-pick (tagged W12): −$15.00 (lost on Chase ATD + CIN ML).
- **Promo:** 3 tickets, $21 credit → $0.
- **Season ledger (all settled, 397 tickets):** staked $5,621.77, **net −$279.09 (−5.0%)**. 0 pending.
- **Official bankroll (bankroll.mjs, counted tickets only):** week −$221.63, season −$1,056.78; exempt DKP/FDP/flagged, Andy's share: week −$192.97, season +$491.51.
- **Paper (AI proposals + imaginary):** 55 W11 tickets settled from tracker grading, 6 won, −$167.89 imaginary.

## Game by game (score · close · ATS/total · our placed unique legs W–L · what decided it)
| Game | Final | Close | Result | Our legs | Note |
|---|---|---|---|---|---|
| IND@HOU (TNF) | 3–26 | HOU −12.5, 44.5 | HOU covers, U (29) | 9–22 | IND offense 3.5 YPP; every IND over (Taylor 60+ → 21, Jones pass TD → 0, Hutchinson/Schultz) died together. Collins ATD single was the week's only cash. |
| ARI@KC | 7–34 | KC −14.5, 40.5 | KC by 27, O | 3–1 | Emmett Johnson 2+ TD missed by one (near miss on two tickets). |
| BAL@CAR | 33–35 | CAR −2.5, 44.5 | BAL cover, O (68) | 3–1 | Henry first TD lost to Bateman. TO margin decided it (CAR +3). |
| MIA@BUF | 9–26 | BUF −16.5, 45.5 | MIA +0.5 ATS loss, U | 1–3 | MIA +16.5 lost by half a point. |
| NO@CHI | 13–21 | CHI −12.5, 48.5 | NO covers, U (34) | 4–1 | Monangai 40+ → 18 (DK 6-pick near miss). CHI plays DET Thu: offense 5.4 YPP but red-zone light. |
| TB@DET | 21–31 | DET −4.5, 48.5 | DET covers, O | 5–2 | Irving 70+ → 68. DET 6.7 YPP into Thu vs CHI. |
| TEN@DAL | 30–51 | DAL −7.5, 54.5 | DAL by 21, O (81) | 2–3 | DAL 7.6 YPP, 51 pts — W12 hosts PHI Thu. TEN +8/+8.5 legs lost. |
| PIT@PHI | 16–19 | PHI +3.5, 37.5 | PHI outright, U | 1–2 | PIT ML lost; Warren ATD 0. PIT 3.7 YPP → hosts DEN Fri. |
| NYJ@LAC | 27–24 | LAC −3, 43.5 | NYJ outright, O | 4–1 | Herbert INT leg lost (0). |
| JAX@NYG | 18–23 | NYG +6, 44.5 | NYG outright, U | **1–14** | Biggest exposure ($201.59 over 13 tickets). JAX won YPP (5.2 vs 3.7) but stalled in the red zone; JAX ML/−6/−6.5 sat on ~13 tickets. |
| LV@DEN | 24–38 | DEN −11.5, 41.5 | DEN covers, O (62) | 7–4 | Coleman first TD / 20+ rec (18) and Gay 2 FG (1) missed. DEN scored a D/ST TD → at PIT Fri. |
| MIN@SF (SNF) | 10–35 | SF −3.5, 45.5 | SF by 25, U | 10–12 | Top exposure ($216.58). MIN +4 dead early; Jefferson ATD 0, Black 29.5 rush → 8, Pineiro 0 FG. |
| CIN@WAS (MNF) | 20–22 | WAS +6, 54.5 | WAS outright, U (42) | 19–20 | 10 real tickets, 0 cashed (−$98.16 cash + FDP bonus). Chase ATD 0, Diggs ATD 0, CIN ML lost; Chase Brown 40+ → 6; Styles 10+ T+A → 5. 3 of 10 tickets died on one leg. |

Leg markets (placed, unique): Anytime TD 10–19 · First TD 1–5 · Rushing yds 3–7 · Tackles+Ast 4–9 · Receptions 8–9 · Receiving yds 6–5 · Moneyline 12–7 · Spread (dog) 2–6 · Spread (fav) 3–3 · Passing TDs 4–3 · QB INT 3–3 · Kicker FGs 4–4 · Total Under 3–0 · Over 1–0.

Rules check: C3, S1 and S5 were broken (5, 13 and 12 cash tickets). The broken tickets lost *less* than the compliant ones this week (−$59.93 / −$165.08 / −$119.91 vs −$354.67 / −$249.52 / −$294.69). One week is noise — keep the rules. C4 followed.

## Lessons for Week 12 prep
1. **Leg count is the leak.** 0 of 31 multi-leg cash tickets won; 3+ legs went 0/30 at a 47% leg rate. W12 cash tickets stay ≤4 legs (S1), with 2–3-leg island tiers. Singles and Andy's own sides (9/11) were the only things that held.
2. **One-game concentration sank the week.** MIN@SF $216.58, JAX@NYG $201.59, CIN@WAS $148.15 — all three went against us. Four underdogs won outright (PHI, NYJ, NYG, WAS); two of them (JAX −6, CIN −6) were the favorites we stacked. → proposed rule R11-1.
3. **Island ladders 0/14 (−$158.06).** TNF and MNF builds all leaned the same script (IND moves the ball; CIN wins), so one wrong script burned every tier. → proposed rule R11-2. W12 has five island games; this matters more than usual.
4. **TD and rushing-yard markets underperformed again** (ATD 10–19, First TD 1–5, rush yds 3–7). The §3a RB1/goal-line gate (#6) and the new run-split check (#5) are the W12 filter; first-TD legs are promo-only.
5. **Model totals run high.** Projection total MAE 10.8 with +4.1 bias; season calibration has the market (MAE 9.29) beating the model (9.86), r = 0.85 between them. Unders went 3–0. Already covered by active rule S22 (Over PLAY needs a named non-model reason) — enforce it.
6. **Grader fix owed:** `lib.py` reads a half sack as short of 0.5+ (adjudicated in `crosscheck-adjudications.json`). Fix before W12 grading.
7. **W12 team notes from W11:** DAL 51 pts / 7.6 YPP (hosts PHI, who won 19–16 under); DET 6.7 YPP vs CHI (CHI failed −12.5 vs NO); KC 34–7 and BUF 26–9 both rolled; DEN 38 incl. D/ST TD at PIT (3.7 YPP vs PHI). GB and LAR were on bye.

## Proposed W12 rules (filed under week 12; Andy to accept: `python3 reports/bets/season-recap/scripts/rules.py accept --id R11-n`)
- **R11-1:** Max $60 cash exposure per game per week; a parlay's full stake counts against every game in it.
- **R11-2:** Island games: at most 6 real tickets per game, 2–3 legs each; Tier 1 carries no leg that needs the favourite to win or cover.
