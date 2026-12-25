# Week 15 matchup intelligence staging

Generated Thu, 12/17, 1:39 PM PT by scripts/analysis/build-weekly-matchup-intel.mjs. Schedule source is public/schedule.json (16 games). Season baselines come from the Week 15 team dossiers (completed data through Week 14). Each pair is away / home. Data only: no picks, no card. Market numbers are non-executable until the exact row is freshly verified.

## Season baselines

| Matchup | Kickoff (PT) | Record | PPG | Points allowed | Off EPA/play | Def EPA/play (lower = better) | SRS | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SF@LAC | Thu, 12/17, 5:15 PM | 12-1-0 / 2-11-0 | 30.5 / 17.8 | 19.8 / 26.1 | 0.206 / -0.142 | -0.015 / 0.023 | 10.4 / -7.7 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/SF@LAC.json) |
| SEA@PHI | Sat, 12/19, 2:00 PM | 8-5-0 / 4-9-0 | 24.2 / 18.8 | 16.5 / 26.2 | -0.000 / -0.124 | -0.106 / 0.071 | 7.5 / -8.4 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/SEA@PHI.json) |
| CHI@BUF | Sat, 12/19, 5:20 PM | 11-2-0 / 11-2-0 | 27.5 / 30.0 | 20.3 / 21.6 | 0.037 / 0.125 | -0.048 / -0.006 | 7.2 / 8.3 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/CHI@BUF.json) |
| MIA@GB | Sun, 12/20, 10:00 AM | 1-12-0 / 7-6-0 | 15.5 / 23.8 | 26.4 / 23.6 | -0.104 / 0.043 | 0.067 / -0.023 | -7.5 / 1.8 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/MIA@GB.json) |
| IND@TEN | Sun, 12/20, 10:00 AM | 4-9-0 / 2-11-0 | 20.6 / 20.6 | 25.5 / 29.1 | -0.094 / -0.014 | 0.014 / 0.112 | -5.2 / -8.8 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/IND@TEN.json) |
| CLE@NYG | Sun, 12/20, 10:00 AM | 8-5-0 / 7-5-1 | 19.6 / 22.5 | 19.9 / 24.2 | -0.022 / -0.007 | -0.021 / 0.010 | -1.4 / -2.5 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/CLE@NYG.json) |
| BAL@PIT | Sun, 12/20, 10:00 AM | 4-9-0 / 8-5-0 | 22.8 / 20.2 | 27.2 / 18.7 | 0.021 / -0.057 | 0.051 / -0.043 | -5.1 / 1.5 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/BAL@PIT.json) |
| NO@TB | Sun, 12/20, 10:00 AM | 3-10-0 / 5-8-0 | 21.5 / 22.8 | 27.8 / 22.4 | -0.043 / -0.045 | 0.055 / -0.063 | -5.7 / 0.4 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/NO@TB.json) |
| ATL@WAS | Sun, 12/20, 10:00 AM | 3-10-0 / 6-6-1 | 18.5 / 22.1 | 25.6 / 23.5 | -0.090 / 0.005 | 0.029 / 0.027 | -4.2 / -2.9 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/ATL@WAS.json) |
| CIN@CAR | Sun, 12/20, 10:00 AM | 9-4-0 / 7-6-0 | 27.5 / 27.8 | 20.8 / 27.2 | 0.097 / 0.066 | 0.008 / 0.044 | 5.4 / -0.1 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/CIN@CAR.json) |
| JAX@HOU | Sun, 12/20, 10:00 AM | 9-4-0 / 5-8-0 | 27.7 / 24.2 | 17.2 / 21.5 | 0.094 / 0.029 | -0.114 / -0.002 | 7.9 / 1.2 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/JAX@HOU.json) |
| NYJ@ARI | Sun, 12/20, 1:05 PM | 4-9-0 / 4-9-0 | 20.5 / 19.0 | 24.2 / 29.8 | 0.001 / -0.068 | 0.033 / 0.088 | -3.9 / -8.5 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/NYJ@ARI.json) |
| DEN@LV | Sun, 12/20, 1:25 PM | 10-3-0 / 5-8-0 | 23.5 / 23.8 | 20.7 / 29.3 | -0.018 / -0.024 | -0.030 / 0.100 | 3.3 / -4.6 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/DEN@LV.json) |
| DAL@LAR | Sun, 12/20, 1:25 PM | 5-8-0 / 7-6-0 | 29.6 / 22.8 | 29.8 / 18.8 | 0.130 / 0.037 | 0.127 / -0.088 | -2.2 / 3.6 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/DAL@LAR.json) |
| DET@MIN | Sun, 12/20, 5:20 PM | 10-3-0 / 10-3-0 | 28.8 / 19.5 | 22.7 / 15.5 | 0.111 / -0.087 | 0.041 / -0.107 | 5.0 / 5.3 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/DET@MIN.json) |
| NE@KC | Mon, 12/21, 5:15 PM | 7-6-0 / 9-4-0 | 22.4 / 24.5 | 22.0 / 16.6 | 0.020 / 0.107 | 0.025 / -0.084 | 2.7 / 6.8 | [dossier](../../../data/generated/team-dossiers/2026-w15/matchups/NE@KC.json) |

