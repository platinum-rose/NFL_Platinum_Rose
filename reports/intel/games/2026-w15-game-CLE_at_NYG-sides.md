# CLE @ NYG — Week 15 game synthesis, pass `sides`

- As of: Fri 2026-12-18 ~6:20 PM PT (generated 2026-12-19T02:20Z)
- Kickoff: Sun 12/20 10:00 AM PT, MetLife Stadium (open air). Inactives come out about 8:30 AM PT Sunday.
- Packet built: 2026-12-19T02:13:36Z (`scratch/w15-game-synthesis-queue-sides.json`). roster_vet: **PASS**, 1.9 h old at build.
- Prices: BKR per-game board `data/generated/props/bookmaker-live-2026-12-18-browns-at-giants.json` (capturedAt 2026-12-19T02:04:34Z, 6:04 PM PT). It matches the gamelines paste `bookmaker-gamelines-2026-12-18-week15.raw.txt` (02:02:33Z, 6:02 PM PT).

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair line | Edge | Play-to / sensitivity |
|---|---|---|---|---|---|---|
| SPREAD | **CLE +3 (-114)** | **LEAN** | model | NYG -1.3 | 1.7 pts toward CLE | Becomes a PLAY at CLE +3.5 (edge 2.2). A LEAN at +3 and at +2.5 (edge 1.2). At -114 the shrunk cover probability (53.1% excluding pushes) is about breakeven (53.3%), so prefer +3 at -110 or better, or the no-juice contest line. |
| TOTAL | **Under 41 (-103)** | **LEAN** | matchup | 40.0 (my view; the fair-lines model says 42.0) | 1.0 pt toward the Under | A LEAN down to 40.5; at 40 or lower it is a coin flip. It becomes a PLAY only if the kickoff wind forecast reaches 15+ km/h sustained. |
| MONEYLINE / SU | PASS (thin value on CLE +137) | PASS | model | CLE 43.3% shrunk vs 41.2% no-vig | +1.1 prob pts | It would take CLE +150 or better to become a LEAN. |
| SuperContest | CLE +3 (contest line NYG -3.0, same as BKR) | candidate y, low priority | model | — | 1.7 | Contest scoring is no-juice, so the price problem goes away. |
| Pool (SU / confidence) | **NYG** straight-up | confidence **3/16** | — | NYG wins about 55% raw (56.7% shrunk) | — | Low-confidence SU pick. Do not lean on it in confidence pools. |

Card-fit: parlay_leg_ok **n** for both (LEANs never go into a cash parlay). standalone_preferred **n** (no edge reaches 2.0).

## Game script

Two teams on backup quarterbacks meet in a playoff-leverage game. Andy confirmed both starters: CLE Shedeur Sanders, NYG J.J. McCarthy [Source: packet `qb_operator_notes`, scratch/w15-qb-confirmations-1218.md 12/18 3:28 PM PT]. CLE's offense is short and quick: a league-low 4.1 air yards per attempt last week, 30/33 for 235 [Source: packet `article_notes` Sharp Football worksheet 12/16; `news_notes` ESPN 12/13]. It meets a NYG pass rush that ranks among the weakest (FTN SK% 5.2%, through W12, stale) [Source: dossiers NYG.md]. NYG's offense is coming off 10 points at SEA and 23 vs SF [Source: NYG.md game log]. It now faces a CLE defense ranked #11 in EPA/play (-0.021) with an 8.3% FTN sack rate [Source: CLE.md]. The NYG line is missing OT Francis Mauigoa (Out) and C Bryan Hudson (IR; John Michael Schmitz returns) [Source: Browns official injury report, live fetch 12/19 02:19Z; ESPN 12/17]. Likely script: a field-position game in the low 20s for each team, decided late. CLE has gone 6-3 in one-score games and NYG 6-2-1 [Source: dossiers].

## QB / availability (final Friday designations)

Official Friday report, from clevelandbrowns.com REG-15 (live fetch 2026-12-19T02:19Z, both teams):
- **CLE Out:** RB Quinshon Judkins (concussion; second straight game missed, Raheim Sanders leads the backfield again [Source: `news_notes` Rotowire 12/18]); DT Mike Hall Jr. (concussion).
- **CLE Questionable:** WR Denzel Boston (concussion/quad; DNP, DNP, then limited Friday).
- **CLE no designation (full practice Friday):** TE Harold Fannin Jr., T Tytus Howard, C Elgton Jenkins, DT Maliek Collins, DE Jared Verse, DE Isaiah McGuire. LB Carson Schwesinger is not on the report, contrary to a podcast claim.
- **NYG Out:** WR Darnell Mooney (knee), OT Francis Mauigoa (shoulder). C Bryan Hudson is on IR.
- **NYG Questionable:** CB Korie Black (groin; full practice all week).
- **NYG no designation:** G Jermaine Eluemunor (limited Thu and Fri), S Jevon Holland, WR Xavier Gipson, WR Malachi Fields, TE Isaiah Likely. DT Darius Alexander missed Friday for a personal reason.

