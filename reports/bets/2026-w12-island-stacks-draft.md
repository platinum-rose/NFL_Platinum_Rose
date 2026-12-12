# W12 island 3-tier stacks — DRAFT v1 (Claude Team 2, Tue 11-24 ~3:30 PM PT)

**Proposals only. Andy places; nothing logged. UNPRICED** — no W12 prop capture exists yet; every leg needs a live price (and the live spread/total) before it becomes a ticket. Drop any leg that prices worse than −150 or whose player is not active.

Built from the five evidence files: `2026-w12-{gb-lar,chi-det,phi-dal,kc-buf,den-pit}-matchup.md` (strict roster gate PASS on all names).

**Rules applied.** R11-1 (ACTIVE): ≤$60 cash per game; a parlay's full stake counts on every game in it. The draft uses **$30 per game** ($10 + $10 + $5 + $5), leaving room for the DKP 10-pick W12 legs and any Sunday add. R11-2 (still PROPOSED, applied anyway as the stricter default): ≤6 tickets per game, 2–3 legs, Tier 1 has no leg that needs the favourite to win or cover. Every game has one ticket for each script, so a single result can't sink the whole game (W11: island ladders 0/14, all one-script).

**W11 lesson.** 0/31 multi-leg cash tickets won. If you'd rather, each T1 can be split into its two legs as $5 singles (same exposure).

| Game | Fav (BKR 11-24) | T1-A $10 (2 legs) | T1-B $10 (2 legs, other script) | T2 $5 (3 legs) | T3 $5 (3 legs) |
|---|---|---|---|---|---|
| GB@LAR Wed | LAR −2.5, 43.5 | Kaleb Johnson U rush yds + Kaleb Johnson O receptions (GB trails, throws to backs) | Tyler Higbee O rec yds + Matthew Golden O receptions (close game, pass volume) | Blake Corum ATD + Higbee O rec yds + K. Johnson U rush yds | Corum ATD + Tutu Atwell O rec yds + K. Johnson U rush yds |
| CHI@DET Thu | CHI −2, 55.5 | Jahmyr Gibbs ATD + Gibbs O rush yds (DET is the dog now, so Tier 1 is OK) | Colston Loveland O rec yds + Luther Burden III O receptions | Loveland ATD + Gibbs ATD + Amon-Ra St. Brown O receptions (shootout) | Loveland ATD + D'Andre Swift ATD + Gibbs O rush yds |
| PHI@DAL Thu | DAL ≈−9 | Joe Milton O rush yds + George Pickens O rec yds | DeVonta Smith O rec yds + CeeDee Lamb O rec yds (PHI trails, both teams throw) | Javonte Williams ATD + Pickens O rec yds + Milton O rush yds | J. Williams ATD + Lamb O rec yds + Pickens O rec yds (DAL blowout) |
| KC@BUF Thu | BUF −3 | Emmett Johnson O rush att + Rashee Rice O rec yds | Rice O rec yds + Ty Johnson O receptions | Josh Allen ATD + Rice O rec yds + E. Johnson O rush att | James Cook ATD + Allen ATD + Rice O rec yds |
| DEN@PIT Fri — **SUSPENDED** (PIT QB change, off the board 11-24 10:25 PM) | DEN −3, ~39.5 | Jaylen Waddle O rec yds + Jonah Coleman U rush yds (DEN throws vs league-most zone) | Jaylen Warren O rush yds + Coleman U rush yds (both run splits; script-neutral) | Pat Freiermuth ATD + Waddle O rec yds + Coleman U rush yds | Darnell Washington ATD + Waddle O rec yds + Evan Engram O rec yds |

**Exposure if all placed:** $30 × 4 = **$120 cash** (DEN@PIT suspended) (no promos assumed). Per game $30 against the $60 R11-1 cap; add any DKP 10-pick W12 leg's full stake to its game.

**Status gates before placing:**
- GB@LAR: Wed ~3:45 PM inactives. If **Jacobs is active**, drop every Kaleb Johnson leg. If **Kyren Williams is out**, Corum ATD moves to T1-A (swap out K. Johnson O receptions).
- PHI@DAL: if Barkley (neck) or Goedert (shin) is out, it doesn't change the legs; if **Milton is not the starter**, drop every Milton leg.
- KC@BUF: Walker OUT is already built in. If wind is over 15 mph at Orchard Park, drop the Rice yardage legs to receptions.
- DEN@PIT: Rodgers is PIT's only healthy QB. Any downgrade voids the Warren legs (PIT script changes).
- Every game: re-run `npm run roster:vet -- --week 12 --date <d> --fetch --strict --card <this file's legs>` on the day.

Pricing to do (Andy, back at the machine): BEO/DKP/BKR prop capture for these legs, then I fill in prices and cut anything at −150 or shorter.
