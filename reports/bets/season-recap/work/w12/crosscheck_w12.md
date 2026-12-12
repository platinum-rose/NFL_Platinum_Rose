# Grader cross-check, Week 12

Blocking: **0** · warnings: 20 · adjudicated: 8

| Source | Legs | recap grade.py W-L | lib.py W-L | stored W-L |
|---|---:|---|---|---|
| placed | 438 | 252-174 | 254-171 | 257-177 |
| paper | 101 | 77-23 | 77-22 | 0-0 |
| ai_record | 112 | 82-30 | 82-30 | 0-0 |

## ADJUDICATED (8)

| Source | Ticket | Leg | Issue | recap / lib / stored |
|---|---|---|---|---|
| placed | `_shakir3_rice_td_allen3passrushtd_downs4` #4 | Josh Allen (BUF) 3+ Thrown + Rushing TDs | neither grader can grade — adjudicated LOST: Josh Allen 0 pass TD + 0 rush TD (need 3+). ESPN box 401873082 (W12 KC@BUF). Claude 2026-12-01. | None (no stat key for market 'pass_rush_td') / None (unsupported market other) / PENDING |
| placed | `_td_kelce4rec_mahomes2ptd_moore40_rice46` #1 | Josh Allen MORE 0.5 Rush + Rec TD | neither grader can grade — adjudicated LOST: Josh Allen 0 rush TD, 0 rec TD. ESPN box 401873082 (W12 KC@BUF). Claude 2026-12-01. | None (no stat key for market 'rush_rec_td') / None (unsupported market other) / PENDING |
| placed | `_td_kelce4rec_mahomes2ptd_moore40_rice46` #3 | James Cook MORE 0.5 Rush + Rec TD | neither grader can grade — adjudicated WON: James Cook III 1 rush TD. ESPN box 401873082 (W12 KC@BUF). Claude 2026-12-01. | None (no stat key for market 'rush_rec_td') / None (unsupported market other) / PENDING |
| placed | `_td_kelce4rec_mahomes2ptd_moore40_rice46` #4 | Emmett Johnson MORE 0.5 Rush + Rec TD | neither grader can grade — adjudicated WON: Emmett Johnson (KC) 1 rush TD. ESPN box 401873082 (W12 KC@BUF). Claude 2026-12-01. | None (no stat key for market 'rush_rec_td') / None (unsupported market other) / PENDING |
| placed | `att_darnold_int_cmc_td_dju_int_jeanty_td` #2 | Zonovan Knight Under 8.5 Rushing Attempts | recap LOST vs stored WON — adjudicated WON: ESPN lists Zonovan Knight as "Bam Knight" (ARI, box 401873092): 8 rush att, under 8.5. Recap grader missed the name -> DNP. Stored WON stands; ticket lost anyway (Burks, Jeanty). Claude 2026-12-01. | LOST (0) / LOST (not in box score (DNP = lost leg)) / WON |
| placed | `bet_20261129_kalshi_jeanty_1td_no_hedge` #1 | Ashton Jeanty 1+ Touchdowns: NO | graders disagree: recap LOST vs lib WON — adjudicated WON: Jeanty 0 TD -> NO wins. recap grade.py inverts NO markets. Claude 2026-12-01. | LOST (0.0) / WON (0) / WON |
| placed | `_20261129_polymarket_jeanty_1td_no_hedge` #1 | Ashton Jeanty 1+ Touchdowns: NO | graders disagree: recap LOST vs lib WON — adjudicated WON: Jeanty 0 TD -> NO wins. recap grade.py inverts NO markets. Claude 2026-12-01. | LOST (0.0) / WON (0) / WON |
| placed | `ck_snf_koonce_sack_judkins_td_watson2ptd` #1 | Malcolm Koonce 0.5+ Total Sacks | graders disagree: recap WON vs lib LOST — adjudicated WON: Koonce 0.5 sacks meets 0.5+ (same half-sack lib.py bug as Bonitto W11). Claude 2026-12-01. | WON (0.5) / LOST (0.5) / WON |

