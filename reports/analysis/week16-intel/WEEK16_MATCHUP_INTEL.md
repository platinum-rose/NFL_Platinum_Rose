# Week 16 matchup intelligence staging

Generated Wed, 12/23, 1:25 PM PT by scripts/analysis/build-weekly-matchup-intel.mjs. Schedule source is public/schedule.json (16 games). Season baselines come from the Week 16 team dossiers (completed data through Week 15). Each pair is away / home. Data only: no picks, no card. Market numbers are non-executable until the exact row is freshly verified.

## Season baselines

| Matchup | Kickoff (PT) | Record | PPG | Points allowed | Off EPA/play | Def EPA/play (lower = better) | SRS | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HOU@PHI | Thu, 12/24, 5:15 PM | 5-9-0 / 4-10-0 | 23.1 / 18.6 | 21.1 / 26.1 | 0.005 / -0.110 | -0.015 / 0.077 | 1.0 / -8.0 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/HOU@PHI.json) |
| GB@CHI | Fri, 12/25, 10:00 AM | 8-6-0 / 11-3-0 | 24.1 / 27.5 | 22.4 / 21.3 | 0.052 / 0.050 | -0.028 / -0.024 | 3.1 / 7.3 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/GB@CHI.json) |
| BUF@DEN | Fri, 12/25, 1:30 PM | 12-2-0 / 11-3-0 | 30.3 / 24.1 | 22.1 / 21.4 | 0.134 / -0.009 | 0.012 / -0.022 | 8.9 / 2.7 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/BUF@DEN.json) |
| LAR@SEA | Fri, 12/25, 5:15 PM | 8-6-0 / 9-5-0 | 23.3 / 24.2 | 19.1 / 16.6 | 0.045 / 0.011 | -0.071 / -0.093 | 3.5 / 6.7 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/LAR@SEA.json) |
| CIN@IND | Sat, 12/26, 1:30 PM | 9-5-0 / 4-10-0 | 26.9 / 20.1 | 22.6 / 25.1 | 0.094 / -0.091 | 0.036 / 0.016 | 3.2 / -6.0 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/CIN@IND.json) |
| WAS@MIN | Sat, 12/26, 5:00 PM | 6-7-1 / 10-4-0 | 22.0 / 19.9 | 23.4 / 16.3 | 0.002 / -0.087 | 0.029 / -0.100 | -3.3 / 5.5 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/WAS@MIN.json) |
| TB@ATL | Sun, 12/27, 10:00 AM | 5-9-0 / 4-10-0 | 22.6 / 18.7 | 23.1 / 25.3 | -0.053 / -0.077 | -0.056 / 0.025 | -0.5 / -4.0 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/TB@ATL.json) |
| LAC@MIA | Sun, 12/27, 10:00 AM | 2-12-0 / 1-13-0 | 18.0 / 14.9 | 26.4 / 26.5 | -0.138 / -0.106 | 0.029 / 0.075 | -7.2 / -8.2 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/LAC@MIA.json) |
| ARI@NO | Sun, 12/27, 10:00 AM | 4-10-0 / 4-10-0 | 18.6 / 22.2 | 30.2 / 27.2 | -0.076 / -0.038 | 0.085 / 0.040 | -9.7 / -4.1 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/ARI@NO.json) |
| NE@NYJ | Sun, 12/27, 10:00 AM | 8-6-0 / 5-9-0 | 22.4 / 21.5 | 21.9 / 23.4 | 0.021 / 0.004 | 0.017 / 0.017 | 3.4 / -2.7 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/NE@NYJ.json) |
| CAR@PIT | Sun, 12/27, 10:00 AM | 8-6-0 / 8-5-1 | 29.0 / 19.7 | 26.7 / 18.3 | 0.088 / -0.065 | 0.045 / -0.053 | 2.1 / 0.7 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/CAR@PIT.json) |
| CLE@BAL | Sun, 12/27, 10:00 AM | 8-6-0 / 4-9-1 | 19.1 / 22.1 | 20.0 / 26.1 | -0.027 / 0.006 | -0.012 / 0.034 | -1.9 / -4.6 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/CLE@BAL.json) |
| TEN@LV | Sun, 12/27, 1:05 PM | 3-11-0 / 5-9-0 | 20.6 / 24.2 | 28.0 / 29.4 | -0.010 / -0.016 | 0.101 / 0.101 | -8.3 / -4.1 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/TEN@LV.json) |
| SF@KC | Sun, 12/27, 1:25 PM | 13-1-0 / 9-5-0 | 30.5 / 24.1 | 19.9 / 17.1 | 0.197 / 0.094 | -0.021 / -0.074 | 9.6 / 6.1 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/SF@KC.json) |
| JAX@DAL | Sun, 12/27, 5:20 PM | 10-4-0 / 5-9-0 | 26.9 / 29.1 | 16.6 / 29.8 | 0.073 / 0.132 | -0.130 / 0.129 | 7.7 / -2.4 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/JAX@DAL.json) |
| NYG@DET | Mon, 12/28, 5:15 PM | 8-5-1 / 11-3-0 | 22.4 / 28.6 | 23.4 / 22.8 | 0.001 / 0.104 | 0.003 / 0.031 | -2.0 / 5.7 | [dossier](../../../data/generated/team-dossiers/2026-w16/matchups/NYG@DET.json) |

