# M7b: legacy BKR open-spot liquidation + fresh postseason open parlays (2026-12-15 ~7:55 PM PT). Proposal only; Andy places.
Script: m7/m7_legacy.py -> m7/legacy-plan.json (same 40k worlds as HEDGE-NETWORK.md; totals and edge sides modeled as fair -110 coin flips, seeded).

## Summary
- **The pot:** $1,134.55 of legacy equity in 5 tickets. The one-side + one-total rule forces 4 sides + 5 totals. Whatever we pick, ~9 legs at -110 cost ~$90, so the expected cash-out is ~$1,046.
  Maximum profit therefore means: never let a ticket expire (that loses all of it), pick legs that carry a real edge or hedge the book (same EV, much less risk), and resolve fast.
- **W15, this week (first game TNF SF@LAC Thu 12/17 5:15 PM PT): fill all five TOTALS.** 731063264 ($401.68, total only) cashes $766.55 or dies by MNF; the four two-spot tickets kill-or-double (~50% each).
  Use at least 3 games (max 2 tickets per game total per slate). Candidates from W15 pass 4a: CHI@BUF Under, BAL@PIT Over, DEN@LV Over. These are model-only leans (rule flag: model totals are not a reason; Unders need wind or a QB downgrade), so the final picks come from the Wed/Thu W15 intel pass.
- **W16: the DEN ML v BUF 12/25 side goes on a SMALL survivor only:** 731536472 ($147 after its total) if alive, else 731062665 ($199). If neither survived, no legacy on DEN (F1 below still covers it).
- **W17-W18: big survivors** (730888303 -> ~$597, 730737412 -> ~$456): the larger takes a W18 scenario side, SEA ML @LAR if GB is still alive (same side as the M6 ladder) else LAR ML v SEA (SEA-out); the other takes the best 2+ point-edge side from the weekly fair-line model. **Every legacy ticket is settled by W18 (1/10).**
- **Result:** expected proceeds $1,046, P(all five lose) 18%, P(>= $500 back) 73%; ~$383 expected by 12/21 (731063264).
| fill plan | E[proceeds] | E[book+legacy] if BUF loses #1 | E[book+legacy] in fine worlds | E net (book+legacy) |
|---|---|---|---|---|
| Book alone (no legacy) | - | -132 | +61 | -5.7 |
| Legacy on unrelated -110 sides | $1054 | -218 | -15 | -86.0 |
| Big ticket on DEN 12/25 (over-hedge) | $1044 | +47 | -162 | -95.8 |
| **Recommended** | $1046 | -82 | -122 | -94.5 |
  Recommended nearly flattens the book across scenarios (gap $40 vs $193 alone) for ~$8 more expected vig than unrelated fills. A big ticket on DEN over-hedges.

## Fresh open parlays for the postseason
- An open slot is pre-committed equity; it only adds value when its fixed legs are bets we want anyway. Pure carriers pay vig for nothing, so **N4 (CIN carrier) is withdrawn** (ai_record w16-m7-N4 withdrawn).
- **F1 = N1 converted:** DEN ML v BUF 12/25 + 2 OPEN slots held for the playoffs (total at WC/Div, side at the AFC title game or SB), instead of W17-W18 fills. $30, funded from 731063264's cash-out if it hits (legacy proceeds), else $20 BKR BetPoints.
  Arrives in January with ~$69 of equity in 89% of the worlds where BUF loses the #1 seed (92% where BUF falls to #3+) and only 20% of fine worlds: hedge capacity lands where the bye is lost.
- **F2 (WC weekend, from legacy proceeds):** 1 fixed WC leg that hedges the books live pairings + 1 OPEN side for conference weekend. A single open slot avoids the side + total rule and takes over the crown tickets' job. Size it from what the legacy fills returned.
- Keep the rest of the legacy cash as off-bankroll BKR cash for conference-weekend / SB hedges: straight hedges then are cheaper than carrying it in parlays.
- N3 ($4) and the M6 ladder are unchanged. New stake drops to M6 $11.60 + N3 $4 + F1 $20 (only if 731063264 loses) + $15 reserve.
- **Check first:** the 2026 BKR open tickets 742743614, 742857115, 742857676, 742857778 (status unknown since W13). If alive, they are already up to 7 fresh open slots for January at no new cost.

## Flags for Andy
- "Fill or kill within a month" overrides the old postseason-only usage rule on 730888303 / 730737412 (otherwise they risk expiry).
- Bankroll: the ledger says new 2026 open-spot tickets count toward 2026; proposal: F1/F2 funded 100% from legacy proceeds stay off-bankroll. Your call.
- Same-game side + total on one ticket is still unconfirmed at BKR. If allowed, a dog ML + same-game Under is mildly correlated but priced as independent (small extra EV); this plan doesn't need it.
- Prices: totals assumed -110 with no edge; DEN W16 from Kalshi mid + hold; W18 sides model-only. Re-check at fill time.
