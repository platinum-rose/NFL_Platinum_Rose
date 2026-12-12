# Cross-Market Coherence - 2026-11-15

> Consensus context only. Actionable means eligible for deterministic coherence math, not approved or executable.
> Liquidity-warned/ineligible rows are excluded from the calculations. Settlement terms remain unverified.

Generated: 2026-11-15T05:02:20.011Z
Eligible-context contracts: 593 | Actionable coherence contracts: 241 | Context-only contracts: 352
Eligible-context teams: 32 | Actionable teams: 32 | Execution-eligible contracts: 0
Incoherent actionable teams: 1 | Ladder inversions: 0 | Nesting violations: 1
Source liquidity warnings: 3939 (79.77%)

## Required Caveats

- Gross yes-price probabilities drive coherence; fee-adjusted net odds remain preserved in the team-market map.
- Liquidity-warned rows can contribute to eligible-context counts but never to actionable coherence probabilities.
- Settlement terms are not locally verified, so this artifact is not an execution source.

## Actionable Coherence by Team (most incoherent first)

| Team | Eligible Context | Actionable | Max Div % | Softest | SB% | Conf% | Div% | Playoff% | Impl. Median Wins | Ladder Mono |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| LAR | 26 | 7 | 3 | super_bowl | 4 | 1 |  | 46 |  | yes |
| ARI | 18 | 6 | 0 |  |  | 1 |  | 1 | 5.75 | yes |
| ATL | 15 | 5 | 0 |  |  |  |  | 18 | 7.12 | yes |
| BAL | 18 | 9 | 0 |  | 1 | 1.5 |  | 16 | 8 | yes |
| BUF | 20 | 12 | 0 |  | 14 | 24.5 | 87 | 96 | 13.91 | yes |
| CAR | 22 | 6 | 0 |  |  |  |  | 28 | 7.51 | yes |
| CHI | 17 | 10 | 0 |  | 10 |  | 39 | 68.5 | 12.53 | yes |
| CIN | 18 | 8 | 0 |  | 6 | 13 | 64 | 93 | 12.8 | yes |
| CLE | 17 | 5 | 0 |  | 1 | 1 |  | 24 | 9 | yes |
| DAL | 23 | 9 | 0 |  | 1 |  | 34 | 35 | 8.55 | yes |
| DEN | 19 | 13 | 0 |  | 4 | 11 | 57 | 79 | 12.94 | yes |
| DET | 17 | 9 | 0 |  | 4 | 23 | 25 | 77 | 11.65 | yes |
| GB | 17 | 7 | 0 |  | 3 | 7 | 13 | 65 | 11.17 | yes |
| HOU | 20 | 9 | 0 |  | 2 | 3 | 10 | 41 | 9.32 | yes |
| IND | 17 | 3 | 0 |  |  |  | 1 |  |  | yes |
| JAX | 20 | 8 | 0 |  |  | 21 | 90.5 | 95 | 13.13 | yes |
| KC | 20 | 8 | 0 |  | 9 | 14 | 43 | 92 | 12 | yes |
| LAC | 18 | 9 | 0 |  |  | 1 |  | 1 | 3.8 | yes |
| LV | 19 | 10 | 0 |  |  | 3.5 | 5 | 11 | 7.54 | yes |
| MIA | 18 | 3 | 0 |  |  |  |  |  | 3.28 | yes |
| MIN | 17 | 10 | 0 |  | 5 | 15 |  | 69 | 11.43 | yes |
| NE | 19 | 6 | 0 |  | 2 | 4 | 10 |  | 10.1 | yes |
| NO | 16 | 4 | 0 |  |  | 1 | 17 | 21 |  | yes |
| NYG | 24 | 10 | 0 |  |  | 11 | 50 | 52 | 8.56 | yes |
| NYJ | 16 | 6 | 0 |  |  | 1 |  | 1 | 5.39 | yes |
| PHI | 18 | 9 | 0 |  |  |  | 1.5 | 1 | 4.9 | yes |
| PIT | 18 | 6 | 0 |  |  | 4 |  | 73 |  | yes |
| SEA | 21 | 8 | 0 |  | 3 | 12.5 |  | 53 | 10.81 | yes |
| SF | 17 | 11 | 0 |  | 14 | 28 | 53 | 98 | 13.61 | yes |
| TB | 17 | 5 | 0 |  | 1 |  |  | 39 | 7.55 | yes |
| TEN | 15 | 2 | 0 |  |  |  |  |  |  | yes |
| WAS | 16 | 8 | 0 |  |  |  | 15 | 18.5 | 7.21 | yes |

## Detected Actionable-Coherence Inconsistencies

### LAR - max divergence 3pp
- Nesting: super_bowl (4%) > conference (1%) by 3pp

