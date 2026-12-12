# Cross-Market Coherence - 2026-11-04

> Consensus context only. Actionable means eligible for deterministic coherence math, not approved or executable.
> Liquidity-warned/ineligible rows are excluded from the calculations. Settlement terms remain unverified.

Generated: 2026-11-04T23:01:03.090Z
Eligible-context contracts: 603 | Actionable coherence contracts: 368 | Context-only contracts: 235
Eligible-context teams: 32 | Actionable teams: 32 | Execution-eligible contracts: 0
Incoherent actionable teams: 1 | Ladder inversions: 1 | Nesting violations: 0
Source liquidity warnings: 4143 (81.57%)

## Required Caveats

- Gross yes-price probabilities drive coherence; fee-adjusted net odds remain preserved in the team-market map.
- Liquidity-warned rows can contribute to eligible-context counts but never to actionable coherence probabilities.
- Settlement terms are not locally verified, so this artifact is not an execution source.

## Actionable Coherence by Team (most incoherent first)

| Team | Eligible Context | Actionable | Max Div % | Softest | SB% | Conf% | Div% | Playoff% | Impl. Median Wins | Ladder Mono |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| PHI | 18 | 16 | 3 | win_total_8 | 1 | 1 | 4 | 4 | 5.46 | no |
| ARI | 15 | 7 | 0 |  | 1 |  |  | 5 | 6.59 | yes |
| ATL | 17 | 10 | 0 |  | 1 | 1 | 21 | 27 | 7.5 | yes |
| BAL | 19 | 15 | 0 |  | 1 | 2 | 5 | 30 | 8.04 | yes |
| BUF | 19 | 12 | 0 |  | 13.5 | 23 | 1 | 94 | 13.46 | yes |
| CAR | 19 | 9 | 0 |  | 1 |  | 32 | 37 | 7.8 | yes |
| CHI | 19 | 15 | 0 |  | 12 | 17 | 37 | 68.5 | 12.45 | yes |
| CIN | 19 | 10 | 0 |  | 5.5 | 12 | 53.5 | 84 | 11.92 | yes |
| CLE | 18 | 11 | 0 |  | 1 | 1.5 | 9 | 31 | 9 | yes |
| DAL | 18 | 14 | 0 |  | 1.5 | 4 | 27 | 31 | 8.22 | yes |
| DEN | 18 | 13 | 0 |  | 5 | 9.5 | 49.5 | 85 | 12.26 | yes |
| DET | 19 | 13 | 0 |  | 4.5 | 9 | 29.5 | 76 | 11.47 | yes |
| GB | 19 | 11 | 0 |  | 3 | 6 | 9.5 | 53 | 10.13 | yes |
| HOU | 20 | 10 | 0 |  | 2 | 3 | 12 | 34 | 8.65 | yes |
| IND | 17 | 11 | 0 |  | 1 |  | 1.5 | 2 | 5.63 | yes |
| JAX | 20 | 13 | 0 |  | 8 | 15.5 | 84.5 | 93 | 12.42 | yes |
| KC | 20 | 14 | 0 |  | 8.5 | 16 | 45 | 83 | 11.65 | yes |
| LAC | 19 | 10 | 0 |  |  |  |  | 2 | 4.57 | yes |
| LAR | 17 | 9 | 0 |  | 6.5 | 11 |  | 52 |  | yes |
| LV | 19 | 12 | 0 |  | 1 | 1 | 5 | 23 | 8.19 | yes |
| MIA | 18 | 8 | 0 |  | 1 |  | 1 | 2 | 3.88 | yes |
| MIN | 19 | 13 | 0 |  | 3.5 | 8 | 24 | 71 | 11.32 | yes |
| NE | 18 | 9 | 0 |  | 3 | 9 | 25 | 75 | 10.69 | yes |
| NO | 23 | 11 | 0 |  | 1 | 1 | 15 | 16 | 6.61 | yes |
| NYG | 19 | 17 | 0 |  | 1 | 3.5 | 32.5 | 60 | 9.11 | yes |
| NYJ | 17 | 7 | 0 |  |  | 1 |  | 2 | 5.36 | yes |
| PIT | 23 | 18 | 0 |  | 2 | 4.5 | 32.5 | 72 | 11 | yes |
| SEA | 22 | 13 | 0 |  | 4.5 | 9 | 13 | 55 | 10.36 | yes |
| SF | 23 | 15 | 0 |  | 14.5 | 25 |  | 96 | 13.26 | yes |
| TB | 19 | 11 | 0 |  | 1 | 2 | 31 | 37 | 8.14 | yes |
| TEN | 16 | 4 | 0 |  |  |  |  | 1 | 4.05 | yes |
| WAS | 17 | 7 | 0 |  | 1 | 1 | 15 | 20 | 6.81 | yes |

## Detected Actionable-Coherence Inconsistencies

### PHI - max divergence 3pp
- Ladder inversion: P(>=8) exceeds P(>=7) by 3pp

