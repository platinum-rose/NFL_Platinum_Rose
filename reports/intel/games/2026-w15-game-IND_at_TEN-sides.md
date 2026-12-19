# 2026 W15 — IND @ TEN — game synthesis, pass `sides`

As of Fri 12/18 ~6:20 PM PT · Kickoff Sun 12/20 10:00 AM PT (Nissan Stadium, open air, grass) · inactives ~8:30 AM PT Sun · packet built 2026-12-19T02:13:36Z · roster_vet PASS (roster 1.9 h old; no IND/TEN flags) · Friday gate GREEN.

## Recommendation box

- **SPREAD: TEN +1 -107 (BKR) | LEAN | basis: news | fair TEN +0.8 | edge 0.2 pts | lean holds at TEN +1 or better; flips to LEAN IND at pick'em; PLAY only at TEN +3 (or IND +1.5)**
- **TOTAL: Over 48 -103 (BKR) | LEAN | basis: news (IND CB room) | fair 48.5 | edge 0.5 pts | lean to 48.5; at 49.5+ it's market-only. The wind Under trigger is technically met too, so the triggers conflict → no PLAY**
- **MONEYLINE/SU: PASS (IND -117 / TEN +104) | fair IND 52.5% vs no-vig 52.4% | no edge**
- **SuperContest: IND +1.5 (contest line TEN -1.5) — YES, candidate. Edge 2.3 pts vs fair; sim cover 55.5% raw / 52.8% shrunk**
- **Pool: straight-up IND (narrow) · confidence 2/16**

All BKR prices come from the per-game board `data/generated/props/bookmaker-live-2026-12-18-colts-at-titans.json` (capturedAt 2026-12-19T02:04:57Z). It matches the gamelines paste `bookmaker-gamelines-2026-12-18-week15.raw.txt` (02:02:33Z) exactly. BetOnline (01:49Z): TEN +1 -110, o48 -113 / u48 -107, ML IND -119 / TEN -101. BKR has the better price on both TEN and Over.

## Game script

