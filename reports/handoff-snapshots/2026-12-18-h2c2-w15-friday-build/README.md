# H2C2 snapshot: W15 Friday build (2026-12-18)

Supports `handoffs/2026-12-18-2000-claude-h2c2-team2-briefing-w15-friday-build.md` (Claude → Claude Team 2). Built Fri 2026-12-18 ~8:00 PM PT at HEAD `2b972fb4` (before the handoff commit), branch `claude/w5-prop-cards-2026-10-11`, unpushed.

**Rules:** point-in-time copies only. Read them; do not build from them or edit them. Live files stay at their original paths; `copies/` mirrors original paths. If a live file and its copy differ, the live file wins unless the briefing says otherwise.

| File | What |
|---|---|
| `file-manifest.md` | every path the two handoffs mention, its git state, and whether it was copied |
| `commits.md` | commits since 2026-12-18 (PT) |
| `week15-ticket-ledger.md` | W15 placed tickets generated from `data/official-picks/user-placed-wagers-2026.json` (read-only) |
| `copies/scratch/w15build/` | the W15 report-input generator (`synth_w15.py`) and its modules, pitch writers, expert post-script, sims |
| `copies/scratch/…`, `copies/data/generated/master-intel/…` | gitignored inputs: QB confirmations, synthesis digest, gate manual attestations, roster vet, verified expert rows |
| `copies/dist/…supercontest…pdf` | the SuperContest PDF (dist/ is gitignored) |

**Not copied (and why):** `dist/nfl_week15_master_packet/` (23 MB; rebuild with build.py, briefing §4.6), `reports/intel/packets-archive/2026-w15/` (101 MB, on the source machine), `scratch/w15-game-synthesis-queue-{sides,props}.json` (1.6 MB each; rebuild with `scripts/intel/build-game-synthesis-queue.py`), `scratch/tmp/` (agent temp), build logs (`*.log`, excluded by design). Missing by design: `data/supercontest/locked-card-week-14.json` and `-15.json` (never frozen), `dist/nfl_week15_master_packet_friday` (Saturday step).

Tool command:
```
python3 scripts/handoff/h2c2_snapshot.py --since 2026-12-18 --slug w15-friday-build --out reports/handoff-snapshots/2026-12-18-h2c2-w15-friday-build --tz America/Los_Angeles --max-file-mb 1 --max-dir-mb 1 \
  --docs handoffs/2026-12-18-2000-claude-h2c2-team2-briefing-w15-friday-build.md handoffs/2026-12-18-1900-claude-h2c2-w15-master-intel-sc-build.md \
  --extra <scratch/w15build/*.py and *.md, scratch/w15build_sims.py, scratch/w15-qb-confirmations-1218.md, scratch/w15-synthesis-digest-sat.md, data/generated/master-intel/w15-{gate-manual,roster-vet,expert-verified}.json, data/official-picks/user-placed-wagers-2026.json, dist/…supercontest…pdf>
```
Secret scan (`grep -rlE "sk-ant-|sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,}|eyJhbGciOi|service_role|ghp_"`) clean at build time.
