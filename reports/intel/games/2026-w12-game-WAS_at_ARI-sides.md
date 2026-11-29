# WAS @ ARI — Week 12 game synthesis, pass: sides

As of Sun 11/29 ~1:00 AM PT (2026-11-29T08:55Z) · Kickoff Sun 11/29 1:25 PM PT (State Farm Stadium, retractable roof) · packet built 2026-11-29T08:49Z · roster_vet **BLOCK** (roster 21:57Z 11/28; blocking item is Brandon Aiyuk SF→WAS; not a factor in any pick here)

## Recommendation box

- **SPREAD: ARI +6.5 -109 (BKR) | LEAN | basis: model | fair ARI +5.8 | edge 0.75 pts | PLAY only at ARI +8 or better; LEAN at +6.5/+7/+7.5; no bet at +6 or worse.**
- **TOTAL: Under 41.5 -108 (BKR) | LEAN | basis: news (QB) | fair 41.0 | edge 0.5 pts | LEAN to 41; drop below 41.**
- **MONEYLINE/SU: PASS (ARI +253 BKR; shrunk 30.2% vs 27.4% no-vig, too thin and fragile). SU winner WAS.**
- **SuperContest: ARI +7.5. Candidate: yes.** Sim 55.6% raw / 52.8% shrunk; fair-line edge 1.75 pts vs contest line, plus the full 7.
- **Pool: WAS straight up, confidence 11 of 16** (BUK BUK: WAS).

Card-fit: parlay_leg_ok **no** for the spread (a LEAN is never a cash parlay leg). Under is also a LEAN, so also no. standalone_preferred: no (edge too small). Best use of the read is the **SuperContest ARI +7.5**.

## Game script

WAS (4-5-1) comes in off a 22-20 MNF comeback over CIN. They play on six days' rest with a cross-country trip. ARI (3-8) lost 34-7 at KC and is on an 11-game home losing streak. [Source: packet news_notes, ESPN 2026-11-26T00:58Z; dossier W11] Josh Johnson starts his second straight game; Carson Beck (back) is OUT and Gardner Minshew is on IR. [Source: news_notes ESPN/PFT 11/27; availability FantasyPros 11/29 07:20Z] ARI's offense has 4 pass plays of 30+ yards, fewest in the league. It has also run only 3 plays all season while leading by double digits. [Source: article_notes, Sharp Football Worksheet (Hribar) 11/26] The likely script is WAS controlling the game behind Jayden Daniels' legs and the short game. ARI stays on schedule with the run and Trey McBride, then has to drive long fields. That is a 23-16 or 24-17 kind of game. WAS winning by exactly 7 is a real outcome (8.6% exact-7 in the sim), which is why +7.5 at the SuperContest is worth much more than +6.5.

## QB / availability

- **ARI QB: Josh Johnson (confirmed starter, LaFleur, 11/27).** Kedon Slovis was claimed off waivers 11/25 as the emergency QB. The packet's projected_starters still lists Jacoby Brissett as ARI QB. That is stale: the fair-lines meta has Brissett at BAL. [Source: fair-lines-w12.json meta.adjustments.BAL/ARI]
- **Final designations (ESPN game page, fetched 11/29):** WAS: CB Amik Robertson OUT (ankle). IR: Laremy Tunsil (OT), Daron Payne (DT), Dyami Brown (WR), Javontae Jean-Baptiste (LB). Terry McLaurin is on IR per the fair-lines meta. Stefon Diggs (personal) came off the report Thursday. ARI: TE Hunter Long, LB Karson Sharar and LB Cody Simon are Questionable. G Jon Gaines II is OUT (ESPN/Weinfuss 11/28). Zach Carter is on IR. Jeremiyah Love (ankle) is on IR for at least this game. Safeties Andrew Wingard and Joey Blount and CB Will Johnson are on IR. [Source: espn.com/nfl/odds/_/gameId/401873092; packet availability]
- **If/then:** Inactives come out at **11:55 AM PT**. If Johnson were scratched (no sign of it) and Slovis started, the side moves toward a WAS lean and the Under firms. If Diggs is surprisingly inactive, the WAS passing game thins further, which favors ARI and the Under.
- Treat every player-level claim as unverified (roster_vet BLOCK, `needs_human_review: true` on every availability row).

## Market

- AN open (Sun 11/22 5:00 PM PT): WAS -7 / 41.5, ML WAS -350 / ARI +280. BKR now (Sat 5:13 PM PT; per-game board 01:16Z agrees): WAS -6.5 -107 / ARI +6.5 -109, 41.5 -108 both ways, ML -300/+253. BetOnline (Sat 8:10 PM PT): ARI +6.5 -107, 41.5 -110, ML +270. [Source: packet market; bookmaker-live-…-commanders-at-cardinals.json; betonline-live-…json 04:10Z]
- Movement: **half a point toward ARI off the 7**, and the moneyline came in from +280 to +253. The total has not moved.
- SuperContest line WAS -7.5 is **1 point above BKR**, which is the biggest structural gap in this game.
- BKR team totals: ARI 17.5 (Over +106 / Under -122), WAS 23.5 (Over -120). The market already shades ARI's total under.
- Splits (AN, 11/28 03:07Z): 84% of bets and money on WAS, 73-74% on the Over. Context only (S13); not a reason for anything.

## Quantitative

