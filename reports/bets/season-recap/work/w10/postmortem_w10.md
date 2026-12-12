# Week 10 post-mortem run (20261117-1000)

- Page: `reports/bets/season-recap/week10-post-mortem.html`
- Scorecard: `work/w10/scorecard_w10.md`
- Rules check: `work/w10/rules_w10.md`
- Grader cross-check: `work/w10/crosscheck_w10.md` (blocking 0, warnings 9, adjudicated 0); placed recap 134-96-2 / lib 134-96-2 / stored 138-97-2 · paper recap 76-52 / lib 76-52 / stored 36-20 · ai_record recap 7-2 / lib 7-2 / stored 0-0
- Leg tables: `w10legs.json`, `w10paper.json` (previous copies in work/w10/*.prev-*)

## Notes
- cfg_w10.py / recaps_w10.py are an AUTO DRAFT: edit the [auto draft] text before sharing the page

## Close the loop
End the write-up with at most 3 rules for Week 11:
`python3 scripts/rules.py propose --week 10 --id R10-1 --text "..." [--check max_legs|read_reuse|lane_pref|shaky_qb|no_master_rr|manual]`
Andy accepts with `rules.py accept --id ...`; the next post-mortem checks whether each was followed and whether it helped.
