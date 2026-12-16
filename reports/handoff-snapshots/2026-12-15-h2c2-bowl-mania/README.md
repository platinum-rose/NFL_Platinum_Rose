# H2C2 snapshot — CFB Bowl Mania 2026 lane (2026-12-15)

Supports: `handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md` (Claude → Claude Team 2).
Built on branch `claude/w5-prop-cards-2026-10-11` at HEAD `3109b32d` (before the handoff commit).

Rules: snapshot only. Read it; don't build from it or edit it. Live files stay at their original paths; `copies/` mirrors those paths as of 12/15 ~16:15 PT.

| File | What |
|---|---|
| `handoff-chain-digest.md` | short digest of the lane's docs and commits 12/10-12/15, with corrections header |
| `commits.md` | all commits on the branch since 12/09 (most are other lanes; Bowl Mania ones say "CFB Bowl Mania"/"Bowl Mania") |
| `file-manifest.md` | every path the briefing and lane docs reference, with git state |
| `copies/data/pickem/odds/monitor/card-input-latest.json` | merged ESPN-API lines used for the S4 card (12/14 20:39 PT); dirty vs HEAD |
| `copies/data/pickem/odds/monitor/alerts.jsonl` | monitor alert log (untracked) |
| `copies/data/pickem/odds/monitor/espn-api-20261214-2039pt.json` | the snapshot behind S4 (untracked) |
| `copies/data/pickem/odds/monitor/_aside-failed-runs-20261214/` | two snapshots from crashed 12/14 runs, moved aside so "prev" diffs work |
| `copies/data/pickem/cfb-bowl-mania-2026-card-monitor.json` | the monitor re-run = S4 content (also committed as `-card-s4.json`) |

Not copied, and why:
- Other ESPN-API snapshots (`data/pickem/odds/monitor/espn-api-*.json`, untracked, 12/11-12/15): not referenced; on Andy's disk.
- `reports/cfb-bowls/bowl-mania-2026-card-s3f.json` (missing): a path typo inside `line-monitor-latest.md`; the real file is `data/pickem/cfb-bowl-mania-2026-card-s3f.json` (committed).
- `scratch/source_slug_master_100percent_exhaustive.md` (missing): referenced by the Antigravity podcast prompt; outside this lane.

Tool command:
```
python3 scripts/handoff/h2c2_snapshot.py --since 2026-12-09 --slug bowl-mania --out reports/handoff-snapshots/2026-12-15-h2c2-bowl-mania \
  --docs 'handoffs/2026-12-15-1610-claude-h2c2-team2-briefing-bowl-mania.md' 'reports/cfb-bowls/*.md' 'docs/antigravity/cfb-bowl-podcast-sweep-prompt-2026-12-11.md' \
  --extra data/pickem/odds/monitor/card-input-latest.json data/pickem/odds/monitor/alerts.jsonl data/pickem/cfb-bowl-mania-2026-card-monitor.json reports/cfb-bowls/line-monitor-latest.md --skip STATE.md
```
