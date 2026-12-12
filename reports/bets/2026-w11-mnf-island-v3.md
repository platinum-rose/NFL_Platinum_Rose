# W11 MNF CIN@WAS — evidence-built ladder v3 (Mon 11/23 ~4:05 PM PT, proposals only)

Supersedes v2. v2 leaned on Action Network picks; v3 starts from team analytics, coaching tendencies, player game logs and market prices, and uses expert picks only as a tiebreaker.
Evidence sources: team dossiers `data/generated/team-dossiers/2026-w11/{CIN,WAS}.json` (nflverse EPA, ESPN splits, FTN pressure), `data/nflverse/2026/play_by_play_2026.csv.gz` (per-game logs through W10), W11 sides/props packets and the Saturday margin sim, BetOnline props Sun 11/22 9:17 AM PT, Bookmaker alt ladders Sat 11/21, DK Predictions Thu 11/19. **Reprice everything before placing.**

## The matchup in numbers
| | CIN | WAS |
|---|---|---|
| Offense EPA/play (rank) | +0.159 (3rd) | -0.003 (15th) |
| Defense EPA/play allowed (rank) | +0.013 (17th) | +0.049 (23rd) |
| SRS | +9.0 | -4.9 |
| Neutral-situation pass rate | 64.4% | 56.8% |
| Red-zone TD rate (trips/game) | 71.1% (4.2) | 54.5% (2.4) |
| Third-down conversion | 51.9% | 33.3% |
| Sack rate | generates 7.9%, allows 4.5% | generates 5.1%, allows 6.6% |
| QB under pressure | Burrow EPA/DB -0.23 (sack on 20% of pressures) | Daniels EPA/DB -0.41, sacked on 31% of pressures |
Market: CIN -6 to -6.5, total 53.5-55 (opened WAS +4.5 / 52). Sat margin sim: CIN by 8.1, CIN -6 covers 53.5%. Model vs experts: the analytics favor Cincinnati controlling the game; 7 positive-record Action Network experts are on WAS +6/+6.5. The sides themselves stay off every ticket (expert spreads cut in the midseason audit; the model edge at -6 is under 1%).

## Player evidence (last games through W10)
- **Burrow:** passing TDs 4, 4, 5, 3, 4 in his last five games; attempts 32, 31, 52, 31, 43; INTs 0, 0, 3, 0, 0. 12 red-zone carries this season.
- **Ja'Marr Chase:** receptions/targets 11/16, 10/12, 11/14 over W8-10. 14 red-zone targets (most on either team).
- **Tee Higgins:** 10/12, 5/6, 5/6. 9 red-zone targets.
- **Chase Brown:** carries 12, 9, 10; receptions 8, 3, 8 (9, 3, 9 targets). 15 red-zone carries. Perine 4, 11, 6 carries with 14 red-zone carries (goal-line share).
- **Gesicki** 4, 2, 1 receptions; **Meyers** 3, 2, 2 — the v2 Over 2.5 legs on both are not supported, dropped.
- **Daniels:** attempts 31, 38, 34; passing TDs 1, 1, 3; INTs 0 in his first five games, 2 in W10; sacked 2, 4, 1. FTN interception-worthy rate 2.2% with zero INTs before W10 = regression candidate. Designed runs: 2, 4, 11 rushes.
- **Diggs:** 3/6, 3/5, 6/10. **Okonkwo:** 2/4, 6/7, 4/8. **Burks:** 3/5, 2/3. **A. Williams:** 5/7, 3/6, 2/2.
- **Tackles (IDP, our best category, 10-3 in W10):** WAS LB Sonny Styles 13, 13, 8, 13, 13 (avg 12.0); Frankie Luvu avg 9.2. CIN LB Barrett Carter avg 8.8, Demetrius Knight 7.4. No tackle prices in any saved capture, and the browser cannot open sportsbooks: check your book's lines.
- v2 errors corrected: T1-A's Chase **Under** 8.5 receptions ran against 11-10-11 recent catches; Daniels Under 31.5 attempts ran against 31-38-34.

## Script 1 — Bengals control (the analytics script)
Cincinnati's top-3 offense converts red-zone trips at 71% against a 23rd-ranked defense; Washington converts third downs at 33% and gets sacked on 31% of pressures. Burrow throws 3+ TDs, Chase eats volume, CIN backs close it out, and Washington chases.

### T1-A — $10 — BEO — +604
| Leg | Price | Evidence |
|---|---|---|
| Joe Burrow over 2.5 passing TDs | -130 | 3+ TDs in five straight; CIN RZ TD 71% |
| Ja'Marr Chase over 8.5 receptions | +117 | 11, 10, 11 catches on 12-16 targets |
| Cincinnati over 3.5 touchdowns | -120 | 4.2 RZ trips/g x 71%; WAS defense 23rd in EPA |
Swap option: if your book has **Sonny Styles over tackles at 10.5 or lower**, use it in place of CIN o3.5 TDs (13 in four of his last five; CIN runs 61 plays/g).

