# Week 12 post-mortem run (20261201-2307)

- Page: `reports/bets/season-recap/week12-post-mortem.html`
- Scorecard: `work/w12/scorecard_w12.md`
- Rules check: `work/w12/rules_w12.md`
- Grader cross-check: `work/w12/crosscheck_w12.md` (blocking 0, warnings 20, adjudicated 8); placed recap 252-174 / lib 254-171 / stored 257-177 · paper recap 77-23 / lib 77-22 / stored 0-0 · ai_record recap 82-30 / lib 82-30 / stored 0-0
- Leg tables: `w12legs.json`, `w12paper.json` (previous copies in work/w12/*.prev-*)

## Notes
- cfg_w12.py / recaps_w12.py are an AUTO DRAFT: edit the [auto draft] text before sharing the page

## Close the loop
End the write-up with at most 3 rules for Week 13:
`python3 scripts/rules.py propose --week 12 --id R12-1 --text "..." [--check max_legs|read_reuse|lane_pref|shaky_qb|no_master_rr|manual]`
Andy accepts with `rules.py accept --id ...`; the next post-mortem checks whether each was followed and whether it helped.
