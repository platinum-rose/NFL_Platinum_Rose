# Platinum Rose W15 game synthesis: NO @ TB (pass: sides)

As of **Fri 12/18 ~6:20 PM PT** (2026-12-19T02:20Z) · Kickoff **Sun 12/20 10:00 AM PT**, Raymond James Stadium (open-air) · Packet built 2026-12-19T02:13:36Z · roster_vet **PASS** (roster age 1.9 h at build) · Inactives due **Sun 8:30 AM PT**.

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| **SPREAD** | **TB -6.5 -110** | **LEAN** | model | TB -7.5 (script: -7.9) | 1.0 pts (script 1.4) | PLAY only at TB -4.5 or shorter; LEAN TB through -8; neutral at -8.5; NO lean at -9 or more |
| **TOTAL** | **Under 43 -113** | **LEAN** | market | 42.5 | 0.5 pts | LEAN Under at 43+; neutral at 42; an Over lean at 41.5 or lower. Upgrade to PLAY only if wind reaches 15+ km/h |
| **MONEYLINE / SU** | TB -281 | **PASS** | model | TB 73.2% (shrunk) vs 73.75% breakeven | -0.6 pts below breakeven | Becomes a LEAN at TB -255 or better |

- **SuperContest:** TB -6.5 (contest line = BKR). `supercontest_candidate`: **n**. The edge is only 1.0 pt, which is LEAN grade. Hold it as a 5th-pick fallback only.
- **Pool:** SU **TB**, confidence **11** (5th-shortest ML of the 15 remaining games: GB, KC, SEA, DEN, then TB). BUK BUK SU: TB.
- Parlay-leg flags: spread and total are LEANs, so **not cash parlay legs** (S22). `standalone_preferred`: n.

Sources: BKR prop board game rows `data/generated/props/bookmaker-live-2026-12-18-saints-at-buccaneers.json` capturedAt 2026-12-19T02:05:52Z (newest). BKR gamelines paste `bookmaker-gamelines-2026-12-18-week15.raw.txt`, captured 02:02:33Z, has identical numbers. Fair lines: `reports/intel/w15-model/fair-lines-w15-fri2.json` (generated 02:13:26Z).

## Game script

TB plays without RB1 Bucky Irving, who was ruled out Friday for ankle/personal reasons amid retirement hints. Kenny Gainwell is on IR. Sean Tucker starts, with Josh Williams as the passing-down back [Source: packet news_notes, Rotowire 12/18 18:23Z, ESPN 12/18 16:53Z]. TB was a 44.9% rush team with the better rushing efficiency (EPA/att -0.022, aRYOE +0.6) [FTN via TB dossier, through W12, stale]. Expect more Mayfield dropbacks to Egbuka, Godwin and Hurst. Godwin returns with a full practice and no designation [Pewter Plank final report, 12/18 21:05Z]. NO's defense ranks #26 in EPA/play and now lacks LB Pete Werner (OUT) and CB Martin Emerson Jr. (OUT, 3rd straight game). LB Kaden Elliss is Questionable [Audacy/WWL Saints final report, 12/18 19:52Z]. The Saints are 25 give / 12 take on turnovers (-13) behind a backup QB. TB's defense ranks #6 in EPA/play with 27 takeaways [dossiers]. Likeliest script: TB builds a lead off Rattler mistakes and short fields, then a lower-efficiency TB offense lets NO stay inside a touchdown into the 4th quarter. The 7 is the decisive number, so **-6.5 rather than -7 matters**. The sim puts 8.1% of results on exactly 7.

## QB / availability

