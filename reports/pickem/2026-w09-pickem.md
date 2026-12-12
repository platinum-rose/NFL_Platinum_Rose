# 2026 Week 9 — pick'em & confidence pools

Generated 2026-11-07T20:13:38.158Z by `scripts/pickem-card.mjs`. Win % = de-vigged moneyline averaged across books (odds as of 2026-11-07T18:10:14.320Z; closing line for games already started). Evidence leans: `data/pickem/leans-2026-w09.json`. Picks already made: `data/pickem/picks-2026-w09.json`. Proposals only — Andy submits.

## the duma 2 (SimplySportsware confidence pool)
Confidence · 93 rows in October 29 overall standings entrants · prizes: weekly, rolling_4_week, season · strategy: **market**
Standings (2026-11-07 ~12:30 PT, after Week 8 + TNF): **19th of 93, 719.5 pts**, 39 behind BrockTua (758.5). Rolling Weeks 6–9 window: **7th, 290**, 16 behind Bloodydamn Goblin (306). Weeks 7–10: 10th, 210, 15 behind Fredzone. Week 8: 104 (39th). 27 of 93 also had JAX at 16. Strategy holds: chalk (cumulative prizes; a 16-point window gap is within one normal week of variance).

Expected points (corrected 2–16 scale, Claude 2026-11-07): **96.9**. The script ranked the open games 1–14 because it assumes a 1..N scale; the duma uses (17−N)..16 = 2–16 with 15 games, so every open slot was shifted up by 1 by hand.

| Conf | Pick | vs | Win % | Kickoff (PT) | Status | Note |
|---|---|---|---|---|---|---|
| 16 | JAX | BAL | 80.2% | Thu 5:15 PM | submitted |  |
| 15 | KC | NYJ | 80.9% | Sun 10:00 AM | open |  |
| 14 | SF | LV | 79.0% | Sun 1:25 PM | open |  |
| 13 | SEA | ARI | 76.7% | Sun 1:25 PM | open |  |
| 12 | DET | MIA | 71.2% | Sun 10:00 AM | open |  |
| 11 | CHI | TB | 70.2% | Sun 5:20 PM | open |  |
| 10 | HOU | LAC | 68.7% | Sun 1:05 PM | open |  |
| 9 | LAR | WSH | 66.7% | Sun 10:00 AM | open |  |
| 8 | DAL | IND | 66.3% | Sun 10:00 AM | open |  |
| 7 | CIN | ATL | 62.3% | Sun 6:30 AM | open |  |
| 6 | NO | CLE | 61.1% | Sun 10:00 AM | open |  |
| 5 | NE | GB | 60.9% | Sun 1:25 PM | open |  |
| 4 | BUF | MIN | 60.4% | Mon 5:15 PM | open |  |
| 3 | NYG | PHI | 59.3% | Sun 10:00 AM | open |  |
| 2 | DEN | CAR | 57.1% | Sun 10:00 AM | open |  |

## Ken's Pickem League (Yahoo Pro Football Pick'em confidence pool)
Confidence · 54 on the Week 4 final standings entrants · prizes: weekly, season · strategy: **weekly_leverage**
Standings (2026-11-03 Week 8 final (API; per-game picks not captured: Yahoo browser session signed out)): rank 20 of 54, ? pts

Expected points: **86.631** vs market-only 86.638 (cost 0.007).

| Conf | Pick | vs | Win % | Kickoff (PT) | Status | Note |
|---|---|---|---|---|---|---|
| 15 | JAX | BAL | 80.2% | Thu 5:15 PM | submitted |  |
| 14 | KC | NYJ | 80.9% | Sun 10:00 AM | open |  |
| 13 | SF | LV | 79.0% | Sun 1:25 PM | open |  |
| 12 | SEA | ARI | 76.7% | Sun 1:25 PM | open |  |
| 11 | DET | MIA | 71.2% | Sun 10:00 AM | open |  |
| 10 | CHI | TB | 70.2% | Sun 5:20 PM | open |  |
| 9 | HOU | LAC | 68.7% | Sun 1:05 PM | open |  |
| 8 | LAR | WSH | 66.7% | Sun 10:00 AM | open |  |
| 7 | DAL | IND | 66.3% | Sun 10:00 AM | open |  |
| 6 | CIN | ATL | 62.3% | Sun 6:30 AM | open |  |
| 5 | NO | CLE | 61.1% | Sun 10:00 AM | open |  |
| 4 | NE | GB | 60.9% | Sun 1:25 PM | open |  |
| 3 | BUF | MIN | 60.4% | Mon 5:15 PM | open |  |
| 2 | NYG | PHI | 59.3% | Sun 10:00 AM | open |  |
| 1 | DEN | CAR | 57.1% | Sun 10:00 AM | open |  |

## BUKBUK NFL POOL (CBS straight-up pick'em)
Straight-up · 73 entries in October 29 standings entrants · prizes: weekly, season · strategy: **su_flips**
Standings (2026-10-29 13:21 PT, overall standings; before Week 8): rank 23 of 73, ? pts

Expected wins: **10.209** vs market-only 10.209 (cost 0).

| Pick | vs | Win % | Kickoff (PT) | Status | Note |
|---|---|---|---|---|---|
| JAX | BAL | 80.2% | Thu 5:15 PM | submitted |  |
| CIN | ATL | 62.3% | Sun 6:30 AM | open |  |
| DEN | CAR | 57.1% | Sun 10:00 AM | open |  |
| DAL | IND | 66.3% | Sun 10:00 AM | open |  |
| KC | NYJ | 80.9% | Sun 10:00 AM | open |  |
| DET | MIA | 71.2% | Sun 10:00 AM | open |  |
| NO | CLE | 61.1% | Sun 10:00 AM | open |  |
| NYG | PHI | 59.3% | Sun 10:00 AM | open |  |
| LAR | WSH | 66.7% | Sun 10:00 AM | open |  |
| HOU | LAC | 68.7% | Sun 1:05 PM | open |  |
| NE | GB | 60.9% | Sun 1:25 PM | open |  |
| SEA | ARI | 76.7% | Sun 1:25 PM | open |  |
| SF | LV | 79.0% | Sun 1:25 PM | open |  |
| CHI | TB | 70.2% | Sun 5:20 PM | open |  |
| BUF | MIN | 60.4% | Mon 5:15 PM | open |  |

## How the strategies work
- **market** — every favorite; confidence ranked by win probability (maximizes expected points; cumulative prizes).
- **weekly_leverage** — market ranking plus ≤1 heavy-favorite fade at a low slot and ≤2 contrarian sides on near coin flips, each backed by tier 1–2 evidence, within the pool's expected-points budget.
- **su_flips** — straight-up favorites; flip ≤2 near coin flips where tier 1–2 evidence backs the dog.
