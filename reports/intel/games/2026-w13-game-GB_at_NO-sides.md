# GB @ NO — Week 13 2026 — pass: sides

- As of: Sat 12/05 ~8:55 PM PT (2026-12-06T04:54Z) · Kickoff: Sun 12/06 10:00 AM PT (18:00Z), Caesars Superdome (dome) · Inactives ~8:30 AM PT
- Packet built_at: 2026-12-06T04:29:56Z (scratch/w13-game-synthesis-queue-sides.json) · roster_vet: PASS (roster 7.8 h old; 6 UNVERIFIED slate-wide)

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **NO +6 -109** | LEAN | model | GB -5.75 | 0.25 pts | LEAN at any number; would need GB -8 (fair edge 2+) for a PLAY |
| TOTAL | **Under 44 -105** | PLAY | news (named QB downgrade: Shough OUT, Rattler starts) | 43.0 | 1.0 pts | PLAY to 43.5; LEAN at 43 or lower |
| MONEYLINE / SU | GB -285 SU winner; ML **PASS** | PASS | model | GB ~69% | ML no-vig 71.7%, no edge | — |
| SuperContest | NO +6.5 (contest line GB -6.5) | LEAN only, candidate **n** | model | GB -5.75 | 0.75 pts | — |
| Pool | SU **GB**, confidence **10/16** | — | market + model | — | — | Drop to 8 if Jacobs and Golden both inactive |

Sim (scripts/intel/margin-simulator.mjs, calibration 2018-2025, selftest PASS): baseline at BKR NO +6 / 44 = 50.0/50.0 (excl. push; side push 2.5%, total push 3.0%). Adjusted (margin_adj +0.5 home, total_adj -2.0): NO +6 51.4% raw → **50.8% shrunk** (no-vig 50.2%); Under 44 56.2% raw → **52.8% shrunk** (no-vig 49.4%); NO win 30.6% raw vs 28.3% no-vig → 29.4% shrunk. At the contest line NO +6.5 with the same view (+1.0 vs 6.5): 52.7% raw, ~51.4% shrunk.

## Game script

Green Bay comes in on extra rest after the Thanksgiving Eve 13-26 loss at the Rams; in its last two games it scored 10 and 13 on 220 and 244 yards [Source: data/generated/team-dossiers/2026-w13/GB.md, game log]. New Orleans turns to Spencer Rattler after Tyler Shough's AC-joint separation. The Saints' last four games were 23-22, 17-20, 13-21 and 9-19 [NO.md]. Most likely shape: a low-possession game. GB leans on Love throwing against a short-handed Saints secondary (Riley and Emerson questionable, Wright on IR). NO stays close only if its improved defense (1.88 pts/drive allowed over the last five, down from 2.54 [packet article_notes]) holds GB to field goals. GB's ESPN-log game totals: 7 of 11 under 44. NO's last four: 45, 37, 34, 28.

## QB / availability