Scenarios:
- **If Boston is inactive:** CLE loses its listed alpha X receiver [Source: `secondary_matchups` CLE offense target list]. Take about 0.3 off the CLE side and add some strength to the Under. The CLE +3 LEAN stays a LEAN.
- **If Boston plays:** the setup is unchanged. NYG's secondary vulnerability is tagged "high" (slot CB Greg Newsome II plus three other CBs on IR), which helps CLE's WRs [Source: `secondary_matchups`, severity 7.09].
- NYG kicker change: Ben Sauls replaces Dominic Zvada, who had 8 missed FGs [Source: `news_notes` ESPN 12/16].

## Market

- **AN open** (Sun 12/13 5:00 PM PT): NYG -2.5 (-116), total 37.5, ML NYG -144 / CLE +122 [Source: packet `market.an_opener`].
- **BKR now** (6:04 PM PT 12/18): NYG -3 -102 / CLE +3 -114, o41 -113 / u41 -103, ML NYG -152 / CLE +137.
- **Movement:** the spread moved 0.5 toward NYG, but BKR now charges the juice on **CLE +3**: no-vig CLE +3 is 51.3%, so BKR is guarding the dog at the key number. The total is up **3.5** and the ML up about 8 cents toward NYG. DK (ESPN feed 12/18 5:50 PM PT): NYG -3 -104, total 41.5 [Source: fair-lines-w15-fri2.json `market_prices`].
- **BKR vs contest line:** contest NYG -3.0 = BKR -3. No gap. Captured 12/17 [Source: `market.supercontest_line`].
- **Splits (context only, S13; not a reason):** about 71-75% of bets and money on CLE ATS; over 79-83% of tickets and money [Source: `splits` AN 12/17 05:19Z; `an_primer.public`]. On the ML, NYG draws 56% of bets but only 32% of money. Sharp claims conflict: Caesars reports sharp money on CLE +3 (X bookmark 12/17), while a Sharp or Square host says wiseguys bet NYG -2.5 early. Neither is used.

## Quantitative

