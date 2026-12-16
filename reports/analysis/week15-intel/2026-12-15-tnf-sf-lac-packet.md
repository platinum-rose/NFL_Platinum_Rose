# Week 15 TNF packet: SF @ LAC

Built Tue 2026-12-15 ~7:40 PM PT (Claude Team 1). Kickoff Thu 12/17 5:15 PM PT. Analysis only: no card, no picks. Every market number is a Tuesday-evening capture and is non-executable until the exact row is re-verified. Wednesday's intel pass 4b (practice reports, BKR re-scrape) should update the injury and market sections before anything is built on this.

## Game read

| | SF (away) | LAC (home) |
| --- | --- | --- |
| Record | 12-1-0 | 2-11-0 |
| Points for / against per game | 30.5 / 19.8 | 17.8 / 26.1 |
| Off EPA/play | +0.206 | -0.142 |
| Def EPA/play (lower = better) | -0.015 | +0.023 |
| Yards per play / allowed | 6.51 / 4.94 | 4.88 / 5.51 |
| SRS | +10.4 | -7.7 |
| Turnover margin | +9 | -8 |

On every season measure this is the best team in the league against one of the worst. SF's offense is about 0.35 EPA/play better than LAC's, and the SRS gap is about 18 points before home field. Shared opponents so far: ARI, DEN, LAR, LV, SEA. Dossier inputs are through Week 14; FTN context is stale (through Week 12).

**Availability (ESPN, Tue 12:46 PM PT; dossier roster gate passed).**
- SF: QB Brock Purdy (ok). IR: De'Zhaun Stribling WR Injured Reserve. Questionable: Deommodore Lenoir CB Questionable; Dre Greenlaw LB Questionable; Mac Jones QB Questionable; Dominick Puni G Questionable; Upton Stout CB Questionable; Garret Wallow LB Questionable; Siran Neal S Questionable; Luke Gifford LB Questionable; Deebo Samuel Sr. WR Questionable; Mike Evans WR Questionable.
- LAC: QB Justin Herbert (ok, healthy per pass 3). IR: Denzel Perryman LB Injured Reserve; Derwin James Jr. S Injured Reserve; Brenen Thompson WR Injured Reserve. Questionable/doubtful: Kimani Vidal RB Doubtful; Daiyan Henley LB Questionable; David Njoku TE Questionable; Tre' Harris WR Questionable; Travis Burke OT Questionable.
- Watch Wednesday: SF's top two wide receivers (Deebo Samuel, Mike Evans) and two corners (Lenoir, Stout) are listed questionable; Mac Jones (QB2) is too. LAC is without Derwin James (IR), and Kimani Vidal is doubtful (Hampton/Black carry the backfield on the prop board).

**Secondary matchups (W15 snapshot).**
- SF pass offense vs LAC: tier high, severity 6.75, 3 secondary absences; tags deep_pass_boost, inside_seam_boost, post_cross_boost, slot_wr_boost, te_middle_boost; targets Deebo Samuel, George Kittle, Mike Evans.
- LAC pass offense vs SF: tier high, severity 5.29, 3 secondary absences; tags boundary_wr_boost, outside_wr_boost, slot_wr_boost, te_middle_boost, underneath_volume_boost; targets Ladd McConkey, Quentin Johnston, Tre' Harris.
- Caveat: the LAC coverage-scheme seed still describes Derwin James in a hybrid role; he is on IR, so the seed understates LAC's absence (the absence list itself does include the IR event chain).

## Model vs market

| | Spread (LAC) | Total |
| --- | --- | --- |
| BKR / DK (Tue) | +10.5 / +10.5 | 50.5 / 50.5 |
| Model raw / fair | +17.4 / +13.9 | 47.1 / 48.8 |
| Edge vs BKR | 3.4 pts toward SF | 1.7 pts toward under |

- Components (LAC-relative points): SRS -18.1, DVOA -21.78, yards/play -14.68, home field +1.5; no ADJ on either side (adj 0/0), so the questionable SF receivers and corners are not priced into the model.
- Simulation at the market number: SF covers 60%, mean margin SF by 14.9, under 55.2%. No-vig market: LAC cover 49.1%; blend LAC cover 44.6%, over 47.4%.
- Line history: SF opened -12.5/-13.5 and fell to -10.5 with reported sharp money on LAC (WagerTalk, pass 3); total opened 46.5 and is 50.5. Pass 3 found no injury or news to explain it, so the 3.4-pt spread edge is a model-vs-market disagreement **against** the move.
- S14 threshold: 3.4 pts clears the 2-pt PLAY bar vs BKR on Tuesday's numbers. The total edge (1.7) does not. Points against acting on it: the sharp move, unpriced SF injuries, and big-favorite cover variance; re-check after Wednesday's reports and BKR re-scrape.
- FTN sensitivity (Team 2, fair-lines-w15-tue-ftn-preMNF.json, 7:30 PM PT): fair +13.8, edge 3.3, total unchanged at 48.8; the read does not depend on the stale FTN inputs.

