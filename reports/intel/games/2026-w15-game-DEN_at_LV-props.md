# DEN @ LV — Week 15 game synthesis, pass: props

- As of: Fri 2026-12-18 ~6:30 PM PT (2026-12-19T02:30Z)
- Kickoff: Sun 12/20 1:25 PM PT (2026-12-20T21:25Z), Allegiant Stadium (dome). Inactives ~11:55 AM PT.
- Packet built: 2026-12-19T02:13:40Z (scratch/w15-game-synthesis-queue-props.json) · roster_vet: PASS (age 1.9 h; INFO 1 / UNVERIFIED 2, not itemised in the queue)
- Own sides output used for game script only: reports/intel/games/2026-w15-game-DEN_at_LV-sides.md

## Recommendation box

**Headline: no player prop can be priced on a real Bookmaker or BetOnline row. Every player prop is PASS (no captured row = no prop pick).** The Bookmaker board (36 rows, capturedAt 2026-12-19T02:08:35Z) holds only game/half/quarter lines. The BetOnline board (22 rows, 01:49:33Z) holds game lines, game specials, and game/team TD totals. Neither has a player-level row. [data/generated/props/bookmaker-live-2026-12-18-broncos-at-raiders.json; betonline-live-2026-12-19-broncos-at-raiders.json]

| Player | Market | Line | Price | Book | capturedAt | Basis | Status | edge_prob | parlay_leg_ok |
|---|---|---|---|---|---|---|---|---|---|
| Brock Bowers (LV) | Rec yds Over | 61.5 (analyst) | -115 (analyst, unpriced here) | none captured | n/a | usage: no designation, snaps up (Kubiak) | PASS (no row) | n/a | n |
| Ashton Jeanty (LV) | Rec yds Over | 29.5/30+ (analyst) | +104 (analyst) | none captured | n/a | usage: target share in Mendoza starts | PASS (no row) | n/a | n |
| Bo Nix (DEN) | Pass att Under | 33.5 (analyst) | -116 (analyst) | none captured | n/a | matchup/game script | PASS (no row) | n/a | n |
| Jonah Coleman (DEN) | Rush yds Over | 70.5 (analyst, Underdog) | n/a | none captured | n/a | usage | PASS (no row) | n/a | n |

Analyst lines were priced at publish time at DK/FD/Underdog and are not executable here. None of the four is a core-four market (INT, pass TDs, receptions, tackles). [props_intel_articles]

**Anytime-TD candidates (for the 7e ATD 7-leg).** All prices are DraftKings Predictions, **reference only, not executable**, captured 2026-12-19T01:48:28Z. An ATD is cash-eligible only under +350 (P6), but no book row exists to execute, so all are unpriced PASS pending a real row.

| Player | Team | DK Pred ATD (ref) | Under +350? | Note |
|---|---|---|---|---|
| Jonah Coleman | DEN | -138 | yes | projected starter RB (packet) |
| Ashton Jeanty | LV | +150 | yes | projected starter RB |
| Brock Bowers | LV | +156 | yes | no designation; snaps up. Action Network TD Show pick (ASR) |
| Jaylen Waddle | DEN | +223 | yes | full practice Friday |
| Pat Bryant | DEN | +233 | yes | |
| RJ Harvey | DEN | +233 | yes | |
| Courtland Sutton | DEN | +335 | yes (barely) | |
| Tre Tucker | LV | +376 | no | |
| Evan Engram | DEN | +376 | no | |
| Bo Nix | DEN | +426 (DK ref); +475 per Action Network show | no | |

**First-TD candidates (8a; promo-only).** DK Predictions reference: Coleman +400, Jeanty +733, Waddle +900, Bowers +1011, Bryant +1150, Harvey +1150, Sutton +1329. Not executable.

Game-level rows that exist (context for TD props, not player props): BetOnline game TDs o4.5 -155 / u4.5 +125; DEN team TDs o2.5 -160 / u2.5 +130; LV team TDs o2.5 +165 / u2.5 -205 (01:49Z). These imply Denver scores about 2.5+ TDs and Las Vegas about 2, so Denver's skill players carry the higher ATD rates.

## Game script
From the sides pass: DEN leads through pass rush and the run game against LV's weak run defense (23rd rush EPA, 31st rush success per VSiN's Burke), while LV hangs around on explosive plays. DEN's rushing share favors Coleman and Harvey. LV's volume runs through Jeanty and Bowers. Both sides lean Over 45 at LEAN, not a PLAY, so TD props are the main exposure.

