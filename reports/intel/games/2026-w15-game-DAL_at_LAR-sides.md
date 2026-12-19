# DAL @ LAR — Week 15 game synthesis, pass `sides`

- As of: Fri 2026-12-18 ~6:20 PM PT (generated 2026-12-19T02:20Z)
- Kickoff: Sun 12/20 1:25 PM PT, SoFi Stadium (CBS). Inactives ~11:55 AM PT Sun.
- Packet built_at: 2026-12-19T02:13:36Z (scratch/w15-game-synthesis-queue-sides.json). roster_vet: PASS (roster 2026-12-18T23:34Z, age 1.9 h at build).
- Price source: BKR per-game board `data/generated/props/bookmaker-live-2026-12-18-cowboys-at-rams.json` capturedAt 2026-12-19T02:07:32Z (6:07 PM PT). Same numbers as the slate paste `bookmaker-gamelines-2026-12-18-week15.raw.txt` (02:02:33Z).

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair line | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **LAR -3 (-122)** | LEAN | model | -3.75 (my view -4.5; fair-lines script fair -4.8) | 0.75 pts (script 1.8) | LEAN at -3/-3.5. No PLAY on current info: needs 2.0 pts on both the script and my adjusted fair (i.e. LAR -2 or better). At -4.5 or worse the lean flips to DAL. Price note: -122 is above my break-even (54.9% ex-push vs my 53.7%); the better expression is -3 at -115 or better, or -3.5 at -105. |
| TOTAL | **Under 51.5 (-108)** | LEAN | matchup | 51.0 (my view 50.5; script 50.5) | 0.5 pts (script 1.0; model total is not a reason) | LEAN at 51.5. PLAY only on a named trigger: Stafford downgrade/limited (QB-downgrade rule). Under 50 the lean fades; at 49.5 or lower consider Over. |
| MONEYLINE / SU | LAR -185 | PASS | market | LAR 63.7% (no-vig 63.4%) | 0.3 pts | No ML bet at -185; DAL +167 also PASS. |
| SuperContest | LAR -3.5 | n (fringe) | model | -3.75 vs contest -3.5 | 0.25-0.5 pts | Cover 52.7% raw / 51.3% shrunk. Not a top-5 contest side. |
| Pool | SU **LAR**, confidence **7** of 16 | — | market + model | — | — | Rank 10th of the 15 Sun/Mon games by BKR ML (-185). |

## Game script

Dallas is off its Week 14 bye [Source: DAL dossier "bye played W14"; Rotowire 12/14 Ferguson note] and brings the league's #2 offense by EPA/play (0.130) with the #32 defense (0.127 allowed) — DAL games average 59.4 combined points [Source: data/generated/team-dossiers/2026-w15/DAL.md]. The Rams are the opposite profile: #4 defense (-0.088), #11 offense, 41.6 combined points per game, slow tempo (28.4 s/play, 31.6 min TOP) and run-heavy (44% rush) [Source: LAR dossier; FTN tempo through W12]. The likely script is LAR leaning on Blake Corum against a soft DAL run defense (EPA/att +0.002, aRYOE +0.93) to shorten the game. Stafford makes a few shots against a blitz-heavy DAL front that generates 32% pressure. Dallas has to move it through the air against a two-high LAR shell missing two corners. The Rams scored 10 and 12 in their last two (KC, @SF) [Source: LAR dossier game log]. Expect LAR scoring to bounce back against the worst defense on the slate. Dallas's ceiling is capped by a defense that has held the opponent under 20 only twice all season.

## QB / availability

