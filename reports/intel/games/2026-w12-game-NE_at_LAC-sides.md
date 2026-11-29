# NE @ LAC — Week 12 game synthesis, pass: sides

As of **Sun 11/29 ~1:00 AM PT** (2026-11-29T08:55Z) · Kickoff **Sun 11/29 1:05 PM PT** (CBS, SoFi Stadium, dome) · Inactives ~**11:35 AM PT** · Packet built 2026-11-29T08:49Z · roster_vet **BLOCK** (3 MISMATCH / 4 UNVERIFIED; player facts below treated as unverified unless cited to an official report).

## Recommendation box

- **SPREAD: NE -3 -115 (BKR)** | **LEAN** | basis: news | fair NE -3.5 (view NE -4.0) | edge 0.5 pt | PLAY only at NE -1.5 or better; LEAN through -3.5; at -4 flip to LAC +4 LEAN.
- **TOTAL: Under 35.5 -110 (BKR)** | **LEAN** | basis: news | fair 34.5 (view 33.5) | edge 1.0 pt | LEAN Under to 34.5; at 34 or below no edge (hold LEAN direction only).
- **MONEYLINE / SU: PASS** (NE -174 / LAC +155) | SU winner **NE** | my NE win 62.8% shrunk vs 63.5% break-even at -174.
- **SuperContest: NE +1.5 — YES, top-tier candidate.** Contest line LAC -1.5 vs market LAC +3 = 4.5-pt gap through the key number 3. Sim at contest line (adj capped -3.0) NE 57.8% raw; fair-lines model 62.2%.
- **Pool: NE straight-up, confidence 9/16.** BUK BUK: NE.

## Game script

Two backup quarterbacks in a dome. NE starts Tommy DeVito (Vrabel named him QB1 Monday) without Drake Maye (fibula), A.J. Brown (hamstring, placed on IR Sat), Romeo Doubs (shoulder, IR) and CB Carlton Davis III (knee, OUT). LAC starts DJ Uiagalelei, his first NFL start, with Justin Herbert OUT (concussion) and Jake Browning signed up from the practice squad as the backup [Source: packet news_notes, ESPN 2026-11-27T23:28Z; Rotowire 2026-11-28T21:13Z]. Expect a run-first, field-position game: NE leans on Rhamondre Stevenson and the short slot game (DeMario Douglas, Mack Hollins starting outside), LAC on Omarion Hampton (14-89 vs NYJ). LAC's offensive line allowed pressure on 43.8% of dropbacks (31st) and the Chargers have been sacked 3.7 per game; a first-time starter behind that line is the most likely source of a turnover or short field for NE [Source: packet article_notes Sharp Football Worksheet 2026-11-25; LAC W11 dossier]. Most likely shape: NE 20-23, LAC 10-14.

## QB / availability (with if-out/in)

Official Chargers report (chargers.com, Week 12): OUT Herbert (concussion), LB Daiyan Henley (knee), RB Keaton Mitchell (knee); DOUBTFUL OLB Akheem Mesidor (ankle), WR Brenen Thompson (hamstring); QUESTIONABLE TE David Njoku (shoulder), CB Tarheeb Still (ankle), DL Dalvin Tomlinson (knee), OLB Tuli Tuipulotu (ankle), S Kendall Williamson (calf). Khalil Mack and Teair Tart: rest, no status [Source: WebFetch chargers.com/team/injury-report.html, 2026-11-29 ~08:55Z]. Derwin James Jr. is on IR [packet secondary_matchups].