| Input | Value |
|---|---|
| SRS (wks 1-11) | WAS -2.06 (#19) · ARI -7.90 (#30) |
| Composite model rank | WAS #20 · ARI #32 |
| FTN off EPA/play | WAS -0.026 · ARI -0.080 (4.8 YPP, 5.6% explosive) |
| FTN def EPA/play | WAS 0.031 · ARI 0.108 (29.4 PPG allowed) |
| Fair-lines model (coordinator) | model ARI +4.8, fair +5.6, edge 0.9 → ARI; fair total 43.4 (ignored, see rule) |
| QB/injury ADJ in model | ARI -1.5 (Johnson, Beck OUT, Love/Benson/Wilson/Bourne IR) · WAS -0.3 |

FTN DVOA columns are blank in the 11-20 export, so the DVOA component is the coordinator's estimate. [Source: ftn-stats-iq…context-latest.json 11-24; fair-lines-w12.json]

Secondary: ARI is zone-match with two-high safeties and has lost FS Wingard. The packet flags deep/post-cross and slot boosts, with Diggs as the top target (opportunity 6). Coach names in that file are ignored. [Source: secondary_matchups]

**My adjustment:** margin +1.5 (home-positive) vs BKR, so my view is ARI +5.0. The reasons: the model's ARI +4.8 already prices Johnson; WAS is missing McLaurin, Tunsil and Payne; WAS is on six days' rest with west-coast travel. I give back a little for ARI's 0-5 home record and 3-of-4 recent games at 7 points or fewer. Total -1.0: Johnson-led offense, ARI's lack of explosives, and WAS without McLaurin. Fair spread is halfway between market and view: ARI +5.75. Fair total: 41.0.

**Simulator** (`margin-simulator.mjs`, selftest PASS, sdMargin 12.77):

| Run | ARI cover | Over | ARI win |
|---|---|---|---|
| BKR +6.5 / 41.5 baseline | 50.0% | 50.0% | 29.4% |
| BKR +6.5, adj +1.5 / -1.0 | **54.1%** (shrunk 52.2% vs no-vig 50.2%) | 47.0% (Under 53.0%, shrunk 51.5%) | 32.9% (shrunk 30.2% vs 27.4%) |
| SC +7.5 baseline | 50.0% | — | 24.9% |
| SC +7.5, adj +2.0 (soft cap; uncapped view is +2.5) | **55.6%** (shrunk 52.8%) | — | 29.4% |

## Expert / article agreement

Expert spread and ML picks are context only (S6). I list them for information; none counts toward a pick.
- **ARI side:** Matt Youmans (VSiN) ARI +7. Tuley (VSiN) notes ATS contests lean ARI 55/45 "on principle".
- **WAS side:** Andrew Erickson (BettingPros) WAS -6.5. Tuley's best bet is WAS -1 in teasers. PFT predicts WAS 27-10.
- **Totals (flag only):** VSiN's system lists Under 42.5 in WAS-ARI. Josh Shepardson (Sharp) has ARI Under 17.5 points. Ian Undery (Action Network, context only) has Over 41.5.
- All of these are W12-specific. Every W11 Bengals-Commanders item in pick_signals was dropped as prior-week.

## Counter-case

- **ARI +6.5:** Johnson is 40 and Arizona looked lifeless at KC (7 points, ARI bottom-3 in nearly every efficiency table). Daniels just won a high-pressure game and gets a defense allowing 0.108 EPA/play with its FS gone. A 27-10 blowout (the PFT score) is very plausible, and the move off 7 says the number may already be fair.
- **Under 41.5:** both defenses are bad (24.8 and 29.4 PPG allowed). The roof removes any weather help. ARI's defensive front cluster risk and WAS missing Payne both point to more points. The coordinator model's fair total is 43.4.
- **ML pass:** the sim's 30% (shrunk) beats +253's 28.3% break-even by under 2 points on a model-only basis. Not worth it.

## Ambiguity / missing data

- No W12 team dossiers (2026-w12/*.md missing). W11 dossiers were used for coach names and identity only.
- Action Network primer missing (listed in packet missing_inputs). No weather file, though the retractable roof makes weather moot. No W12 podcast or YouTube picks. No expert_picks_pull rows.
- projected_starters is stale (lists Brissett, Allgeier etc.; only one source).
- ESPN lists the kickoff as 9:25 PM ET. The packet's 21:25Z (1:25 PM PT) is the reliable time; ESPN appears to show UTC as ET.
- The slate file is a Claude draft not confirmed by Andy. The Supabase pull was rebuilt through the connector.

## Pre-kickoff delta checklist

1. **ARI reaches +7 at BKR:** still a LEAN with a better price; **+8 or better makes it a PLAY**. If it drops to +6, there is no edge (the fair line is +5.75).
2. **11:55 AM PT inactives:** check Johnson active (Slovis starting means flip to no ARI lean), Diggs and Daniels active, and McBride active (if McBride is out, drop the ARI lean to neutral).
3. **Total:** if BKR moves to 42.5+, the Under lean improves. If it drops to 40.5, the Under has no edge left.
4. Roof status is moot. No action needed.

## Gate notes

- missing_inputs: AN primer. The splits and opener feed did not depend on it, so no pick is affected.
- roster_vet BLOCK: the blocking item is Aiyuk, who appears in no pick. All player references are unverified.
- Kickoff has not passed, so this is a forward pick.
- QB facts come from news plus the ESPN game page. qb_operator_notes is empty, so nothing here is confirmed by Andy.
- Final injury designations were taken from the ESPN game page (one search plus one fetch). A first search hit an SI article from 2024, which was discarded.
- Weather file is missing; the stadium has a retractable roof.
- The SuperContest sim used margin-adj +2.0 at the soft cap; the uncapped view is +2.5, under the hard cap of 3.