## WARN (20)

| Source | Ticket | Leg | Issue | recap / lib / stored |
|---|---|---|---|---|
| placed | `kc45_lamb7_mahomes2td_cin_ml_stafford2td` #1 | Ja'Marr Chase Anytime TD Scorer | one grader can't grade (lib: no box score) | LOST (0.0) / None (no box score) / LOST |
| placed | `kc45_lamb7_mahomes2td_cin_ml_stafford2td` #9 | CIN Bengals To Win | neither grader can grade; stored status used | None (None) / None (no box score) / LOST |
| placed | `314_2leg_sgp_live_kcbuf_2h_buf05_2h_o205` #1 | Buffalo Bills +0.5 2nd Half | one grader can't grade (recap: no stat key for market 'second_half_spread') | None (no stat key for market 'second_half_spread') / WON (BUF 13-10) / LOST |
| placed | `314_2leg_sgp_live_kcbuf_2h_buf05_2h_o205` #2 | Kansas City Chiefs/Buffalo Bills Over 20.5 2nd Half | one grader can't grade (lib: unsupported market other) | LOST (2H total 13) / None (unsupported market other) / LOST |
| placed | `_warren_td_coleman54_bernard14_dowdle_td` #1 | Jaylen Warren YES Rush + Rec TD | neither grader can grade; stored status used | None (no stat key for market 'rush_rec_td') / None (unsupported market other) / LOST |
| placed | `_warren_td_coleman54_bernard14_dowdle_td` #4 | Rico Dowdle YES Rush + Rec TD | neither grader can grade; stored status used | None (no stat key for market 'rush_rec_td') / None (unsupported market other) / LOST |
| placed | `tle_td_cmc_td_deebo85rush_awilliams25rec` #2 | Ashton Jeanty MORE 0.5 Rush + Rec TD | neither grader can grade; stored status used | None (no stat key for market 'rush_rec_td') / None (unsupported market other) / LOST |
| placed | `tle_td_cmc_td_deebo85rush_awilliams25rec` #4 | George Kittle MORE 0.5 Rush + Rec TD | neither grader can grade; stored status used | None (no stat key for market 'rush_rec_td') / None (unsupported market other) / WON |
| placed | `tle_td_cmc_td_deebo85rush_awilliams25rec` #5 | Christian McCaffrey MORE 0.5 Rush + Rec TD | neither grader can grade; stored status used | None (no stat key for market 'rush_rec_td') / None (unsupported market other) / WON |
| placed | `ker2passrushtd_phillips_sack_tremble3rec` #2 | Baker Mayfield (TB) 2+ Thrown + Rushing TDs | neither grader can grade; stored status used | None (no stat key for market 'pass_rush_td') / None (unsupported market other) / LOST |
| paper | `paper_w11w12_dkp_10pick_original_build` #1 | CIN Bengals To Win | neither grader can grade | None (None) / None (no box score) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #2 | Ja'Marr Chase Anytime TD Scorer | one grader can't grade (lib: no box score) | LOST (0.0) / None (no box score) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #3 | Christian Watson 5+ Receptions | stored PENDING, box says LOST | LOST (4.0) / LOST (4) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #4 | Kyren Williams 3+ Receptions | stored PENDING, box says WON | WON (4.0) / WON (4) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #5 | Dak Prescott 2+ Passing TDs | stored PENDING, box says WON | WON (2.0) / WON (2) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #6 | Javonte Williams Anytime TD Scorer | stored PENDING, box says WON | WON (3.0) / WON (3) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #7 | DAL Cowboys To Win | stored PENDING, box says LOST | LOST (DAL 38-39) / LOST (DAL 38-39) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #8 | James Cook Anytime TD Scorer | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #9 | Travis Kelce Anytime TD Scorer | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11w12_dkp_10pick_original_build` #10 | KC Chiefs +4.5 (Alternate Spread) | stored PENDING, box says WON | WON (KC 10-13) / WON (KC 10-13) / PENDING |
