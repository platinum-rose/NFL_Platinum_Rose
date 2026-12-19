# CHI @ BUF — Week 15 game synthesis, pass: props

As of Fri 2026-12-18 evening PT · Kickoff Sat 12/19 5:20 PM PT (Highmark Stadium, open-air) · Packet built 2026-12-19T02:13:36Z · roster_vet PASS (1.9 h old) · Inactives Sat 3:50 PM PT

All prices are real captured Bookmaker (BKR) rows, capturedAt 2026-12-19T02:02:58Z (Fri 6:02 PM PT) [Source: data/generated/props/bookmaker-live-2026-12-18-bears-at-bills.json]. BetOnline (BOL, 2026-12-19T01:48Z) used for cross-check. DraftKings Predictions and Kalshi are reference only. No prop reaches PLAY (needs 4+ pts over no-vig); all are LEAN. Probabilities are my reads shrunk halfway to the no-vig price; props have no calibrated joint model.

## Recommendation box

| Player / market | Line | Price | Book | Status | Basis | Raw / shrunk vs no-vig | edge_prob | core_four | parlay_leg_ok |
|---|---|---|---|---|---|---|---|---|---|
| Caleb Williams Under pass TDs | 1.5 | +140 | BKR | LEAN | matchup (wind) | 45% / 42.5% vs 40.1% | +2.5 | yes | n (LEAN) |
| Caleb Williams Under pass yds | 254.5 | -108 | BKR (BOL 255.5 -115) | LEAN | matchup (wind) | 55% / 52.2% vs 49.4% | +2.8 | no | n |
| Josh Allen Under pass yds | 253.5 | -108 | BKR (BOL 254.5 -115) | LEAN | matchup (wind, run mix) | 54.5% / 51.9% vs 49.4% | +2.6 | no | n |
| D'Andre Swift Under receptions | 2.5 | -120 | BKR (BOL -125) | LEAN | usage | 57% / 54.8% vs 52.5% | +2.2 | yes | n |
| Rome Odunze Over receptions | 4.5 | +103 | BKR (BOL +100) | LEAN | usage (core-four exempt) | 53% / 50.2% vs 47.5% | +2.8 | yes | n |
| Rome Odunze Over rec yds | 65.5 | -108 | BKR (BOL 64.5 -115) | LEAN | expert + usage | 53.5% / 51.8% vs 50.0% | +1.8 | no | n |

Price-sensitivity: Williams TD Under stays a LEAN down to +125; QB yardage Unders to -115; Swift Under to -125; Odunze receptions to +100; Odunze yards to 66.5.

PASS notes: Cook rush yds 92.5 (-116 U / +100 O) and carries 18.5 (-106/-110): no named reason for an Over, no sourced basis for an Under. Allen pass TD Under 1.5 +114 (CHI missing two CBs argues against it). Raymond rec Under 3.5 -179 and Monangai Under 1.5 -163: price too heavy. Burden rec 4.5 and Moore rec 4.5: mixed signals. Shakir and Kincaid have BOL rows only, no BKR row.

### Anytime-TD candidates (DK Predictions reference, not executable; reprice on BKR/BOL at card stage)
7e ATD 7-leg pool, in order: Cook BUF -223, Allen BUF -178, Swift CHI -122 (knee, no designation), Monangai CHI +113, Odunze CHI +117, Moore BUF +133, Burden CHI +150. Next tier: Kincaid +233, Shakir +257, Raymond +285, Roush +317. Cash-eligible only under +350 (P6). Expert ATD context: Allen (Undery, Action Network, no price), Roush +320 and Shakir +270 (Touchdown Show, publish-time prices; DK ref now +317 and +257, so about flat).

### First-TD candidates (8a; promo-only, DK reference)
Cook +400, Allen +488, Swift +733, Monangai +900, Moore +1011, Odunze +1150, Burden +1329, Shakir +1567. BKR team-to-score-first-TD: BUF -166 / CHI +138.

## Game script
Sides pass: BUF -3, total 56.5, lean Under on weather; fair lean BUF by a field goal to a touchdown [Source: reports/intel/games/2026-w15-game-CHI_at_BUF-sides.md]. Forecast 27F, wind 18.3 km/h, gusts 47.2 km/h, precip 13% [Source: packet weather, Open-Meteo]. Expect rushing share up for both teams, shorter passing games, QB yardage and long-play Unders.

## QB / availability
Williams and Allen start; no change in qb_operator_notes (key non-QB OUT: BUF Keleki Latu). CHI out per Thu 12/17 report (via sides file): TE Loveland, CB Lewis, CB Phillips III, OT Trapilo; Questionable S Bryant, DE Booker. BUF Questionable DE Rousseau. Swift (knee) has no designation and Monangai returns to the No. 2 role [Source: packet availability, ESPN 12/17]. If Swift is limited or out, his Under dies and Monangai props open. I ran the one allowed web search for final injuries: it returned mostly stale or other-week items; the one possibly relevant headline (NBC Chicago, "Bryant on practice field, Booker out") was not fetched or dated, so unverified. Saturday inactives (3:50 PM PT) decide.

## Expert agreement
- Unapproved podcast context (the packet field youtube_picks_approved, pending Andy's review; not counted as expert support): Chris Welsh, Shakir first TD +1700.
- Over side: Frank Ammirante (Action Network) Williams o255.5 -112, Odunze o66.5 -112, Moore o60.5 -114; Sharp Football Moore o59.5 -115; Ian Undery Allen o249.5 (no price). These oppose my QB Unders; they were priced at publish and BKR is within a point of each.
- Under side: Nick Giffen (Action Network) Swift longest rush Under 13.5 -118 (no BKR row; BOL has longest-rush rows, not priced here); BettingPros Williams completions Under 22.5 (BKR 21.5 -122 is a stricter line).
- Moore: the intel row labels him CHI; BKR, BOL, DK and ESPN news place him on BUF. Treated as BUF.

## Counter-case
Listed per prop in the table JSON. The shared risk: all four Unders and the Odunze Over rest on wind. If sustained wind is under 15 km/h or CHI trails early, the QB Unders flip; then Odunze/Swift receptions benefit.

## Ambiguity / missing data
- BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR; the Bookmaker boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin.
- BKR has no ATD/First-TD board for this game; those prices are DK reference.
- Moore team label conflict (above). FTN is stale (through W12).

## Pre-kickoff delta
Inactives Sat 3:50 PM PT; Swift snaps; Rousseau/Bryant/Booker; wind under 15 km/h removes the Unders; re-capture BKR rows at the card stage.

## Gate notes
missing_inputs empty. roster_vet PASS (2 UNVERIFIED in totals, none used). Kickoff not passed. No git, Supabase, ledger or paid calls.
