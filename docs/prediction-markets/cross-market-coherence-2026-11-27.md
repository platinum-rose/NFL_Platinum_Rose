# Cross-Market Coherence - 2026-11-27

> Consensus context only. Actionable means eligible for deterministic coherence math, not approved or executable.
> Liquidity-warned/ineligible rows are excluded from the calculations. Settlement terms remain unverified.

Generated: 2026-11-27T23:01:14.098Z
Eligible-context contracts: 496 | Actionable coherence contracts: 299 | Context-only contracts: 197
Eligible-context teams: 32 | Actionable teams: 32 | Execution-eligible contracts: 0
Incoherent actionable teams: 2 | Ladder inversions: 2 | Nesting violations: 0
Source liquidity warnings: 4006 (81.67%)

## Required Caveats

- Gross yes-price probabilities drive coherence; fee-adjusted net odds remain preserved in the team-market map.
- Liquidity-warned rows can contribute to eligible-context counts but never to actionable coherence probabilities.
- Settlement terms are not locally verified, so this artifact is not an execution source.

## Actionable Coherence by Team (most incoherent first)

| Team | Eligible Context | Actionable | Max Div % | Softest | SB% | Conf% | Div% | Playoff% | Impl. Median Wins | Ladder Mono |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| KC | 15 | 11 | 7 | win_total_11 | 8.5 | 19 | 44.5 | 98 | 12.5 | no |
| MIN | 15 | 13 | 5 | win_total_9 | 4.5 | 8 | 29 | 85 | 12.26 | no |
| ARI | 12 | 5 | 0 |  | 1 | 1 |  | 2 |  | yes |
| ATL | 15 | 8 | 0 |  | 1 |  |  | 10 | 6.33 | yes |
| BAL | 14 | 8 | 0 |  | 1 |  | 1 | 9 | 7.04 | yes |
| BUF | 15 | 12 | 0 |  | 17 | 45.5 | 99 | 99 | 14.81 | yes |
| CAR | 14 | 9 | 0 |  | 1 | 1 | 54 | 55 | 8.47 | yes |
| CHI | 15 | 13 | 0 |  | 9 | 30 | 47.5 | 93 | 13.32 | yes |
| CIN | 15 | 8 | 0 |  | 7.5 | 39 | 74.5 | 98 | 12.65 | yes |
| CLE | 14 | 9 | 0 |  | 1 |  | 9 | 64 | 10 | yes |
| DAL | 17 | 15 | 0 |  | 1 | 2 | 5 | 11 | 7.65 | yes |
| DEN | 16 | 8 | 0 |  | 4.5 | 13 | 53 | 98 |  | yes |
| DET | 15 | 10 | 0 |  | 3.5 |  | 19 | 82 | 12.07 | yes |
| GB | 15 | 12 | 0 |  | 1.5 | 2 | 1 | 22 | 9.74 | yes |
| HOU | 19 | 10 | 0 |  | 1 |  |  | 44 | 8.96 | yes |
| IND | 13 | 3 | 0 |  |  |  |  |  |  | yes |
| JAX | 15 | 9 | 0 |  | 8 | 19 | 55 | 99 | 12.42 | yes |
| LAC | 15 | 9 | 0 |  | 1 |  | 1 | 1 | 3.82 | yes |
| LAR | 24 | 13 | 0 |  | 5.5 | 9 |  | 57 | 10.7 | yes |
| LV | 15 | 8 | 0 |  | 1 | 7 | 1 | 7 | 6.8 | yes |
| MIA | 13 | 6 | 0 |  |  |  |  | 1 | 2.92 | yes |
| NE | 16 | 10 | 0 |  | 1 |  | 2 | 28 | 7.93 | yes |
| NO | 14 | 4 | 0 |  | 1 |  |  | 7 |  | yes |
| NYG | 23 | 14 | 0 |  | 1 | 9.5 | 67 | 72 | 9.76 | yes |
| NYJ | 12 | 5 | 0 |  | 1 |  |  | 1 | 6.25 | yes |
| PHI | 15 | 11 | 0 |  | 1 |  | 3.5 | 5 | 6.62 | yes |
| PIT | 20 | 12 | 0 |  | 1 | 1 | 10 | 68 | 9.93 | yes |
| SEA | 15 | 10 | 0 |  | 3.5 |  |  | 55 | 10.81 | yes |
| SF | 18 | 14 | 0 |  | 20.5 | 49 |  | 99 | 14.61 | yes |
| TB | 15 | 7 | 0 |  | 1 |  | 23.5 | 33 |  | yes |
| TEN | 12 | 4 | 0 |  |  |  |  |  |  | yes |
| WAS | 15 | 9 | 0 |  | 1 | 8 | 22 | 25 | 8.17 | yes |

## Detected Actionable-Coherence Inconsistencies

### KC - max divergence 7pp
- Ladder inversion: P(>=11) exceeds P(>=10) by 7pp

### MIN - max divergence 5pp
- Ladder inversion: P(>=9) exceeds P(>=8) by 5pp