## Quarterbacks and availability

ESPN starter per team dossier; AMBIGUOUS = ESPN status unresolved (re-verify after the Wed/Thu practice reports). Counts are OUT-IR / Q-D entries. Availability as of: ESPN status 2026-12-15T20:46:40Z, projected starters 2026-12-15T18:00:38.926Z, roster snapshot 2026-12-15T16:38:22.346313+00:00.

| Matchup | Away QB | Home QB | Away OUT-IR / Q-D | Home OUT-IR / Q-D | Away line risk | Home line risk |
| --- | --- | --- | --- | --- | --- | --- |
| SF@LAC | Brock Purdy | Justin Herbert | 1 / 10 | 3 / 5 | - | - |
| SEA@PHI | Sam Darnold | Joe Milton III | 3 / 4 | 0 / 7 | OL watch | - |
| CHI@BUF | Caleb Williams | Josh Allen | 5 / 3 | 2 / 1 | - | - |
| MIA@GB | Kyle McCord | Jordan Love | 3 / 5 | 4 / 3 | OL watch | DL cluster |
| IND@TEN | Anthony Richardson Sr. | Cam Ward | 3 / 4 | 1 / 5 | DL watch | OL watch |
| CLE@NYG | Shedeur Sanders | J.J. McCarthy | 0 / 2 | 2 / 3 | - | DL watch |
| BAL@PIT | Jacoby Brissett | Mason Rudolph | 3 / 7 | 2 / 4 | OL watch | OL watch |
| NO@TB | Spencer Rattler | Baker Mayfield | 3 / 3 | 1 / 4 | - | - |
| ATL@WAS | Andy Dalton | Jayden Daniels | 2 / 4 | 2 / 3 | - | - |
| CIN@CAR | Joe Burrow | Bryce Young | 0 / 0 | 3 / 2 | - | OL watch |
| JAX@HOU | Trevor Lawrence **AMBIGUOUS** | C.J. Stroud | 1 / 3 | 1 / 7 | DL watch | OL watch |
| NYJ@ARI | Geno Smith | Carson Beck **AMBIGUOUS** | 2 / 0 | 1 / 6 | OL cluster | - |
| DEN@LV | Bo Nix | Fernando Mendoza | 1 / 2 | 0 / 4 | - | - |
| DAL@LAR | Dak Prescott | Matthew Stafford | 2 / 6 | 4 / 2 | OL watch, DL watch | OL watch |
| DET@MIN | Jared Goff | Kirk Cousins | 4 / 6 | 3 / 2 | OL cluster | - |
| NE@KC | Tommy DeVito **AMBIGUOUS** | Patrick Mahomes **AMBIGUOUS** | 4 / 3 | 2 / 2 | OL watch | - |

## Secondary matchup vulnerability (high / medium)

21 of 32 offense-vs-secondary pairings rate medium or high (snapshot 2026-12-16T02:42:48.410Z). Manual review required; none is a pick. Full detail: [secondary-matchup-vulnerability-2026-w15.md](../../../docs/secondary-matchups/secondary-matchup-vulnerability-2026-w15.md).

