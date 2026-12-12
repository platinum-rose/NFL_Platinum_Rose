# Chiefs at Rams — Island ladder replay

Week 13 TNF, December 3, 2026. Six $10 paper units, $60 total. This is a postgame construction exercise using archived pregame lines and pregame analysis. The result was already known before this version was assembled, so the grades belong in a retrospective exercise. The six stacks and exact legs below are fixed for the next grading pass.

## Template and market sources

This uses [Slot 9 of the NFL Weekly Card Process](../../../docs/NFL_WEEKLY_CARD_PROCESS.md) and the [Week 8](../../bets/2026-w08-tnf-island-ladder-2026-10-29.md) and [Week 10](../../bets/2026-w10-tnf-island-stacks.md) TNF examples. The usual bands are +600–1000, +1800–3000, and +6500–20000. All six use the requested $10 unit. Each stack uses one book and no exact leg recurs.

The [Bookmaker game capture](../../../data/generated/props/bookmaker-live-2026-12-03-chiefs-at-rams.json) is timestamped 4:00 p.m. PT. The [BetOnline pregame board](../../../data/generated/props/betonline-live-2026-12-03-week13.pregate.raw.txt) was saved at 1:10 p.m. PT and lists its Parlay Builder alongside the game markets. These are archived individual prices. The product column multiplies decimal leg prices for comparison with the old tier bands. It makes an independence assumption that fails for correlated outcomes. Exact SGP prices and permitted combinations are unverified, so these are non-executable paper stacks.

## Fixed stacks

| ID | Island tier | Book | Unit | Leg-price product |
| --- | --- | --- | ---: | ---: |
| A | 1 · Rams run / low total | Bookmaker | $10 | +614 |
| B | 1 · Rams pressure / field goals | BetOnline | $10 | +802 |
| C | 2 · Chiefs pass volume | Bookmaker | $10 | +2198 |
| D | 2 · TD scorers | BetOnline | $10 | +2425 |
| E | 3 · Rams win a shootout | Bookmaker | $10 | +10150 |
| F | 3 · Kansas City wins with defense | BetOnline | $10 | +7123 |

All lines are full-game markets. `ATD` means anytime touchdown scorer.

| ID | Selection | Archived odds |
| --- | --- | ---: |
| A | Game total under 43.5 | -109 |
| A | Matthew Stafford under 214.5 passing yards | -107 |
| A | Blake Corum over 70.5 rushing yards | -108 |
| B | Patrick Mahomes over 0.5 interceptions thrown | +115 |
| B | Rams over 2.5 team sacks | +115 |
| B | Game over 3.5 made field goals | -105 |
| C | Chiefs moneyline | -113 |
| C | Patrick Mahomes 26+ completions | +238 |
| C | Rashee Rice over 42.5 receiving yards | -118 |
| C | Chiefs team total over 21.5 | -105 |
| D | Kenneth Walker III ATD | -125 |
| D | Rashee Rice ATD | +230 |
| D | Tyler Higbee ATD | +325 |
| E | Rams moneyline | +100 |
| E | Game total over 43.5 | -107 |
| E | Matthew Stafford 3+ passing TDs | +335 |
| E | Patrick Mahomes 3+ passing TDs | +219 |
| E | Travis Kelce over 49.5 receiving yards | -110 |
| F | Chiefs -1 spread | -110 |
| F | Matthew Stafford over 0.5 interceptions thrown | -130 |
| F | Chiefs over 1.5 team sacks | -125 |
| F | Rams under 1.5 made field goals | +105 |
| F | Travis Kelce ATD | +210 |
| F | Konata Mumpfield under 44.5 receiving yards | -115 |

## Why these fit the templates

- **A.** The archived model was around 42 points. Corum was over 70.5 in four of his last five. A close game gives the Rams room to stay on the ground. The counter is that Stafford's passing-yards under had hit in only four of 11 games, including three of his last five.
- **B.** Kansas City was missing two offensive linemen. Pressure gives the Rams a path to three sacks and creates turnover chances. Stalled drives can turn into field goals if they reach kicking range. Mahomes had four interceptions in 11 games, and the Rams had three or more sacks in only three of 11. This is matchup-driven.
- **C.** A close Chiefs win through the air can get Rice volume and put Kansas City over its team total. Rice cleared 42.5 in four of his previous five receiving games. Mahomes reached 26 completions in three of 11, including two of his previous five. A run-heavy lead works against the completions leg.
- **D.** The TD-only template uses an RB, WR, and TE. Walker scored in five of his eight prior appearances, Rice in two of eight games with a receiving entry, and Higbee in two of ten games with a receiving entry. This needs two Kansas City offensive TDs by different players and a Rams TE score. Walker's return workload and Higbee's role are the main uncertainties.
- **E.** The shootout is the opposite of A. Both quarterbacks had four games with at least three passing TDs through Week 12, and Kelce cleared 49.5 receiving yards in eight of 11. Requiring six passing scores and a Rams win makes this a tail scenario against the fair total near 42.
- **F.** Kansas City recorded at least two sacks in five of 11, including four of its last five. Stafford threw an interception in nine of 11. Sacks and turnovers can keep the Rams out of field-goal range and cap their WR volume. Mumpfield stayed below 44.5 in seven of ten receiving entries, but went over in both of his latest two. Kelce needs a TD even if Kansas City wins with defense. C and F both depend on a Kansas City win, and F needs a margin of at least two points to cover outright.

The card covers spreads, moneylines, game and team totals, QB, RB, WR, TE, team defense, and kicking. The archived boards verify team sack and field-goal lines. No individual defender tackle/sack or kicker made-field-goal row was verified for these stacks, so those positions are represented by their team markets.

Analysis sources: [Matchup dossier](../../../data/generated/team-dossiers/2026-w13/matchups/KC@LAR.json) · [Week 13 fair-line summary](../../intel/w13-model/w13-fair-lines-summary.md) · [Frozen pregame evidence review](2026-12-03-kc-at-lar-codex-prop-stack-draft.md) · [Chiefs injury report](https://www.chiefs.com/news/week-13-injury-report-chiefs-vs-rams-2026). Player teams were checked against the December 2 ESPN roster and the refreshed strict Week 13 check.

For grading, report leg hits, misses, pushes, and DNPs and full-stack sweeps. Grade the Chiefs -1 as a push on a one-point Kansas City win. Use gamebook stats for sacks and made field goals and the usual touchdown-scorer distinction, excluding passing TDs and two-point conversions. A sweep requires all legs to hit. Preserve the 24 legs above and keep payout and ROI ungraded without accepted combined quotes.