- **QBs:** Dak Prescott and Matthew Stafford start. Andy-confirmed level: "all others = normal starters" [Source: scratch/w15-qb-confirmations-1218.md, Fri 3:28 PM PT]. Stafford has a right-elbow UCL sprain that may need offseason surgery; he is playing through it and practiced fully [Source: packet news_notes, PFT 12/15 and 12/16]. In the 12/13 loss at SF he went 20/34 for 236 yards, 0 TD and 2 INT [Source: Rotowire 12/14].
- **LAR final Friday report** (therams.com, Stu Jackson, 12/18 1:20 PM): LB Omar Speights OUT, CB Josh Wallace OUT. OLB Myles Garrett (knee) QUESTIONABLE: McVay expects him to play and Garrett says he will play (DNP Wed/Thu, limited Fri for the second straight week). CB Trent McDuffie (ankle) good to go. Also out per the packet: CB Jaylen Watson (IR), WRs Puka Nacua and Davante Adams (IR; Adams not returning this week per PFT 12/16), RT Warren McClendon Jr. (IR, triceps).
- **DAL Friday:** TE Jake Ferguson (knee/ankle) QUESTIONABLE (limited all week). WRs KaVontae Turpin and Jonathan Mingo QUESTIONABLE. G T.J. Bass and DT LT Overton on IR. CeeDee Lamb and Javonte Williams were not on the report [Source: packet availability (ESPN injuries API 12/18 21:33Z); ESPN game page cache].
- **Scenarios:** *If Garrett is inactive*: move ~0.75 pt toward DAL. My view drops to LAR -3.75 and the spread is a toss-up at -3; stay off LAR -3 -122. *If Ferguson is out*: ~0.3 to LAR and a small Under nudge. *If Stafford is limited or a mid-week elbow report surfaces*: Under becomes a PLAY candidate (QB-downgrade trigger) and the side moves toward DAL.

## Market

- **AN open** (Sun 12/13 5:43 PM PT): LAR -6 (-108), total 51.5, ML LAR -265 / DAL +215 [Source: packet market.an_opener]. The AN primer lists total_open 53.5; that conflicts with the openers file (see Ambiguity).
- **Current BKR** (02:07Z): LAR -3 -122 / DAL +3 +105, o/u 51.5 -108/-108, ML -185/+167. 1H LAR -2.5 -108, 1H total 26. Team totals: DAL 23.5 (o -118), LAR 27.5 (o -125).
- **Movement:** 3 full points toward Dallas through 5.5/4/3.5. The ML shortened from -265 to -185 and the total is flat. Elsewhere it is LAR -3.5 -110 at BetOnline (01:49Z) and -3.5 -108 at DK Predictions (reference only). BKR is hanging the key number with a ~12-cent tax.
- **SuperContest:** LAR -3.5 (captured 12/17 23:31Z). That is half a point worse for LAR than BKR, but without the -122 juice.
- **Splits (context only, S13):** spread bettors 51% LAR / money 62% LAR; Over 67% bets / 70% money; ML LAR 87% bets [Source: packet splits, AN 12/17 05:19Z]. Not used.

## Quantitative

