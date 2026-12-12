# Grader cross-check, Week 11

Blocking: **0** · warnings: 214 · adjudicated: 1

| Source | Legs | recap grade.py W-L | lib.py W-L | stored W-L |
|---|---:|---|---|---|
| placed | 180 | 82-92-2 | 82-95-2 | 84-94-2 |
| paper | 211 | 76-118 | 74-110 | 5-4 |

## ADJUDICATED (1)

| Source | Ticket | Leg | Issue | recap / lib / stored |
|---|---|---|---|---|
| placed | `leman_atd_coleman60_herbert_int_hall_atd` #1 | Nik Bonitto 0.5+ Total Sacks | graders disagree: recap WON vs lib LOST — adjudicated WON: Nik Bonitto 0.5+ sacks W11 LV@DEN: nflverse PBP Q2 1:17 'sack split by 99-Z.Allen and 15-N.Bonitto' = 0.5 sacks, meets 0.5+. lib.py reads half sack as short. Claude 2026-11-24. | WON (0.5) / LOST (0.5) / WON |

## WARN (214)

| Source | Ticket | Leg | Issue | recap / lib / stored |
|---|---|---|---|---|
| placed | `jax_lac_hou_chi_det_sf_den_cin_andy_solo` #2 | Los Angeles Chargers ML | neither grader can grade; stored status used | None (None) / None (no box score) / WON |
| placed | `reads_mia165_jax65_sf25_ten85_tb75_boost` #3 | SF 49ers -2.5 (Alternate Spread) | one grader can't grade (recap: no stat key for market 'alternate_spread') | None (no stat key for market 'alternate_spread') / WON (SF 35-10) / WON |
| placed | `reads_mia165_jax65_sf25_ten85_tb75_boost` #4 | TEN Titans +8.5 (Alternate Spread) | one grader can't grade (recap: no stat key for market 'alternate_spread') | None (no stat key for market 'alternate_spread') / LOST (TEN 30-51) / LOST |
| placed | `reads_mia165_jax65_sf25_ten85_tb75_boost` #5 | TB Buccaneers +7.5 (Alternate Spread) | one grader can't grade (recap: no stat key for market 'alternate_spread') | None (no stat key for market 'alternate_spread') / LOST (TB 21-31) / LOST |
| paper | `_carries_stroud_pass_treadwell_rec_under` #1 | Jonathan Taylor Over 13.5 Carries | stored PENDING, box says LOST | LOST (11.0) / LOST (11) / PENDING |
| paper | `_carries_stroud_pass_treadwell_rec_under` #2 | C.J. Stroud Over 251.5 Passing Yards | stored PENDING, box says LOST | LOST (194.0) / LOST (194) / PENDING |
| paper | `_carries_stroud_pass_treadwell_rec_under` #3 | Laquon Treadwell Under 2.5 Receptions | stored PENDING, box says WON | WON (0.0) / WON (0) / PENDING |
| paper | `_treadwell_mcgowan_anderson_burks_unders` #1 | Laquon Treadwell Under 2.5 Receptions | stored PENDING, box says WON | WON (0.0) / WON (0) / PENDING |
| paper | `_treadwell_mcgowan_anderson_burks_unders` #2 | Seth McGowan Under 6.5 Carries | stored PENDING, box says WON | WON (3.0) / WON (3) / PENDING |
| paper | `_treadwell_mcgowan_anderson_burks_unders` #3 | Will Anderson Jr. 4+ Tackles + Assists | stored PENDING, box says WON | WON (5.0) / WON (5) / PENDING |
| paper | `_treadwell_mcgowan_anderson_burks_unders` #4 | Deion Burks Under 16.5 Receiving Yards | stored PENDING, box says WON | WON (0.0) / WON (0) / PENDING |
| paper | `paper_w11_master_morning_parlay_slot_3` #1 | PIT -4 | stored PENDING, box says LOST | LOST (PIT 16-19) / LOST (PIT 16-19) / PENDING |
| paper | `paper_w11_master_morning_parlay_slot_3` #2 | Under 48 | stored PENDING, box says WON | WON (total 34) / WON (total 34) / PENDING |
| paper | `paper_w11_master_morning_parlay_slot_3` #3 | JAX ML | stored PENDING, box says LOST | LOST (JAX 18-23) / LOST (JAX 18-23) / PENDING |
| paper | `paper_w11_master_morning_parlay_slot_3` #4 | SF ML (SNF cap) | stored PENDING, box says WON | WON (SF 35-10) / WON (SF 35-10) / PENDING |
| paper | `paper_w11_master_afternoon_parlay_slot_4` #1 | CAR ML | stored PENDING, box says WON | WON (CAR 35-33) / WON (CAR 35-33) / PENDING |
| paper | `paper_w11_master_afternoon_parlay_slot_4` #2 | PIT ML | stored PENDING, box says LOST | LOST (PIT 16-19) / LOST (PIT 16-19) / PENDING |
| paper | `paper_w11_master_afternoon_parlay_slot_4` #3 | JAX -5.5 | stored PENDING, box says LOST | LOST (JAX 18-23) / LOST (JAX 18-23) / PENDING |
| paper | `paper_w11_master_afternoon_parlay_slot_4` #4 | SF ML (SNF cap) | stored PENDING, box says WON | WON (SF 35-10) / WON (SF 35-10) / PENDING |
| paper | `paper_w11_master_hybrid_parlay_slot_5` #1 | PIT -4 | stored PENDING, box says LOST | LOST (PIT 16-19) / LOST (PIT 16-19) / PENDING |
| paper | `paper_w11_master_hybrid_parlay_slot_5` #2 | JAX -5.5 | stored PENDING, box says LOST | LOST (JAX 18-23) / LOST (JAX 18-23) / PENDING |
| paper | `paper_w11_master_hybrid_parlay_slot_5` #3 | CIN -6 | stored PENDING, box says LOST | LOST (CIN 20-22) / LOST (CIN 20-22) / PENDING |
| paper | `paper_w11_master_hybrid_parlay_slot_5` #4 | Under 46.5 | stored PENDING, box says WON | WON (total 45) / WON (total 45) / PENDING |
| paper | `percontest_4_team_parlay_slot_6_ticket_a` #1 | TEN +7 | stored PENDING, box says LOST | LOST (TEN 30-51) / LOST (TEN 30-51) / PENDING |
| paper | `percontest_4_team_parlay_slot_6_ticket_a` #2 | NYJ +3 | stored PENDING, box says WON | WON (NYJ 27-24) / WON (NYJ 27-24) / PENDING |
| paper | `percontest_4_team_parlay_slot_6_ticket_a` #3 | SF -3.5 | stored PENDING, box says WON | WON (SF 35-10) / WON (SF 35-10) / PENDING |
| paper | `percontest_4_team_parlay_slot_6_ticket_a` #4 | MIA +16 | stored PENDING, box says LOST | LOST (MIA 9-26) / LOST (MIA 9-26) / PENDING |
| paper | `ntest_2_team_round_robin_slot_6_ticket_b` #1 | TB +3.5 | stored PENDING, box says LOST | LOST (TB 21-31) / LOST (TB 21-31) / PENDING |
| paper | `ntest_2_team_round_robin_slot_6_ticket_b` #2 | TEN +7 | stored PENDING, box says LOST | LOST (TEN 30-51) / LOST (TEN 30-51) / PENDING |
| paper | `ntest_2_team_round_robin_slot_6_ticket_b` #3 | NYJ +3 | stored PENDING, box says WON | WON (NYJ 27-24) / WON (NYJ 27-24) / PENDING |
| paper | `ntest_2_team_round_robin_slot_6_ticket_b` #4 | SF -3.5 | stored PENDING, box says WON | WON (SF 35-10) / WON (SF 35-10) / PENDING |
| paper | `ntest_2_team_round_robin_slot_6_ticket_b` #5 | MIA +16 | stored PENDING, box says LOST | LOST (MIA 9-26) / LOST (MIA 9-26) / PENDING |
| paper | `1_master_dog_ml_round_robin_slot_2_by_2s` #1 | NYJ ML | stored PENDING, box says WON | WON (NYJ 27-24) / WON (NYJ 27-24) / PENDING |
| paper | `1_master_dog_ml_round_robin_slot_2_by_2s` #2 | LV ML | stored PENDING, box says LOST | LOST (LV 24-38) / LOST (LV 24-38) / PENDING |
| paper | `1_master_dog_ml_round_robin_slot_2_by_2s` #3 | TEN ML | stored PENDING, box says LOST | LOST (TEN 30-51) / LOST (TEN 30-51) / PENDING |
| paper | `1_master_dog_ml_round_robin_slot_2_by_2s` #4 | TB ML | stored PENDING, box says LOST | LOST (TB 21-31) / LOST (TB 21-31) / PENDING |
| paper | `1_master_dog_ml_round_robin_slot_2_by_2s` #5 | NO ML | stored PENDING, box says LOST | LOST (NO 13-21) / LOST (NO 13-21) / PENDING |
| paper | `paper_w11_master_2_td_3_leg_promo` #1 | Jahmyr Gibbs 2+ TDs | stored PENDING, box says WON | WON (2.0) / WON (2) / PENDING |
| paper | `paper_w11_master_2_td_3_leg_promo` #2 | Emmett Johnson 2+ TDs | stored PENDING, box says LOST | LOST (1.0) / LOST (1) / PENDING |
| paper | `paper_w11_master_2_td_3_leg_promo` #3 | Javonte Williams 2+ TDs | stored PENDING, box says WON | WON (2.0) / WON (2) / PENDING |
| paper | `er_w11_master_sunday_night_tier_1_min_sf` #1 | Deebo Samuel Sr. under 14.5 longest reception | neither grader can grade | None (no stat key for market 'longest_reception') / None (unsupported market other) / PENDING |
| paper | `er_w11_master_sunday_night_tier_1_min_sf` #2 | Jauan Jennings under 12.5 longest reception | neither grader can grade | None (no stat key for market 'longest_reception') / None (unsupported market other) / PENDING |
| paper | `er_w11_master_sunday_night_tier_1_min_sf` #3 | Kaelon Black over 28.5 rushing yards | stored PENDING, box says LOST | LOST (8.0) / LOST (8) / PENDING |
| paper | `er_w11_master_sunday_night_tier_1_min_sf` #4 | Christian McCaffrey anytime TD | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `er_w11_master_sunday_night_tier_2_min_sf` #1 | Brock Purdy under 1.5 passing TDs | stored PENDING, box says LOST | LOST (3.0) / LOST (3) / PENDING |
| paper | `er_w11_master_sunday_night_tier_2_min_sf` #2 | Under 46.5 | stored PENDING, box says WON | WON (total 45) / WON (total 45) / PENDING |
| paper | `er_w11_master_sunday_night_tier_2_min_sf` #3 | Justin Jefferson anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `er_w11_master_sunday_night_tier_2_min_sf` #4 | Aaron Jones anytime TD | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_master_mnf_tier_1_cin_was` #1 | Samaje Perine over 6.5 carries | stored PENDING, box says LOST | LOST (6.0) / LOST (6) / PENDING |
| paper | `paper_w11_master_mnf_tier_1_cin_was` #2 | Joe Burrow over 2.5 passing TDs | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_master_mnf_tier_1_cin_was` #3 | Chase Brown anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_master_mnf_tier_1_cin_was` #4 | CIN -6 | stored PENDING, box says LOST | LOST (CIN 20-22) / LOST (CIN 20-22) / PENDING |
| paper | `r_w11_master_mnf_tier_3_moonshot_cin_was` #1 | Ja'Marr Chase 2+ TDs | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `r_w11_master_mnf_tier_3_moonshot_cin_was` #2 | Tee Higgins first TD | stored PENDING, box says WON | WON (Tee Higgins) / WON (Tee Higgins (CIN) scored 1st TD) / PENDING |
| paper | `r_w11_master_mnf_tier_3_moonshot_cin_was` #3 | CIN ML | stored PENDING, box says LOST | LOST (CIN 20-22) / LOST (CIN 20-22) / PENDING |
| paper | `r_w11_master_mnf_tier_3_moonshot_cin_was` #4 | Joe Burrow over 2.5 passing TDs | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `er_w11_master_morning_6_leg_beo_template` #1 | Chuba Hubbard over 75.5 rushing yards | stored PENDING, box says WON | WON (120.0) / WON (120) / PENDING |
| paper | `er_w11_master_morning_6_leg_beo_template` #2 | Ty Johnson over 1.5 receptions | stored PENDING, box says WON | WON (7.0) / WON (7) / PENDING |
| paper | `er_w11_master_morning_6_leg_beo_template` #3 | D'Andre Swift over 64.5 rushing yards | stored PENDING, box says LOST | LOST (51.0) / LOST (51) / PENDING |
| paper | `er_w11_master_morning_6_leg_beo_template` #4 | Joe Milton III under 0.5 passing TDs | stored PENDING, box says WON | WON (0.0) / WON (0) / PENDING |
| paper | `er_w11_master_morning_6_leg_beo_template` #5 | Over 3.5 game field goals | neither grader can grade | None (no stat key for market 'game_field_goals') / None (unsupported market other) / PENDING |
| paper | `er_w11_master_morning_6_leg_beo_template` #6 | Travis Kelce over 41.5 receiving yards | stored PENDING, box says WON | WON (74.0) / WON (74) / PENDING |
| paper | `aster_afternoon_night_4_leg_beo_template` #1 | Braelon Allen over 33.5 rushing yards | stored PENDING, box says WON | WON (75.0) / WON (75) / PENDING |
| paper | `aster_afternoon_night_4_leg_beo_template` #2 | Malik Nabers under 68.5 receiving yards | stored PENDING, box says WON | WON (55.0) / WON (55) / PENDING |
| paper | `aster_afternoon_night_4_leg_beo_template` #3 | Jonah Coleman over 22.5 receiving yards | stored PENDING, box says LOST | LOST (18.0) / LOST (18) / PENDING |
| paper | `aster_afternoon_night_4_leg_beo_template` #4 | Brock Purdy under 31.5 pass attempts | stored PENDING, box says WON | WON (26.0) / WON (26) / PENDING |
| paper | `1_master_hybrid_8_leg_beo_template_promo` #1 | Justice Hill over 13.5 rushing yards | stored PENDING, box says WON | WON (69.0) / WON (69) / PENDING |
| paper | `1_master_hybrid_8_leg_beo_template_promo` #2 | Over 5.5 game touchdowns | neither grader can grade | None (no stat key for market 'game_touchdowns') / None (unsupported market other) / PENDING |
| paper | `1_master_hybrid_8_leg_beo_template_promo` #3 | Juwan Johnson under 20.5 receiving yards | stored PENDING, box says WON | WON (0.0) / WON (0) / PENDING |
| paper | `1_master_hybrid_8_leg_beo_template_promo` #4 | Jaylen Warren over 65.5 rushing yards | stored PENDING, box says LOST | LOST (28.0) / LOST (28) / PENDING |
| paper | `1_master_hybrid_8_leg_beo_template_promo` #5 | Tony Pollard over 19.5 receiving yards | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `1_master_hybrid_8_leg_beo_template_promo` #6 | J.J. McCarthy under 1.5 passing TDs | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `1_master_hybrid_8_leg_beo_template_promo` #7 | Courtland Sutton over 3.5 receptions | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `1_master_hybrid_8_leg_beo_template_promo` #8 | Samaje Perine over 20.5 rushing yards | stored PENDING, box says WON | WON (26.0) / WON (26) / PENDING |
| paper | `paper_w11_master_anytime_td_7_leg_promo` #1 | D'Andre Swift anytime TD | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_master_anytime_td_7_leg_promo` #2 | Jaylen Warren anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_master_anytime_td_7_leg_promo` #3 | Derrick Henry anytime TD | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_master_anytime_td_7_leg_promo` #4 | Courtland Sutton anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_master_anytime_td_7_leg_promo` #5 | Bhayshul Tuten anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_master_anytime_td_7_leg_promo` #6 | Tony Pollard anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_master_anytime_td_7_leg_promo` #7 | Chase Brown anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_master_first_td_3_leg_promo` #1 | Jahmyr Gibbs first TD | stored PENDING, box says LOST | LOST (Amon-Ra St. Brown) / LOST (Amon-Ra St. Brown (DET) scored 1st TD) / PENDING |
| paper | `paper_w11_master_first_td_3_leg_promo` #2 | Emmett Johnson first TD | stored PENDING, box says LOST | LOST (Travis Kelce) / LOST (Travis Kelce (KC) scored 1st TD) / PENDING |
| paper | `paper_w11_master_first_td_3_leg_promo` #3 | James Cook first TD | stored PENDING, box says LOST | LOST (DJ Moore) / LOST (DJ Moore (BUF) scored 1st TD) / PENDING |
| paper | `ster_sunday_night_tier_3_moonshot_min_sf` #1 | Christian McCaffrey first TD | stored PENDING, box says LOST | LOST (George Kittle) / LOST (George Kittle (SF) scored 1st TD) / PENDING |
| paper | `ster_sunday_night_tier_3_moonshot_min_sf` #2 | Justin Jefferson 2+ TDs | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `ster_sunday_night_tier_3_moonshot_min_sf` #3 | George Kittle anytime TD | stored PENDING, box says WON | WON (2.0) / WON (2) / PENDING |
| paper | `paper_w11_master_mnf_tier_2_cin_was` #1 | Jayden Daniels over 223.5 passing yards | stored PENDING, box says WON | WON (289.0) / WON (289) / PENDING |
| paper | `paper_w11_master_mnf_tier_2_cin_was` #2 | Ja'Marr Chase anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_master_mnf_tier_2_cin_was` #3 | Tee Higgins anytime TD | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_master_mnf_tier_2_cin_was` #4 | Stefon Diggs anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_7a_morning6` #1 | Chuba Hubbard over 75.5 rushing yards | stored PENDING, box says WON | WON (120.0) / WON (120) / PENDING |
| paper | `paper_w11_sun_7a_morning6` #2 | Ty Johnson over 1.5 receptions | stored PENDING, box says WON | WON (7.0) / WON (7) / PENDING |
| paper | `paper_w11_sun_7a_morning6` #3 | Kyle Monangai over 45.5 rushing yards | stored PENDING, box says LOST | LOST (18.0) / LOST (18) / PENDING |
| paper | `paper_w11_sun_7a_morning6` #4 | Joe Milton III under 0.5 passing TDs | stored PENDING, box says WON | WON (0.0) / WON (0) / PENDING |
| paper | `paper_w11_sun_7a_morning6` #5 | Over 3.5 game field goals | neither grader can grade | None (no stat key for market 'game_field_goals') / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_7a_morning6` #6 | Travis Kelce over 40.5 receiving yards | stored PENDING, box says WON | WON (74.0) / WON (74) / PENDING |
| paper | `paper_w11_sun_7d_hybrid8` #1 | Justice Hill over 13.5 rushing yards | stored PENDING, box says WON | WON (69.0) / WON (69) / PENDING |
| paper | `paper_w11_sun_7d_hybrid8` #2 | Over 5.5 game touchdowns | neither grader can grade | None (no stat key for market 'game_touchdowns') / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_7d_hybrid8` #3 | Juwan Johnson under 21.5 receiving yards | stored PENDING, box says WON | WON (0.0) / WON (0) / PENDING |
| paper | `paper_w11_sun_7d_hybrid8` #4 | Saquon Barkley under 9.5 receiving yards | stored PENDING, box says WON | WON (0.0) / WON (0) / PENDING |
| paper | `paper_w11_sun_7d_hybrid8` #5 | Javonte Williams over 77.5 rushing yards | stored PENDING, box says LOST | LOST (67.0) / LOST (67) / PENDING |
| paper | `paper_w11_sun_7d_hybrid8` #6 | J.J. McCarthy under 1.5 passing TDs | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_sun_7d_hybrid8` #7 | Courtland Sutton over 3.5 receptions | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_7d_hybrid8` #8 | Sam LaPorta under 35.5 receiving yards | stored PENDING, box says LOST | LOST (62.0) / LOST (62) / PENDING |
| paper | `paper_w11_sun_7e_atd7` #1 | D'Andre Swift anytime TD | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_sun_7e_atd7` #2 | Jaylen Warren anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_7e_atd7` #3 | Derrick Henry anytime TD | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_sun_7e_atd7` #4 | Courtland Sutton anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_7e_atd7` #5 | Bhayshul Tuten anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_7e_atd7` #6 | Tony Pollard anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_7e_atd7` #7 | Bucky Irving anytime TD | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_sun_single_tyjohnson_recyds` #1 | Ty Johnson over 13.5 receiving yards | stored PENDING, box says WON | WON (55.0) / WON (55) / PENDING |
| paper | `paper_w11_sun_single_justicehill_rush` #1 | Justice Hill over 13.5 rushing yards | stored PENDING, box says WON | WON (69.0) / WON (69) / PENDING |
| paper | `paper_w11_sun_2leg_monangai_laporta` #1 | Kyle Monangai over 45.5 rushing yards | stored PENDING, box says LOST | LOST (18.0) / LOST (18) / PENDING |
| paper | `paper_w11_sun_2leg_monangai_laporta` #2 | Sam LaPorta under 35.5 receiving yards | stored PENDING, box says LOST | LOST (62.0) / LOST (62) / PENDING |
| paper | `_sun_2leg_pressure_mayfield_mccarthy_int` #1 | Baker Mayfield over 0.5 interceptions | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `_sun_2leg_pressure_mayfield_mccarthy_int` #2 | J.J. McCarthy over 0.5 interceptions | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_2leg_d_allen_lacfg` #1 | Braelon Allen over 33.5 rushing yards | stored PENDING, box says WON | WON (75.0) / WON (75) / PENDING |
| paper | `paper_w11_sun_2leg_d_allen_lacfg` #2 | LAC over 1.5 team field goals | one grader can't grade (lib: unsupported market other) | LOST (LAC FGs 1) / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_single_jennings_longest` #1 | Jauan Jennings under 12.5 longest reception | neither grader can grade | None (no stat key for market 'longest_reception') / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_aft_a_7b` #1 | Braelon Allen over 33.5 rushing yards | stored PENDING, box says WON | WON (75.0) / WON (75) / PENDING |
| paper | `paper_w11_sun_aft_a_7b` #2 | Malik Nabers under 68.5 receiving yards | stored PENDING, box says WON | WON (55.0) / WON (55) / PENDING |
| paper | `paper_w11_sun_aft_a_7b` #3 | Jonah Coleman over 21.5 receiving yards | stored PENDING, box says LOST | LOST (18.0) / LOST (18) / PENDING |
| paper | `paper_w11_sun_aft_a_7b` #4 | Brock Purdy under 1.5 passing TDs | stored PENDING, box says LOST | LOST (3.0) / LOST (3) / PENDING |
| paper | `paper_w11_sun_aft_b_kick_pressure` #1 | LAC over 1.5 team field goals | one grader can't grade (lib: unsupported market other) | LOST (LAC FGs 1) / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_aft_b_kick_pressure` #2 | J.J. McCarthy over 0.5 interceptions | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_aft_b_kick_pressure` #3 | DEN over 1.5 team field goals | one grader can't grade (lib: unsupported market other) | LOST (DEN FGs 1) / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_aft_b_kick_pressure` #4 | Jauan Jennings under 12.5 longest reception | neither grader can grade | None (no stat key for market 'longest_reception') / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_aft_c_vidal_nabers` #1 | Kimani Vidal over 14.5 rushing yards | stored PENDING, box says WON | WON (36.0) / WON (36) / PENDING |
| paper | `paper_w11_sun_aft_c_vidal_nabers` #2 | Malik Nabers under 5.5 receptions | stored PENDING, box says LOST | LOST (7.0) / LOST (7) / PENDING |
| paper | `paper_w11_sun_aft_ftd3` #1 | Jonah Coleman first TD | stored PENDING, box says LOST | LOST (Adam Trautman) / LOST (Adam Trautman (DEN) scored 1st TD) / PENDING |
| paper | `paper_w11_sun_aft_ftd3` #2 | Bhayshul Tuten first TD | stored PENDING, box says LOST | LOST (Jameis Winston) / LOST (Jameis Winston (NYG) scored 1st TD) / PENDING |
| paper | `paper_w11_sun_aft_ftd3` #3 | Omarion Hampton first TD | stored PENDING, box says LOST | LOST (Breece Hall) / LOST (Breece Hall (NYJ) scored 1st TD) / PENDING |
| paper | `paper_w11_sun_snf_t1` #1 | Jauan Jennings under 12.5 longest reception | neither grader can grade | None (no stat key for market 'longest_reception') / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_snf_t1` #2 | Brock Purdy under 31.5 pass attempts | stored PENDING, box says WON | WON (26.0) / WON (26) / PENDING |
| paper | `paper_w11_sun_snf_t1` #3 | SF over 1.5 team field goals | one grader can't grade (lib: unsupported market other) | LOST (SF FGs 0) / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_snf_t1` #4 | Kirk Cousins over 0.5 interceptions | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_sun_snf_t2` #1 | Brock Purdy under 1.5 passing TDs | stored PENDING, box says LOST | LOST (3.0) / LOST (3) / PENDING |
| paper | `paper_w11_sun_snf_t2` #2 | Kaelon Black over 28.5 rushing yards | stored PENDING, box says LOST | LOST (8.0) / LOST (8) / PENDING |
| paper | `paper_w11_sun_snf_t2` #3 | Deebo Samuel under 14.5 longest reception | neither grader can grade | None (no stat key for market 'longest_reception') / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_snf_t2` #4 | T.J. Hockenson over 49.5 receiving yards | stored PENDING, box says WON | WON (55.0) / WON (55) / PENDING |
| paper | `paper_w11_sun_snf_t2` #5 | MIN over 1.5 team field goals | one grader can't grade (lib: unsupported market other) | LOST (MIN FGs 1) / None (unsupported market other) / PENDING |
| paper | `paper_w11_sun_snf_t3` #1 | George Kittle anytime TD | stored PENDING, box says WON | WON (2.0) / WON (2) / PENDING |
| paper | `paper_w11_sun_snf_t3` #2 | Jordan Mason anytime TD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_sun_snf_t3` #3 | Justin Jefferson over 84.5 receiving yards | stored PENDING, box says WON | WON (86.0) / WON (86) / PENDING |
| paper | `paper_w11_sun_snf_t3` #4 | Kirk Cousins over 0.5 interceptions | stored PENDING, box says WON | WON (1.0) / WON (1) / PENDING |
| paper | `paper_w11_sun_snf_t3` #5 | Christian McCaffrey over 90.5 rushing and receiving yards | stored PENDING, box says LOST | LOST (62.0) / LOST (62) / PENDING |
| paper | `paper_w11_sun_snf_t3` #6 | Over 3.5 game field goals | neither grader can grade | None (no stat key for market 'game_field_goals') / None (unsupported market other) / PENDING |
| paper | `paper_w11_mnf_v2_t1a` #2 | Sinnott u4.5 rec yds | stored PENDING, box says LOST | LOST (0) / LOST (not in box score (DNP = lost leg)) / PENDING |
| paper | `paper_w11_mnf_v2_t1a` #3 | Chase u8.5 receptions | stored PENDING, box says WON | WON (5.0) / WON (5) / PENDING |
| paper | `paper_w11_mnf_v2_t1a` #4 | Under 6.5 game TDs | neither grader can grade; stored status used | None (no stat key for market 'game_touchdowns') / None (unsupported market other) / WON |
| paper | `paper_w11_mnf_v2_t2a` #1 | Burrow o2.5 pass TDs | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_v2_t2a` #2 | Perine o6.5 carries | stored PENDING, box says LOST | LOST (6.0) / LOST (6) / PENDING |
| paper | `paper_w11_mnf_v2_t2a` #3 | Higgins o5.5 rec | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_v2_t2a` #4 | Chase Brown ATD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v2_t2a` #5 | Diggs o4.5 rec | stored PENDING, box says LOST | LOST (4.0) / LOST (4) / PENDING |
| paper | `paper_w11_mnf_v2_t3a` #1 | Diggs ATD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v2_t3a` #2 | Burrow 4+ pass TDs | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_v2_t3a` #3 | Chase 2+ TDs | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v2_t1b` #1 | Washington o1.5 FGs | one grader can't grade (lib: unsupported market other) | WON (WSH FGs 5) / None (unsupported market other) / WON |
| paper | `paper_w11_mnf_v2_t1b` #2 | Okonkwo o4.5 rec | stored PENDING, box says LOST | LOST (4.0) / LOST (4) / PENDING |
| paper | `paper_w11_mnf_v2_t1b` #3 | A. Williams o3.5 rec | stored PENDING, box says WON | WON (9.0) / WON (9) / PENDING |
| paper | `paper_w11_mnf_v2_t1c` #1 | Cincinnati o3.5 TDs | one grader can't grade (lib: unsupported market other) | LOST (CIN TDs 2) / None (unsupported market other) / PENDING |
| paper | `paper_w11_mnf_v2_t1c` #2 | Gesicki o2.5 rec | stored PENDING, box says WON | WON (5.0) / WON (5) / PENDING |
| paper | `paper_w11_mnf_v2_t1c` #3 | Meyers o2.5 rec | stored PENDING, box says LOST | LOST (1.0) / LOST (1) / PENDING |
| paper | `paper_w11_mnf_v2_t2b` #1 | Burks o2.5 rec | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_v2_t2b` #2 | Sample o1.5 rec | stored PENDING, box says LOST | LOST (1.0) / LOST (1) / PENDING |
| paper | `paper_w11_mnf_v2_t2b` #3 | Over 55 | stored PENDING, box says LOST | LOST (total 42) / LOST (total 42) / PENDING |
| paper | `paper_w11_mnf_v2_t2b` #4 | Longest TD o41.5 yds | neither grader can grade; stored status used | None (no stat key for market 'longest_touchdown') / None (unsupported market other) / LOST |
| paper | `paper_w11_mnf_v2_t3b` #1 | Daniels o2.5 pass TDs | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v2_t3b` #2 | Daniels o303.5 pass yds | stored PENDING, box says LOST | LOST (289.0) / LOST (289) / PENDING |
| paper | `paper_w11_mnf_v2_t3b` #3 | Okonkwo o4.5 rec | stored PENDING, box says LOST | LOST (4.0) / LOST (4) / PENDING |
| paper | `paper_w11_mnf_v2_t3b` #4 | Chase Brown o13.5 carries | stored PENDING, box says LOST | LOST (6.0) / LOST (6) / PENDING |
| paper | `paper_w11_mnf_v3_t1a` #1 | Burrow o2.5 pass TDs | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_v3_t1a` #2 | Chase o8.5 rec | stored PENDING, box says LOST | LOST (5.0) / LOST (5) / PENDING |
| paper | `paper_w11_mnf_v3_t1a` #3 | Cincinnati o3.5 TDs | one grader can't grade (lib: unsupported market other) | LOST (CIN TDs 2) / None (unsupported market other) / PENDING |
| paper | `paper_w11_mnf_v3_t1b` #1 | Daniels 1+ INT | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v3_t1b` #2 | Chase Brown o4.5 rec | stored PENDING, box says WON | WON (5.0) / WON (5) / PENDING |
| paper | `paper_w11_mnf_v3_t1b` #3 | Perine o6.5 carries | stored PENDING, box says LOST | LOST (6.0) / LOST (6) / PENDING |
| paper | `paper_w11_mnf_v3_t1c` #1 | Washington o1.5 FGs | one grader can't grade (lib: unsupported market other) | WON (WSH FGs 5) / None (unsupported market other) / WON |
| paper | `paper_w11_mnf_v3_t1c` #2 | Diggs u4.5 rec | stored PENDING, box says WON | WON (4.0) / WON (4) / PENDING |
| paper | `paper_w11_mnf_v3_t1c` #3 | Under 6.5 game TDs | neither grader can grade; stored status used | None (no stat key for market 'game_touchdowns') / None (unsupported market other) / WON |
| paper | `paper_w11_mnf_v3_t1c` #4 | Longest FG o48.5 yds | neither grader can grade; stored status used | None (no stat key for market 'longest_field_goal') / None (unsupported market other) / WON |
| paper | `paper_w11_mnf_v3_t2a` #1 | Burrow o305.5 pass yds | stored PENDING, box says LOST | LOST (300.0) / LOST (300) / PENDING |
| paper | `paper_w11_mnf_v3_t2a` #2 | Higgins o5.5 rec | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_v3_t2a` #3 | Chase Brown o44.5 rush yds | stored PENDING, box says LOST | LOST (6.0) / LOST (6) / PENDING |
| paper | `paper_w11_mnf_v3_t2a` #4 | A. Williams o3.5 rec | stored PENDING, box says WON | WON (9.0) / WON (9) / PENDING |
| paper | `paper_w11_mnf_v3_t2a` #5 | Longest TD o41.5 yds | neither grader can grade; stored status used | None (no stat key for market 'longest_touchdown') / None (unsupported market other) / LOST |
| paper | `paper_w11_mnf_v3_t2b` #1 | Over 55 | stored PENDING, box says LOST | LOST (total 42) / LOST (total 42) / PENDING |
| paper | `paper_w11_mnf_v3_t2b` #2 | Washington o2.5 TDs | one grader can't grade (lib: unsupported market other) | LOST (WSH TDs 1) / None (unsupported market other) / PENDING |
| paper | `paper_w11_mnf_v3_t2b` #3 | Okonkwo o4.5 rec | stored PENDING, box says LOST | LOST (4.0) / LOST (4) / PENDING |
| paper | `paper_w11_mnf_v3_t2b` #4 | Burks o2.5 rec | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_v3_t2b` #5 | TD scored in every quarter | neither grader can grade; stored status used | None (no stat key for market 'td_every_quarter') / None (unsupported market other) / LOST |
| paper | `paper_w11_mnf_v3_t3a` #1 | Burrow o3.5 pass TDs | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_v3_t3a` #2 | Chase 2+ TDs | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v3_t3a` #3 | Chase Brown o13.5 carries | stored PENDING, box says LOST | LOST (6.0) / LOST (6) / PENDING |
| paper | `paper_w11_mnf_v3_t3a` #4 | Daniels 1+ INT | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v3_t3b` #1 | Washington ML | stored PENDING, box says WON | WON (WSH 22-20) / WON (WSH 22-20) / PENDING |
| paper | `paper_w11_mnf_v3_t3b` #2 | Daniels o2.5 pass TDs | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v3_t3b` #3 | Diggs ATD | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_v3_t3b` #4 | Burrow 1+ INT | stored PENDING, box says LOST | LOST (0.0) / LOST (0) / PENDING |
| paper | `paper_w11_mnf_easy_s1` #1 | Burrow 3+ pass TDs | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_easy_s1` #2 | Chase 8+ rec | stored PENDING, box says LOST | LOST (5.0) / LOST (5) / PENDING |
| paper | `paper_w11_mnf_easy_s1` #3 | Higgins 4+ rec | stored PENDING, box says LOST | LOST (2.0) / LOST (2) / PENDING |
| paper | `paper_w11_mnf_easy_s2` #1 | Styles 10+ T+A | stored PENDING, box says LOST | LOST (5.0) / LOST (5) / PENDING |
| paper | `paper_w11_mnf_easy_s2` #2 | Luvu 7+ T+A | stored PENDING, box says WON | WON (12.0) / WON (12) / PENDING |
| paper | `paper_w11_mnf_easy_s2` #3 | Knight 7+ T+A | stored PENDING, box says WON | WON (7.0) / WON (7) / PENDING |
| paper | `paper_w11_mnf_easy_s3` #1 | Daniels 200+ pass yds | stored PENDING, box says WON | WON (289.0) / WON (289) / PENDING |
| paper | `paper_w11_mnf_easy_s3` #2 | Okonkwo 4+ rec | stored PENDING, box says WON | WON (4.0) / WON (4) / PENDING |
| paper | `paper_w11_mnf_easy_s3` #3 | Drew Stevens 2+ FGs | stored PENDING, box says WON | WON (5.0) / WON (5) / PENDING |
| paper | `paper_w11_mnf_easy_s4` #1 | Chase Brown 40+ rush yds | stored PENDING, box says LOST | LOST (6.0) / LOST (6) / PENDING |
| paper | `paper_w11_mnf_easy_s4` #2 | Croskey-Merritt 30+ rush yds | stored PENDING, box says WON | WON (54.0) / WON (54) / PENDING |
| paper | `paper_w11_mnf_easy_s4` #3 | McPherson 2+ FGs | stored PENDING, box says WON | WON (2.0) / WON (2) / PENDING |
