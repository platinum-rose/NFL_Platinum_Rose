# Week 11 post-mortem run (20261128-1129)

- Page: `reports/bets/season-recap/week11-post-mortem.html`
- Scorecard: `work/w11/scorecard_w11.md`
- Rules check: `work/w11/rules_w11.md`
- Grader cross-check: `work/w11/crosscheck_w11.md` (blocking 0, warnings 214, adjudicated 1); placed recap 82-92-2 / lib 82-95-2 / stored 84-94-2 · paper recap 76-118 / lib 74-110 / stored 5-4
- Leg tables: `w11legs.json`, `w11paper.json` (previous copies in work/w11/*.prev-*)

## Notes
- cfg_w11.py / recaps_w11.py are an AUTO DRAFT: edit the [auto draft] text before sharing the page

## Close the loop
End the write-up with at most 3 rules for Week 12:
`python3 scripts/rules.py propose --week 11 --id R11-1 --text "..." [--check max_legs|read_reuse|lane_pref|shaky_qb|no_master_rr|manual]`
Andy accepts with `rules.py accept --id ...`; the next post-mortem checks whether each was followed and whether it helped.
