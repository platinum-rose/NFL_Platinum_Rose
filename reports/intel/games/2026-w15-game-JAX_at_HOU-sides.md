# JAX @ HOU — Week 15 game synthesis, pass: sides
As of Fri 2026-12-18 6:20 PM PT · Kickoff Sun 12/20 10:00 AM PT (NRG, retractable roof) · Packet built 2026-12-19T02:13:36Z · roster_vet PASS (roster age 1.9h; 1 INFO / 2 UNVERIFIED slate-wide)

## Recommendation box
- **SPREAD: JAX +4 -106 (BKR) | PLAY (thin, model-only) | basis: model | fair HOU -1.9 | edge 2.1 pts | PLAY at +4 or better (BetOnline +4.5 -115 also qualifies); LEAN at +3.5**
- **TOTAL: Under 40 -108 (BKR) | LEAN | basis: news (QB downgrade + run-first script) | fair 39 (judgment; model 41.4 ignored per rule) | edge 1.0 | LEAN at any number; strengthens at 41+**
- **MONEYLINE / SU: JAX +180 (BKR) | LEAN (small) | basis: model | sim JAX win 41% raw / 38% shrunk vs 34.9% no-vig | PASS below +165**
- **SuperContest: JAX +3.5 = candidate (secondary)** — fair -1.9 vs contest -3.5 = 1.6-pt edge; shrunk cover 52.1%.
- **Pool (SU / confidence): HOU SU, confidence 4/16** (shrunk HOU win ~62%; value is on JAX, the likelier winner is HOU).

## Game script
Jacksonville loses Trevor Lawrence and should lean on its run game and the league's best defense: Bhayshul Tuten carried 20 times in his return Monday and J.K. Dobbins added 9 [Source: packet.news_notes, Rotowire 2026-12-15]. Houston has scored 10 and 19 in its last two (4 FGs and a 25% red-zone TD rate vs WAS) [Source: data/generated/team-dossiers/2026-w15/HOU.md, game log W13–W14]. Most likely: low-possession game, HOU kicks field goals against a defense allowing 17.2 PPG, while Ewers is protected with play-action and runs. The main swing risk is HOU's pass rush (8.3% sack rate generated vs JAX 4.7% allowed) turning Ewers mistakes into short fields [Source: HOU.md / JAX.md efficiency, nflverse W14].

## QB / availability
- **JAX: Trevor Lawrence OUT (concussion) → Quinn Ewers starts** — Andy-confirmed [Source: scratch/w15-qb-confirmations-1218.md; packet.qb_operator_notes]. Official Friday report also has LB Jalen McLeod OUT and S Kaevon Merriweather Questionable; Parker Washington (full) and Tuten (limited) carry no designation [Source: nfl.com/injuries, fetched ~2026-12-19T02:18Z].
- **HOU: C.J. Stroud starts.** OUT: G Ed Ingram, TE Marlin Klein. Questionable: DT Christian Barmore (limited), LB Henry To'oTo'o (DNP Fri), DE Logan Hall (limited), OT Trent Brown and OT Aireontae Ersery (both full), LB Jake Hansen (full). OT Blake Fisher is on IR [Source: nfl.com/injuries; data/research-intel/source-evidence/espn-status-w15-fri1750.json].
- No QB scenario split needed: Lawrence is officially out. If To'oTo'o and Barmore sit, HOU's run defense thins and the JAX ground plan gets easier (small further JAX lean).
- Inactives come out ~8:30 AM PT Sunday.

## Market
- **AN open (Sun 12/13 5:00 PM PT): JAX -1.5, total 47.5** → **BKR now HOU -4 -110 / JAX +4 -106, o/u 40 -108/-108, ML HOU -200 / JAX +180** (BKR live board capturedAt 2026-12-19T02:05:06Z; gamelines paste 02:02:33Z, identical) [Source: data/generated/props/bookmaker-live-2026-12-18-jaguars-at-texans.json; bookmaker-gamelines-2026-12-18-week15.raw.txt]. That is a 5.5-pt move toward HOU, which matches the Lawrence news (operator adjustment -5.0). The 47.5 opener looks wrong: the AN primer gives total open 42.5 [Source: packet.an_primer.game.total_open]. Treat the total move as about -2.5.
- SuperContest locked HOU -3.5. BKR gives JAX 0.5 more than the contest line. BetOnline has JAX +4.5 -115 and total 39.5 (o -117 / u -103) at 01:48:56Z [Source: betonline-live-2026-12-19-jaguars-at-texans.json].
- BKR team totals: JAX 17.5 (u -118), HOU 22.5 (o -112). 1H: HOU -3, total 20.
- Splits (context only, S13): 76% of bets / 66% of money on JAX spread (AN primer), 79%/88% on 12/17 [Source: packet.splits, packet.an_primer]. Not a reason either way.

