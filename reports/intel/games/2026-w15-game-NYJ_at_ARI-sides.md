# NYJ @ ARI: Week 15 game synthesis, pass `sides`

As of Fri 2026-12-18 ~6:20 PM PT (02:20Z 12/19) · Kickoff Sun 12/20 1:05 PM PT (21:05Z), State Farm Stadium (retractable roof) · Packet built 2026-12-19T02:13:36Z · roster_vet **PASS** (roster source 2026-12-18T23:34Z, 1.9 h old at build) · Inactives due **11:35 AM PT Sun**.

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| **SPREAD** | **ARI +5.5 -106** | **LEAN** | model | ARI +5.2 | 0.3 pts | LEAN at +5.5 or better. PLAY only at ARI +7.5 (needs fair edge 2.0+). Neutral at +5. Flips to NYJ at +4.5 |
| **TOTAL** | **Over 43.5 -107** | **LEAN** | matchup | 44.7 | 1.2 pts | LEAN to 44. Neutral 44.5–45. Flips to Under at 45.5+ |
| **MONEYLINE / SU** | NYJ to win SU. ML **PASS** (NYJ -246 / ARI +216) | PASS | model | ARI win 31.0% (no-vig 30.8%) | ~0 | none |
| SuperContest | NYJ -4.5 (contest line) is the contest-side value, 0.7 pts. **Not a candidate** (n) | | | | | |
| Pool | SU **NYJ**, confidence **9/16** (market ranks it 10th of 15 remaining) | | | | | |

BKR prices are from the per-game board, captured 2026-12-19T02:06:29Z. They match the gamelines paste (02:02:33Z): NYJ -5.5 -110 / ARI +5.5 -106, o/u 43.5 -107/-109, ML -246/+216. [Source: data/generated/props/bookmaker-live-2026-12-18-jets-at-cardinals.json; bookmaker-gamelines-2026-12-18-week15.raw.txt]

## Game script
Arizona comes off its bye with Kedon Slovis making his second straight start. In Week 13 he went 17/23 for 309 yards, 3 TD and 1 INT in a 39-38 win over PHI, and Tyler Allgeier ran 29 times for 141 yards. [Source: packet news_notes/article_notes, PFT 2026-12-16; availability ESPN 2026-12-07]

Expect ARI to run Allgeier heavily and protect Slovis. The Jets should move the ball against a defense that allows 2.94 pts/drive at home (31st). ARI's starting FS Andrew Wingard is on IR, which tags the matchup `deep_pass_boost` / `slot_wr_boost` (NYJ-offense vulnerability tier "high"). [Source: Sharp Football worksheet 2026-12-17; secondary_matchups sec_340208735bba018d]

NYJ's red zone limits their ceiling. They convert 40% of red-zone trips into TDs. OC Frank Reich said 12/17 that he has "underperformed" there, and Jason Sanders went 5-for-6 on FGs in the 24-22 loss to DEN. [Source: NYJ dossier; ESPN 2026-12-17; availability ESPN 2026-12-14]

Base case is NYJ by 4–7 with FGs in place of TDs. That spread of margins is why +5.5 is barely live.

## QB / availability
- **QBs (Andy-confirmed):** NYJ Geno Smith, ARI **Kedon Slovis**. [Source: scratch/w15-qb-confirmations-1218.md 3:28 PM PT] Coach Mike LaFleur called it "a fluid situation." Carson Beck (back) is the backup, LP all week and **Questionable**.
  - If Slovis is pulled or hurt, Beck enters. The fair-lines file already prices a Beck-Q downgrade (-1.5 for ARI).
- **Final Friday report** [Source: azcardinals.com/team/injury-report/week/reg-15; newyorkjets.com Friday 12/18 report]
  - **NYJ:** OUT DE Tyler Baron (knee) and G Anez Cooper (shoulder). QUESTIONABLE LB Marcelino McCrary-Ball (ankle, FP all week) and OT Max Mitchell (concussion, FP Thu/Fri). WR Adonai Mitchell (hip) and DT Harrison Phillips (ankle) have no designation. Dossier also lists OL Blake Freeland Out.
  - **ARI:** QUESTIONABLE QB Carson Beck (back), RB **Jeremiyah Love** (ankle, LP Wed–Fri) and S **Wydett Williams Jr.** (knee, **DNP Fri**). TE Teagan Quitoriano (hamstring) was LP Friday with no designation. CB Max Melton, LB Cody Simon, OLB Eku Leota, RB Bam Knight and OL Jon Gaines II were all FP Friday with no designation. James Conner is not on the report; FantasyPros lists him out (12/17).
