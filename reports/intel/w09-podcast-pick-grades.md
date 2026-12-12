# Week 9 podcast pick grades (2026)

Source: `data/podcasts/youtube-extracted-picks-2026-w09.json` (85 unique positions, Pass 1 + 2a + 2b, Claude-verified). Graded by `scripts/master-intel/grade_podcast_picks.py --week 9` against the cached ESPN summaries. Machine-readable: `reports/intel/w09-podcast-pick-grades.json`. Grader fix 11/10: picks with no spoken line are now ungradable instead of crashing (backup `grade_podcast_picks.py.bak-claude-20261110-nullline`).

## Headline

- **32-49-0, -20.01 units** (flat 1u; spoken price only, else -110). 4 ungradable (2 no spoken line; 2 completions/attempts markets the grader doesn't handle yet).
- Ross Tucker / Even Money 2-16 (-14.18u) drove most of the loss: 0-9 for Tucker himself. Warren Sharp the only clearly positive outlet (3-1, +1.70u).
- By market: sides/totals 23-29 (-8.17u); player yardage/counts 8-17 (-9.75u); anytime/first TD 1-3 (-2.09u).

## By outlet

| Outlet | W-L-P | Ungradable | Units |
|---|---|---:|---:|
| Warren Sharp | 3-1-0 | 0 | +1.70 |
| The Volume | 2-2-0 | 0 | -0.18 |
| Sharp or Square | 2-2-0 | 0 | -0.18 |
| BettingPros | 18-18-0 | 4 | -1.71 |
| Action Network | 5-10-0 | 0 | -5.46 |
| Ross Tucker | 2-16-0 | 0 | -14.18 |

## By expert (season-to-date = W8 + W9)

| Expert | W-L-P | Ungradable | W9 units | W8 + W9 units |
|---|---|---:|---:|---:|
| Simon Hunter + Chad Millman (joint) | 2-0-0 | 0 | +1.82 | +1.82 |
| Matt Perrault | 3-1-0 | 1 | +1.65 | +1.62 |
| Tara Roberts | 4-2-0 | 1 | +1.64 | +1.64 |
| Matt Moore | 1-0-0 | 0 | +0.91 | +1.82 |
| Warren Sharp | 1-0-0 | 0 | +0.89 | +1.76 |
| Rich Hribar | 2-1-0 | 0 | +0.82 | -0.31 |
| Scott Bogman | 1-1-0 | 1 | -0.09 | -0.21 |
| Simon Hunter | 2-2-0 | 0 | -0.18 | +0.54 |
| Pat Fitzmaurice | 2-2-0 | 0 | -0.18 | -0.18 |
| The Favorites show (Brandon Kravitz & Kendra Middleton; joint contest plays) | 2-3-0 | 0 | -1.18 | -1.18 |
| Chad Millman | 0-2-0 | 0 | -2.00 | -5.09 |
| Andrew Erickson | 2-4-0 | 0 | -2.18 | +3.43 |
| BettingPros show (Erickson/Wormeli; turn not attributable from captions) | 6-8-0 | 1 | -2.55 | -2.55 |
| Steve Fezzik | 2-7-0 | 0 | -5.18 | -4.64 |
| Brandon Anderson | 2-7-0 | 0 | -5.18 | -17.12 |
| Ross Tucker | 0-9-0 | 0 | -9.00 | -9.00 |

Speaker labels follow the Pass 2 rules (show-level when the transcript does not name the speaker), so some W8 names and W9 show labels do not line up; season-to-date only joins exact name matches.