**BKR derivative lines (Tue 6:17 PM PT).** 1H Los Angeles Chargers 7 (-108); 1H San Francisco 49ers -7 (-108); 1H Over 24.5 (-108); 1H Under 24.5 (-108); 49ers Team Total Over 30.5 (-123); 49ers Team Total Under 30.5 (107); Chargers Team Total Over 19.5 (-116); Chargers Team Total Under 19.5 (101); 49ers 1H Team Total Over 16.5 (-106); 49ers 1H Team Total Under 16.5 (-107); Chargers 1H Team Total Over 8.5 (-111); Chargers 1H Team Total Under 8.5 (-103).

**Price movement (2026-w15 file, Tue 1:10-6:20 PM PT).** 32 tracked SF@LAC rows; largest probability moves: DKP total Over 51.5 0.48->0.52; BEO special Under 26.5 0.5238->0.5; BEO special Over 48.5 0.5238->0.5455; BEO special Under 48.5 0.5455->0.5238; DKP total Under 51.5 0.54->0.52. Intraday only; BKR moves start at its next scrape.

## TNF prop board

BKR posted no SF@LAC player props on Tuesday (game lines and team totals only). Lines below: DKP main line, oddspapi DK and Bovada main lines (captured 5:46 PM PT; some rows last changed earlier), and the nearest Kalshi milestone with its yes probability. Prices are over/under. Rows with a big cross-book line gap are flagged; most look like feed artifacts, not opportunities.

| Market | Player | DKP | DK (oddspapi) | BOV (oddspapi) | Kalshi nearest | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| carries | Brock Purdy | 4.5 (122/-150) | 4.5 (120/-154) | - | 4.5 = 0.43 |  |
| carries | Christian McCaffrey | 14.5 (-122/-104) | 14.5 (-125/-102) | - | 14.5 = 0.51 |  |
| carries | Kaelon Black | 7.5 (-117/-104) | 7.5 (-126/-101) | - | 7.5 = 0.5 |  |
| carries | Omarion Hampton | 15.5 (-133/100) | 16.5 (100/-128) | - | 16.5 = 0.45 | 1.0-pt gap |
| pass_td | Brock Purdy | 2.5 (138/-156) | 2.5 (125/-159) | 2.5 (125/-165) | 2.5 = 0.42 |  |
| pass_td | Justin Herbert | 1.5 (156/-186) | 1.5 (150/-191) | 1.5 (150/-200) | 1.5 = 0.39 |  |
| pass_yds | Brock Purdy | 261.5 (-117/-117) | 264.5 (-112/-112) | 264.5 (-115/-115) | 249.5 = 0.6 | 3.0-pt gap |
| pass_yds | Justin Herbert | 214.5 (-117/-117) | 216.5 (-113/-111) | 216.5 (-115/-115) | 224.5 = 0.47 | 2.0-pt gap |
| rec | Christian McCaffrey | 3.5 (-138/113) | 3.5 (-149/116) | - | 3.5 = 0.56 |  |
| rec | David Njoku | 2.5 (-127/100) | 2.5 (-130/102) | - | - |  |
| rec | Deebo Samuel | 3.5 (-113/-108) | 3.5 (-115/-111) | - | - |  |
| rec | George Kittle | 4.5 (122/-144) | 4.5 (116/-148) | - | 4.5 = 0.43 |  |
| rec | Keenan Allen | 2.5 (-156/138) | 3.5 (133/-170) | - | 2.5 = 0.6 | 1.0-pt gap |
| rec | Ladd McConkey | 4.5 (-138/113) | 4.5 (-136/106) | - | 4.5 = 0.55 |  |
| rec | Mike Evans | 3.5 (-156/117) | 3.5 (-157/122) | - | - |  |
| rec | Omarion Hampton | 1.5 (104/-122) | 1.5 (-102/-125) | - | 1.5 = 0.47 |  |
| rec | Quentin Johnston | 2.5 (117/-144) | 2.5 (123/-158) | - | 2.5 = 0.45 |  |
| rec | Tre Harris | 2.5 (-150/108) | 2.5 (-148/116) | - | - |  |
| rec_yds | Christian McCaffrey | 32.5 (-113/-117) | 102.5 (-113/-113) | 102.5 (-115/-115) | 29.5 = 0.57 | ARTIFACT? oddspapi line far off DKP/Kalshi; verify |
| rec_yds | David Njoku | 20.5 (-113/-117) | 20.5 (-110/-114) | 20.5 (-115/-115) | 19.5 = 0.55 |  |
| rec_yds | Deebo Samuel | 36.5 (-117/-117) | 48.5 (-114/-112) | 36.5 (-115/-115) | 39.5 = 0.48 | ARTIFACT? oddspapi line far off DKP/Kalshi; verify |
| rec_yds | George Kittle | 53.5 (-113/-108) | 54.5 (-114/-110) | 54.5 (-115/-115) | 49.5 = 0.57 | 1.0-pt gap |
| rec_yds | Keenan Allen | 30.5 (-117/-117) | 30.5 (-113/-111) | 30.5 (-115/-115) | 29.5 = 0.52 |  |
| rec_yds | Ladd McConkey | 60.5 (-117/-117) | 61.5 (-112/-112) | 61.5 (-115/-115) | 59.5 = 0.53 | 1.0-pt gap |
| rec_yds | Mike Evans | 56.5 (-117/-117) | 56.5 (-113/-111) | 56.5 (-115/-115) | 59.5 = 0.48 |  |
| rec_yds | Omarion Hampton | 7.5 (-108/-117) | 69.5 (-115/-111) | 69.5 (-120/-110) | 9.5 = 0.44 | ARTIFACT? oddspapi line far off DKP/Kalshi; verify |
| rec_yds | Quentin Johnston | 28.5 (-113/-117) | 28.5 (-115/-109) | 28.5 (-120/-110) | 29.5 = 0.5 |  |
| rec_yds | Tre Harris | 28.5 (-113/-117) | 28.5 (-110/-114) | 28.5 (-115/-115) | - |  |
| rush_yds | Brock Purdy | 19.5 (-108/-108) | 11.5 (-111/-117) | 20.5 (-110/-120) | 19.5 = 0.5 | ARTIFACT? oddspapi line far off DKP/Kalshi; verify |
| rush_yds | Christian McCaffrey | 64.5 (-108/-108) | 64.5 (-113/-111) | 64.5 (-115/-115) | 64.5 = 0.5 |  |
| rush_yds | Deebo Samuel | 7.5 (-117/-108) | - | - | 9.5 = 0.45 |  |
| rush_yds | Justin Herbert | 25.5 (-122/-113) | 26.5 (-111/-113) | 26.5 (-115/-115) | 24.5 = 0.52 | 1.0-pt gap |
| rush_yds | Kaelon Black | 31.5 (-113/-117) | 31.5 (-110/-114) | 31.5 (-115/-115) | 29.5 = 0.53 |  |
| rush_yds | Omarion Hampton | 57.5 (-113/-113) | 58.5 (-114/-110) | 58.5 (-115/-115) | 59.5 = 0.47 | 1.0-pt gap |

