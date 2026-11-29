# NO @ CIN — Week 12 game synthesis, pass `sides`

- As of: Sun 11/29 ~1:00 AM PT (2026-11-29T09:00Z). Kickoff: Sun 11/29 10:00 AM PT (18:00Z), Paycor Stadium (open-air). Inactives ~8:30 AM PT.
- Packet built_at: 2026-11-29T08:49:01Z (`scratch/w12-game-synthesis-queue-sides.json`). roster_vet: **BLOCK** (blocking rows are Brandon Aiyuk SF/WSH, not this game; NO/CIN players still treated as unverified).

## Recommendation box

- **SPREAD: CIN -10 -101 (BKR) | PLAY (model-only) | basis: model | fair CIN -12.1 | edge +2.1 pts vs BKR (fair-lines script +2.6; +2.3 Higgins-out) | play-to: PLAY at -10 to -110; LEAN at -10.5 or worse**
- **TOTAL: Under 49 -112 (BKR) | LEAN | basis: market | fair 48.6 | edge 0.4 pts | lean holds to 48; at 47.5 or lower, no lean**
- **MONEYLINE/SU: CIN (-537) | PASS | basis: model | model 82.7% raw / 82.2% shrunk vs 84.3% break-even at -537 (no-vig 81.7%)**
- **SuperContest:** CIN -10 (contest line = BKR). Candidate: yes (sim 56.2% excl push, shrunk 52.3%).
- **Pool:** SU CIN, confidence 15 of 16.

## Game script

Cincinnati scores in bunches at home (30.9 pts/g, 6.4 yd/play, Burrow-era passing EPA/db +0.298, scoring-drive rate 51.1%) [Source: FTN team-offense overview/efficiency/passing-analytics/tempo, `data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json`, captured 2026-11-24]. New Orleans' offense is bottom-tier: -0.076 EPA/play, 5.0 yd/play, 17 turnovers in 10 games, a 31.3% rush success rate, and 6.6% sack rate [same file]. The likely path is CIN building a two-score lead by the second half while NO lives on Tyler Shough scrambles and Chris Olave volume. The backdoor is real: NO is 3-0 ATS as a road dog (context only), and the sim puts 2.5% on an exact 10-point margin (push).

## QB / availability

No `qb_operator_notes` in the packet. Starters from `projected_starters`: Tyler Shough (NO), Joe Burrow (CIN). Burrow went 28/40, 300 yds, 2 TD, 0 INT in the MNF loss at WAS [Source: packet `availability.CIN`, ESPN 2026-11-24].

Web searches for the Friday 11/27 official reports returned only 2025 pages, so the designations below come from the packet feed (ESPN/FantasyPros/Rotowire, 11/27-11/28), which `source_note` says has misclassification bugs. Treat them as unverified:
- **CIN:** WR Tee Higgins **Q** (hamstring, Friday DNP; "sore" per Zac Taylor) [ESPN 2026-11-27T21:59Z]; WR Andrei Iosivas activated from IR Sat, **Q** (thumb) [ESPN/Fox19 2026-11-28]; G Dalton Risner **OUT** (knee) [Fox19 2026-11-28T02:04Z]. CB Jalen Davis (slot) and CB Ja'Sir Taylor on IR [secondary_matchups].
- **NO:** TE Juwan Johnson **OUT** (hamstring/wrist); TE Noah Fant **Q** (calf); OT Taliese Fuaga **Q** (knee); OT Asim Richards **Q** (knee); C Erik McCoy full Thursday; CB Martin Emerson Jr. no designation [ESPN 2026-11-27/28]. CB Rejzohn Wright IR.
- **If Higgins OUT:** fair moves -12.6 to -12.3 (scenario row in `fair-lines-w12.json`); still a PLAY at -10. **If both NO tackles (Fuaga + Richards) OUT:** adds CIN edge (about +0.5 judgment) and strengthens the side. **If Higgins and Iosivas both play:** no change.

## Market

- AN open (Sun 11/22 5:00 PM PT): CIN -10 (-110), total 51.5, ML CIN -579 / NO +426 [packet `market.an_opener`].
- BKR (Sat 11/28 5:13 PM PT; prop board row 01:14:30Z the same): CIN -10 -101 / NO +10 -115, o49 -104 / u49 -112, ML CIN -537 / NO +428. Team totals CIN 29.5, NO 19.5; 1H CIN -6.5, 24.5 [`data/generated/props/bookmaker-live-2026-11-28-saints-at-bengals.json`, capturedAt 2026-11-29T01:14:30Z].
- BetOnline (Sat 8:10 PM PT): CIN -10 +100 / NO +10 -120, total 48 [`reports/intel/w12-model/bol-lines-2026-11-28-2010.json`]. DK schedule -9.5 / 48.5.
- Movement: spread flat at 10 since open, but the juice has moved to the NO side at both books (NO +10 -115/-120). The total is down 2.5 (BKR) to 3.5 (BOL) from 51.5. BKR's 49 is the highest total on the board.
- SuperContest CIN -10, identical to BKR (0 gap) [`data/supercontest/week-12-lines.json`, 2026-11-28T20:49Z].
- Splits (context only, S13): 91% bets / 91% money on CIN; Over 59/62 [Action Network, 2026-11-28T03:07Z]. Not used.

## Quantitative