- **NO QB Spencer Rattler starts; Tyler Shough is OUT** (right shoulder). Andy confirmed this [scratch/w15-qb-confirmations-1218.md, 3:28 PM PT], and the Friday report matches. This was already in place for W14 (Rattler: 24/35, 327 yds, 2 TD, 2 INT in a 35-52 loss at CAR), and the fair-lines model already carries a -2.5 NO adjustment for it.
- **TB QB Baker Mayfield** is the normal starter.
- **Friday final designations (web check):**
  - TB OUT: Irving (RB), Antoine Winfield Jr. (S, 5th straight game, so already in the recent data), Justin Skule (OT).
  - TB Questionable: Alex Anzalone (LB, ankle; limited Friday after two DNPs).
  - TB no designation: Tykee Smith (S, full Friday), Godwin (WR), Anthony Nelson (OLB).
  - NO OUT: Shough, Werner, Emerson, Barion Brown (WR).
  - NO Questionable: Elliss (LB, hamstring), Isaiah Stalbird (LB, illness).
  - NO no designation: Kamara (RB, full Friday), Kelvin Banks Jr. (OT), Quincy Riley (CB), Charlie Smyth (K).
  - Sources: [buccaneers.com Dec.18 report headline; thepewterplank.com 12/18; audacy.com/wwl 12/18].
- **If/then:**
  - If Anzalone is inactive, TB's LB depth is thin (shade ~0.25 toward NO).
  - If Elliss is out, NO starts Danny Stutsman plus Jaylan Ford (shade ~0.25 toward TB).
  - Neither flips the LEAN.

## Market

| | AN open (Sun 12/13 5:00 PM PT) | BKR current (12/19 02:05Z) | Move |
|---|---|---|---|
| Spread | TB -6.5 (-111) | TB -6.5 -110 / NO +6.5 -106 | 0.0 (held through the Irving news) |
| Total | 44.5 | 43 (o -103 / u -113) | **-1.5**, with Under juice |
| ML | TB -300 / NO +250 | TB -281 / NO +239 | slight toward NO |

- SuperContest line TB -6.5 (captured 12/17 23:31Z): no gap to BKR.
- BetOnline (01:49Z): TB -6.5 -110, o43 -105 / u43 -115, TB ML -300.
- DK Predictions (reference only): TB -6.5 51%, Over 42.5 52%, TB win 74%.
- BKR 1H: TB -3.5 -108, 21.5. Team totals: TB 24.5 (o-103/u-111), NO 17.5 (o+102/u-117).
- Splits (AN, 12/17, **context only, S13**): TB 63% bets / 62% money; Over 78% / 79%; TB ML 94% / 90%. These are not used as a reason.

## Quantitative

