# Week 13 post-mortem run (20261208-1552)

- Page: `reports/bets/season-recap/week13-post-mortem.html`
- Scorecard: `work/w13/scorecard_w13.md`
- Rules check: `work/w13/rules_w13.md`
- Grader cross-check: `work/w13/crosscheck_w13.md` (blocking 0, warnings 6, adjudicated 0); placed recap 105-154 / lib 106-154 / stored 105-154 · paper recap 86-62 / lib 85-62 / stored 81-61 · ai_record recap 130-125 / lib 130-125 / stored 0-0
- Leg tables: `w13legs.json`, `w13paper.json` (previous copies in work/w13/*.prev-*)

## Notes
- cfg_w13.py / recaps_w13.py are an AUTO DRAFT: edit the [auto draft] text before sharing the page

## Close the loop
End the write-up with at most 3 rules for Week 14:
`python3 scripts/rules.py propose --week 13 --id R13-1 --text "..." [--check max_legs|read_reuse|lane_pref|shaky_qb|no_master_rr|manual]`
Andy accepts with `rules.py accept --id ...`; the next post-mortem checks whether each was followed and whether it helped.
