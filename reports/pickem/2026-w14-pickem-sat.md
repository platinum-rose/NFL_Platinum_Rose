# Week 14 pools - SATURDAY RE-CHECK (Sat 12/12 ~10:05 PM PT, Claude Team 2)

Supersedes the Thu 12/10 card for the 14 Sunday/Monday games. MIN@NE (TNF) locked: Kenny's 9 / Duma 10. No picks were changed on any site.

## Inputs
- Market: no-vig ML, Bookmaker 12/12 5:14 PM PT capture (BKR Chrome logged out at 10 PM PT, not re-signed) + BetOnline fresh 12/12 10:02 PM PT capture -> `data/pickem/odds/odds-2026-w14-bkr-bol-1212-2204.json` (14/14 games, 2 books each); `node scripts/pickem-card.mjs` (plan-2026-w14.json; its 1..14 numbering is superseded by the slot map below).
- Model: `fair_lines_w14.py` -> `reports/intel/w14-model/fair-lines-w14-sat.json` (FTN 12/09 capture, BKR 12/12 raw). Model win prob = Phi(-model_line/13.5) on the raw model margin (not the market-blended fair line, to avoid counting market twice).
- BLEND p = 0.7 x market + 0.3 x model.
- ADJ changed: **DET -0.5 -> -1.0** (Sewell to IR Sat; Gibbs still Q, Pacheco activated as cover). Notes refreshed, values unchanged: NO -2.5 (Shough OUT, Rattler), MIA -1.5 (McCord starts), WAS -0.5 (Daniels full Thu). Script edit left uncommitted (not on the commit list).

## News check (availability 12/13 01:50Z + Sat gate/STATE)
- DET: Gibbs Q (DNP/DNP/Lim), Sewell IR, Pacheco up. DET still 82% blend, 5.8 pts clear of SEA: no slot move. Check inactives ~90 min pre-kick.
- NO: Shough OUT -> Rattler (already priced; CAR 69.3% mkt). MIA: McCord starts (priced). WAS: Daniels full, no limits. CHI Swift Q / Loveland OUT, GB Jacobs Q (exp. play), LV Bowers Q (exp. play), BUF Rousseau OUT, LAC Vidal OUT.
- No game where news should move a slot beyond what the market shows.

## Side by side (sorted by BLEND)

| Game | Pick | Mkt % | Model % (fav) | Blend % | Kenny's mkt / blend | Duma mkt / blend | BUK BUK | Entered (K/D) | Change vs entered |
|---|---|---|---|---|---|---|---|---|---|
| CHI@MIA | CHI | 91.6  | 82.3 | 88.8 | 15 / 15 | 16 / 16 | CHI | CHI 15/16 | none |
| TEN@DET | DET | 80.2  | 86.2 | 82.0 | 14 / 14 | 15 / 15 | DET | DET 14/15 | none |
| NYG@SEA | SEA | 78.9  | 70.1 | 76.2 | 13 / 13 | 14 / 14 | SEA | SEA 13/14 | none (SEA mkt 74.5 -> 78.9) |
| PIT@JAX | JAX | 72.8  | 74.0 | 73.2 | 12 / 12 | 13 / 13 | JAX | JAX 12/13 | none |
| NO@CAR | CAR | 69.3  | 75.2 | 71.1 | 11 / 11 | 12 / 12 | CAR | CAR 11/12 | none |
| LAR@SF | SF | 68.4  | 73.1 | 69.8 | 10 / 10 | 11 / 11 | SF | SF 10/11 | none |
| ATL@CLE | CLE | 61.6  | 63.9 | 62.3 | 8 / 8 | 9 / 9 | CLE | CLE 8/9 | none |
| LAC@LV | LV | 59.7  | 66.1 | 61.6 | 6 / 7 | 7 / 8 | LV | LV 4/5 | LV 4 -> 7: market moved LV 57.1 -> 59.7, model LV -5.6 (66%) |
| HOU@WAS | HOU | 60.0  | 57.9 | 59.4 | 7 / 6 | 8 / 7 | HOU | HOU 7/8 | HOU 7 -> 6: LV passes it |
| KC@CIN | KC | 57.0  | 61.6 | 58.4 | 2 / 5 | 3 / 6 | KC | KC 5/6 | KC stays 5 (model KC 61.6% lifts it; market alone has KC 2) |
| BUF@GB | BUF | 57.0  | 59.7 | 57.8 | 3 / 4 | 4 / 5 | BUF | BUF 3/4 | BUF 3 -> 4 |
| IND@PHI | PHI | 57.6  | 57.1 | 57.4 | 4 / 3 | 5 / 4 | PHI | PHI 2/3 | PHI 2 -> 3 |
| DEN@NYJ | DEN (flip: NYJ) | 58.4  | 55.0 | 57.4 | 5 / 2 | 6 / 3 | DEN (NYJ opt.) | DEN 6/7 | DEN 6 -> blend 2 (market 58.4 but model only 55.0); FLIP to NYJ 2 recommended |
| TB@BAL | BAL (flip: TB) | 55.4  | 47.6 | 53.1 | 1 / 1 | 2 / 2 | TB | TB 1/2 | TB flip holds at 1 (model TB by 0.8; BAL blend only 53.1%) |

