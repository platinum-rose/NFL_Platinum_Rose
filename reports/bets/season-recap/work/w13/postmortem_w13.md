# Week 13 post-mortem run (20261207-2119)

- Page: `reports/bets/season-recap/week13-post-mortem.html`
- Scorecard: `work/w13/scorecard_w13.md`
- Rules check: `work/w13/rules_w13.md`
- Grader cross-check: `work/w13/crosscheck_w13.md` (blocking 5, warnings 76, adjudicated 0); placed recap 89-111 / lib 90-111 / stored 51-93 · paper recap 75-55 / lib 74-55 / stored 19-12 · ai_record recap 128-124 / lib 128-124 / stored 0-0
- Leg tables: `w13legs.json`, `w13paper.json` (previous copies in work/w13/*.prev-*)

## Notes
- BLOCKING grader mismatches: see work/w13/crosscheck_w13.md
- cfg_w13.py / recaps_w13.py are an AUTO DRAFT: edit the [auto draft] text before sharing the page

## Close the loop
End the write-up with at most 3 rules for Week 14:
`python3 scripts/rules.py propose --week 13 --id R13-1 --text "..." [--check max_legs|read_reuse|lane_pref|shaky_qb|no_master_rr|manual]`
Andy accepts with `rules.py accept --id ...`; the next post-mortem checks whether each was followed and whether it helped.
