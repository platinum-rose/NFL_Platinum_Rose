# Week 12 matchup post-mortem: team grades and Week 13 intel (2026-12-01)

Claude. Research context, not a betting recommendation. Nothing was placed.

- **Source:** nflverse play-by-play through Week 12, all 16 games incl. MNF CAR@TB (refreshed 12/1 3 PM PT); ESPN box-score team table; DraftKings Tuesday-open lines (12/1 10 AM) in the schedule cache.
- **Scripts:** `reports/analysis/season/claude/scripts/team_postmortem.py --week 12` and `matchup_postmortem.py --week 12` (no network, no paid calls).
- **Data files (reports/analysis/season/claude/out/):** `week-12-teams.json/.csv/-summary.md`, `week-12-matchup-grades.json`, `week-12-matchup-intel.json` (+ `.md`, every remaining game), `week-12-matchups-data.md` (raw tables).
- **Player status:** availability notes come from `data/projected-starters/2026/latest.json` (12/1 10 AM build). Verify with `npm run roster:vet -- --week 13 --fetch --strict` before any name goes on a card.

## How the grades work
Unit value is EPA/play, opponent-adjusted (leave-this-game-out). Grades are percentiles across every team-game W1-12: A+ 95+, A 85+, B 65+, C 35+, D 15+, F below. Overall = net adjusted EPA x 62 plays + special teams EPA. One game is noise; the season ratings carry the signal.

## Grades at a glance
- **Best games:** NE 35-10 over LAC (A, 91; LAC F, 2, the worst team-game of the week). CAR 38-20 at TB (A, 88; offense A+, rush A+). SEA (A, 88) lost 17-20 at SF on a dominant defense (pass D A). BUF (A, 86) won 13-10 over KC on special teams (+7.5 EPA) with an F passing game.
- **Worst games:** LAC (F), MIA (F, 8, 12-23 vs NYJ), ARI (F, 14, 17-27 vs WAS), TB (D, 16), DAL (D, 17; scored 38 but defense F, ST F), DEN (D, 20; 5 points at PIT).
- **Defenses that travelled:** PIT held DEN to 5 (def A+, pass D A+). KC's pass D was A+ in a 3-point loss. LAR (def A, pass D A) beat GB 26-13.

## Game by game (W12)
| Game | Result | What decided it |
|---|---|---|
| GB @ LAR (Wed) | LAR 26-13 | LAR defense A (adj -0.170 EPA/pl); GB passing D. |
| CHI @ DET (Thu) | CHI 39-35 | Both run games A+; both run defenses F. Shootout matched the units. |
| PHI @ DAL (Thu) | PHI 39-38 | DAL pass O A but defense F and ST F (-7.9). PHI won on special teams (+7.9). |
| KC @ BUF (Thu) | BUF 13-10 | BUF passing F, KC pass D A+; BUF special teams A+ (+7.5) the difference. |
| DEN @ PIT (Fri) | PIT 27-5 | PIT def A+; DEN offense F (-0.296). |
| ATL @ MIN | MIN 28-14 | ATL rush O A but def D and ST F (-5.2). |
| BAL @ HOU | HOU 26-23 | Even game (C/C); HOU rush O F. |
| NO @ CIN | CIN 19-9 | NO offense D, rush F. Low-event game. |
| NYG @ IND | NYG 34-30 | Both defenses D; NYG pass D F. IND rush D F. |
| NYJ @ MIA | NYJ 23-12 | MIA offense F (-0.289), ST F. |
| TEN @ JAX | JAX 37-20 | TEN offense B actually outgained JAX per play; JAX won on ST (+4.6) and finishing. |
| WAS @ ARI | WAS 27-17 | Both passing games F; WAS pass D A. |
| NE @ LAC | NE 35-10 | Complete mismatch: LAC offense F (-0.306), defense F. |
| SEA @ SF | SF 20-17 | SEA graded better (A vs C) and lost; SF ST -3.4 nearly cost them. |
| LV @ CLE (SNF) | LV 16-13 | LV ST A+ (+9.5) carried a D offense; CLE ST F. |
| CAR @ TB (MNF) | CAR 38-20 | CAR offense A+ (+0.373, best of the week), both run games A+; TB defense F (+0.259 allowed). |

