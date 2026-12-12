# Cross-Market Coherence - 2026-11-18

> Consensus context only. Actionable means eligible for deterministic coherence math, not approved or executable.
> Liquidity-warned/ineligible rows are excluded from the calculations. Settlement terms remain unverified.

Generated: 2026-11-18T23:01:04.046Z
Eligible-context contracts: 515 | Actionable coherence contracts: 273 | Context-only contracts: 242
Eligible-context teams: 32 | Actionable teams: 32 | Execution-eligible contracts: 0
Incoherent actionable teams: 1 | Ladder inversions: 1 | Nesting violations: 0
Source liquidity warnings: 3772 (81.14%)

## Required Caveats

- Gross yes-price probabilities drive coherence; fee-adjusted net odds remain preserved in the team-market map.
- Liquidity-warned rows can contribute to eligible-context counts but never to actionable coherence probabilities.
- Settlement terms are not locally verified, so this artifact is not an execution source.

## Actionable Coherence by Team (most incoherent first)

| Team | Eligible Context | Actionable | Max Div % | Softest | SB% | Conf% | Div% | Playoff% | Impl. Median Wins | Ladder Mono |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| SF | 20 | 12 | 2 | win_total_10 | 15 | 29.5 | 85 |  | 14 | no |
| ARI | 14 | 3 | 0 |  |  |  |  |  | 5.56 | yes |
| ATL | 15 | 8 | 0 |  |  | 1 | 8.5 | 11 | 6.5 | yes |
| BAL | 14 | 7 | 0 |  | 1 |  |  | 11 | 7.36 | yes |
| BUF | 15 | 9 | 0 |  | 14 | 53 | 98 | 98 |  | yes |
| CAR | 15 | 6 | 0 |  | 1 |  | 39 | 45 | 7.95 | yes |
| CHI | 17 | 12 | 0 |  | 10 | 27.5 | 32 | 87 | 12.64 | yes |
| CIN | 15 | 11 | 0 |  | 8 | 27.5 |  | 98 | 13.41 | yes |
| CLE | 13 | 10 | 0 |  | 1 | 5 |  | 59 | 9.65 | yes |
| DAL | 16 | 10 | 0 |  | 1 | 2 | 25.5 | 28 | 8.13 | yes |
| DEN | 15 | 10 | 0 |  | 5 |  | 51 | 96 | 13.07 | yes |
| DET | 17 | 11 | 0 |  | 4 | 14 | 28.5 | 81 | 12.16 | yes |
| GB | 21 | 11 | 0 |  | 2 | 5 | 12.5 | 40 | 10.32 | yes |
| HOU | 20 | 12 | 0 |  | 1 |  | 4 | 32 | 8.63 | yes |
| IND | 14 | 3 | 0 |  |  |  |  |  | 5.57 | yes |
| JAX | 16 | 10 | 0 |  | 12 | 23 | 95.5 | 97 | 13.19 | yes |
| KC | 15 | 5 | 0 |  | 9 |  |  | 96 |  | yes |
| LAC | 14 | 9 | 0 |  |  |  |  | 1 | 4.84 | yes |
| LAR | 29 | 11 | 0 |  | 6 | 9 | 6 | 50 | 10.57 | yes |
| LV | 14 | 9 | 0 |  | 1 | 1 |  | 9 | 7.15 | yes |
| MIA | 13 | 6 | 0 |  |  |  | 1 | 1 | 3.11 | yes |
| MIN | 16 | 14 | 0 |  | 8 | 15 | 38.5 | 92 | 12.75 | yes |
| NE | 14 | 9 | 0 |  |  |  | 2 | 20 | 7.96 | yes |
| NO | 15 | 4 | 0 |  |  | 1 |  | 11 |  | yes |
| NYG | 24 | 11 | 0 |  | 1 | 2.5 | 53.5 | 55 | 8.78 | yes |
| NYJ | 12 | 5 | 0 |  |  |  |  | 1 | 5.24 | yes |
| PHI | 17 | 8 | 0 |  |  |  | 1.5 | 1 | 4.87 | yes |
| PIT | 15 | 7 | 0 |  |  | 3 |  | 74 | 10.65 | yes |
| SEA | 15 | 10 | 0 |  | 4 | 8 |  | 57 | 10.91 | yes |
| TB | 16 | 9 | 0 |  | 1 | 3 | 39 | 38 | 7.56 | yes |
| TEN | 13 | 3 | 0 |  |  |  |  |  | 3.7 | yes |
| WAS | 16 | 8 | 0 |  |  | 1 | 15 | 18 | 7.15 | yes |

## Detected Actionable-Coherence Inconsistencies

### SF - max divergence 2pp
- Ladder inversion: P(>=10) exceeds P(>=9) by 2pp