- **Power ratings:** TB SRS +0.36 (#16) vs NO -5.66 (#27); Pythag .510 vs .352. TB is 3-6 in one-score games and has underperformed Pythag by 1.6 wins [team-power-ratings-2026.json].
- **Efficiency:** TB offense EPA #24 and defense #6; NO offense #23 and defense #26. TB allows a 9.8% sack rate; NO generates 7.9% [dossiers, nflverse through W14].
- **Fair-lines script:** components SRS 6.01, DVOA 6.35, YPP 1.68, HFA 1.5, NO adjustment -2.5 (Rattler). Model line -9.3, fair -7.9, edge 1.4. Fair total 44.1 (+1.1 over). That model-total edge is **not a reason** (backtest 11-23 at 2+), and it carries no Irving adjustment.
- **Secondary matchups:** NO's passing targets get a "high" vulnerability tag vs TB's secondary (Winfield out, Benjamin Morrison IR). TB's targets get "medium" vs NO's (Emerson out, Rejzohn Wright IR). The coverage-note coach names are stale and ignored.
- **My view:** TB by **8.5**. That is the model's 9.3, plus 0.75 toward NO for Irving (not in the model), minus 0.25 for NO's LB losses, regressed slightly for TB's #24 offense. Total view **42**: market drop plus a less efficient TB rushing attack.

**Simulator** (`margin-simulator.mjs`, selftest passed):

| Run | Home line / total | margin_adj / total_adj | TB cover | Under (excl push) | TB win |
|---|---|---|---|---|---|
| Baseline | -6.5 / 43 | 0 / 0 | 50.0% | 50.0% | 70.6% |
| Adjusted (BKR = SC line) | -6.5 / 43 | +2.0 / -1.0 | **55.5% raw → 53.0% shrunk** (no-vig 50.4%) | **53.1% raw → 52.1% shrunk** (no-vig 51.1%) | 75.1% raw → 73.2% shrunk (no-vig 71.4%; breakeven at -281 is 73.75%) |

The SuperContest run is the same as the adjusted run because the contest line equals BKR.

## Expert / podcast / article

- **NO +6.5:**
  - Andrew Erickson, BettingPros best bet. The article and the YouTube video are **one opinion**.
  - Simon Hunter, Sharp or Square (bet a little now, hoping for +7).
  - Brandon Kravitz, Action Network.
- **TB:** Pro Football Talk predicts TB 30-23. That margin of 7 covers -6.5. Its total of 53 is a flag only.
- All of these are spread/ML picks, so they are **context_only (S6)**. The podcast files are still **pending Andy's review**, so they are unapproved context.
- The fair-lines file flags 3 expert votes on NO (`dissent_flag: true`). The dissent is noted, but it carries no weight.
- AN trends (context only): Saints 6-0 ATS on the road at TB since 2020; TB 13-29-1 ATS at home over five seasons; Rattler 2-13 ATS as an underdog; 6+ point favorites 27-11 ATS since W9; TB 8-0 to the Over vs backup QBs.

## Counter-case

- **Against TB -6.5:**
  - TB's offense is below average (#24 EPA) and loses its best runner.
  - TB is 2-5 at home and 3-6 in one-score games.
  - TB is coming off an emotional last-second 33-32 win at BAL.
  - A divisional road dog with a pass-heavy, garbage-time-friendly QB is a classic backdoor cover.
  - The line held -6.5 through the Irving news, so the market may already rate TB lower than the model does.
- **Against Under 43:**
  - Both secondaries are depleted.
  - Rattler interceptions create short fields.
  - NO's last game produced 87 points.
  - League Overs are 111-97.
  - The model's own fair total is 44.1.
- **Against passing on the ML:** if Rattler's turnover rate holds, TB's true win probability could exceed 75%.

## Ambiguity / missing data

- `missing_inputs[]` is empty. `expert_picks_pull` is empty.
- FTN data is through W12 (stale).
- ESPN's feed lists WR Jalen Moreno-Cropper as Questionable, but he is not on the Saints' Friday report. Treat him as unverified.
- The secondary file lists TB WR Jalen McMillan as a target, but he is not in TB's projected starters. Unverified (no effect on sides).
- The power-ratings attribution note says "prior-season" while showing 13 games played in 2026. Treated as current.
- The Irving adjustment (0.75) is my judgment. The 2+ edge backtest (W3-10: 24-16) is not proven, and this edge is model-led.

## Pre-kickoff delta checklist

1. **Inactives (Sun 8:30 AM PT):** Anzalone and Elliss as above. Any surprise TB skill-player inactive is a shade toward NO.
2. **Spread:** TB -7 = LEAN TB (edge 0.75). TB -4.5 or shorter = **PLAY**. TB -9 or more = flip to a NO LEAN.
3. **Total:** 44 or higher strengthens the Under LEAN. 42 = neutral. 41.5 or lower = Over LEAN.
4. **Weather:** the forecast is 65°F, 12.9 km/h wind (gusts 15.8), 0% precipitation. If wind reaches 15+ km/h, the Under is eligible for PLAY review.
5. **ML:** TB -255 or better makes it a LEAN.

## Gate notes

- Roster: PASS, 1.9 h old at queue build. Not rerun.
- Kickoff is in the future, so this is not a retrospective.
- Player teams, roles and statuses come from operator notes, the packet, and Friday reports from team and beat sources. Nothing is from memory.
- The Friday injury step used one web search plus two page reads.
- Podcast pick files are unapproved and treated as context only.
- Splits and AN trends are context only.
- The fair-lines file's market_total of 42.5 (DK) differs from BKR's 43. I priced from BKR.
- Coach names in the secondary notes are stale and ignored. The dossiers are authoritative (Kellen Moore / Todd Bowles).