MIN@NE: MIN locked at Kenny's 9 / Duma 10 (BUK BUK MIN).

Near-ties (within 2% blend): CLE 62.3 / LV 61.6; HOU 59.4 / KC 58.4 / BUF 57.8 / PHI 57.4 / DEN 57.4 (the 57-59 block is effectively a coin-flip order; swapping inside it costs <0.02 pts per swap). TB/BAL 53.1 is the only true near-50 game.

## Standings strategy (on BLEND)

- Flip costs: TB over BAL (p_fav 0.531): Kenny's slot 1 = 0.061 pts; Duma slot 2 = 0.123; BUK BUK 0.061 wins. NYJ over DEN (p_fav 0.574): Kenny's slot 2 = 0.294; Duma slot 3 = 0.442; BUK BUK 0.147 wins.
- Only TB@BAL has the model on the underdog. Of the other sub-58% games, DEN@NYJ has the weakest model support for the favorite (55.0%), so it is the second flip when one is wanted. BUF/PHI/KC: model agrees with the favorite -> do not flip.
- **Kenny's (19th/54, 45 back, worst week dropped): 2 flips - TB 1, NYJ 2.** The dropped week caps the downside of a bad week, and 45 back needs separation. Cost 0.36 expected pts.
- **The Duma (23rd/93, 39 back, weekly + Quattro W13-16 prizes): 2 flips - TB 2, NYJ 3.** Weekly prize in a 93-entry field rewards a differentiated card. Cost 0.57 expected pts.
- **BUK BUK (126 vs 132, ~15th/78): 1 flip - TB (already entered).** NYJ optional (+0.15 expected wins cost) if Andy wants a second contrarian win shot; default no.

EV check (Kenny's scale, blend probs): entered card 79.61; blend chalk + TB 79.72; recommended (TB + NYJ) 79.43.

## Recommended entry (BLEND, default)

| Pick | Kenny's | Duma |
|---|---|---|
| CHI | 15 | 16 |
| DET | 14 | 15 |
| SEA | 13 | 14 |
| JAX | 12 | 13 |
| CAR | 11 | 12 |
| SF | 10 | 11 |
| MIN | 9 | 10 |
| CLE | 8 | 9 |
| LV | 7 | 8 |
| HOU | 6 | 7 |
| KC | 5 | 6 |
| BUF | 4 | 5 |
| PHI | 3 | 4 |
| NYJ | 2 | 3 |
| TB | 1 | 2 |

**Slot changes vs entered.** Kenny's: LV 4->7, HOU 7->6, BUF 3->4, PHI 2->3, DEN 6 -> NYJ 2 (pick change); CHI/DET/SEA/JAX/CAR/SF/CLE/KC/TB/MIN unchanged. Duma: LV 5->8, HOU 8->7, BUF 4->5, PHI 3->4, DEN 7 -> NYJ 3 (pick change); rest unchanged. BUK BUK: no change (NYJ optional).

If Andy skips the NYJ flip: Kenny's DEN 2 (Duma 3), everything else as above.

MARKET-only alternative (Kenny's): HOU 7, LV 6, DEN 5, PHI 4, BUF 3, KC 2, TB-flip 1 (top 7 + CLE same).

## Tiebreaker 1 (Kenny's, deadline Sun 12/13 10:00 AM PT)

- PIT@JAX: market JAX -6.5 / 37.5 (BKR), model JAX -8.7 / 41.8 -> blend margin 7.2, total 38.8. **Change PIT 17-JAX 24 -> PIT 16-JAX 23** (margin 7, total 39). Same score works for BUK BUK MNF tiebreaker.
- BUF@GB: market BUF -2.5 / 51, model BUF -3.3 / 47.2 -> blend margin 2.7, total 49.9. **Keep BUF 26-GB 23** (margin 3, total 49).

Limits honored: no site changes, no ledger/Supabase writes, no bets, no paid calls, no sign-ins.