## Quantitative
| Input | JAX | HOU |
|---|---|---|
| Record / point diff | 9-4, +137 | 5-8, +34 |
| SRS (rank) | 7.87 (#3) | 1.24 (#15) |
| Model rank | #2 | #12 |
| EPA/play off / def | 0.094 (#7) / -0.114 (#1) | 0.029 (#12) / -0.002 (#14) |
| One-score record | 2-3 | 2-7 |
[Sources: packet.power_ratings; team dossiers W14]

Fair-lines script (fri2, 02:13Z): SRS -6.62, DVOA -9.35, YPP -2.5, HFA +1.5, JAX adjustment -5.0 → **model HOU +0.4**, model fair total 41.4 [Source: reports/intel/w15-model/fair-lines-w15-fri2.json]. My adjustments: JAX on a short week (Monday night → Sunday road) -0.5. HOU missing G Ingram and TE Klein +0.3. **My view HOU +0.2; fair line = halfway to BKR -4 = HOU -1.9; edge 2.1.** Almost all of this edge is the model's team-strength gap (the model has JAX about 7 points better on a neutral field with Lawrence; the lookahead market had about 3). W3–10 backtest: 2+ edges went 24-16, not yet proven.

FTN (through W12, stale): HOU defense SK% 7.8 and pressure 30%. JAX defense rush EPA/att -0.211 [Source: dossiers, FTN section].

Simulator (selftest PASS; calibration 2018–2025):
| Run | Line / total | margin-adj / total-adj | JAX cover (excl. push) | Under (excl. push) | HOU win |
|---|---|---|---|---|---|
| Baseline | -4 / 40 | 0 / 0 | 50.0% | 50.0% | 64.1% |
| Adjusted BKR | -4 / 40 | -2.0 (soft cap; view -2.1) / -1.0 | **55.5% raw → 52.5% shrunk** (no-vig 49.6%) | **53.1% raw → 51.6%** | 59.0% |
| SuperContest | -3.5 / 40 | -1.6 / -1.0 | 54.2% raw → 52.1% | — | 58.9% |
| Stress (hard cap) | -4 / 40 | -3.0 / 0 | 58.1% | — | 56.4% |

## Expert / podcast / article read
- **HOU side:** Simon Hunter (Sharp or Square) HOU -2.5. Steve Fezzik HOU -2.5, his "best bet", on a Splash contest line. Both are in the unapproved podcast files (context only), and Fezzik's is from a Ross Tucker show (context only under S6). Wes Reynolds (VSiN) Texans -3 (context only). PFT predicts Texans 20-17: an expert total of 37, flag_only, and it agrees with the Under lean [Source: packet.youtube_picks_approved, packet.pick_signals]. All of these were priced at -2.5/-3. BKR is now -4, so HOU bettors are laying 1–1.5 more points than these analysts did.
- **JAX side:** Zachary Cohen (VSiN) "Jaguars -6.5", captured 12/16. It is likely stale or misparsed and is not used. Other "Jaguars -6" rows are Week 14 vs PIT and are dropped.
- Hunter's "huge Jaguars OL injuries" claim is not on the official Friday report. Several JAX linemen show as roster day-to-day/IR on ESPN, and that is already in recent results.
- AN systems and trends (all context only) go both ways: JAX is 17-5 ATS in the division; HOU is home off an OT game, 5-11 ATS as a favorite, and 2-7 in one-score games.

## Counter-case
- **Spread:** The market's 5.5-pt move may undersell the drop to a backup facing an elite pass rush on a short week. HOU won the first meeting 34-31, and its one-score losses (2-7) point to a better team than its record. All of the edge comes from the model. If the model's JAX rating is inflated (W13 9-27 at CHI), the fair line is closer to -3.
- **Total:** Indoor games are 41-26 to the Over this season. A backup QB under pressure can give HOU short fields. The first meeting produced 65 points, and the model fair total is 41.4.
- **ML:** HOU is still the likelier winner. +180 is a price play, not a SU call.

## Ambiguity / missing data
AN opener total (47.5 vs 42.5). JAX OL depth not verified beyond the official report. FTN is stale (W12). The podcast pick files are not approved (context only). The W6 "home" game was in London, so read H/A splits with care. Secondary-matchup coverage notes may carry stale names. Coach names here come from the dossiers.

## Pre-kickoff delta checklist
- JAX +3.5 at BKR → spread drops to LEAN. HOU -4.5 or worse → PLAY strengthens (edge 2.6).
- Total 41+ → Under LEAN strengthens. 38.5 or lower → Under edge is about zero (stays a LEAN).
- JAX +180 falls below +165 → ML to PASS.
- Sunday ~8:30 AM PT inactives: To'oTo'o/Barmore out (small JAX boost). Brown or Ersery out (HOU pass protection weakens; supports the Under).
- Any late JAX OL scratch → cut the spread to LEAN.

## Gate notes
1. missing_inputs: none.
2. roster_vet PASS, 1.9h old.
3. Kickoff not passed.
4. Player teams and statuses come from the packet, the operator notes and the official nfl.com Friday report. The availability feed's "Travis Hunter (CB) OUT 2025-04-03" row is stale and ignored.
5. No QB scenario needed (Lawrence officially out).
6. Final Friday designations taken from nfl.com/injuries (one web search; most search hits were 2025 or W6 pages, then a live nfl.com fetch).
7. Coach names come from the dossiers.