- Power: CIN SRS +6.74 (rank 5, 7-3); NO SRS -4.55 (rank 23, 3-7). Prediction-market CIN win-total median 12.65 (market rank 4, delta about 0 vs model) [packet `power_ratings`, `prediction_markets`].
- Fair-lines model (W12, SRS 0.4 / DVOA 0.4 / YPP 0.2, HFA 1.5): SRS component 11.3, DVOA 18.0 (11-20 export), YPP 9.8 → model CIN -15.2, fair -12.6, edge +2.6. No QB/injury ADJ for either team; Higgins-out scenario fair -12.3 [`reports/intel/w12-model/fair-lines-w12.json`, generated 2026-11-29T06:19Z]. The DVOA component is the largest and comes from a 9-day-old export.
- My adjustment: **margin +2.1** (= +2.6 model shift, -0.25 expected Higgins cost at roughly 50% to sit, -0.25 for CIN's Monday-to-Sunday turnaround in Thanksgiving week [ESPN preview 2026-11-26]). **Total -0.4** (rain, 75% chance, high 51°F [weather widget forecast, Paycor Stadium, fetched 2026-11-29]; NO TE1 out; Higgins Q).
- FTN matchup: NO defense blitzes 36.3% with 25.3% pressure, but allows 0.161 EPA/db against its most-used coverage and 25.7 pts/g; CIN blitzes the least, a scramble lane for Shough (CIN allows 10.7 yds per scramble, 2nd most; Shough 204 yds on 25 scrambles) [ESPN preview via `article_notes`, FTN team-defense]. The secondary-matchup board tags CIN's slot as weak (Jalen Davis out), which suits NO's short game; coach names in its coverage notes are stale and ignored.

| Sim run (BKR line) | home cover | away cover | push | over | under | CIN win |
|---|---|---|---|---|---|---|
| -10 / 49, no adj | 48.7% | 48.7% | 2.5% | 48.5% | 48.5% | 79.6% |
| -10 / 49, +2.1 / -0.4 (mine) | 54.8% (56.2% excl push) | 42.7% | 2.5% | 47.3% | 49.7% (51.3% excl) | 83.4% |
| -10 / 49, +2.6 (script) | 56.3% (57.7% excl) | 41.3% | 2.4% | — | — | 84.3% |
| -10.5, +1.6 (play-to check) | 54.6% | 45.4% | 0 | — | — | — |

SuperContest line = BKR line, so the SC run is the same row (56.2% excl push). Shrunk halfway to no-vig (CIN 48.4%): **52.3%**. Under shrunk halfway to no-vig 50.9%: **51.1%**.

## Expert / article signals (this matchup, this week only)

- Saints +10: Dave Tuley (VSiN) best bet, noting Saints 67/33 in ATS contests [`pick_signals`, 2026-11-25]. Context only (S6: VSiN and best bets).
- Bengals: PFT predicted score CIN 31-20 (margin 11, total 51) [2026-11-25]. Context only (ML/spread expert).
- Andrew Erickson (BettingPros) note: NO 3-0 ATS as a road dog [`article_selections`]. Context only.
- Dropped: every Bengals-Commanders W11 item in `pick_signals`/`news_notes`; "VSiN Cohen Bengals -5.5" (wrong number for this game, probably a W11 carry-over).
- No podcasts and no approved YouTube picks for W12.
- Net: the only named expert side is on NO; none of it counts.

## Counter-case

- **Spread (NO +10):** this is a model-only edge built mostly on an 11-20 DVOA export. CIN just lost to WAS on MNF and was outgained 428-297 [PFF recap 2026-11-24], comes in on a short week with Higgins at risk and a guard out. NO has covered as a road dog all year, and Shough's scrambling attacks CIN's weakest defensive trait. A 10-point favorite needs to win by 11, and a late NO touchdown makes a two-score game a push or a loss.
- **Total (Over 49):** CIN averages 30.9 pts at a 51% scoring-drive rate; NO allows 25.7. One defensive or return score plus CIN's pace clears 49. The market may already have overcorrected from 51.5.
- **ML:** none needed; PASS on price.

## Ambiguity / missing data

- Action Network primer missing (`missing_inputs`); W12 team dossiers (`data/generated/team-dossiers/2026-w12/*.md`) do not exist on disk; Open-Meteo weather file missing (used the weather widget forecast instead, which gives no wind figure).
- Friday official injury reports are not verified by web search (only 2025 pages came back).
- FTN DVOA is the 11-20 export (the 11-24 export's DVOA column is blank); FTN team tables here are from the 11-24 capture.
- Slate file drafted by Claude, `operator_confirmed: false`; Supabase pull rebuilt via the connector.

## Pre-kickoff delta checklist

1. Inactives (~8:30 AM PT): Higgins OUT → still PLAY (fair -12.3). Fuaga and Richards both OUT → strengthens CIN.
2. Price: CIN -10.5 or worse → LEAN. CIN -10 at worse than -110 → LEAN. A -9.5 → stronger PLAY.
3. Total: if BKR drops to 48 → Under is still a LEAN; at 47.5 or lower → flip to no lean / consider Over LEAN. Measured wind 15+ km/h with rain → Under can become a PLAY.
4. Any Burrow limitation news (none in the packet) → re-run the sim.

## Gate notes

- `missing_inputs`: AN primer. No market depends on it; the primer adds context only.
- roster_vet BLOCK (Aiyuk SF/WSH mismatch, not this game). Packet players are treated as unverified; no props in this pass.
- Kickoff not passed (10:00 AM PT Sun); forward picks are allowed.
- Final injury designations: three web searches and one team-site fetch found no 2026 W12 Friday report. I used the packet's 11/27-28 feed.
- Weather: packet `weather` is null. Open-air stadium, rain 75%, no wind data → Under PLAY gate (wind 15+ km/h or QB downgrade) not met.
- Coach names in `secondary_matchups` coverage notes are ignored (stale).
- Spread PLAY is model-only. The W3-10 backtest for 2+ edges was 24-16, which does not prove the edge yet.
