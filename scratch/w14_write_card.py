tickets=open('scratch/w14-card-tickets.md').read(); sc=open('scratch/w14-card-selfcheck.md').read()
def sect(title,keys):
    parts=tickets.split('\n### ')
    return f"\n## {title}\n"+"".join('\n### '+p for p in parts if any(p.startswith(k) for k in keys))
head="""# Week 14 card — Saturday synthesis (Sat 12/12, repriced ~5:30 PM PT on the 5:14 PM BKR re-capture, Claude Team 2) — PROPOSALS ONLY, no bets placed

Books: **BKR + BEO only** (Andy 12/12: no DKP/FD wagers this weekend). Prices: BKR game lines + SGP re-capture 12/12 5:14 PM PT, BEO main board 11:00 + Props Builder 11:16 PT. Fair lines: `reports/intel/w14-model/fair-lines-w14-wed-ftn14.json` (Wed 12/10, pre-Friday injuries). Single-book tickets. Units: $20 singles, $10 parlays.

**DKP exposure groups honored (4 PENDING DKP tickets):** no stacking onto James Cook TD (BUF@GB), the DET pass game, the SEA offense, DEN@NYJ or NO@CAR. No prop leg on any of those players or games; side/total legs that *oppose* them are flagged as partial hedges.

## Freshness
| Input | As of | Status |
|---|---|---|
| BKR game lines + SGP props | 12/12 5:14 PM PT re-capture (10:26 AM files kept as .bak-1026am) | OK; CHI -15.5 -> -17 after Willis news; KC@CIN total 47.5 -> 48.5; no ATD/First-TD markets on new BKR site |
| BEO main + Props Builder | 12/12 11:00 / 11:16 PT | THIN: ATL@CLE, CHI@MIA, PIT@JAX (gate S2). Re-capture Sun AM. |
| Fair lines | Wed 12/10 (FTN) | STALE vs Fri injuries (Gibbs Q, Bowers Q, Jacobs Q). Directional only. |
| Queues / pull | 12/12 11:55 (158 signals, Grok W14 in packets) | OK |
| MIA QB | 12/12 after 4 PM ET deadline | **CLOSED: Willis NOT activated from IR; Kyle McCord starts (5th straight).** |
| Gate E10 + S2 | Sat RED 2 | **WAIVED by Andy 12/12 ~5:20 PM** for tonight's placement (no card leg depends on them) |
| Weather | 2026-w14-weather-venue.json | KC@CIN rain HIGH, PIT@JAX rain HIGH (MNF), NYG@SEA rain MOD, CHI@MIA wind MOD, BUF@GB 25F |

## Bills-credit play
Standing decision 12/10: BEO promo/free-bet money goes to the futures portfolio. If Andy uses the credit on a side anyway: Andy's default = **GB +2.5** (BEO -105). Best-supported ~-110 side/total on the slate = **BUF@GB Under 51** (BEO -110; fair 48.4). Andy picks.

## RRs
- **Dog 2-team RR: SKIPPED.** Only one dog clears the S14 PLAY bar (NYG +9). TB +2, MIA +15.5, ATL +3, IND +2.5, LAC +3 are leans or model-opposed; R13-3/S14 keep leans out of cash parlays.
- **Master RR: SKIPPED.** Fewer than 8 legs survive.
"""
mid=sect("2-leg / singles (Platinum Rose straight first, R13-1)",["Single"])+sect("Sides/totals parlays",["Morning","Afternoon"])+"""
- **Hybrid (slot 5, PR totals): SKIPPED.** Only two PR totals (LAC@LV O43.5, BUF@GB U51); both go as singles, O43.5 is already on the Afternoon parlay, and U51 can't share a ticket with the SNF ML cap.
- Afternoon parlay reuses the Morning's BUF ML cap (Andy's template caps both with the SNF ML). That's a duplicate leg across live tickets: flagged; swap the cap for a second afternoon PLAY if Andy prefers.

## SuperContest
Dashboard AI five (contest lines; tracked separately from Andy & Amanda's official five):
- DET -9.5
- MIA +16.5
- CAR -5.5
- TB +2.5
- LV -3

Alternates: CLE -3.5 · JAX -6.5 · KC -2.5

SC lines `data/supercontest/week-14-lines.json`. SC edge = fair (Wed) vs contest line.

| # | Pick | SC line | BKR now | Fair | SC edge | Notes |
|---|---|---|---|---|---|---|
| 1 | DET | -9.5 | -9.5 | -11.9 | 2.4 | Gibbs Q (DNP/DNP/Lim) is the risk. |
| 2 | MIA | +16.5 | +17 (was +15.5 before the Willis news) | +14.5 | 2.0 | McCord confirmed (0-4 as starter); BKR now half a point better than the contest. |
| 3 | CAR | -5.5 | -6 | -7.4 | 1.9 | Contest only: NO@CAR is a DKP exposure group, so CAR stays off the BKR SC tickets. |
| 4 | TB | +2.5 | +2 | BAL -0.8 | 1.7 | |
| 5 | LV | -3 | -3 | -4.3 | 1.3 | Bowers Q. |
| alt | CLE | -3.5 | -3 (-117) | -4.7 | 1.2 | Swaps in for CAR on BKR tickets; runs against ATL+pts sharp x3. |
| alt 2 | JAX | -6.5 | -6.5 | -7.6 | 1.1 | MNF; heavy rain forecast (92%/31 mm) narrows margins; PIT 8-4. |
| alt 3 | KC | -2.5 | -2.5 | -3.3 | 0.8 | Contest number below the 3; rain at Paycor; CIN 8-4. |

Middle window: NYG@SEA SC SEA -7 vs BKR -9 (2 pts). Ticket B (2-team RR, $10 = 10 x $1) uses the same five as Ticket A. **Rule flag:** at BKR numbers DET (2.4) and MIA +17 (2.5 vs a Wed fair line that partly predates McCord) clear the S14 bar; TB/LV/CLE are leans, so tickets A/B are preference plays under S14 (rules grade placed tickets only).
"""
tail=sect("Prop stacks by window",["BEO Morning","BEO ATD"])+"""
- **Afternoon/late BEO stack: SKIPPED.** Afternoon games with intel-backed legs are DKP-exposed (SEA offense) or have Q players (Evans, Bowers). 
- ATD 7-leg built from the BEO 12/12 board (BEO posts ATD on only 6 of the games outside the DKP groups, hence 2 legs in HOU@WAS). RB1 ATD coverage gate: RB1s with no ATD leg = DET, TEN, TB, BAL, LAC, LV, BUF, GB, PIT, JAX, MIA (no BEO market posted), CHI (Swift Q), IND (JT = DKP), NYJ/DEN/NO/CAR/SEA/NYG (DKP groups or not offered).
- **8a First TD 3-leg ($5): Kenneth Walker III, Bijan Robinson, Jacory Croskey-Merritt (one per game, all RB1s).** No First-TD market appears in either capture, so price it at placement on whichever book posts it (BEO or BKR); skip if neither does.
- 8b 2+TD: skipped (no market captured).
- BKR props are same-game only (S-rule), so there's no BKR cross-game prop stack.
"""+sect("Island ladder (SNF BUF@GB)",["SNF"])+"""
- Under-script ladder; Tier 1/2 share no legs; Tier 3 reuses legs (moonshot exemption). Partial hedge against DKP Cook TD. Single-game cash on BUF@GB = $20 single + $20 SGPs = $40 (R11-1 cap $60).
- **MNF PIT@JAX ladder: DEFERRED to the MON chat** (BEO thin on PIT@JAX; 92%/31 mm rain forecast conflicts with the model's 40.6 total).

## Futures
No change Saturday. All 12/10 promo deployed (`m5/DEPLOY-2026-12-10.md`). Kalshi positions unchanged.

## Left off and why
- ATL +3 (sharp x3: Caesars, Tuley, lockandcash) vs model CLE (fair -4.7): **conflict, no cash play.** Under 36 vs model over 38.8: same conflict.
- CHI@MIA: model over 43.4 vs sharp Under 42.5 + 25 km/h wind + McCord: conflict, pass. MIA +15.5 lean only (SC uses +16.5).
- PIT@JAX Over (model 40.6 vs 37.5) overridden by heavy-rain forecast; decide Monday.
- IND@PHI Over 42.5 (fair 44.3, YT Over x4, IND vs PHI HIGH secondary 8.4): LEAN 1.8, off the cash card.
- LAR@SF SF -5.5 (1.4), PIT@JAX JAX -6.5 (1.1), TB +2 (1.2): leans.
- NO@CAR CAR -6 (1.4), DEN@NYJ, Hubbard/RJ Harvey props: DKP exposure groups.
- K. Walker o2.5 rec: replaced by his rush-yards over (stronger defensive case; one Walker leg per stack).

## Self-check (computed)
"""+sc+"""
- QB-shared exposure: SNF tiers 1-3 all ride Allen/Love (inherent to an island ladder); Morning + Afternoon share the BUF ML cap.
- No leg past -350; no ticket with more than two legs shorter than -200; BEO stack at the 2-legs-per-game cap (KC@CIN).
- Roster gate: see `ROSTER VET` line at the bottom.
"""
open('reports/bets/2026-w14-card.md','w').write(head+mid+tail)
print(len(head+mid+tail))