**Pattern:** special teams decided at least 4 one-score games (BUF, PHI, LV, JAX's margin). Run defenses were the weak spot league-wide: F rush D in CHI, DET, TB, CAR, LAC, IND.

## Season ratings: movers and mismatches
- **Top 4 by net rating:** BUF +15.8, SF +13.5, JAX +11.9, LAR +9.4. LAR's last-4 net (+20.1) is the best in the league; defense rank 1.
- **Better than record:** SEA (6-5, rk 8, defense rk 2), HOU (5-6, rk 10), TB (3-8, rk 14; pass D rk 6), ATL (3-8, rk 25) is not.
- **Worse than record:** CHI (9-2, rk 9, run D rk 28), MIN (8-3, rk 12, offense rk 28), DEN (8-3, rk 11, last-4 net -2.9), NYG (7-3-1, rk 17), PIT (7-4, rk 18).
- **Falling:** ARI last-4 -18.9, LAC -15.8, MIA -14.6, IND -13.2, ATL -10.8, NE -9.9 (despite beating LAC).
- **Units to target:** DAL defense (rk 32, pass D 32, rush D 31). TEN defense rk 31. LV defense rk 30. LAC sack rate allowed rk 32 (10.9%). MIN pass rush is rk 1 (11.2% sack rate).

## Week 13 board (model vs DraftKings Tuesday open)
Model = walk-forward calibrated net-rating gap (r 0.45 vs actual margins; market MAE 9.13 vs model 9.61). It does not model QB changes. Positive diff = model likes the home side more than the market.

| Game | DK home line | Model home margin | Diff | Matchup notes (script) | Availability (verify) |
|---|---:|---:|---:|---|---|
| JAX @ CHI | CHI -3.5 | JAX by 3.2 | -6.7 | JAX run game (13) vs CHI run D (28); CHI run game into JAX run D (1): fade CHI rushing overs | JAX: Tuten RB OUT |
| MIA @ DEN | DEN -14.5 | DEN by 8.4 | -6.1 | MIA pass O (29) into DEN pass D; DEN rush vs MIA protection (rk 28) | MIA: Willis QB IR |
| CAR @ MIN | MIN -6.5 | MIN by 0.8 | -5.7 | MIN pass rush (rk 1) vs CAR protection (rk 24): sack spot | MIN: Wentz, Brosmer QB OUT; Addison, Darrisaw, Cashman, Rodgers OUT |
| KC @ LAR (TNF) | LAR +2.5 | LAR by 1.1 | +3.6 | No strong unit edge; LAR defense rk 1, KC protection rk 1 | LAR: Adams WR IR |
| GB @ NO | NO +7 | GB by 3.5 | +3.5 | Both run games bottom-2 into average run Ds: fade rushing overs | - |
| PHI @ ARI | ARI +4.5 | PHI by 2.0 | +2.5 | PHI run game (26) into ARI run D (8): fade PHI rushing | ARI: Minshew IR, Beck OUT (QB) + 5 others |
| DET @ ATL | ATL +5.5 | DET by 7.6 | -2.1 | DET run game (1) vs ATL run D (18); DET explosives (3) vs ATL allowed (32) | - |
| DAL @ SEA (MNF) | SEA -6.5 | SEA by 4.7 | -1.8 | SEA pass O vs DAL pass D (32): big edge; DAL rush vs SEA protection (27) | - |
| CIN @ CLE | CLE +7 | CIN by 5.7 | +1.3 | CIN pass O (2) vs CLE pass D (15); CIN explosives vs CLE (29) | **CLE: Watson QB OUT** (he played W12; verify) |
| SF @ NYG | NYG +6.5 | SF by 7.6 | -1.1 | SF pass O (1) vs NYG pass D (17); SF explosives (2) | SF: Purdy QB OUT (Mac Jones played W12) |
| LAC @ TB | TB -7 | TB by 8.0 | +1.0 | LAC pass O (31) into TB pass D (6); TB run game (4) vs LAC run D (30) | LAC: Herbert OUT; TB: Winfield S OUT |
| BUF @ NE | NE +9.5 | BUF by 8.7 | +0.8 | BUF run game (2) vs NE run D (16); BUF explosives (1) vs NE allowed (28) | NE: Maye QB OUT |
| WAS @ TEN | TEN +5.5 | WAS by 5.6 | -0.1 | No edge | - |
| HOU @ PIT (SNF) | PIT +2.5 | HOU by 2.4 | +0.1 | HOU run game (29) into PIT run D (6): fade HOU rushing | - |

**Biggest model-vs-market gaps:** JAX@CHI (model has JAX winning), MIA@DEN (model says 14.5 is too many), CAR@MIN (model near pick'em; MIN QB situation is the swing factor, which the model can't see). KC@LAR is the TNF game; the model leans LAR, the market leans KC.

## W12 betting post-mortem (season-recap pipeline)
- Page: `reports/bets/season-recap/week12-post-mortem.html` (cfg/recaps are an AUTO DRAFT; edit before sharing). Scorecard `work/w12/scorecard_w12.md`, rules `work/w12/rules_w12.md`.
- Official bankroll W12 **+$376.82** on 38 counted tickets; season **-$679.96**. All-cash view: 73 tickets, 11 won, +$802.43.
- Ticket size: 1-2 leg tickets +$607 on 9 tickets; 7+ legs -$192.82 on 21 tickets (1 win).
- Families: singles +$451, island SGP ladders +$395, game-line parlays +$72, prop parlays/stacks -$94, master RR -$22.
- AI-backed positions hit 75% on props (12/16) vs Andy-only 49% (78/158).
- Rules broken: C3 (rushing-lane / lowest-rung receiving) on 17 tickets, 0 won, -$164.83; S1 (leg caps) on 34, -$127.53; S5 (max 2 per player/total) on 48, +$77.14.
- Grader cross-check: 0 blocking after 8 adjudications (see crosscheck-adjudications.json).
- Rules for W13: none proposed yet (max 3; `rules.py propose --week 12 ...`, Andy accepts).