## Quarterbacks and availability

ESPN starter per team dossier; AMBIGUOUS = ESPN status unresolved (re-verify after the Wed/Thu practice reports). Counts are OUT-IR / Q-D entries. Availability as of: ESPN status 2026-12-23T21:13:25Z, projected starters 2026-12-23T21:16:51.015Z, roster snapshot 2026-12-23T21:13:23.132400+00:00.

| Matchup | Away QB | Home QB | Away OUT-IR / Q-D | Home OUT-IR / Q-D | Away line risk | Home line risk |
| --- | --- | --- | --- | --- | --- | --- |
| HOU@PHI | C.J. Stroud | Tanner McKee | 2 / 6 | 4 / 10 | OL watch, DL cluster | OL watch, DL watch |
| GB@CHI | Jordan Love | Caleb Williams | 5 / 5 | 2 / 5 | DL cluster | OL watch |
| BUF@DEN | Josh Allen | Bo Nix | 3 / 4 | 1 / 5 | DL watch | - |
| LAR@SEA | Matthew Stafford | Sam Darnold | 3 / 4 | 2 / 3 | OL watch | - |
| CIN@IND | Joe Burrow **AMBIGUOUS** | Anthony Richardson Sr. | 3 / 5 | 5 / 2 | DL watch | DL watch |
| WAS@MIN | Jayden Daniels | Kirk Cousins | 1 / 11 | 2 / 6 | DL watch | - |
| TB@ATL | Baker Mayfield | Daniel Jones | 3 / 3 | 0 / 8 | OL watch, DL watch | - |
| LAC@MIA | Justin Herbert | Malik Willis | 1 / 5 | 1 / 5 | OL watch | OL watch |
| ARI@NO | Carson Beck | Spencer Rattler | 6 / 4 | 3 / 3 | OL cluster, DL watch | - |
| NE@NYJ | Tommy DeVito | Geno Smith | 3 / 1 | 2 / 1 | OL watch | OL watch, DL watch |
| CAR@PIT | Bryce Young | Will Howard | 4 / 4 | 5 / 3 | OL watch | OL watch, DL watch |
| CLE@BAL | Shedeur Sanders | Jacoby Brissett | 0 / 5 | 3 / 3 | - | - |
| TEN@LV | Cam Ward | Fernando Mendoza | 4 / 3 | 0 / 6 | OL watch, DL watch | OL watch, DL watch |
| SF@KC | Brock Purdy | Patrick Mahomes | 1 / 3 | 1 / 5 | - | OL watch, DL watch |
| JAX@DAL | Trevor Lawrence **AMBIGUOUS** | Dak Prescott | 1 / 5 | 4 / 2 | OL watch | OL watch |
| NYG@DET | J.J. McCarthy | Jared Goff | 3 / 5 | 6 / 5 | OL watch | OL cluster |

## Secondary matchup vulnerability (high / medium)

18 of 32 offense-vs-secondary pairings rate medium or high (snapshot 2026-12-23T02:07:03.247Z). Manual review required; none is a pick. Full detail: [secondary-matchup-vulnerability-2026-w16.md](../../../docs/secondary-matchups/secondary-matchup-vulnerability-2026-w16.md).