| Offense vs defense | Tier | Severity | Secondary absences | Top targets (roster-gated) | Weakness tags |
| --- | --- | --- | --- | --- | --- |
| CLE vs NYG | high | 7.09 | 4 | Denzel Boston, Jerry Jeudy | alpha_wr_boost, hot_read_boost, inside_seam_boost, outside_wr_boost |
| SF vs LAC | high | 6.75 | 3 | Deebo Samuel, George Kittle | deep_pass_boost, inside_seam_boost, post_cross_boost, slot_wr_boost |
| CIN vs CAR | high | 6.08 | 2 | Ja'Marr Chase, Tee Higgins | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, outside_wr_boost |
| HOU vs JAX | high | 5.41 | 4 | Marvin Harrison Jr., Nico Collins | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, hot_read_boost |
| LAC vs SF | high | 5.29 | 3 | Ladd McConkey, Quentin Johnston | boundary_wr_boost, outside_wr_boost, slot_wr_boost, te_middle_boost |
| SEA vs PHI | medium | 4.79 | 4 | Cooper Kupp, Jaxon Smith-Njigba | boundary_wr_boost, inside_seam_boost, outside_wr_boost, post_cross_boost |
| NYJ vs ARI | medium | 4.73 | 3 | Garrett Wilson, Isaiah Williams | deep_pass_boost, inside_seam_boost, post_cross_boost, slot_wr_boost |
| BAL vs PIT | medium | 4.58 | 3 | Zay Flowers, Mark Andrews | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, hot_read_boost |
| PHI vs SEA | medium | 4.5 | 3 | DeVonta Smith, Darius Cooper | boundary_wr_boost, deep_pass_boost, inside_seam_boost, post_cross_boost |
| GB vs MIA | medium | 4.21 | 3 | Matthew Golden, Savion Williams | inside_seam_boost, post_cross_boost, slot_wr_boost, te_middle_boost |
| BUF vs CHI | medium | 4.05 | 3 | Dalton Kincaid, Khalil Shakir | inside_seam_boost, slot_wr_boost, underneath_volume_boost |
| LAR vs DAL | medium | 4.05 | 1 | Konata Mumpfield, CJ Daniels | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, hot_read_boost |
| NE vs KC | medium | 4.05 | 1 | DeMario Douglas, Efton Chism III | alpha_wr_boost, boundary_wr_boost, hot_read_boost, inside_seam_boost |
| TEN vs IND | medium | 3.6 | 1 | Calvin Ridley, Carnell Tate | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, outside_wr_boost |
| PIT vs BAL | medium | 3.55 | 3 | DK Metcalf, Michael Pittman Jr. | alpha_wr_boost, boundary_wr_boost, deep_pass_boost, hot_read_boost |
| CHI vs BUF | medium | 3.38 | 2 | Kalif Raymond | inside_seam_boost, slot_wr_boost, te_middle_boost, underneath_volume_boost |
| MIA vs GB | medium | 3.15 | 2 | Chris Bell, Kevin Coleman Jr. | boundary_wr_boost, inside_seam_boost, outside_wr_boost, post_cross_boost |
| DAL vs LAR | medium | 3.04 | 1 | CeeDee Lamb, George Pickens | boundary_wr_boost, outside_wr_boost, slot_wr_boost, underneath_volume_boost |
| IND vs TEN | medium | 2.7 | 2 | Ashton Dulin, Anthony Gould | boundary_wr_boost, deep_pass_boost, inside_seam_boost, post_cross_boost |
| MIN vs DET | medium | 2.7 | 2 | Jordan Addison, T.J. Hockenson | inside_seam_boost, post_cross_boost, slot_wr_boost, te_middle_boost |
| WAS vs ATL | medium | 2.62 | 2 | Stefon Diggs, Antonio Williams | inside_seam_boost, post_cross_boost, slot_wr_boost, te_middle_boost |

## Market win probabilities (de-vigged)

From plan-2026-w15.json (odds as of 2026-12-16T04:56:19.416Z; file:data/pickem/odds/odds-2026-w15-bkr-bol-1215-2058.json). Favorite probability only; pick'em confidence assignments live in the plan file and are not reproduced here.

| Matchup | Favorite | P(fav) | Books |
| --- | --- | --- | --- |
| MIA@GB | GB | 87.2% | betonline, bookmaker |
| SF@LAC | SF | 84.3% | betonline, bookmaker |
| SEA@PHI | SEA | 83.8% | betonline, bookmaker |
| NE@KC | KC | 82.4% | betonline, bookmaker |
| NO@TB | TB | 71.9% | betonline, bookmaker |
| DEN@LV | DEN | 71.5% | betonline, bookmaker |
| ATL@WSH | WSH | 68.5% | betonline, bookmaker |
| DET@MIN | MIN | 66.5% | betonline, bookmaker |
| NYJ@ARI | NYJ | 65.6% | betonline, bookmaker |
| CIN@CAR | CIN | 64.0% | betonline, bookmaker |
| DAL@LAR | LAR | 63.6% | betonline, bookmaker |
| JAX@HOU | HOU | 62.3% | betonline, bookmaker |
| CLE@NYG | NYG | 58.8% | betonline, bookmaker |
| CHI@BUF | BUF | 57.7% | betonline, bookmaker |
| BAL@PIT | PIT | 56.5% | betonline, bookmaker |
| IND@TEN | IND | 51.6% | bookmaker |

## Freshness and gates

- Roster gate (data/nfl-rosters/espn-full-rosters-latest.json, generated 2026-12-15T16:38:22.346313+00:00): 73 named players checked, 0 fail.
- FTN context in dossiers is through Week 12/13 (stale flag where older than the nflverse inputs).
- Injury designations change through Friday; QB flags and Q-D counts are a Tuesday-night snapshot.


TNF stack review at 1:58 p.m. PT is held pending a fresh strict roster check and current availability and row verification. [TNF blockers](2026-12-17-tnf-stack-blockers.md).


## Saturday intake status — December 19

The 2:02 p.m. PT Saturday gate is RED. Availability, projected starters, Bookmaker capture, the Master Intel pull and article evidence exceed freshness limits. The Sunday Twitter media queue has one pending video, the saved pull has no bookmark signals, and both synthesis queues require refresh after current inputs. BetOnline prop coverage is thin for several matchups. The latest saved strict roster result is PASS from December 18 and requires a current recheck before final narratives. Market observations remain non-executable pending fresh exact-row verification. [Saturday gate](../../intel/gates/w15-final-gate-saturday.md).
