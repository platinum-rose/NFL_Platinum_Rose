# Source: WalrusQuant sportsleader-data (ESPN-derived NFL snapshots)
Added 2026-12-02 (Claude, @WalrusQuant sports-leader-mcp v0.10.1 review). Fetch: `python scripts/intel/fetch_sportsleader.py` -> `data/external/sportsleader/nfl/...` (gitignored; index-nfl.json has sha256/updated_at).

## Use
- **Roster-vet fallback.** `rosters/2026.parquet` (current rows: `valid_to` null) and `depth_charts`: ESPN rosters incl. IR and practice squad, rebuilt nightly ~02:15 PT and served from github.com, which the device can reach (ESPN it cannot). Spot-check 12/2 vs our ESPN 11:11 AM pull: Watson CLE IR, Nacua LAR IR, Aiyuk WSH PS, A.J. Brown NE IR all match.
- **Injury history as of a time** (`injuries`, sources espn + nfl_practice_report, `valid_from/valid_to`), 2026 only: lets an injury feature be backtested without look-ahead.
- **Weather forecasts by phase** (`weather`: fetch_phase, hour_offset, wind/gust/precip), 2026 only, for totals work.

## Not for
- Final inactives or late-week status: nightly, so the 12/2 file did not have Wednesday's practice report. Before a card, the live ESPN pull + Thursday/Sunday reports still rule.
- Team/box/play data: nflverse (PBP, games with spread_line and rest) is richer; keep it.
- Their modeling lab: scores vs Elo/home baselines only, no market, no ATS/CLV. See reports/intel/backtest/fair-line-backtest-2026.md for our own test.

## Caveats
Plain names collide (two "Justin Jefferson": MIN WR and CLE defense) - match on team + position, same gap as the roster_vet plain-name backlog item. Single maintainer; schema can change; pin by sha256 when a result depends on it. Reading Parquet needs pyarrow or duckdb (not installed in the Cowork VM).