## QB / availability
- QBs: Bo Nix (DEN) and Fernando Mendoza (LV), Andy-confirmed. [qb_operator_notes]
- Final Friday reports (raiders.com, 2026-12-18; one web search done, it returned the same source as the sides pass): DEN OLB Jonathon Cooper OUT; LT Garett Bolles DNP Friday (illness), no game designation; Waddle, Hufanga, Zach Allen full participants with no designation. LV questionable: WR Jack Bech (DNP Fri), G Trey Zuhn (DNP Thu/Fri), CB Darrell Luter, DT JJ Pegues; TE Brock Bowers has no designation.
- If Bolles is out: Nix's protection drops, which is slightly negative for DEN pass props and positive for LV pass-rush props. If Bech sits: Tucker, Nailor and Meyers absorb targets. LV WR Jakobi Meyers is only "estimated" in projected_starters, so treat him as unverified.

## Market
Spread DEN -7 -108 (AN open DEN -4.5), total 45 (AN open 44.5), contest line DEN -7. See sides report. BetOnline price differences are minor.

## Quantitative
No joint model exists for props, so no model probabilities are stated for any player prop. Sides simulator (adjusted +1.0/+1.0): LV cover 51.5% shrunk, Over 51.6% shrunk, both inside the LEAN range.

## Expert / article view
All pending Andy's review; the packet field `youtube_picks_approved` is mislabeled, so these are **unapproved podcast context** and are not counted as approved expert support.
- Written experts (count as props evidence under policy): Adam Burke (VSiN) Nix pass attempts Under 33.5 -116; ESPN Solak/Bowen/Walder and Mike Clay Jeanty rec yds Over 29.5/30+ +104; Andrew Erickson (BettingPros) Bowers rec yds Over 61.5 -115; BettingPros W15 column Coleman Over 70.5 rush (Underdog 2-pick with Warren u73.5).
- Unapproved podcast context: Erickson video also has Bowers Over 61.5 (same person as the article, one opinion); Action Network Touchdown Show: Nix ATD +475 and Bowers ATD.
- Disagreement: none found on the same player. All four support the Overs/Under listed. The Sharp or Square / Ross Tucker material is sides-only.
- Re-pricing: no BKR/BEO row exists, so line movement from publish time cannot be measured.

## Counter-case
- Bowers: ankle return, snaps still managed; DEN 8th-most TE yards allowed supports the Over but the line (61.5) is already high.
- Jeanty: if LV trails big, his rushing role shrinks but receiving rises. If DEN leads comfortably, Jeanty's receiving may help the Over; if Mendoza is sacked 5+ times again, targets collapse.
- Nix Under attempts: if LV keeps it close, DEN passes more.
- Coleman Over 70.5: a Denver lead helps, but Harvey's share is unconfirmed.
- ATD: Coleman at -138 is an even-money-plus-juice read of a short-yardage role, and LV's dome offense has scored 24 in the last meeting.

## Ambiguity / missing data
- **Thin boards:** BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR; the Bookmaker boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin. This game's Bookmaker board is one of the thin ones: it has 36 rows of game/period lines and no player rows. I priced only what exists, which is game and team-TD context. No player prop was priced.
- Packet shows 22 BetOnline rows for this game (game lines, specials, TD totals), so the BetOnline note applies to player props only.
- Kalshi (397 rows) and DK Predictions feed (687 rows) exist for this game but are reference only; I did not use them for any pick.
- Roster vet has 2 UNVERIFIED slate-wide; not itemised for this game, so I treated Meyers and any non-starter as unverified.

## Pre-kickoff delta checklist
1. Any BKR or BEO player-prop board for DEN@LV posting before kickoff: reprice Bowers/Jeanty/Nix/Coleman and re-run this pass.
2. Bolles active/inactive (inactives ~11:55 AM PT).
3. Bech/Zuhn inactive: shifts LV target mix.
4. Bowers snap count report.
5. Mendoza or Nix not active: rerun everything.

## Gate notes
- missing_inputs: bookmaker player-prop board thin/missing (36 rows); betonline player-prop board thin/missing (22 rows). Every player prop is therefore PASS.
- Roster vet PASS (1.9 h). Kickoff not passed.
- `youtube_picks_approved` treated as unapproved podcast context per coordinator.
- Splits not used. No wagers, git, Supabase, ledger writes or paid calls.
