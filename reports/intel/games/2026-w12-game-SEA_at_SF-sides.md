# Platinum Rose W12 game synthesis: SEA @ SF (pass: sides)

- **As of:** Sun 11/29/2026 ~1:00 AM PT | **Kickoff:** Sun 11/29 1:25 PM PT (Levi's Stadium, open-air) | **Inactives:** ~11:55 AM PT
- **Packet built:** 2026-11-29T08:49Z | **roster_vet:** BLOCK (3 MISMATCH / 4 UNVERIFIED, age 0.0h). Treat affected players as unverified.
- **Slate:** w12-slate.json drafted by Claude, not yet confirmed by Andy.

## Recommendation box

| Market | Pick @ book | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| **SPREAD** | **SF +2 -112 (BKR 11/28 5:13 PM PT)** | **PLAY** (model-only, thin price) | model | SF -0.9 | +2.9 pts vs BKR | PLAY to SF +1.5 -110; LEAN at SF +1 or SF +1.5 at -120 or worse |
| **TOTAL** | **Under 42.5 -114 (BKR)** | **LEAN** | news (Purdy OUT) | 41.3 (not a reason) | +1.2 pts | Becomes PLAY at u42.5 -105 or better, or 43+; stays LEAN to 41.5; at 40.5 (BOL) the edge is gone |
| **MONEYLINE / SU** | SF +110 (BKR) | **PASS** | model | SF ~49-50% | ~+0.7 prob pts (shrunk) | n/a |
| **SuperContest** | **SEA +3** (contest line SF -3) | candidate: **yes** | model | SF -0.9 | +2.1 pts vs contest | Same model, different number |
| **Pool (SU / confidence)** | SF SU (coin flip) | 2 / 16 | model | | | |

Sim (BKR SF +2, margin-adj +2.0): SF cover 55.4% excl push, raw. Shrunk to the no-vig 50.9% that is **53.1%**. Break-even at -112 is 52.8%, so the price is thin. The 2.0+ point rule makes this a PLAY. Backtest: W3-10 2+ point edges went 24-16, not yet proven. This edge comes from the model alone. [Source: reports/intel/w12-model/fair-lines-w12.json row SEA@SF, 2026-11-29T06:19Z; scripts/intel/margin-simulator.mjs]

## Game script

Two of the league's best defenses meet. Sharp Football ranks SEA (4.0) and SF (4.6) 1st and 2nd in yards allowed per play. [Source: packet news_notes, Sharp Football Worksheet 2026-11-26]. With Purdy out, SF plays Shanahan's ball-control game: under-center play-action, McCaffrey volume and quick game for Mac Jones. SEA is bringing Darnold back from two missed games (quad) behind an OL missing RT Abraham Lucas and G Quenton Nelson. The likely game has few possessions, field position and turnovers decide it, and a one-score finish is near-certain. The W5 meeting (SF 32-29 at SEA) went over 46.5 only because of seven combined giveaways and a defensive/ST TD on 520 total yards. That result is a variance warning, not a scoring baseline. [Source: data/archive/2026/season/team-weeks.csv W5]

## QB / availability

**Official final report (49ers.com Week 12 page, fetched 11/29):**
- **SF OUT:** QB Brock Purdy (ankle), WR Jordan Watkins (groin).
- **SF QUESTIONABLE:** WR Mike Evans (Achilles), LB Dre Greenlaw (neck), DB Siran Neal (knee/foot), OL Austen Pleasants (knee), CB Upton Stout (shoulder/neck).
- **SEA OUT:** OT Abraham Lucas (ankle), G Quenton Nelson (knee), DT Jarran Reed (toe). No other SEA designations. Darnold and Smith-Njigba carry no designation.

[Source: https://www.49ers.com/team/injury-report/ ; packet availability (ESPN injuries API 11/27-28)]

- **Mac Jones starts** per Shanahan [Source: packet news_notes, ESPN 2026-11-27T23:05Z; Rotowire]. In 8 starts for an injured Purdy in 2025 he went 5-3, completed 69.6% of his passes and threw 13 TD against 6 INT. He has no 2026 snaps. [Source: packet article_notes 14495]
- **Darnold "ready to roll"** after practicing fully all week [Source: ESPN 2026-11-28T01:02Z]. The model *docks* SEA 1.0 for Darnold vs Lock, because Lock posted +0.303 EPA/dropback on 98 dropbacks against Darnold's -0.060 on 228. Another 0.5 comes off for Lucas, Nelson and Reed. [Source: fair-lines meta.adjustments.SEA]
- **If Darnold is a surprise inactive** (Milroe or Lock starts), the model's SEA scenario of -3.5 moves fair to SF -1.9 and the SF edge to +3.4.
- **If Evans is OUT:** SF's boundary and deep threat thins further for a backup QB, which supports the Under and does little to the side. The fair-lines row already includes Evans Q.

## Market

- **AN open (Sun 11/22 5 PM PT, before Purdy's injury):** SF -2.5 -118, total 46.5, ML SF -149.
- **BKR 11/28 5:13 PM PT:** SEA -2 -104 / SF +2 -112, o42.5 -102 / u42.5 -114, ML SEA -125 / SF +110. The BKR prop board (capturedAt 01:16Z) matches. [Source: data/generated/props/bookmaker-gamelines-2026-11-28-week12.raw.txt; bookmaker-live-2026-11-28-seahawks-at-49ers.json]
- **BetOnline 8:10 PM PT:** SEA -1.5 -110, total **40.5** (o -115 / u -105), ML SEA -120 / SF +100. [Source: betonline-live-2026-11-29-seahawks-at-49ers.json 04:10Z]
- **Movement:** the side moved 4.5 points toward SEA, the size of a Purdy discount. The total fell 4 points at BKR and 6 at BOL. Note BKR's total was 2 points higher than BOL's three hours later, so check BKR for staleness before acting.
- **SuperContest line:** SF -3, 5 points away from BKR's SF +2. The contest locked before the market fully priced Purdy OUT. Treat the two as separate decisions.
- **BKR team totals:** SF o/u 20.5, SEA o/u 21.5.
- **Splits (context only, S13):** SF spread 68% of bets / 62% of money, Over 79% / 76%, SF ML 89% / 78% (AN 11/28 03:07Z). Not a reason for anything.

## Quantitative

- **Power ratings:** SF SRS 10.57 (1st), 9-1, model rank 2. SEA SRS 4.76 (9th), 6-4, model rank 9. [Source: team-power-ratings-2026.json]
- **FTN (11-24 export; DVOA blank, so the model uses the 11-20 export):** SF offense +0.229 EPA/play, but passing +0.391 EPA/dropback is almost all Purdy. SF defense is middling: -0.045 EPA/play, 4.2% sack rate, 20.6 points allowed per game. SEA defense is elite: -0.113 EPA/play, 17.5 points allowed per game, 7.5% sack rate and 36.3% pressure rate. SEA offense: -0.022 EPA/play and 16 turnovers. [Source: ftn-stats-iq-weekly-synthesis-context-latest.json, 2026-11-24]
- **Fair-lines components:** SRS 5.8, DVOA 6.07, YPP 2.34, HFA 1.5, ADJ SF -5.0 / SEA -1.5. That gives a model line of SF -3.2 and a fair line (halfway to market) of SF -0.9.
  - Purdy discount scenarios: -3.5 gives fair SF -1.6 (edge +3.1); -6.5 gives fair SF -0.1 (edge +1.6, **LEAN**).
- **Secondary matchups:** SF zone shell (Cover 3/4). Tags: slot, TE-middle and underneath boosts for Kupp, Smith-Njigba and Barner. SEA secondary tier "medium" (Julian Neal and Bud Clark on IR). The SF target list still includes Brandon Aiyuk, who was released 11/23, so that list is stale.

| Sim run | SF cover | SEA cover | Over | Under | SF win |
|---|---|---|---|---|---|
| BKR SF +2 / 42.5, baseline | 50.0% | 50.0% | 50.0% | 50.0% | 45.1% |
| BKR SF +2, margin +2.0, total -1.0 | **55.4%** | 44.6% | 47.0% | **53.0%** | 50.4% |
| BOL SF +1.5 / 40.5, margin +2.0 | 55.2% | 44.8% | 50.0% | 50.0% | 51.6% |
| Contest SF -3, baseline | 50.0% | 50.0% | | | 60.1% |
| Contest SF -3, margin -2.0 | 44.3% | **55.7%** | | | 55.0% |

Cover figures exclude pushes. Push rate at -3 is 8.2%.

**Adjustments:**
- **Margin +2.0 (SF), at the soft cap.** The halfway fair line implies +2.9. I trimmed it because the model and the market disagreed about these teams before Purdy got hurt. The model had healthy SF at about -6.7 and the market opened SF -2.5. Some of the "edge" is that old disagreement, not Purdy news.
- **Total -1.0:** fair 41.3 against 42.5.

## Expert / article agreement (all context_only or flag_only; none count)

- **For SEA:**
  - Dave Tuley (VSiN), SEA +3.5. Tuesday 11/25, before Purdy was ruled out; the line has since moved 5.5 points.
  - Matt Youmans (VSiN), SEA -1 (11/28, after the news).
  - PFT predicted SEA 27-23.
- **For SF:** Zachary Cohen (VSiN), SF -3 and ML -135, Thursday 11/26 while Purdy was still uncertain. Stale.
- **Total (flag_only):** Andrew Erickson (BettingPros), Under 44.5. That price is now gone.
- Matt Bowen (ESPN) "early" piece: side not captured.

No approved YouTube or podcast picks this week.

## Counter-case

- **Spread (SF +2):** the market moved 4.5 points and may still be underpricing how much of SF's 9-1 was Purdy, since SF's passing EPA is elite only with him. Mac Jones faces the NFL's best pass defense, with SEA allowing 16.8% of passing plays to go 10+ yards, 1st. If SEA's pass rush (36% pressure rate) wins against a backup, SEA covers easily. The model's SF edge is model-only and drops below the PLAY line if the true Purdy discount is about 6.5.
- **Under 42.5:** turnovers and short fields made the W5 game a 61-point over. The two defenses' EXP% allowed is low, but return TDs and short fields don't care about that. SEA team total 21.5 is reachable if Jones throws two interceptions.
- **SC SEA +3:** a 3-point SF win pushes, which is 8.2% of outcomes. SF at home with McCaffrey can grind out 24-20.

## Ambiguity / missing data

- Action Network primer missing. Weather file missing (Open-Meteo blocked; Levi's is open-air, so check wind and rain before kickoff). No W12 podcasts or YouTube.
- W12 team dossiers referenced by the packet (`data/generated/team-dossiers/2026-w12/`) **do not exist**. Not opened; coaching names come from news only.
- FTN DVOA column is blank in the 11-24 export.
- roster_vet is BLOCK. `latest.json` lists McCaffrey, Keenan Allen and others as "UNKNOWN" (a known feed bug). The official SF report does not list them.
- Model penalizes Darnold vs Lock. A small sample could flip the sign.

## Pre-kickoff delta checklist

1. **Inactives ~11:55 AM PT:** Darnold active? (If not, the SF edge grows.) Evans? Greenlaw/Stout?
2. **BKR spread:** SF +1.5 is still a PLAY at -110 or better. At SF +1 or worse, or at -120 or worse, it is a LEAN.
3. **BKR total:** if it falls to 41 or 40.5 like BOL, the Under is a LEAN with no edge. At u42.5 -105 or 43+, it is a PLAY.
4. **Weather:** rain or wind 15+ km/h at Levi's strengthens the Under (makes it a PLAY).
5. **SC:** SEA +3 holds on the model regardless of market movement.

## Gate notes

- missing_inputs: Action Network primer. Weather, YouTube picks and W12 dossiers are also absent. The total is capped at LEAN partly for this reason.
- roster_vet BLOCK: affected players are unverified. No props in this pass.
- Kickoff not passed: forward pick.
- QB facts come from news (ESPN, Rotowire) and the official 49ers.com injury report. `qb_operator_notes` is empty (no Andy-confirmed note).
- Market split: BKR (5:13 PM) vs BOL (8:10 PM); the fair-lines market used BOL.
- SuperContest line (SF -3) is treated separately from the market.
- Secondary feed lists the released Aiyuk; ignored.