### T1-B — $10 — DKP combo — +790
| Leg | Price | Evidence |
|---|---|---|
| Jayden Daniels 1+ interception | +117 | QB INT is a top audit category (9-4 W10); INT-worthy 2.2% with 2 INTs in 7 starts; -0.41 EPA/DB under pressure vs a 7.9% CIN sack rate |
| Chase Brown over 4.5 receptions | +104 | 8 and 8 catches in two of the last three |
| Samaje Perine over 6.5 carries | -104 | Goal-line back (14 RZ carries); 11 carries in the last CIN win by margin |
Script: Washington throws from behind into pressure; Cincinnati's backs handle the late possessions.

### T2-A — $5 promo — BEO — +2602
| Leg | Price | Evidence |
|---|---|---|
| Joe Burrow over 305.5 passing yards | -114 | 43-52 attempts in competitive games; 64% neutral pass rate |
| Tee Higgins over 5.5 receptions | +102 | 10, 5, 5; nine RZ targets |
| Chase Brown over 44.5 rushing yards | -114 | 9-12 carries; WAS run D -0.059 EPA/att (middling) |
| Antonio Williams over 3.5 receptions | +103 | 5, 3 catches when the game script forces volume |
| Longest touchdown over 41.5 yards | -115 | Two top-15 passing offenses vs a 23rd-ranked defense |

### T3-A Moonshot — $5 — +8437 (BKR alt ladder + DKP)
Burrow over 3.5 passing TDs (+209, BKR) · Ja'Marr Chase 2+ TDs (+456, DKP) · Chase Brown over 13.5 carries (+129, BKR) · Daniels 1+ INT (+117, DKP). A blowout: four Burrow TDs with two to Chase, Brown closes it out, Daniels forces it late.

## Script 2 — Washington hangs around (the expert/market script)
The case for the experts' WAS +6.5: Washington's +7 turnover margin, a 56.8% neutral pass rate that shortens games, and a red offense that moves the ball but kicks (54.5% RZ TDs, 33% third downs). Cincinnati's defense is only 17th in EPA.

### T1-C — $10 — BEO — +926
| Leg | Price | Evidence |
|---|---|---|
| Washington over 1.5 field goals | -135 | Stalls: 54.5% RZ TDs, 33% third downs |
| Stefon Diggs under 4.5 receptions | -118 | 3, 3, 6 catches; Okonkwo and the backs absorb short targets |
| Under 6.5 game touchdowns | -135 | WAS drives end in FGs; CIN slows down with a lead |
| Longest field goal over 48.5 yards | -120 | More WAS kicks = more long tries |

### T2-B — $5 promo — BEO — +2695 (the close-shootout version)
| Leg | Price | Evidence |
|---|---|---|
| Over 55 points | -110 | Market moved 52 to 55 |
| Washington over 2.5 touchdowns | -145 | Requires WAS to finish drives: the risk leg |
| Chig Okonkwo over 4.5 receptions | +102 | 6/7 and 4/8; healthy, main TE role |
| Treylon Burks over 2.5 receptions | +134 | 3/5, 2/3; WR3 with McLaurin and Brown out of the picture |
| A touchdown scored in every quarter | -120 | Back-and-forth pace |

### T3-B Moonshot — $5 — +7715
Washington moneyline (+241, BKR) · Daniels over 2.5 passing TDs (+256, BKR) · Diggs anytime TD (+190, AN/DKP +194) · Burrow 1+ INT (+122, DKP). The upset: Daniels outplays Burrow and Cincinnati turns it over.

## Exposure and overlap
- The T1 tickets share no players: T1-A Burrow/Chase/CIN TDs; T1-B Daniels/Brown/Perine; T1-C game and kicking markets plus Diggs.
- Player counts outside moonshots: Chase Brown 2 (T1-B, T2-A), Burrow 2 (T1-A, T2-A); everyone else 1. The moonshots reuse players (allowed).
- Already placed: FDP bonus 6-leg (Diggs TD, Chase TD, Gesicki 1+, Okonkwo 4+, Daniels 2+ TD, Burrow 2+ TD) and FDP cash 5-leg (CIN win, Daniels 200+, Higgins 5+, Brown 3+, Burrow 2+ TD). Both are on the Bengals-control script, as are T1-A, T1-B and T2-A. **If you want balance, weight Script 2 (T1-C) more.**
- Categories used: QB passing TDs, receptions, team TDs, QB INT, carries, rush yards, pass yards, kicking (team FG, longest FG), game totals/specials; IDP tackles as a swap pending a price.

## Expert overlap (tiebreaker only)
Doug Ziefel (Daniels u31.5 att) and Koerner (Sinnott u4.5 yds) were in v2; the game logs don't support the attempts under, so both are out of v3. Dan Freddy's Burrow o2.5 TDs and Daniels o31.5 attempts line up with Script 1. Fezzik, Simon Hunter, Chad Millman and the AN group on WAS +6.5 line up with Script 2.