**Anytime TD / first TD (DKP):** Christian McCaffrey -233 / +335; George Kittle +133 / +900; Mike Evans +144 / +900; Omarion Hampton +150 / +1011; Ladd McConkey +203 / +1900; Deebo Samuel +233 / +1329; Kaelon Black +317 / +1900; Keenan Allen +317 / +1567; Tre Harris +355 / +1567; David Njoku +376 / +3233.

Board notes: McCaffrey and Hampton receiving-yards lines of 102.5 and 69.5 in the oddspapi feed are probably rush+rec or mislabeled markets (DKP and Kalshi sit near 30 and 8). Deebo's 48.5 DK row last changed at 11:55 AM PT, before the 36.5 DKP/BOV lines; treat it as stale. Purdy rush yards 11.5 (DK via oddspapi) vs 19.5-20.5 elsewhere is likely an alt line. Both SF receivers on the board (Deebo, Evans) are questionable, so their lines can move after Wednesday's report.

## Wednesday checklist (feeds pass 4b)

1. ESPN status after practice: Deebo Samuel, Mike Evans, Lenoir, Stout, Greenlaw, Puni (SF); Njoku, Tre' Harris, Vidal (LAC). Add ADJ if a top SF receiver or corner is out, then rerun fair lines.
2. BKR re-scrape: first BKR price moves; check whether BKR posts SF@LAC player props.
3. Fresh BEO pregate (Tuesday's props gate failed at 216 rows) for a second prop source.
4. Re-check the spread against the sharp-LAC story: if it moves below -10, the edge grows on paper; if SF goes back toward -12, the move was noise.
5. Re-roster-gate any player before any proposal (today: 28 of 28 board players pass against the 12/15 8:38 AM PT ESPN snapshot).

Sources: [matchup dossier](../../../data/generated/team-dossiers/2026-w15/matchups/SF@LAC.json), [fair lines](../../intel/w15-model/fair-lines-w15-tue-p4.json), [model notes](../../intel/w15-model/NOTES.md), [secondary matchups](../../../docs/secondary-matchups/secondary-matchup-vulnerability-2026-w15.md), [BKR capture](../../../data/generated/props/bookmaker-live-2026-12-15-49ers-at-chargers.json), [DKP feed](../../../data/generated/props/draftkings-predictions-feed-2026-12-15-sf-at-lac.json), [price movement](../../../data/odds/price-movement/2026-w15.md), [matchup intel](./WEEK15_MATCHUP_INTEL.md).