- **If Love is active**, ARI's run game gets a second legit back. That is mildly pro-ARI (+0.3) and pro-Over.
- **If Williams Jr. sits** alongside Wingard (IR), the safety room is thin. That is pro-NYJ passing and pro-Over.
- **If Max Mitchell sits**, NYJ's OL cluster deepens (Cooper and Freeland already out). That is pro-ARI and pro-Under.

## Market
| | AN open (Sun 12/13 5 PM PT) | BKR now (02:06Z 12/19) | Move |
|---|---|---|---|
| Spread | NYJ -3.5 (-115 home) | NYJ -5.5 -110 | **2.0 toward NYJ** (through 4 and 5) |
| Total | 45.5 | 43.5 | **-2.0** |
| ML | NYJ -179 / ARI +147 | -246 / +216 | toward NYJ |

- **SuperContest:** NYJ -4.5, locked 12/17. That is 1 point cheaper on NYJ than BKR. [Source: data/supercontest/week-15-lines.json]
- **Splits (context only, S6/S13):** AN 12/17 had NYJ 54% of bets / 58% of money and the Over 74%/77%. The primer had NYJ 53/60 and the Over 72/79. These are not a reason for any pick.
  - The total fell 2 points against Over-heavy tickets. That is market data I record as a counter-case, not a sharp signal.

