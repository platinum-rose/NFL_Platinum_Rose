# Chain digest — Bowl Mania lane, 12/10-12/15

**Corrections header (the briefing wins over anything below or in older docs):** the card on ESPN is S4, not S3d/S3f; game #1 was lost (Prairie View A&M 51, South Carolina State 34); the line monitor's card step has crashed on every run since 12/12 09:00 PT; scheduled-task prompts carry an outdated `--force` and no `--pts` (the lane STATE has the current flags).

This lane had no dated session handoffs; its history is the lane STATE plus these reports. Written directly by the handing-off session (the lane's docs total ~55 KB, so no subagent digest was needed).

## Timeline
- 12/10 00:30 `3dd705f0` S2: ESPN pick-page ML + public % (`data/pickem/odds/cfb-bowl-mania-2026-espn-ml-public-20261210-0020pt.json`), `reports/cfb-bowls/bowl-mania-2026-intel-s2.md`.
- 12/10 00:57 `701576d5` S3: `scripts/pickem/cfb-bowl-card.mjs`; national-field card (superseded); CFP bracket-path probabilities from FanDuel title futures (`data/pickem/odds/cfb-cfp-title-futures-fd-20261207.json`); `reports/cfb-bowls/bowl-mania-2026-s3-linemoves.md`.
- 12/10 01:02 `d47efa12` S3b: field 27 (near-chalk).
- 12/10 01:24 / 01:32 `dae8b7ec` / `8c858e69`: 2024 and 2025 group grids + `bowl-mania-group-review-2024-2025.md` (winners 844 / 794; winners keep picks against the group few and low-point).
- 12/10 01:45 `4bba3553`: underdog notes (Baylor, SDSU rejected, Louisiana).
- 12/10 01:58 `5bf68c82` S3c: `--force` flyers Baylor/Louisiana; line monitor + `register-bowl-monitor.ps1`; baseline snapshot `espn-api-20261210-0156pt.json`.
- 12/10 02:19 `c979324a` S3d: hedge bank `--pts "45:44,46:4,47:24"`; `bowl-mania-2026-season-plan.md` (playbook).
- 12/10 20:56 `5c9144ed` S3e: Louisiana now favorite → 14 pts; UCLA 31; LaTech 6.
- 12/11 07:35 `3a127546` S3f: Clemson 3, Stanford 2, Ole Miss 5; `bowl-mania-2026-intel-articles-20261211.md` (watch list); Antigravity podcast prompt.
- 12/12: Andy entered the card; #1 South Carolina State 38 locked 09:00; lost 34-51.
- 12/14 20:39: scheduled review; monitor crash found; S4 re-run (Tulsa 36→23; Northwestern, USC, Memphis switches).
- 12/15 12:30 `50204937`: S4 files, `review-20261215.md`, lane STATE. Andy entered the full S4 card.

## Standing rules (from the scheduled-task prompts Andy approved and the lane STATE)
No ESPN submissions/edits by Claude; no paid calls; no ledger/Supabase writes; free sources with source + timestamp; field ~27, near chalk, picks against the favorite only at low points; keep low-point flyers unless news breaks; commit named files with a temp index; scheduled runs never push.

## Still open as of 12/15
Monitor fix (needs OK); news checks on #21/#36/#42; watch list (Texas State QB, Washington, Miami OH QB, Georgia Southern second line, Missouri opt-outs, Oklahoma State QB); 2026 group id; tiebreaker lock behavior; Antigravity podcast sweep status; who runs the scheduled check-ins.
