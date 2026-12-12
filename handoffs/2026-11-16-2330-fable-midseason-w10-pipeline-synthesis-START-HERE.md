# Fable run: W1-10 post-mortem, pipeline audit, synthesis review (Claude, 2026-11-16 23:30 PT)

Repo `E:\dev\projects\NFL_Dashboard`, branch `claude/w5-prop-cards-2026-10-11` (unchanged; nothing committed to it). Prompt: `handoffs/2026-11-16-fable-midseason-postmortem-and-pipeline-audit-PROMPT.md`.
Audit and propose only. No pipeline code, scheduled task, weight, card rule or ledger was changed.

## Delivered (all under `reports/analysis/midseason-2026/`)
| File | What |
|---|---|
| `midseason-postmortem.md` + `.html` | W1-10 post-mortem with the one-page "what changed with W10", product split, P1-P12 scored on W10, audits A1-A6 incl. CLV. W1-9 version: `.bak-w1-9-20261116` and `w1-9-snapshot/` |
| `synthesis-review-2026-11.md` + `.html` | Part 3: stage attribution, failure modes, construction, synthesizer calibration, 15 ranked changes for W11-18 |
| `pipeline-audit-2026-11.md` + `.html` | Part 2: task inventory, freshness, bankroll reconciliation, ranked fixes as patches |
| `w10/*.py` + `w10/*.json` | every number in the three reports (scripts are read-only on inputs) |
| `tw.py`; edits to `build_picks.py`, `audit.py`, `grade_experts.py`, `grade_pitches.py`, `score_models.py`, `score_kalshi.py` | extended to W10 |
| `reports/bets/season-recap/w10legs.json`, `w10paper.json`, `work/w10/*` | from `postmortem.py --week 10 --no-page` (the standard Tuesday step, run early; page not built) |
| `reports/intel/w10-podcast-pick-grades.json` | W10 podcast grades (standard grader, gamesum read from season-recap) |
| Branch `claude/closing-line-capture-2026-11` (commit `a9784148`) | `scripts/closing-lines/` capture + 8 tests + README. Review: `git diff eef3603e claude/closing-line-capture-2026-11` |
| `data/official-picks/closing-lines-2026.json`, `closing-line-values-2026.json` | the capture's output for W1-10 (150 games, 705 legs). New files; ledgers untouched (hash checked) |

## Headlines
- W10 cash: 39 tickets, 3 won, **-$309.62** (full-ticket, legacy fill excluded). Legs 58%. Season cash **-$532** (not distinguishable from zero).
- The Under-inverting settler is **`scripts/reconcile-settlement.mjs`** (nightly 2:30 AM task), not `settle_from_mobile_state.py`. The ledger itself is clean: 1,930 legs re-graded, 1 real mismatch (W5 Cameron Thomas 1+ sacks, stored PUSH, should be LOST; ticket lost anyway).
- Season bankroll: `-$490.35` does not reproduce from any rule ($99.00 off the nearest one); `+$548.15` was the season total of exempt tickets, not W10. No bankroll function exists in code.
- Closing lines for all 150 games were already on disk (ESPN summaries). Main-line CLV: beat 43, tied 32, worse 18 (+0.12 pts).
- Out of sample in W10: 7+ leg cash tickets 0 of 15; fair lines 6-3 ATS; expert spreads 27-35; the four preferred prop categories 36-18; receiving-yard Overs 5-8.

## Still open
1. **Independent blind re-grade (step 5) not finished.** The sample (61 picks, 10% of each layer) is at `w10/regrade_sample_blind_w10.json`, our key at `w10/regrade_key_ours_w10.json`. The grading agent stopped on a usage limit before writing results. Resume it, then adjudicate into `w10/regrade_results_independent_w10.json`. Until then the W10 grades rest on two in-house graders agreeing (cross-check: 0 blocking mismatches) plus the ledger re-grade.
2. Pools and Grok/X picks not re-scored for W10; W10 prop screen never run.
3. W8/W9 freshness not re-audited (W10 only). GitHub workflow run history not checked (no credentials on the bridge).
4. Closing-line step not wired into `toolbox.mjs` (file has Andy's uncommitted changes). Hook is in `scripts/closing-lines/README.md`.
5. `.git/objects/maintenance.lock` predates this run (11/16 8:37 PM commit).
6. The prompt says W11 TNF is HOU @ IND; ESPN and the tracker have **IND @ HOU, Thu 5:15 PM PT**.

## Decisions for Andy (yes / no)
Bankroll and ledger
1. Official bankroll rule: **every** DraftKings Predictions, Pick6 and FanDuel Predicts ticket is off the bankroll (solo and split, cash- or promo-funded), and DK is booked at account balance minus deposits? (Today only some are flagged; W10 is -$226.68 as flagged, -$62.07 under this rule.)
2. The 14 split tickets with no `ownership_shares` (mostly W8): count Andy's share at 50%?
3. OK to correct the W5 Cameron Thomas "1+ Sacks" leg from PUSH to LOST?
4. OK to build one shared bankroll function and backfill the `bankroll_exempt` / `ownership_shares` flags once 1 and 2 are answered?

Pipeline
5. Switch the nightly `settlement-reconciliation` task to `--dry-run` now (stops it writing the ledger)?
6. Then replace its grader with the mobile tracker's `gradeLeg` (one grader)?
7. Merge `claude/closing-line-capture-2026-11` and add the two-line Tuesday hook?
8. Add QB INT, kicker FG and reception-milestone rows to the DKP feed parser?
9. Record each leg's feed price on DKP tickets when they are logged?
10. Re-run article review and props intel on Saturday before the synthesis queue?
11. Disable the dead tasks (podcast-ingestion-sync, twitter-bookmarks-sync, twitter-harvester-daemon, yahoo-survivor-sync) and the `podcast-ingest.yml` cron?
12. Cut betting-splits-ingest to twice on game days and drop `injury-ingest.yml`?

Rules for W11-18 (numbers match `synthesis-review-2026-11.md`, section 6)
13. Cash tickets max 4 legs; 5-6 legs only on DKP; 7+ promo only? (#1)
14. Sides/totals need a fair-line edge of 2+ points to be bet or used as a cash leg? (#2)
15. Props default to Unders; Overs need a named volume reason; no receiving-yard Overs at 70+? (#3)
16. Build cash tickets and the Alejandro split from QB INT, passing TDs, receptions and tackles: 3-4 legs at +300 to +600? (#4)
17. `check_overlap.py` blocks a 3rd ticket on one player or one game total at build time? (#5)
18. Expert spreads, best bets, Action Network, Ross Tucker and VSiN out of pick weighting; expert totals down to a flag? (#6)
19. WR/TE anytime TD, first TD and 2+ TD on promo tickets only; RB anytime TD stays under +350? (#7)
20. Replace A/B/C tiers with edge + basis code, and shrink stated probabilities halfway to the market until they prove out? (#8)
21. Island: only the +400 to +1500 band (4-5 legs) for cash; Tiers 2-3 promo? (#9)
22. Total Unders need a stated reason (wind 15+ km/h, fair-total edge 2+, or QB downgrade)? (#10)
23. Stop buying points on parlay legs unless it crosses 3 or 7? (#11)
24. One notch lower on rushing-yard milestones for 3-4 leg tickets? (#12)
25. Drop splits / public-fade as a reason? (#13)
26. Keep C5, P1 and P2 as approved? (#15)

## Standing rules (unchanged)
Never place, log or settle wagers without Andy's OK. Back up the ledger before any edit. `git commit --only <paths>` on a branch; never `git add -A`. Supabase writes and paid runs need per-run approval. No paid API was called in this run.
