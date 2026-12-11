# STATE — CFB Bowl Mania 2026 (Claude Team 2) — rewritten 2026-12-10 ~02:05 PT, end of S3

Entry: Andrew's 1st Entry · Confidence 1–47 · id 75add5f0-f46f-11f1-a17c-2bbbf58149aa · URL fantasy.espn.com/games/college-football-bowl-mania-2026/
Field: ~24-30 (group "RIP Super Spreadsheet"; 2024 id 92ba8981-…, 2025 id 427c0dcd-7877-4739-b9ac-d03ac8fa3c11; 2026 join status TBD). Run cards with --field 27.
Format: 47 games, rolling locks, max 3 entries, tiebreaker = CFP final total. NOTHING submitted on ESPN yet.

## CURRENT CARD = S3f (12/11 07:34 lines + article intel): reports/cfb-bowls/bowl-mania-2026-card-s3f.md (+ .json); intel: reports/cfb-bowls/bowl-mania-2026-intel-articles-20261211.md; plan + endgame playbook: reports/cfb-bowls/bowl-mania-2026-season-plan.md
- S3d = S3c on ESPN-API lines + HEDGE BANK on the last 3 games: --pts "45:44,46:4,47:24" (Orange SF 44, Sugar SF 4, final 24). Always pass --pts with --force on re-runs. Bank finalizes 1/2 4:30 PM PT.
- Near-chalk, field 27, low-point dogs: Baylor 1, USC 2 (coin flip), Louisiana 3, Virginia 5. EV 774.2 vs chalk 776.1 (bank ~0.5 of that).
- S3f vs S3e: Clemson 3 (was OkSt), Stanford 2 (was Oregon St 8), Ole Miss 5 (was USC). Watch: Texas State QB Jackson portal risk (#11, 45 pts), Washington QB Williams (#14). Antigravity CFB podcast prompt: docs/antigravity/cfb-bowl-podcast-sweep-prompt-2026-12-11.md
- S3e vs S3d: Louisiana now market fav 55% -> 14 pts; UCLA 31; OkSt 2 (now 50/50); LaTech 6; Baylor drifted to 38% (still 1). Early locks unchanged.
- Before 12/12 09:00 PT: SC State 38 pts (enter the whole card); tiebreaker 48 (provisional). W2: North Texas 43, Tulsa 36. W3: Texas 47, Alabama 40, Miami 35, Tennessee 29, UConn 20, BYU 11.
- Re-run: node scripts/pickem/cfb-bowl-card.mjs --espn <json> --captured "<ts>" --field 27 --force "37:Baylor,15:Louisiana,29:Clemson,17:Stanford" --pts "45:44,46:4,47:24" --tag sN [--locked locked.json]
- SDSU over UNLV researched and REJECTED (no edge, single-source line). Notes per game in data/pickem/cfb-bowl-mania-2026-adjustments.json.

## LINE MONITOR (built S3)
- scripts/pickem/cfb-bowl-line-monitor.mjs: ESPN public scoreboard API (DraftKings open + current), free/no login; 39/40 set games matched (Celebration = FCS, not in API).
- Each run: snapshot data/pickem/odds/monitor/espn-api-<ts>pt.json; card-input-latest.json (current ML + pick-page public %); re-runs the card (tag monitor, with --pts bank) and diffs vs S3d;
  alerts (fav flip, ≥4pp vs last run, ≥8pp vs open, spread ≥1.5, PIVOT) → reports/cfb-bowls/line-monitor-latest.md + data/pickem/odds/monitor/alerts.jsonl.
- Schedule: scripts/pickem/register-bowl-monitor.ps1 (Windows Task Scheduler, 07:05/12:05/17:05/22:05 daily to 1/26). Andy runs it once; -Unregister removes it.
- Baseline 12/10 01:56: moves since open — Indiana 56%→46% (BYU now fav), Delaware 47%→56%, Baylor 30%→45%. ESPN pick page = same DK feed.

- Claude review check-ins (one-shot scheduled tasks, 8 PM PT, run monitor + news check + recommend; no ESPN edits): 12/14, 12/17, 12/20, 12/25, 12/28, 12/31 (output reports/cfb-bowls/review-<date>.md). Endgame check-ins: 1/2 8 AM (set bank before 4:30 PM lock), 1/14 9 AM (Orange SF value/side), 1/15 9 AM (Sugar vs final) -> reports/cfb-bowls/endgame-<date>.md.

## Files / history
- S2: data/pickem/odds/cfb-bowl-mania-2026-espn-ml-public-20261210-0020pt.json (pick-page ML + public %); reports/cfb-bowls/bowl-mania-2026-intel-s2.md
- S3: cards s3 (national, superseded), s3b, s3c; bowl-mania-2026-s3-linemoves.md; CFP title futures data/pickem/odds/cfb-cfp-title-futures-fd-20261207.json
- Group history: reports/cfb-bowls/bowl-mania-group-review-2024-2025.md; raw data/pickem/history/bowl-mania-202{4,5}-group-picks.json.
  Winners 844 / 794; top entries keep picks vs the group few and LOW-points; bottom entries lose 100-330 pts on high-point upsets.
- S1 files (slate, DK 00:07 capture, baseline) never arrived; not needed (monitor supplies openers).

## Open items
- 2nd-source check before W3+: Georgia Southern -298 (now API GaSo -7.5 ✓ consistent), UConn, IND/BYU; Miami (OH) QB before 12/22; opt-outs (SBD tracker) each session; weather ~48h before outdoor locks.
- Tiebreaker: revisit when QF/SF totals post.

## Lane rules
No ESPN submissions without Andy's OK on the final card · no paid calls · no ledger/Supabase writes · free sources, log source + timestamp · commit named paths only · rewrite this file each session.