| Offense vs defense | Tier | Severity | Secondary absences | Top targets (roster-gated) | Weakness tags |
| --- | --- | --- | --- | --- | --- |
| DET vs NYG | high | 10.27 | 6 | Amon-Ra St. Brown, Sam LaPorta | alpha_wr_boost, boundary_wr_boost, hot_read_boost, inside_seam_boost |
| GB vs CHI | high | 7.72 | 6 | Matthew Golden, Savion Williams | inside_seam_boost, slot_wr_boost, te_middle_boost, underneath_volume_boost |
| PIT vs CAR | high | 6.08 | 2 | DK Metcalf, Michael Pittman Jr. | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, outside_wr_boost |
| LAR vs SEA | high | 5.77 | 4 | CJ Daniels, Konata Mumpfield | boundary_wr_boost, deep_pass_boost, inside_seam_boost, outside_wr_boost |
| CIN vs IND | high | 5.32 | 2 | Ja'Marr Chase, Tee Higgins | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, inside_seam_boost |
| JAX vs DAL | high | 5.32 | 2 | Brian Thomas Jr., Parker Washington | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, hot_read_boost |
| NO vs ARI | medium | 4.73 | 3 | Chris Olave, Bryce Lance | deep_pass_boost, inside_seam_boost, post_cross_boost, slot_wr_boost |
| CAR vs PIT | medium | 4.58 | 3 | Tetairoa McMillan, Jalen Coker | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, hot_read_boost |
| DAL vs JAX | medium | 4.58 | 3 | CeeDee Lamb, George Pickens | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, hot_read_boost |
| DEN vs BUF | medium | 3.38 | 2 | Evan Engram, Pat Bryant | inside_seam_boost, slot_wr_boost, te_middle_boost, underneath_volume_boost |
| LAC vs MIA | medium | 3.38 | 2 | Ladd McConkey, David Njoku | inside_seam_boost, post_cross_boost, slot_wr_boost, te_middle_boost |
| KC vs SF | medium | 3.38 | 2 | Rashee Rice, Josh Downs | slot_wr_boost, te_middle_boost, underneath_volume_boost |
| SEA vs LAR | medium | 3.04 | 1 | Cooper Kupp, Jaxon Smith-Njigba | boundary_wr_boost, outside_wr_boost, slot_wr_boost, underneath_volume_boost |
| ATL vs TB | medium | 2.86 | 2 | Drake London, Jahan Dotson | boundary_wr_boost, hot_read_boost, outside_wr_boost, slot_wr_boost |
| HOU vs PHI | medium | 2.7 | 2 | Kayshon Boutte, Dalton Schultz | inside_seam_boost, post_cross_boost, slot_wr_boost, te_middle_boost |
| CHI vs GB | medium | 2.7 | 2 | Kalif Raymond, Rome Odunze | boundary_wr_boost, inside_seam_boost, outside_wr_boost, post_cross_boost |
| MIA vs LAC | medium | 2.7 | 2 | Chris Bell, Kevin Coleman Jr. | inside_seam_boost, post_cross_boost, slot_wr_boost, te_middle_boost |
| NYG vs DET | medium | 2.7 | 2 | Malik Nabers, Isaiah Likely | inside_seam_boost, post_cross_boost, slot_wr_boost, te_middle_boost |

## Market win probabilities (de-vigged)

From plan-2026-w16.json (odds as of 2026-12-22T21:00:00+00:00; supabase:game_odds_snapshots (moneyline, de-vigged, book average)). Favorite probability only; pick'em confidence assignments live in the plan file and are not reproduced here.

| Matchup | Favorite | P(fav) | Books |
| --- | --- | --- | --- |
| HOU@PHI | HOU | 75.1% | betmgm, draftkings, fanduel |
| CIN@IND | CIN | 74.7% | betmgm, draftkings, fanduel |
| WSH@MIN | MIN | 73.6% | betmgm, draftkings, fanduel |
| ARI@NO | NO | 70.7% | betmgm, draftkings, fanduel |
| NYG@DET | DET | 69.8% | betmgm, draftkings, fanduel |
| LAC@MIA | LAC | 65.9% | betmgm, draftkings, fanduel |
| JAX@DAL | JAX | 64.7% | betmgm, draftkings, fanduel |
| GB@CHI | CHI | 63.2% | betmgm, draftkings, fanduel |
| LAR@SEA | SEA | 63.1% | betmgm, draftkings, fanduel |
| SF@KC | SF | 61.8% | betmgm, draftkings, fanduel |
| BUF@DEN | BUF | 61.1% | betmgm, draftkings, fanduel |
| CAR@PIT | CAR | 58.9% | betmgm, draftkings, fanduel |
| TB@ATL | TB | 58.4% | betmgm, draftkings, fanduel |
| TEN@LV | LV | 57.3% | betmgm, draftkings, fanduel |
| CLE@BAL | BAL | 56.6% | betmgm, draftkings, fanduel |
| NE@NYJ | NYJ | 54.7% | betmgm, draftkings, fanduel |

## Freshness and gates

- Roster gate (data/nfl-rosters/espn-full-rosters-latest.json, generated 2026-12-23T21:13:23.132400+00:00): 68 named players checked, 0 fail.
- FTN context in dossiers is through Week 15 (stale flag where older than the nflverse inputs).
- Injury designations change through Friday; QB flags and Q-D counts are a Tuesday-night snapshot.


## Thursday refresh — December 24

The local Week 16 schedule lists Houston at Philadelphia on December 24 at 5:15 p.m. PT. Week 16 game synthesis is present for the matchup. The underlying team baseline remains through Week 15. BookMaker and BetOnline matchup captures were saved at 12:19 p.m. and 1:10 p.m. PT, respectively. Market observations are non-executable unless the exact row is freshly verified. [TNF review and blockers](2026-12-24-hou-phi-stack-review.md).
