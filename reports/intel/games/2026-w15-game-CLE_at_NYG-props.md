# CLE @ NYG - Week 15, pass `props`
As of 2026-12-19T02:54Z (Fri 12/18 evening PT). Kickoff Sun 12/20 10:00 AM PT, MetLife (open air, 44F, wind 14 km/h). Inactives ~8:30 AM PT. Packet: scratch/w15-game-synthesis-queue-props.json. roster_vet PASS (1.9 h). Prices: BKR `bookmaker-live-2026-12-18-browns-at-giants.json` capturedAt 2026-12-19T02:04:34.361Z.

## Recommendation box (all LEAN; no prop beats no-vig by 4+ pts)
| Player | Market | Line / price | Book | capturedAt | Basis | Status | edge_prob (shrunk) | parlay_leg_ok |
|---|---|---|---|---|---|---|---|---|
| J.J. McCarthy | Pass yds Under | 213.5 -121 | BKR | 2026-12-19T02:04:34.361Z | matchup | LEAN | +2.2 (57 raw) | n |
| Shedeur Sanders | Pass TD Under (core-four) | 1.5 -225 | BKR | same | usage | LEAN | +2.7 (72 raw) | n (too heavy) |
| J.J. McCarthy | Pass TD Under (core-four) | 1.5 -202 | BKR | same | matchup | LEAN | +2.0 | n |
| Harold Fannin | Rec Over (core-four) | 4.5 -130 | BKR | same | usage | LEAN | +2.8 | y |
| KC Concepcion | Rec Over (core-four) | 4.5 +104 | BKR | same | usage | LEAN | +2.7 | y |
| Isaiah Likely | Rec Over (core-four) | 4.5 -102 | BKR | same | usage | LEAN | +2.3 | y |
PASS: Sampson rec yds 26.5, Skattebo rec 1.5 Under -197, Sanders pass yds 220.5, McCarthy cmp 17.5, rush props. Probabilities are shrunk halfway to the no-vig price; these are judgment reads, not model probabilities. Price sensitivity: each LEAN above is a PASS about 10-15 cents worse than listed.

**Anytime TD (7e candidates; DK Predictions reference only, no BKR/BOL ATD row captured):** Skattebo +163, Raheim Sanders +178, Likely +203, Nabers +223 (status unverified), Fannin +257, Sampson +285, Concepcion +300, Boston +300 (Questionable). All under +350 so cash-eligible by P6 if a real row appears.
**First TD (8a candidates, promo-only, DK reference):** Skattebo +669, R. Sanders +809, Likely +900, Fannin +1150, Sampson +1150, Boston +1329, Concepcion +1567.

## Context
Script (from the sides file): low-scoring, field-position game; CLE is short-area (4.1 air yds/att), NYG offense is thin (Mooney Out, Mauigoa Out, Hudson IR). Both QBs Andy-confirmed: CLE Shedeur Sanders, NYG J.J. McCarthy [qb_operator_notes]. CLE Out: Judkins (so Raheim Sanders leads, Sampson expanded), Hall. CLE Questionable: Boston. Fannin cleared (full Friday practice). NYG Out: Mooney, Mauigoa; Questionable: Korie Black; Gipson listed questionable in packet feed, no designation in official report. Source: sides file official Friday fetch 12/19 02:19Z; one web search for final reports returned undated mixed-year pages, nothing contradicting.

## Experts
Counts for props: ESPN betting preview (Solak/Walder/Bowen) McCarthy pass yds Under 213.5 (Tier 3, priced -111, BKR now -121, 10c worse); Walder bold take Nabers under 30 rec yds (no price, no BKR row). Unapproved podcast context (packet field `youtube_picks_approved`, pending Andy's review, not counted): Sharp or Square (Millman, Hunter) NYG -2.5, sides only, no props.

## Counter-cases
Unders on QB TDs: trailing teams throw late; Fannin/Concepcion/Likely Overs fail if Boston plays and spreads targets or if scripts run. PFF flags Sanders clean play and CLE rush after contact, which supports run volume over pass.

## Ambiguity
BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR (here 22 rows, no player props); Bookmaker boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin. No BKR ATD/FTD, QB INT or tackle rows. Nabers Friday status unverified. DK Predictions and Kalshi reference only.

## Pre-kickoff delta
Check 8:30 AM PT inactives (Boston, Gipson, Nabers, Likely); reprice BKR Sunday AM; Boston out strengthens Fannin/Concepcion Overs.

## Gate notes
roster_vet PASS; missing_inputs: BetOnline player-prop board thin (22 rows); Nabers unverified; no gate stopped the run.
