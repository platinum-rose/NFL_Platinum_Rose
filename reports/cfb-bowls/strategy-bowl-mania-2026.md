# Bowl Mania 2026: rival strategy (12/23 6:45 PM PT, Claude Team 2)

Proposal only; Andy enters every pick. Rivals' unlocked picks are hidden until lock, so everything about them below is inferred from 18 locked games.

## Rivals
| Rival | Score | Max | Projected final | Chance to win | How they play |
|---|---|---|---|---|---|
| Us (S5a) | 407 | 1041 | 835 | 11% | favorites, a few low-point dogs |
| Siddflippy | 434 | 1047 | 834 | 10% | market favorite in all 18; points follow the odds |
| Adam's 1st Entry | 375 | 1085 | 836 | 11% | market favorite in all 18 |
| PortalPick$ | 346 | 1114 | 826 | 14% | 14-2, but wins came on low points, so the big chips are unspent |
| Lane Kiffin Guac Party | 392 | 1068 | 818 | 8% | dogs at 10 or less; most chips are mid-size (top is 38) |
| Matt in AZ | 398 | 1070 | 808 | 7% | loose points: 25 on Indiana, 37 on Oregon State |
| David's 1st Entry (Lougheed) | 363 | 1053 | 815 | 4% | market favorite in all 18 |
| Amit Kachalia | 406 | 1033 | 812 | 4% | near-favorites, dogs at 9 or less |

## Rules
1. **Beat the favorite-players on points, not picks.** Siddflippy, Adam, Lougheed and Policare1 should be on most of our sides. Differences come from Tulane, Baylor, probably Memphis and Clemson (both opened as dogs), and from point order.
2. **Keep flips cheap** (about 12 points or less). Order if we need more: San Diego State, Army, Penn State, Virginia.
3. **Adjust by projected gap to the best rival after each lock window:** ahead by 20+, drop flips and match favorites; within 20, hold S5a; behind by 20+, add flips from the list. The 20-point lines are judgment, not optimized.
4. **Hold 34 / 28 / 23 for the last three CFP games.** On the night of 1/2 each rival has exactly three chips left and we can see which. Re-choosing our last three then adds about 5 points of win probability (12% to 17% in simulation). Larger reserves (42/40/35) and smaller ones (20/16/15) both did worse.

## Checkpoints (rerun rip-field-capture.mjs after each lock)
12/24 after 11:30 AM (before Hawaii 4 PM) · 12/26 night · 12/28 night · 12/30 night · 1/1 night · **1/2 night** · 1/14 · 1/15 · 1/25 before 4:30 PM

## Simulation (300,000 runs, rival-specific)
| Card | Mean | P(1st) | P(top 3) |
|---|---|---|---|
| S4e as entered | 833 | 7.3% | 29.0% |
| S5a with Wyoming | 836 | 10.4% | 34.4% |
| **S5a** | 835 | 11.1% | 34.5% |
| S5a + San Diego State 7 | 834 | 11.8% | 33.9% |
| S5a + SDSU, Army, Penn St, Virginia | 832 | 12.9% | 33.2% |

This replaces the 10% to 14% estimate in review-20261223.md, which treated every rival as an average group member. Assumes the four favorite-players keep taking favorites (~96%), and that rivals do not adapt late.

## Update 12/23 7:10 PM PT: pool pays the top 3 (Andy)
Re-optimized for payout (split unknown; tested 60/25/15 and 50/30/20). S5a stands for the 12/24 and 12/26 games.
- Tulane over Wyoming: P(1st) 11.3% -> 12.0%, top 3 unchanged at 36.6%.
- UNLV stays: San Diego State raises P(1st) to 12.8% but cuts top 3 to 36.0%; payout value is a wash.
- Saturday upsets (Pitt, Illinois, Central Michigan, Minnesota) all lower payout value. Keep all five favorites.
- QBs: UCF Barnett confirmed; Northwestern Marchiol expected (Chiles not expected to play). DK lines unchanged at 7:00 PM.

## Update 12/24 12:20 PM PT: S5b (now 4th, 409)
Liberty's loss put us behind, and Adam broke pattern with Tulane, so rule 3's cheap flips now pay. 300,000 runs, payout 60/25/15:
| Card | P(1st) | P(top 3) |
|---|---|---|
| S4e (as entered) | 5.6% | 23.3% |
| S5a | 8.5% | 28.8% |
| **S5b** | 9.7% | 29.1% |
- UNLV 7 -> 12 (line moved -3 to -5.5); San Diego State is off.
- Army (10) and Penn State (5) replace Virginia Tech and Kentucky. Lock 12/28 and 12/30; recheck after Saturday.
- A wider flip set (adds Wisconsin, Ole Miss, Nebraska) reaches 11.6% for first but drops top 3 to 28.1%.

## Update 12/25 12:05 AM PT: S5c (now 5th, 421; 35 behind 3rd)
300,000 runs, payout 60/25/15:
| Card | P(1st) | P(top 3) |
|---|---|---|
| S4e (Kentucky 7) | 3.1% | 16.4% |
| S5b | 6.8% | 22.9% |
| S5b + Virginia 4 | 7.1% | 23.0% |
| **S5c** (+ Nebraska 11, Ole Miss 3, Wisconsin 7) | 8.3% | 23.1% |
Only Virginia locks Saturday; recheck the other three before 12/31 and 1/2. Flipping Pitt or Minnesota lowers payout value.