Patriots (the team page showed no designations; from the packet's ESPN/FantasyPros feed): OUT Maye, Brown (IR), Doubs (IR), Davis III; QUESTIONABLE G Alijah Vera-Tucker, OT Walter Rouse (concussion), DT Christian Barmore (knee), FB Reggie Gilliam (knee); C Ben Brown full practice [Source: packet availability, 2026-11-28]. TreVeyon Henderson IR per fair-lines meta.

- **If Tuipulotu and Still are both out** (with Henley out and Mesidor doubtful), LAC's front seven and slot coverage are thin; it pushes toward NE -3 and slightly off the Under.
- **If Barmore and Vera-Tucker are out**, NE's lines on both sides weaken; it trims the NE lean toward a pick at -3.
- **If Uiagalelei is pulled for Browning in-game**, there's no material change; both are backup-level.
- Herbert is ruled out, so there's no "if in" scenario.

## Market

BKR (paste 2026-11-29T01:13Z and per-game board 01:15Z, identical): NE -3 -115 / LAC +3 +100, o35.5 -106 / u35.5 -110, ML NE -174 / LAC +155. Team totals NE 19.5, LAC 16.5. 1H NE -2.5, 17 [Source: data/generated/props/bookmaker-live-2026-11-28-patriots-at-chargers.json]. BetOnline (04:10Z): NE -3 -122, total **34.5** [betonline-live-2026-11-29]. DK 34.5 [BettingPros 11-29].

**AN open (Sun 11/22): LAC -1.5, total 37.5, ML LAC -131.** That's a 4.5-pt move through 3 to NE -3 and a 2-3 pt drop in the total after the Herbert news and the Brown/Doubs outs. **BKR 35.5 is 1 pt above the rest of the market**, which matters for the Under. The SuperContest line (LAC -1.5) was set at the opener number.

Splits (AN 11-28 03:07Z): spread 41% bets / 43% money on LAC; total 85%/85% Over; ML 29%/43% LAC. **Context only (S6/S13): not a reason.**

## Quantitative

- **Power ratings:** NE SRS +0.15 (rank 15), LAC -8.71 (31st); LAC 1-9 after the 27-24 loss to NYJ. Season EPA/play: LAC offense -0.206 (#32); NE defense 0.073 (#28) [packet power_ratings; W11 dossiers].
- **Fair-lines model (BetOnline Sat 8:10 PM):** components SRS -8.85, DVOA -9.55, YPP -5.49, HFA +1.5, QB/injury ADJ NE -4.5 / LAC -1.0 → model LAC +3.5, fair +3.2, edge -0.2 (toward NE). Scenarios: bigger Uiagalelei discount (-2.5) → fair +4.0; smaller DeVito discount (-3) → fair +4.0. The model's fair total of 38.0 is an artifact of the QB ADJ pass-through and is **not used** [reports/intel/w12-model/fair-lines-w12.json; summary line 30].
- **My view: LAC +4.0, total 33.5.** I take the model's LAC +3.5 and add 0.5 for a heavier first-start discount on Uiagalelei. The model's -1.0 rests on Herbert's -0.165 EPA/db, but that understates a first start behind a 43.8%-pressure line, and LAC's front is also short Henley, Mesidor and probably Tuipulotu. Total: two backup QBs, NE's top two WRs out, and a LAC offense ranked #32 even with Herbert. That's -2.0 vs 35.5.
- **Secondary:** NE pass game vs LAC is a "high" vulnerability (severity 8.02; James IR, Still Q; slot/TE-middle boosts that fit Douglas and Hunter Henry). LAC vs NE is "medium" (4.05; Davis OUT, outside-WR boost for Ladd McConkey/Quentin Johnston). Coach names in the coverage notes are ignored per rule.

**Simulator** (selftest PASS; calibration 2018-25, sdMargin 12.77):

| Run | home line | total | margin_adj | total_adj | NE cover (excl push) | push | Under | LAC win |
|---|---|---|---|---|---|---|---|---|
| Baseline BKR | +3 | 35.5 | 0 | 0 | 50.0% | 8.3% | 50.0% | 39.9% |
| Adjusted BKR | +3 | 35.5 | -1.0 | -2.0 | **52.9%** | 8.2% | **56.0%** | 37.3% |
| Baseline SC | -1.5 | 35.5 | 0 | 0 | 50.0% | 0 | — | 53.6% |
| Adjusted SC (capped) | -1.5 | 35.5 | -3.0 (true gap -5.5) | -2.0 | **57.8%** | 0 | 56.0% | 45.8% |

Shrunk halfway to no-vig: NE -3 is 52.3% (no-vig 51.7%), Under 35.5 is 53.2% (no-vig 50.4%), NE ML is 62.8% (no-vig 61.8%; -174 needs 63.5%).

## Expert / article agreement

All side/ML expert picks are **context_only** under S6 and are not reasons. NE side: Matt Youmans (VSiN) "Best Bet Patriots -3"; Andrew Erickson (BettingPros) Patriots ML on 11-27 and again 11-29; PFT predicted NE 16-10 (a 26 total, so flag-only for a low total). LAC side: Zachary Cohen (VSiN) "Chargers -3.5" captured 11-26, which is ambiguous: probably a pre-news or teaser leg, since LAC was never -3.5 at market, so I don't count it. Wes Reynolds (VSiN) has a LAC +9 teaser leg, which isn't comparable to the full-game number. The Sharp Football worksheet (Hribar) sees DeVito posting a high completion rate vs LAC's soft zone (blitz 23.5%, man 13.3%), and notes NE allowed 2.80 pts/drive over its last 4 games (30th). That last point is the main Over-side argument. No podcasts or YouTube picks were ingested for W12.

## Counter-case

- **Spread (NE -3):** LAC's defense is the better unit (EPA def #14 vs NE #28). NE without Brown, Doubs and Maye scored 10 at DET, and DeVito's prior sample is -0.353 EPA/db. A 13-10 or 16-13 game lands on 3, a push at -115. A division-less 1-9 home team getting points with the market already moved 4.5 is a classic "too far" spot.
- **Total (Under 35.5):** The market already moved 37.5 → 34.5/35.5 on the same QB news, so the downgrade is priced. NE's defense has leaked 2.80 pts/drive lately, and backup QBs produce turnovers, which produce short fields and defensive scores. The model's base total is 41.5.
- **SuperContest (NE +1.5):** The same as the spread counter-case, but at +1.5 only an outright LAC win by 2+ beats it.

## Ambiguity / missing data

Action Network primer missing; weather file missing (moot, dome); no W12 dossiers (used W11 dossiers through W10; NE was on bye W11); FTN DVOA from the 11-20 export (through W10); slate drafted by Claude and not confirmed by Andy; Supabase pull rebuilt via the connector with 0 expert rows; roster_vet BLOCK. The SuperContest sheet lists 8:20 PM ET, which is stale: the game was flexed out of SNF and kicks at 1:05 PM PT (chargers.com, bvmsports 11-17). The NE final designations weren't on the official team page I reached, so the packet feed was used. The Erickson "Over 1.5" article_selection is a parse error and was dropped. The Stefon Diggs notes are tagged NE/WAS from a prior-season context and were dropped.

## Pre-kickoff delta checklist

1. Inactives 11:35 AM PT: Tuipulotu, Still, Njoku, Tomlinson, Williamson (LAC); Barmore, Vera-Tucker, Rouse (NE).
2. BKR spread: NE -1.5 or better makes it a PLAY; -3.5 stays a LEAN; -4 flips to a LAC +4 LEAN. Watch the -115 juice moving to -120+ at -3.
3. BKR total: 35.5 → 34.5 cuts the edge to roughly 0; Under PLAY only if BKR rises to 37+.
4. Any report that Uiagalelei is limited or Browning starts: no change.
5. NE ML: worth a look only at -155 or shorter.

## Gate notes

- missing_inputs: AN primer, so the total and spread are capped at LEAN (both already LEAN).
- roster_vet BLOCK: player roles are from official/ESPN reports and marked unverified; no props this pass.
- Kickoff not passed (12 h out).
- Final injury report: Chargers official confirmed via web; Patriots from the packet feed (the team page showed no designations).
- The SuperContest sheet kickoff time is stale (flex); the 1:05 PM PT kickoff is verified.
- Splits and expert sides are context only. The model fair total wasn't used.
