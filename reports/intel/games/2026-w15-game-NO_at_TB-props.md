# Platinum Rose W15 game synthesis: NO @ TB (pass: props)

As of Fri 12/18 evening PT · Kickoff **Sun 12/20 10:00 AM PT** (Raymond James, open air, 65F, wind 12.9 km/h, low materiality) · Packet built 2026-12-19T02:13:40Z · roster_vet **PASS** (1.9 h) · Inactives due **Sun 8:30 AM PT**.
Board: BKR `data/generated/props/bookmaker-live-2026-12-18-saints-at-buccaneers.json`, capturedAt **2026-12-19T02:05:52.828Z** (222 rows). DK Predictions and Kalshi are reference only.

## Recommendation box (props)

No prop clears the PLAY bar (4+ pts over no-vig). Everything below is LEAN or PASS. Probabilities shrunk halfway to no-vig; raw shown in JSON.

| Player | Market | Line / price | Book, capturedAt | Basis | Status | edge_prob | Core-four | Parlay leg |
|---|---|---|---|---|---|---|---|---|
| Baker Mayfield (TB) | Pass TD Over | 1.5 -109 | BKR 02:05Z | usage | LEAN | +2.0 | yes | maybe (LEAN, cash tickets built from core four) |
| Chris Olave (NO) | Receptions Over | 5.5 +114 | BKR 02:05Z | usage | LEAN | +2.0 | yes | maybe |
| Jordyn Tyson (NO) | Receptions Over | 3.5 +106 | BKR 02:05Z | usage | LEAN | +2.0 | yes | maybe |
| Sean Tucker (TB) | Rush yds Under | 64.5 +106 | BKR 02:05Z | usage | LEAN | +2.0 | no | n (LEAN) |
| Baker Mayfield | Pass yds Over | 232.5 +102 | BKR 02:05Z | usage | LEAN | +1.5 | no | n |
| Sean Tucker | Carries Under | 15.5 +118 | BKR 02:05Z | usage | LEAN | +1.5 | no | n (correlated with rush-yds Under; use one) |
| Spencer Rattler (NO) | Pass TD Under | 1.5 -230 | BKR 02:05Z | market | PASS | 0 | yes | n, price too steep |
| Travis Etienne Jr. (NO) | Rush yds | 44.5 -114/-102 | BKR 02:05Z | market | PASS | 0 | no | n |

Unders were screened first (rule 15). Overs carry a named reason: Irving and Gainwell out (TB pass volume), WR Barion Brown out (NO target vacancy), NO a 6.5 dog behind a backup QB. Price sensitivity is in the JSON `playable_to`. Tucker has no Over rung used; for the Tucker Over side BKR carries ladder o14.5 carries -204 / o15.5 -132.

### Anytime TD candidates (7e 7-leg) and First-TD candidates (8a)
No BKR or BetOnline ATD/First-TD row was captured, so these carry **reference prices only** (DK Predictions 01:48Z / Kalshi ask-with-fee 01:50Z). Re-price on a real book before use. Cash-eligible only under +350.

| ATD candidate | DK Pred / Kalshi | Note |
|---|---|---|
| Sean Tucker (TB) | -108 / -116 | lead back, Irving out; Kravitz ATD -100 (AN expert feed) |
| Emeka Egbuka (TB) | +178 / +166 | |
| Travis Etienne Jr. (NO) | +194 / +181 | |
| Chris Olave (NO) | +223 / +218 | |
| Ted Hurst III (TB) | +270 / +252 | unapproved podcast context: Welsh Hurst ATD +255 |
| Josh Williams (TB) | +270 / +266 | passing-down back |
| Cade Otton (TB) | +317 / +296 | |

First-TD candidates: Tucker (DK +488 / Kalshi +456; VSiN +550), Egbuka (+809 / +756), Etienne (+900 / +841), Olave (+1150 / +1241). Bucky Irving still sits on the DK board (-233) but is OUT; excluded.

## Game script
TB (-6.5, total 43, TB team total 24.5, NO 17.5 [BKR 02:05Z]) without Irving; Tucker starts with Josh Williams in a "collective" backfield [OC Zac Robinson, 12/18]. See `reports/intel/games/2026-w15-game-NO_at_TB-sides.md` (TB lean -6.5, Under 43 lean): likeliest path is a TB lead with NO throwing in the second half, which supports NO receptions overs and a capped Tucker workload.

## QB / availability
NO QB Spencer Rattler, Shough OUT (qb_operator_notes, Andy-confirmed). TB QB Mayfield. TB OUT: Irving, Winfield, Skule; Anzalone Questionable. NO OUT: Shough, Werner, Emerson, Barion Brown; Elliss and Stalbird Questionable; Kamara no designation (sides file, from Friday reports; my own search returned only report headlines, e.g. the Audacy/WWL Saints final Week 15 report). If Anzalone or Elliss is inactive, marginal shade only; no prop flips. If Kamara is inactive, Etienne/Estime props must be repriced.

## Expert agreement
- Mayfield pass yds Over: Frank Ammirante (AN feed, o238.5 -112) with me; a lower line than the 232.5 +102 on BKR is not available, so the price differs.
- Tucker: Brandon Kravitz has Over 68.5 +140 and ATD -100, **against** my Under. Weight: expert-feed prop.
- Tyson receptions Over 3.5: ESPN preview (Solak/Walder/Bowen), agrees.
- **Unapproved podcast context (field `youtube_picks_approved`, not Andy-approved, not counted):** Chris Welsh Josh Williams rec yds o10.5; Andrew Erickson Bauer Sharp ATD +1300 (no BKR/ref row used); Welsh Hurst ATD +255. PFF SGP pieces: Rattler o249.5, Tyson o79.5 yds (SGP legs, not comparable).

## Counter-case
Each recommendation row lists its counter in the JSON. Main one: TB's #6 EPA defense with a likely lead can cut NO pass volume (hurts Olave/Tyson/Mayfield-yards) while a lead raises Tucker's carries (hurts the Under).

## Ambiguity
- BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR; BetOnline NO@TB has 6 game-line rows. The Bookmaker boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin.
- BKR board here lacks ATD/First-TD and any Egbuka, Godwin, Hurst, Kamara, Williams-receiving rows.
- `youtube_picks_approved` is mislabeled (pending review).

## Pre-kickoff delta checklist
Inactives (Anzalone, Elliss, Stalbird, Kamara); Mayfield TD price at -125 or worse = PASS; Tucker/Williams split in warmup reports; wind 15+ km/h would hurt pass props (currently 12.9).

## Gate notes
roster_vet PASS; missing input: BetOnline player-prop board thin (6 rows); kickoff not passed; no PLAY-grade prop; no git, Supabase, ledger or paid calls.