- **NO QB: Tyler Shough OUT** (officially ruled out 12/04; separated shoulder, not on IR) → **Spencer Rattler starts** [packet news_notes 2026-12-04T20:50Z; availability ESPN 2026-12-02]. Zach Wilson was listed as a coach's-decision inactive last week, so he is the likely backup [availability].
- GB Friday designations (packet feed, Packers' official site via RotoWire/ESPN, 12/04-12/05): **Questionable**: Josh Jacobs (finger; "truly a game-time decision", protective glove), Matthew Golden (ankle), Christian Watson (concussion/rib; Pelissero 12/05: *expected to play*), Jonnu Smith (glute), Kevin Zeitler (G, back), Keisean Nixon (CB, foot), Javon Bullard (S, neck), Lukas Van Ness (DE, toe), Zaire Franklin (LB, shin), Jonathan Ford (DT). **Micah Parsons (knee): no designation.**
- NO: **Questionable**: CB Quincy Riley (back), CB Martin Emerson Jr. (shin). No designation: OT Taliese Fuaga (knee; returns after 3 games), TE Juwan Johnson, TE Noah Fant, C Erik McCoy, OT Asim Richards. RB Travis Etienne Jr. (personal) practiced Friday.
- **If Jacobs is out:** GB's run game, which was already weak, falls to MarShawn Lloyd/Chris Brooks. That slightly helps both the NO side lean and the Under. **If Jacobs, Golden and Watson are all active**, GB's offensive ceiling rises, which is the main threat to the Under.
- **If both Riley and Emerson are out:** Love vs a man-heavy secondary with depth CBs is GB's best path to 27+. Downgrade the Under to LEAN.

## Market

- Spread: AN open GB -6.5 (-111 home), 11/30 02:14Z → BKR **GB -6 -107 / NO +6 -109** (paste 2026-12-06T04:00:54Z; per-game BKR board 04:01:39Z, same number). Move: 0.5 toward NO. A YouTube pick (Sharp or Square) says some books had GB -7.5 before Rattler was named, then fell to -6/-5.5.
- Total: AN open 45.5 → BKR **44** (o -110 / u -105); AN primer shows 44.5 → 43.5 elsewhere. That is 1.5 down from open.
- ML: AN open GB -277 / NO +224 → BKR GB -285 / NO +242.
- BKR vs SuperContest: contest GB -6.5 (captured 12/03 22:34Z) is 0.5 better for NO than BKR +6.
- BKR team totals: GB 24.5 (o -120), NO 19.5 (u -111); 1H GB -3.5, 1H total 21.5.
- Splits (AN, context only, S6/S13): GB 86% bets / 90% money; Over 61% bets / 65% money. Not used as a reason. No sharp flag is used.

## Quantitative

- Power: GB SRS +1.07 (#15), net PPG -0.7, Pythag .480 (model #19); NO SRS -3.92 (#23), net PPG -4.7, Pythag .379 (#24) [team-power-ratings-2026.json]. SRS gap 5.0 plus ~1 pt NO home field (NO 1-5 at home) → about GB -4 with Shough. Rattler for Shough is worth about -1.5 → **model GB -5.5**. Prediction markets give GB a 30% playoff chance and NO 4% (context).
- Efficiency (nflverse thru W12): GB off EPA/play +0.017 (#13), def -0.045 (#8); NO off -0.055 (#24), def +0.027 (#20). Turnover margin: GB +3, NO -9.
- FTN (weekly, context only, through W10 tables): Love EPA/DB 0.118, aDOT 9.4, sack rate 6.1%. Shough EPA/DB -0.009. Rattler has no 2026 sample. NO pass pro: Fuaga 7.6% and Richards 8.7% pressure rates are the weak spots.
- Secondary matchups: NO man-heavy Cover-1 (0.76 confidence) with Wright on IR and Riley/Emerson questionable. GB zone-match. The coach names in that file are stale and ignored.
- Adjustments: margin_adj **+0.5 home** (model GB -5.5 vs market -6; GB's offense has scored 23 points in its last two games and is 0-3 SU indoors this season, offset by the Rattler downgrade); total_adj **-2.0** (named NO QB downgrade, NO's recent 9/13/17-point outputs, GB's under-heavy profile, partly priced by the 1.5-pt drop).

## Expert / podcast / article agreement

- **GB side** (spread picks are context only, S6): Andrew Erickson (BettingPros, GB -5.5, best bet), Josh Shepardson (Sharp Football, GB -5.5), Las Vegas Chris (VSiN, GB -6, best bet), Simon (Sharp or Square, GB -6, teasers), Matt Perrault and Doug (GB 1H). PFT predicts GB 24-16.
- **NO side**: Dave Tuley (VSiN, NO +6 best bet), Lock & Cash (NO +6.5 best bet; sees Rattler as no downgrade), Stuckey (Action Network, NO ML in an underdog parlay).
- **Total (flag only)**: Lock & Cash Under 45.5, still likes it to 44.5. This flags the game; it is not support. PFT's 24-16 implies 40. Erickson's "Over 31.5 pass attempts" is a player prop, not the total.
- Article selections attributed to this game for Mahomes, Mumpfield, Corum, Parkinson and Gesicki belong to other games and were dropped.

## Counter-case

- **NO +6 LEAN:** Rattler is a real downgrade (1-13 career as a starter), and NO is 1-5 SU at home. GB's defense ranks #8 in EPA, Parsons has no designation, and GB has 11 days of rest against NO's 7. A GB double-digit win is a live outcome; 77 halftime multi-score leaders this year are 72% ATS.
- **Under 44 PLAY:** It's a dome, NO's secondary is depleted, and GB's rush defense ranks 30th in EPA (Etienne/Kamara efficiency). Love's 9.4 aDOT can produce explosive plays; GB scored 45 at NE. The market has already taken 1.5 points off for the QB change, so the edge left is only about 1 point.
- **GB SU:** GB has lost two straight with a one-dimensional offense, and NO's defense has allowed 1.88 pts/drive over its last five.

## Ambiguity / missing data

- `missing_inputs[]` is empty. `projected_starters` lacks second-source depth reconciliation. Rattler has no 2026 efficiency sample, so the -1.5 QB adjustment is judgment.
- FTN tables are through W10. The secondary-matchup file is keyed to W12 and is manual_review_capped.
- `expert_picks_pull` is empty. The packers.com/neworleanssaints.com Friday report pages could not be opened (fetch quota hit), so final designations come from the packet's RotoWire/ESPN items citing the Packers' official site.

## Pre-kickoff delta checklist

1. Inactives (~8:30 AM PT): if Jacobs is OUT, the NO lean holds and the Under firms. If Jacobs, Golden and Watson are all ACTIVE, keep the Under but watch for a move to 43.
2. If Riley and Emerson are both OUT, downgrade the Under to LEAN.
3. Price: if the total falls to 43 or lower, the Under becomes a LEAN. If it rises to 45 or higher, the Under PLAY strengthens.
4. Spread: GB -7 or higher makes the NO lean stronger (it crosses 7). GB -5 or lower makes it a coin flip, still LEAN NO.
5. Any Saints QB news (Rattler unavailable → Zach Wilson) moves the side to LEAN GB and the Under stays.

## Gate notes

- missing_inputs: none.
- Roster: PASS, 7.8 h old. No props in this pass.
- Kickoff not passed.
- Friday designations: one web search returned only Wed/Thu pages plus old 2025 PFT pieces. A WebFetch of a third article hit the usage limit (blocked). Designations taken from the packet's 12/04-12/05 RotoWire/ESPN items.
- `player-availability/latest.json` has known misclassification bugs; the statuses cited are corroborated by the news_notes headlines.
- Secondary-matchup coach names (Dennis Allen, Jeff Hafley) are stale and ignored.
- Splits, AN trends and expert spread/ML picks are context only (S6/S13). The expert total is flag only.