Two bottom-10 teams. TEN is 2-11 (SRS #32, defense EPA/play +0.112, #31). IND is 4-9 (SRS #26, offense EPA/play -0.094, #29) [Source: team dossiers 2026-w15, nflverse through W14]. TEN plays fast: 29.5% no-huddle and 26.3 s/play. They have scored 20+ in 8 straight games and gone Over 8 straight [Source: FTN tempo via TEN dossier; AN primer W15_custom_1797278198487; Hribar worksheet, article_notes 17021]. IND runs through Jonathan Taylor (31 carries last week) and takes Richardson's deep shots at a TEN pass D that allows the league's highest rate of 10+ yard pass plays (32.7%) [Source: availability feed 12/13; article_notes 17021]. Expect a back-and-forth game in the mid/high-40s, decided by a field goal or less. Both team totals sit at 23.5 on BKR.

## QB / availability (final Friday reports, team sites, scraped 12/18 ~6:15 PM PT)

- **QBs (Andy-confirmed):** IND Anthony Richardson, TEN Cam Ward [Source: scratch/w15-qb-confirmations-1218.md]. IND's season efficiency (EPA/DB -0.234, 13 INT) is mostly the Daniel Jones era: 11 of 12 FTN games [Source: IND dossier FTN QB1]. IND's offense in Richardson's two starts (6.4 and 5.0 YPP vs a 4.61 season average) is the biggest thing the model can't see. I credit IND +1.0.
- **IND secondary is thin.** Sauce Gardner (CB1, elite) is on IR for the season [Source: ESPN 12/16, news_notes]. CBs Justin Walley (hip) and Johnathan Edwards were both DNP Friday and are **Questionable** [Source: colts.com/team/injury-report/week/REG-15]. DE Arden Key is **OUT**, as are TEs Andrew Ogletree and Will Mallory (TE room down to Tyler Warren plus newly signed Harrison Bryant). WR Alec Pierce is on IR. Charvarius Ward and Grover Stewart were rest days only, full Friday.
- **TEN:** DE Truman Jones **OUT**. OT JC Latham (shoulder), G Peter Skoronski and G Jackson Slater are Questionable but all practiced fully Friday, so they likely play. P Tommy Townsend is Q (LP all week). Tony Pollard (ankle) has no designation [Source: tennesseetitans.com/team/injury-report/week/REG-15].
- **Net adjustment:** model IND -0.7, plus Richardson +1.0, minus the IND CB/EDGE losses (-1.3: Gardner 0.7, Walley/Edwards risk 0.3, Key 0.2, TE depth 0.1), plus TEN's T. Jones out (+0.1 IND) = **IND -0.6**.
- **If Walley AND Edwards are inactive**, TEN's WRs (Tate/Ridley, "alpha_x"/"field_stretcher", high-tier) get a medium-tier secondary boost [Source: secondary_matchups sec_ba681f85977cd332, severity 4.05]: TEN lean firms, Over firms. **If both play**, fair moves to ~IND -0.9 and the BKR side is a coin flip.

## Market

- AN open (Sun 12/13 5:00 PM PT): **TEN -1.5 -110, total 46.5**, ML TEN -121 / IND -102 [Source: packet market.an_opener].
- BKR path: TEN -1 / 48 (Tue 12/15), then **IND -1 / 48** after the Thursday 12/17 BKR run [Source: reports/intel/w15-model/NOTES.md, PASS 5b; fair-lines-w15-tue-bkr vs thu2]. That is a 2.5-point move toward IND and +1.5 on the total since the open. BKR prices the Under at -113 and the Over at -103, so the book is shading the Under. BetOnline has it the other way (o -113).
- SuperContest locked line: **TEN -1.5** (captured 12/17 23:31Z), a 2.5-point gap to the current BKR number. The SC line is the stale one, and the gap is in IND's favour.
- Splits (context only, S6/S13; not a reason): spread 46% bets / 36% money on TEN; total 71% bets / 81% money on Over [Source: splits, AN 12/17 05:19Z].

## Quantitative

- Power: SRS IND -5.24 / TEN -8.78. Model composite rank IND #25, TEN #30 [Source: team-power-ratings-2026.json]. Prediction markets: thin, coherent, no divergence (context only).
- Fair-lines script (fri2, 02:13Z): model TEN +0.7, fair TEN +1.1 vs BKR +1 (edge -0.1), base total 47.9, fair total 48.2. The script's SC sim has IND +1.5 covering 56.8% [Source: reports/intel/w15-model/fair-lines-w15-fri2.json].
- FTN (through W12, stale): TEN D coverage EPA/DB 0.263 allowed, success rate 55.2%. IND D EPA/DB 0.094 [Source: dossiers FTN tables].
- Simulator (selftest PASS; calibration 2018-2025):

| Run | home line | total | margin_adj | total_adj | TEN cover (excl. push) | Over (excl. push) | TEN win |
|---|---|---|---|---|---|---|---|
| BKR baseline | +1 | 48 | 0 | 0 | 50.0% | 50.0% | 46.4% |
| BKR adjusted | +1 | 48 | +0.4 | +1.0 | 51.1% | 53.1% | 47.4% |
| SC baseline | -1.5 | 48 | 0 | 0 | 50.0% | 50.0% | 52.4% |
| SC adjusted | -1.5 | 48 | -2.1 | +1.0 | TEN 44.5% / **IND 55.5%** | 53.1% | 46.9% |

- Adjustment reasons: **margin +0.4** (home-positive) = view IND -0.6 vs market IND -1, from the QB and injury netting above. **Total +1.0** = IND CB depletion plus Key OUT plus TEN's no-huddle pace, partly offset by wind and IND's 28.8 s/play tempo. **SC margin -2.1** is the same view expressed against TEN -1.5. It sits above the 2.0 soft cap because it reflects a real 2.5-point market move, not judgment, and it is within the 3.0 hard cap.
- Shrunk probabilities: TEN +1 50.4% (raw 51.1%, no-vig 49.8%). Over 48 51.0% (raw 53.1%, no-vig 48.9%). IND ML 52.5% (raw 52.6%, no-vig 52.4%). SC IND +1.5 52.8% (raw 55.5% vs 50%).

## Expert / podcast / article agreement

- **Total (flag_only, never support):** Over 47.5 to 48 from Josh Shepardson (Sharp), Zachary Cohen (VSiN, +100), Wes Reynolds (VSiN) and Andrew Erickson (BettingPros). Pat Fitzmaurice (BettingPros, podcast file **pending Andy's review, unapproved**) is also on the Over. No named Under. The AN Bet Labs "Med to High Wind" Under system matches this game (context only). This flags the Over as worth a look; it isn't a reason for the lean.
- **Side (context only, S6):** TEN: Steve Makinen (VSiN) TEN +1.5 at publish, now +1 (0.5 worse); PFT predicts TEN 24-21. IND: Ross Tucker and Steve Fezzik used IND +1.5 as a teaser leg (up to +7.5) on Tuesday. The teaser isn't comparable to the full-game number, and the podcast is unapproved. The fair-lines expert_votes show IND 2. Every AN trend (TEN 4-18 ATS in division, Richardson 5-1 ATS in division, the road-shutout letdown spot) is context only.

## Counter-cases

- **TEN +1 (lean):** Richardson may be a bigger upgrade than +1.0. IND's offense looked different in his two starts, and the market's 2.5-point move toward IND is real information. TEN's defense is #31 and TEN is 1-5 at home. If both IND CBs are active, my edge disappears.
- **Over 48 (lean):** Wind 16 km/h with 30 km/h gusts in an open stadium. IND is a #29 offense at 4.6 YPP that wants to run Taylor and drain clock (31 carries last week). BKR is shading the Under. IND's floor games include 7-42 and 3-26.
- **SC IND +1.5:** Richardson's turnover profile could give TEN short fields. TEN's WRs against a CB room without Gardner could produce a TEN win by 2-6 (the one losing band at +1.5 is a TEN win by 2 or more).

## Ambiguity / missing data

- missing_inputs[] is empty. FTN data runs through W12 (weekly by design), so Richardson's starts are barely in the efficiency data. The +1.0 QB credit comes from a two-game sample.
- Walley and Edwards were added to the Friday report as DNP with no injury listed for Edwards. Their role in the CB rotation without Gardner can't be verified from the packet.
- The packet availability feed says "Drew Ogletree"; the official report says Andrew Ogletree. Same TE, OUT either way.
- The podcast picks files are unapproved, so Fitzmaurice, Tucker and Fezzik are context only.

## Pre-kickoff delta checklist

1. **Inactives (~8:30 AM PT Sun):** If Walley and Edwards are both OUT, TEN +1 and Over firm. If both are active, the side is a coin flip, so look for IND at pick'em or better.
2. If Latham or Skoronski is inactive, shade toward IND/Under (TEN OL cluster risk is already flagged).
3. **BKR spread crossings:** TEN +1.5 or better improves the lean. At pick'em, flip to LEAN IND. TEN +3 → PLAY TEN. IND +1.5 → PLAY IND.
4. **BKR total crossings:** 47.5 or lower improves the Over. At 49.5 or higher, drop the lean to market-only. Sustained wind of 25+ km/h → switch to Under PLAY (wind trigger plus direction).
5. SC: lock IND +1.5 unless IND goes on a late injury slide (Richardson or Taylor). The contest line can't move.

## Gate notes

- Roster: PASS, 1.9 h old; no IND/TEN UNVERIFIED rows. missing_inputs: none.
- Kickoff hasn't passed. The pick is forward-looking.
- Final Friday designations came from a web search of both team sites (REG-15 pages). The packet feed lagged on Walley, Edwards, Skoronski, Slater and Townsend.
- The packet field `youtube_picks_approved` holds picks from files that are still pending Andy's review. Per the dispatcher, they are treated as unapproved context only.
- Coach names come from the dossiers (Steichen, Saleh). The secondary-matchup notes' coordinator names (Wilson, Bradley) were not used.