## Quantitative
- **Power ratings:** NYJ SRS -3.86 (#22), net -3.7 ppg. ARI SRS -8.46 (#31), net -10.8 ppg, Pythag 0.255. ARI is 3-1 in one-score games, about 0.7 wins above Pythag. [Source: team-power-ratings-2026.json]
- **EPA/play:** NYJ offense 0.001 (#16) vs ARI defense 0.088 (#29). ARI offense -0.068 (#26) vs NYJ defense 0.033 (#22). Turnover margin is NYJ +5 vs ARI -6.
- **Sack rates:** NYJ generates 8.7%; ARI allows 7.3%. [Source: dossiers, nflverse W14]
- **Prediction markets (context):** median win totals are NYJ 6.25 and ARI 5.78. Both ladders are coherent and show no divergence.
- **FTN (stale, NYJ through W12, ARI through W13):** NYJ 59.2 plays/g, ARI 63.5. ARI's offensive explosive rate is 6.3%.
- **Fair-lines model** [Source: reports/intel/w15-model/fair-lines-w15-fri2.json, 02:13Z]:
  - Base model line ARI +5.8 (components SRS -4.6, DVOA -6.5, YPP -6.98, HFA +1.5, ARI Beck-Q adj -1.5).
  - The model file's own Slovis-start scenario gives fair ARI +5.2.
  - Base total 45.8, fair total 44.7.
- **My view:** ARI +5.0. That is base 5.8 with about half of the Beck-Q penalty restored, because Slovis is the confirmed starter coming off a 309-yard game. Fair = halfway to market = **ARI +5.2**.

| Simulator run (home=ARI) | margin_adj | total_adj | ARI cover | Over | ARI win (ex-tie) |
|---|---|---|---|---|---|
| BKR +5.5 / 43.5 baseline | 0 | 0 | 50.0% | 50.0% | 30.4% |
| BKR +5.5, fair-line view | +0.3 | +1.2 | 50.8% | 53.6% | 31.1% |
| BKR +5.5, raw model view | +0.5 | +2.3* | 51.4% | 57.0% | 31.6% |
| SC +4.5 baseline | 0 | 0 | 50.0% | — | 32.6% |
| SC +4.5, raw view | -0.5 | +2.3* | 48.65% (NYJ 51.35%) | 57.0% | 31.4% |

\*2.3 exceeds the 2.0 soft cap (under the 3.0 hard cap). It is the unmodified gap between the model's base total and the market.

**Shrunk halfway to no-vig:**
- ARI +5.5: 50.5% (raw 51.4%, no-vig 49.6%)
- Over 43.5: 53.4% (raw 57.0%, no-vig 49.8%)
- ARI ML: 31.2% (raw 31.6%, no-vig 30.8%)
- NYJ -4.5 at the contest line: 50.7% (raw 51.35%)

The selftest passed.

## Expert / podcast / article agreement
Every expert side pick here is **context_only (S6)** and none counts toward a pick.
- **NYJ side:** Steve Fezzik (Ross Tucker show) takes NYJ -4.5, his Splash line, with a power rating of 5. That is BKR -5.5 now. Dave Tuley (VSiN) uses NYJ in teasers.
- **ARI side:** Steve Makinen (VSiN) has "Cardinals +4.5" as a best bet; BKR now offers +5.5, a point better. PFT predicts ARI 24-21 straight up. Zachary Cohen (VSiN) uses ARI +8.5 as a teaser/parlay leg.
- **Totals (flag only):** Cohen has a "Jets & Over 37.5" alt-line combo, which is not comparable to 43.5.
- **AN trends (context):** ARI 23-8 to the Over at home over four seasons and 11-1 to the Over as a home dog of 4+. Geno Smith 19-7 to the Over indoors. ARI 2-12 ATS at home since 2025. NYJ 8-22-2 ATS vs NFC since 2020.
- The podcast extraction files are pending Andy's review. They hold nothing else on this game's sides or total.

## Counter-case
- **ARI +5.5:** ARI is the league's #31 rated team (-141 point differential) and is overperforming Pythag and one-score luck. Slovis's 309-yard game is a one-game sample against a PHI team with its own QB issues. The market moved 2 points toward NYJ after Slovis was named. ARI's -6 turnover margin with a backup QB is the obvious path to a two-score Jets win.
- **Over 43.5:** The market dropped 2 points despite Over-heavy tickets. ARI is starting a backup QB. NYJ's red-zone failures turn drives into FGs. NYJ's away games average 43 combined points, right on this number.
- **NYJ SU:** Arizona's 31% win probability is real. They have home games of 39-38 and a bye-week rest edge.

## Ambiguity / missing data
- The AN primer lists `total_open 40.5`; the packet opener (timestamped 12/14 02:58Z) says 45.5. I used the packet value.
- Projected starters list Jacoby Brissett, Josh Johnson and Beck as ARI QBs, which is stale. I deferred to Andy's operator note (Slovis).
- The dossier tags Jeremiyah Love "Injured Reserve," but the official Friday report has him Questionable. That is a feed misclassification.
- The fair-lines file's `market_prices` (o -102 / u -117, +199 / -240) are an older snapshot. I priced off BKR 02:06Z.
- FTN data is stale (W12/W13). The weather row is null; the roof makes it moot.

## Pre-kickoff delta checklist
- **11:35 AM PT inactives:**
  - Love active → nudges ARI and the Over.
  - Williams Jr. out → strengthens the Over lean.
  - Max Mitchell out → strengthens ARI and weakens the Over.
- **Spread:** ARI +6 or better firms the LEAN. **ARI +7.5 = PLAY threshold.** +5 is neutral; +4.5 or lower flips the lean to NYJ.
- **Total:** at 45+ drop the Over lean (45.5+ → Under lean). At 43 or lower the Over lean firms.
- **QB:** any report that Beck starts or Slovis is limited → re-run with the Beck-Q adj (fair moves back toward ARI +5.7).

## Gate notes
1. `missing_inputs[]` is empty.
2. roster_vet PASS (1.9 h; INFO 1 / UNVERIFIED 2 slate-wide).
3. Kickoff not passed.
4. QB/roles come from `qb_operator_notes` (Andy-confirmed). The projected-starter QB list is stale (see Ambiguity).
5. Final Friday injury reports were pulled from both team sites.
6. Coverage notes in `secondary_matchups` carry stale coach and player names (Gannon, Saleh, Gardner, Reed). I ignored them; the dossiers give HCs Aaron Glenn (NYJ) and Mike LaFleur (ARI).
7. A web result about the Jets "shutting down Garrett Wilson" is from a page dated Friday Dec 19. That is the 2025 calendar (12/19/2026 is a Saturday), and Wilson played W14 2026 and is not on the Week 15 report. I did not apply it.
8. Podcast pick files are unapproved; their picks are treated as context only.
9. The simulator total_adj exceeds the soft cap (noted above).