- **Power ratings:** CLE SRS -1.41 (#18), NYG -2.45 (#20). Pythag win%: CLE .491, NYG .457. The market rates both teams above the model: CLE +0.32z, NYG +0.45z [Source: packet `power_ratings`].
- **Fair-lines model** (fri2, 02:13Z): model line NYG +0.4, meaning CLE by 0.4 (SRS -1.04, DVOA -1.82, YPP -3.67, HFA +1.5, QB adjustments -0.5 each side). Fair line = **NYG -1.3**, edge **1.7 toward CLE**. Fair total 42.0 [Source: reports/intel/w15-model/fair-lines-w15-fri2.json]. The model disagrees with the expert votes (NYG 4; dissent_flag true).
- **Prediction markets** (context): NYG 67% to win the division and 68% to make the playoffs; CLE 73% to make the playoffs [Source: `prediction_markets`].
- **Secondary matchups:** NYG pass D is "high" vulnerability (7.09). CLE pass D is "watch" (1.35); Damarri Mathis is on IR [Source: `secondary_matchups`]. Coach names in those notes are ignored (gate 7).

**Simulator** (`margin-simulator.mjs`; self-test passed):

| Run | Home line / total | margin_adj / total_adj | CLE cover (excl push) | Push | Under (excl push) | NYG win |
|---|---|---|---|---|---|---|
| Baseline | -3 / 41 | 0 / 0 | 50.0% | 8.2% | 50.0% | 60.1% |
| Adjusted (BKR = contest line) | -3 / 41 | -1.7 / -1.0 | **54.8%** | 8.2% | **53.1%** | 55.8% (54.5% excl tie) |
| Play-to check | -3.5 / 40.5 | -2.2 / -0.5 | 55.8% | 0 | 51.5% | — |
| If -2.5 returns | -2.5 / 41 | -1.2 / 0 | 53.1% | 0 | — | — |

- **Adjustments.** margin_adj -1.7 = fair line -1.3 minus market -3 (model basis). I add no extra judgment points. Mauigoa's absence plus CLE's pass rush offsets Judkins and Hall being out for CLE.
- total_adj -1.0 is my matchup view: CLE's road offense and CLE's defense outweigh NYG's leaky TD rate.
- Shrunk probabilities: CLE +3 53.1% (raw 54.8%, no-vig 51.3%); Under 41 51.0% (raw 53.1%, no-vig 48.9%); CLE ML 43.3% (raw 45.5%, no-vig 41.2%).

## Experts / podcasts / articles (all context only under S6; none count)

- **NYG side:** Wes Reynolds (VSiN best bet, NYG -3 -102), Chad Millman (Sharp or Square best bet, NYG -2.5), Simon Hunter (NYG -3, plus an NYG ML round-robin leg), Steve Fezzik (NYG -2.5 Splash contest), John Jastremski (Action Network contest, NYG -2.5), Action Network preview (NYG -3), PFT (NYG 23-20 SU).
- **CLE side:** PFF "data-backed" piece (Browns have value; Sanders has no turnover-worthy plays under pressure; NYG has few answers vs man coverage, 12/18). ESPN early pick Browns +2.5 at -102 (12/14; the line is now +3 at -114, so half a point better but 12 cents worse). Dave Tuley, Browns +9 in teasers.
- **Total:** Andrew Erickson, Over 40.5 (-117) as a best bet. It is flag_only, and BKR has since moved half a point against it to 41.
- **Props context:** ESPN McCarthy Under 213.5 passing yards (-111); Seth Walder's bold call that Nabers stays under 29.5. Both are relevant to the props pass.
- The podcast files (YouTube and publisher transcripts) are still pending Andy's review, so I treat them as unapproved context.
- All of these were checked as CLE@NYG Week 15 items.

## Counter-case

- **CLE +3 (why NYG is right):** NYG's lookahead line was -3.5/-4 before back-to-back losses to SF and SEA, so this is a buy-low spot. CLE is 2-4 away and scores a league-low 1.43 points per drive on the road [Source: Sharp worksheet note]. This is CLE's first road game since W9. CLE is without its RB1 and its WR1 is questionable. The 1.7-point edge is model-only; the W3-10 record of 2+ point edges (24-16) is not yet proven, and this edge does not even reach 2.0. NYG is playing for the division lead.
- **Under 41 (why the Over is right):** NYG's last five games all reached 41+ (about 50 points per game on average). NYG allows a 6.6% passing TD rate (29th) [Source: Sharp worksheet]. NYG's weak pass rush gives Sanders a clean pocket. The fair-lines model sits at 42.0. Overs are 53.4% league-wide this season. Wind of 14 km/h is not a factor.
- **ML PASS / NYG SU:** CLE is the better team by SRS, and if NYG's offense repeats its last two weeks, CLE wins outright.

## Ambiguity / missing data

- The AN opener total is 37.5 (12/14 01:24Z), but `an_primer.game.total_open` says 39.5. Total movement is either +3.5 or +1.5.
- The availability feed stamps the Watson and Dart IR rows `published_at` 2026-12-19T07:20Z, which is in the future: a feed timestamp bug. Their statuses are confirmed by the operator notes.
- The packet field is named `youtube_picks_approved`, but the coordinator says these picks are unapproved. I treated them as unapproved.
- FTN team tables run only through W12 (stale). Fair-lines `meta.inputs.availability` cites a 12/02 file, so QB adjustments came from the operator notes.
- Eluemunor's starting role is unverified; I make no role claim.

## Pre-kickoff delta checklist

1. **CLE +3.5 appears at BKR** → spread becomes a **PLAY**, at any price -115 or better.
2. **CLE +3 goes to -120 or worse** → no value at BKR. Keep it as a contest-only lean.
3. **NYG -2.5 returns** → still LEAN CLE (edge 1.2), but the push protection is gone.
4. **Boston inactive (about 8:30 AM PT Sunday)** → CLE side drops about 0.3; the Under strengthens.
5. **Eluemunor or Korie Black inactive** → small extra NYG downgrade (OL / CB depth).
6. **Sunday kickoff forecast with sustained wind of 15+ km/h** → Under PLAY criteria met.
7. **Total at 42+** → the Under lean improves. **Total at 40 or lower** → the Under lean is marginal.
8. **Any QB change** (neither starter has a designation) → rerun.

## Gate notes

1. missing_inputs: none.
2. Roster: PASS, 1.9 h old at packet build (slate totals: INFO 1, UNVERIFIED 2; none flagged for this game).
3. Kickoff has not passed.
4. Player facts come from qb_operator_notes and the official Friday report. Jared Verse (DE) is listed on CLE's official report, which settles the feed's "UNKNOWN" row.
5. QBs are confirmed, so no QB scenario swings the pick. The Boston scenario is listed above.
6. The Friday injury report was done with one web search; the result pages were cached and pre-Friday, so I did a live fetch of clevelandbrowns.com REG-15, which carries both teams' Friday designations.
7. DC names in `secondary_matchups` were ignored. HCs per the dossiers: Todd Monken (CLE), John Harbaugh (NYG).
8. Under PLAY gate: McCarthy replacing Dart is a named QB downgrade, but he started W12-14. It is already in the -0.5 adjustment, and the total rose through it. I do not treat it as new, so the Under stays a LEAN.