- **Power:** LAR SRS +3.55 (#10) vs DAL -2.18 (#19). Pythag .613 vs .497. Prediction markets give LAR a 9.46 median win total and DAL 7.32 [Source: packet power_ratings, prediction_markets].
- **Fair-lines script** (fri2, 02:13Z): model LAR -6.2 (SRS 5.73 / DVOA 6.54 / YPP 6.32, HFA 1.5, LAR adj -1.5 for Nacua/Adams). Fair -4.8 vs DK -3.5; edge vs BKR 1.8. Base total 49.6, fair total 50.5 [Source: reports/intel/w15-model/fair-lines-w15-fri2.json].
- **My adjustments to the model view** (LAR-positive points): CB cluster with Wallace OUT and Watson IR, against DAL's #2 pass offense (-0.6; McDuffie playing limits it). Stafford elbow and three straight sub-200-yard passing games, partly already in the data (-0.5). RT McClendon lost for the season (-0.3). DAL off a bye vs LAR off a road divisional game (-0.3). Net view **LAR -4.5**, which is a +1.5 margin-adj vs BKR -3 and +1.0 vs the contest -3.5. Total view 50.5 (-1.0): LAR ball-control and the Stafford passing slump, partly offset by the thin LAR secondary.
- **FTN** (stale: LAR through W12, DAL through W13): Dak under pressure EPA/DB -0.34 (29% pressure rate). Stafford under pressure -0.49. LAR defense INT-worthy rate 6.5%, DAL 2.3%. DAL pass rush 32.3% pressure / 7.2% sack rate vs LAR 25.0% / 5.1%.
- **Secondary matchups:** DAL offense vs LAR is rated *high* vulnerability (severity 6.49; outside, alpha and slot WR boosts for Lamb and Pickens). LAR offense vs DAL is *medium* (4.05; DaRon Bland IR) [Source: packet secondary_matchups; coach names in those notes ignored].

**Simulator** (`scripts/intel/margin-simulator.mjs`, selftest PASS):

| Run | LAR cover (ex-push) | Push | Under | LAR win |
|---|---|---|---|---|
| BKR -3 / 51.5 baseline | 50.0% | 8.3% | 50.0% | 60.1% |
| BKR -3, margin +1.5, total -1.0 | **54.3%** (shrunk 53.7% vs no-vig 53.0%) | 8.2% | **53.0%** (shrunk 51.5%) | 63.9% |
| Contest -3.5, margin +1.0, total -1.0 | 52.7% (shrunk 51.3%) | 0 | 53.0% | — |
| Model-only reference: -3, margin +3.2 | 59.1% | 8.0% | 53.0% | 68.1% |

## Expert / podcast / article agreement

- **DAL side:** Simon Hunter (Sharp or Square YouTube, small bet DAL "at a plus number", +3.5). This is pending Andy's review, so unapproved context only. Pro Football Talk picks DAL 30-24 straight up. Dave Tuley (VSiN) has DAL +9.5 as a possible teaser leg. All are context_only (S6); none counts.
- **LAR side:** no expert side picks in the packet; the model is the only LAR basis.
- **Total:** Steve Makinen (VSiN) best bet Under 51.5 (flag_only/context_only). PFT's 30-24 implies 54 (Over). Andrew Erickson has Rams team total Over 27.5 (context only). Rich Hribar (Sharp Football) notes Rams home games are 6-1 to the Under. Action Network trends (Dak 1-13 ATS vs NFC West; DAL 14-1 Over off a bye; Under 14-6-1 in 50+ totals when a team posted under 200 pass yards three straight weeks) are context only and are not used.
- **Props intel (game-script context only):** Blake Corum o99.5 rush yards (ESPN, Frank Ammirante) and George Pickens receptions Under (Erickson) both fit a LAR-ground / DAL-contained script.

## Counter-case

- **Spread (DAL +3):** The market has already moved 3 points off LAR and every expert in the packet is on Dallas. The model's season-long ratings overweight a Rams team that has scored 22 points in two games with a hurt QB and no top two receivers. DAL is rested, and LAR is 0-4 SU/ATS when allowing 21+ (AN trend, context only). A DAL backdoor in a 50+ total is live at +3.
- **Total (Over):** DAL games average 59.4 points. DAL's defense is #32, LAR is missing two corners, and DAL is off a bye. Indoor Overs are 61% this season (AN context). The LAR 27.5 team total says the market expects a LAR scoring rebound.
- **ML:** LAR's recent form and McVay-future noise make -185 thin.

## Ambiguity / missing data

- Packet `missing_inputs[]` is empty and `expert_picks_pull` is empty.
- Venue: the LAR dossier identity line says "Melbourne Cricket Ground (dome)", which is a data bug. ESPN, therams.com and the weather file all say SoFi Stadium. The AN primer says roof "outdoor"; SoFi is canopied, so weather is moot either way (materiality none).
- The AN total open is 51.5 (openers file) vs 53.5 (primer).
- The availability feed lists "Aaron Donald DT UNKNOWN" for LAR (known misclassification), ignored.
- FTN is 1-2 weeks stale.
- The Garrett knee status is genuinely open until inactives.

## Pre-kickoff delta checklist

1. **Garrett inactive** (Sun ~11:55 AM PT): drop the LAR lean to a coin flip and stay off -3 -122. If BKR moves to -3.5+, the lean flips to DAL.
2. **Stafford limited / elbow news:** Under to PLAY candidate (QB-downgrade rule); side toward DAL.
3. **BKR LAR -2.5 or better** (or -3 at -110 or better): the price becomes acceptable. It is still a LEAN unless my fair edge reaches 2.0.
4. **BKR -4 or worse:** lean flips to DAL +4.
5. **Ferguson OUT:** small LAR / Under nudge, no status change.
6. **Total 53+:** Under lean strengthens. **49.5 or lower:** re-evaluate toward Over.

## Gate notes

- roster_vet PASS (1.9 h) — no affected players for this pass.
- missing_inputs: none.
- Kickoff not passed.
- `qb_operator_notes` is empty for this game; QB status comes from the operator confirmations file (normal starters).
- Friday designations: the first WebSearch returned a 2019 therams.com page and a Thursday-cached ESPN page. A second (Firecrawl) search found the Rams' 12/18 final report. Dallas's Friday designations come from the packet's ESPN feed (Ferguson 12/18 21:33Z); no separate DAL team-site page was read.
- The packet's `youtube_picks_approved` holds Simon Hunter and Chris Welsh entries. Per the coordinator, those files are pending Andy's review, so they are treated as unapproved context.
- secondary_matchups coach names ignored (rule 7).
- Simulator props/SGP not modeled (sides pass).
