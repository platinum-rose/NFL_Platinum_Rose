# Large-Spread Game-State Usage Hypothesis

**Status:** Tracking pilot — Week 11, 2026. Not a placement rule and not a recommendation.

## Why this exists

One-sided games can change player usage materially after the favorite establishes a multi-score lead. This note records a falsifiable framework rather than treating the 2026 Week 11 Thursday game as proof.

## Anchor case: Indianapolis at Houston — 2026 Week 11

Final score: Houston 26, Indianapolis 3.

| Phase | Houston rushes | Houston dropbacks | Indianapolis rushes | Indianapolis dropbacks |
|---|---:|---:|---:|---:|
| First half | 13 | 19 | 11 | 20 |
| Second half | 24 | 10 | 6 | 13 |

Houston moved from near-balanced first-half usage to closeout usage after building its advantage. Indianapolis became more pass dependent while trailing, but that did not create efficient passing production. Houston RB1 David Montgomery logged 15 of his 26 carries after Houston first led by at least 14; RB2 usage was present but secondary. Source: ESPN play-by-play and final team/player box score, event `401873066`, retrieved after the final.

## Hypotheses to test

1. **Favorite early scoring:** In games that become one-sided, favorite passing-TD or first-half scoring paths are more plausible before the game state changes than full-game passing-volume paths.
2. **Favorite RB1 closeout:** Once a favorite leads by 14 or more, its primary back is the first rushing-volume beneficiary. Measure carries, rush attempts share, and rushing production after the threshold.
3. **RB2 is conditional:** RB2 volume is not assumed from the spread alone. Consider it only after a withdrawal gate: a 21-plus lead, a clearly reduced RB1 role, or team-specific historical fourth-quarter evidence.
4. **Trailing underdog risk:** A trailing underdog may pass more, but high-leverage passing, sacks, turnovers, and shortened drives can suppress both skill-player efficiency and field-goal opportunities. Do not infer a passing-over or kicker-over automatically.

## Candidate-screen rules

Track a game only when the pregame favorite is at least 9.5 points by a timestamped market capture. Before interpreting results, record starter status, weather, active backfield depth, and any game-specific personnel limitation.

Do not use this framework when:

- a quarterback, lead back, or offensive-line absence changes the expected game script;
- the market capture is stale or the price is not row-verified;
- a team is rotation-prone for a reason unrelated to score (injury limitation, suspension return, or declared snap count);
- the game never reaches the applicable lead threshold.

## Measurement plan

For every tracked game, log:

- first time favorite leads by 14 and by 21;
- each team's first-half and second-half rushes/dropbacks;
- RB1 and RB2 carries before and after each threshold;
- favorite QB pass attempts and passing TDs by half;
- underdog drives, sacks, turnovers, rush attempts, pass attempts, and field-goal attempts after the threshold;
- final score, final lead, and relevant inactive/starter notes.

Evaluate the pilot after all four designated Week 11 targets are final. The strategy advances only if the results support the mechanisms across games; a single replay of the Houston result does not validate it.

## Parlay-construction implications

Use the framework as a **correlation map**, not a license to stack every correlated leg:

- Separate early favorite scoring from late RB1 closeout exposure; they can coexist but must be priced as a real same-game offering.
- Treat RB2 as a distinct, higher-variance branch requiring the withdrawal gate.
- Avoid pairing the game-script thesis with automatic underdog rushing or kicker overs.
- For any combined build, use a fresh, accepted builder quote; standalone historical prices are not a combined price.
- Record the game-script hypothesis independently of any wager so its predictive accuracy is measurable without selection bias.

## Failure / review criteria

Mark the hypothesis down if favored RB1 post-lead usage fails to exceed team baseline, the favorite keeps throwing at normal volume after a 14-plus lead, or underdog late-game production repeatedly contradicts the proposed fragility. Revisit thresholds only after a documented sample, not after an isolated miss or hit.
