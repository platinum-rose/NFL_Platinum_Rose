# Cross-Market Coherence - 2026-11-07

> Consensus context only. Actionable means eligible for deterministic coherence math, not approved or executable.
> Liquidity-warned/ineligible rows are excluded from the calculations. Settlement terms remain unverified.

Generated: 2026-11-07T02:02:35.936Z
Eligible-context contracts: 639 | Actionable coherence contracts: 326 | Context-only contracts: 313
Eligible-context teams: 32 | Actionable teams: 32 | Execution-eligible contracts: 0
Incoherent actionable teams: 1 | Ladder inversions: 0 | Nesting violations: 1
Source liquidity warnings: 4295 (77.84%)

## Required Caveats

- Gross yes-price probabilities drive coherence; fee-adjusted net odds remain preserved in the team-market map.
- Liquidity-warned rows can contribute to eligible-context counts but never to actionable coherence probabilities.
- Settlement terms are not locally verified, so this artifact is not an execution source.

## Actionable Coherence by Team (most incoherent first)

| Team | Eligible Context | Actionable | Max Div % | Softest | SB% | Conf% | Div% | Playoff% | Impl. Median Wins | Ladder Mono |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| LAR | 28 | 11 | 5 | super_bowl | 7 | 2 | 11 | 52 |  | yes |
| ARI | 17 | 7 | 0 |  |  |  | 1 | 4 | 6.82 | yes |
| ATL | 18 | 6 | 0 |  | 1 |  | 22.5 | 27 |  | yes |
| BAL | 22 | 16 | 0 |  | 1 | 1.5 | 2.5 | 17 | 8 | yes |
| BUF | 21 | 13 | 0 |  | 13.5 | 25 | 76 | 94 | 13.45 | yes |
| CAR | 24 | 9 | 0 |  | 1 |  | 32 | 30 | 7.78 | yes |
| CHI | 19 | 16 | 0 |  | 12.5 | 29.5 | 38 | 85 | 12.38 | yes |
| CIN | 21 | 14 | 0 |  | 5.5 | 19 | 55 | 83 | 12.23 | yes |
| CLE | 19 | 10 | 0 |  | 1 | 1 | 9 | 29 | 9 | yes |
| DAL | 19 | 10 | 0 |  | 2 | 4 | 28 | 29 | 8.3 | yes |
| DEN | 18 | 13 | 0 |  | 5 | 10.5 | 51 | 84 | 12.21 | yes |
| DET | 19 | 9 | 0 |  | 4.5 | 26 | 29 | 77 |  | yes |
| GB | 19 | 6 | 0 |  | 3 |  | 9 | 53 | 10.3 | yes |
| HOU | 21 | 12 | 0 |  | 1.5 | 3 | 10 | 33 | 8.74 | yes |
| IND | 18 | 5 | 0 |  |  |  | 1 | 2 | 5.49 | yes |
| JAX | 20 | 18 | 0 |  | 10.5 | 18 | 79.5 | 95 | 12.75 | yes |
| KC | 20 | 12 | 0 |  | 8 | 14 | 49 | 85 | 11.53 | yes |
| LAC | 19 | 7 | 0 |  |  |  |  |  | 4.35 | yes |
| LV | 19 | 7 | 0 |  | 1 |  |  | 22 | 8.06 | yes |
| MIA | 19 | 6 | 0 |  | 1 |  |  |  | 3.75 | yes |
| MIN | 19 | 9 | 0 |  | 3.5 |  | 26 | 73 | 11.42 | yes |
| NE | 25 | 14 | 0 |  | 3.5 | 9 | 24 | 77 | 10.67 | yes |
| NO | 19 | 5 | 0 |  | 1 |  | 15 | 13 |  | yes |
| NYG | 26 | 12 | 0 |  | 1.5 | 3 | 33 | 60 | 9 | yes |
| NYJ | 17 | 5 | 0 |  |  |  | 1 | 3 | 5.33 | yes |
| PHI | 19 | 13 | 0 |  | 1 | 1 | 5.5 | 6 | 5.62 | yes |
| PIT | 19 | 12 | 0 |  | 2 | 5 | 33 | 74 | 11.22 | yes |
| SEA | 18 | 10 | 0 |  | 5.5 | 10 | 23.5 | 54 | 10.38 | yes |
| SF | 24 | 16 | 0 |  | 14 | 36.5 | 77 | 96 | 13.3 | yes |
| TB | 19 | 8 | 0 |  | 1 | 2 | 32 | 36 | 8.07 | yes |
| TEN | 16 | 7 | 0 |  | 1 |  | 1 | 3 |  | yes |
| WAS | 18 | 8 | 0 |  | 1 | 2 | 18 | 18 |  | yes |

## Detected Actionable-Coherence Inconsistencies

### LAR - max divergence 5pp
- Nesting: super_bowl (7%) > conference (2%) by 5pp

