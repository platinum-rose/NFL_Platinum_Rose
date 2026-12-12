# Week 10 card (2026)

**HOLD. Skeleton only; nothing proposed, placed or logged.** Built Tue 11/10 ~5:45 PM PT by Claude Team 2 from the W9 matchup post-mortem, the W10 fair lines and Tuesday's news.
Log AI picks at proposal time with `python reports/bets/season-recap/scripts/ai_record.py add --week 10 ...` (-> `data/official-picks/ai-proposals/2026-w10.json`).

## Rules for Week 10 (read before every ticket)

Rules version **2026-W10-r2** (11/13: P1, P2, P3, P6 added from `reports/analysis/midseason-2026/midseason-postmortem.md`). Tag tickets and AI proposals with it.

| Rule | What it says | Status |
|---|---|---|
| **R9-1** | Cash tickets max **6 legs**. 7+ legs are promo/bonus only. | New (replaces C1, accepted 11/10) |
| **C2** | One read on at most **2-3 cash tickets**. | Active |
| **C3** | Prefer rushing-lane legs; receiving props at the **lowest rung**. | Active (broken 3x in W9; compliant tickets netted more) |
| **C4** | No totals or same-team stacks on a **shaky-QB game** before inactives. | Active. **W10 shaky-QB games: MIN@GB (Cousins named starter Fri 11/13), SEA@LV (Mendoza debut; Lock Q), LAR@ARI (Beck debut), MIA@IND (McCord), LAC@BAL (Brissett debut; Herbert Q), WAS@NYG (McCarthy Q).** |
| **C5** | Skip master round robins. | Active |
| **P1** | Same-game side+total 2-teamers only when the fair line backs **both** legs (edge ≥ 1.5 pts each). First-TD and 2+TD three-packs are promo-only. | **New, approved 11/13** (mid-season post-mortem) |
| **P2** | No cash long-shot prop parlays (5+ legs) at **BetOnline**. BEO is for bonus/reload-funded plays and straight bets where its price is best. | **New, approved 11/13** |
| **P3** | **Correlation cap:** at most **2 tickets per slate** may share a player-stat leg or a game total. Run `python scripts/cards/check_overlap.py --week 10` before buying. | **New, approved 11/13** |
| **P6** | Anytime-TD legs only when priced **under +350**. First TD, 2+ TD, ATD at +350 or longer, and podcast ATD long shots are promo-only. | **New, approved 11/13** |
| Standing | Leg floor **-350** (promo tickets exempt). No wagers, ledger edits, Supabase writes or TheOddsAPI calls without Andy's per-action OK. Andy pastes every slip. | Standing |

## QB picture (news-checked Tue 11/10; details in `2026-w10-slate-qb-notes.md`)

Four of the five handoff QB situations changed on deadline day:
- **MIN**: Cousins acquired from LV Tue; **O'Connell not committing (Wed)**. Else Wentz (now an ankle injury, benched in W9) or Brosmer. Murray expected out.
- **BAL**: **Brissett** (from ARI) expected to start MNF, not Fagnano.
- **ARI**: Minshew to IR; rookie **Carson Beck** expected to start.
- **LV**: rookie **Fernando Mendoza** starts (Cousins traded). **MIA**: **Kyle McCord** starts (Willis IR).
- Unchanged but designated: NYG McCarthy Q (hip, full Tue), SEA Lock Q (oblique), KC Mahomes (elbow) practicing in full Wed, LAC Herbert Q (finger, "should be good to go").

## Slate, market and fair lines (home line / total)

Fair lines: `reports/intel/w10-model/w10-fair-lines-summary.md` (DK Tuesday open, plus BEO 1:10 PM PT). Re-run 11/10 6:30 PM PT on the W9 FTN capture (BUF/MIN missing MNF); re-run 11/11 ~12:50 PM PT for Watson (CLE); re-run 11/11 ~6:30 PM PT on the full W9 FTN capture (MNF in; only MIN@GB, BUF@NYJ and LAR/LAC moved, by 0.1-0.4). Intel = EPA model in the W9 matchup post-mortem (no QB changes).

| Kick (PT) | Game | DK Tue open | BEO 1:10 PM | Fair (vs BEO) | Intel | Lean from numbers | C4? |
|---|---|---|---|---|---|---|---|
| Thu 5:15 PM | WAS@NYG | NYG -2.5 / 41.5 | -2.5 / 41 | NYG -2.3 | NYG -0.9 | none on side | yes (McCarthy Q) |
| Sun 6:30 AM | NE@DET | DET -2.5 / 51.5 | -3 / 51 | DET -2.2 | DET -0.8 | NE +3 small | no |
| Sun 10:00 | KC@ATL | ATL +3.5 / 45.5 | +3 / 45 | ATL +4.5 | ATL +3.9 | KC 1.5 (Mahomes full Wed) | no |
| Sun 10:00 | HOU@CLE | CLE +4.5 / 39.5 | +5 / 40 | CLE +4.7 | CLE +3.9 | none on side | no (Watson back) |
| Sun 10:00 | MIN@GB | GB -5.5 / 40.5 | -3.5 / 42 | GB -3.7 | GB -2.2 | none at BEO (was MIN at -5.5) | yes |
| Sun 10:00 | JAX@TEN | TEN +10.5 / 46.5 | +10.5 / 46.5 | TEN +13.1 | TEN +13.5 | **JAX** (both models) | no |
| Sun 10:00 | MIA@IND | IND -2.5 / 40.5 | -3.5 / 38 | IND -2.9 | IND -0.4 | none after the move | yes |
| Sun 10:00 | CAR@NO | NO -1.5 / 48.5 | PK / 49 | NO +1.8 | NO +3.4 | **CAR** (both models) | no |
| Sun 10:00 | BUF@NYJ | NYJ +8.5 / 50.5 | +8 / 51 | NYJ +8.4 | NYJ +9.4 | none on side | no |
| Sun 1:05 | SEA@LV | LV +3.5 / 43.5 | +6.5 / 40.5 | LV +7.4 | LV +5.2 | SEA ~1 left after the move | yes |
| Sun 1:05 | LAR@ARI | ARI +9.5 / 40.5 | +10 / 38.5 | ARI +10.1 | ARI +5.1 | none (intel pre-Beck) | yes |
| Sun 1:25 | SF@DAL | DAL +4.5 / 55.5 | +4 / 55.5 | DAL +6.5 | DAL +6.1 | **SF** (both models) | no |
| SNF 5:20 | PIT@CIN | CIN -3.5 / 48.5 | -3.5 / 49.5 | CIN -3.8 | CIN -3.0 | none on side | no |
| MNF 5:15 | LAC@BAL | BAL -5.5 / 38.5 | -5 / 38.5 | BAL -6.8 | BAL -2.5 | **models disagree**: skip the side | yes |

Totals: don't use the fair-total Overs in C4 games (the totals model doesn't see the QB changes; W9 total bias -1.4, five games under 35).

## Leads from the matchup intel (verify against injuries and price before any leg)

Sources: `reports/analysis/season/claude/out/week-09-matchup-intel.json`, `reports/analysis/week9-postmortem/w09-matchup-notes.json`.

| # | Game | Lead | Evidence | Tuesday check |
|---|---|---|---|---|
| L1 | SF@DAL | **SF side + SF yardage** | SF #2 pass O / #3 run O vs DAL #32 pass D / #32 run D; fair DAL +6.5 vs +4 | Purdy fine. Rushing split: McCaffrey 18-68 + Kaelon Black 11-70 in W9 (lowest rungs). Evans + Deebo Q, Aiyuk out: target share narrows to Kittle/Cooks. Total 55.5 already high. SF ST worst in league. |
| L2 | HOU@CLE | **HOU pass rush / sacks** | HOU sack rate #2 vs CLE protection #31 (10.6%); Watson sacked at 10.4% in his 8 starts (Sanders 12%) | **Watson named the starter (Wed)**, back from a concussion; still the best sack spot of the week. CLE run game F in W9 (Judkins 15-43): fade CLE rushing. Montgomery Q (Woody Marks is the HOU lead back anyway). |
| L3 | CAR@NO | **CAR side + Hubbard rushing lane** | CAR run #13 vs NO run D #31; fair NO +1.8 vs PK; intel NO +3.4 | Hubbard 22-81 / 16-79 last two (lead back). NO Etienne IR. The market already moved NO -1.5 -> PK. |
| L4 | MIN@GB | **Under / fade both run games** | MIN #1 pass rush vs GB #10 protection; MIN run #30 into GB D #12; GB run #31; Jacobs OUT | **C4: wait for MIN starter.** Total moved 40.5 -> 42 at BEO on the Cousins news; Under 42 is better than the open if it holds. |
| L5 | LAC@BAL | **Under** | LAC #32 offense, worst protection; BAL with backup QB | **C4.** Brissett (not Fagnano) and Herbert Q. Total 38.5 already low. Henry is the BAL lane: Andy's fantasy exposure. |
| L6 | MIA@IND | **Taylor rushing lane; IND pass rush** | IND run #5 vs MIA run D #28; MIA protection #29 | Taylor's share is slipping (18 / 8 / 13 carries; McGowan 11/5/6). Use the lowest rung. McCord debut = C4 for totals; total already 38. |
| L7 | PIT@CIN | **PIT rushing lane; CIN passing; fade CIN rushing** | PIT run #1 vs CIN run D #18; CIN pass #1 vs PIT pass D #13; CIN run #17 into PIT run D #1 | PIT off a bye (14 days). Warren 18-101 / 17-143 in W7-W8 (Dowdle splits). |
| L8 | BUF@NYJ | **BUF passing; Cook rushing** | BUF pass #4 vs NYJ pass D #30; BUF explosives #1 | Cook 31-107 in W9. Garrett Wilson Q. Andy has Allen / Wilson / Hall in fantasy. |
| L9 | JAX@TEN | **JAX side**; fade TEN rushing | JAX pass #3 vs TEN pass D #28; TEN run #19 into JAX run D #3; fair TEN +13 vs +10.5 | No JAX QB issue. JAX backs split (Tuten / Rodriguez / Abdullah): no clean rushing lane. |
| L10 | NE@DET | Long plays both ways | Both offenses top-4 explosive; both defenses bottom-7 allowed | Stevenson D, Brown + Henderson Q. Total 51 already prices it; fair total 49.8. |
| L11 | KC@ATL | KC explosives; KC run game #2 | KC explosives #5 vs ATL allowed #29 | Mahomes practicing in full (Wed); Worthy Q. Recheck Friday. |
| L12 | SEA@LV / LAR@ARI | Fade LV rushing and ARI rushing | LV run #28 into SEA run D #6; ARI run #14 into LAR run D #2 | Both start rookie QBs; the SEA side moved 3 points already. Puka DOUBTFUL for LAR. |

**Rushing lanes (C3):** CAR Hubbard, IND Taylor (lowest rung), SF backs (split), PIT Warren, BUF Cook.
**Rushing fades:** MIN and GB, ARI, LV, TEN, CLE, CIN.

## Andy's fantasy exposure (Yahoo; last sync 11/04, re-sync before Sunday)
- On bye: Bucky Irving (starting in 3 leagues), Caleb Williams, Odunze, Swift, Trotter, Devin Bush.
- Derrick Henry: now with **Brissett** at QB (MNF vs LAC). Josh Allen / Garrett Wilson (Q) / Breece Hall in BUF@NYJ. Deebo (Q) and Dak in SF@DAL.

## Sections to fill
### TNF WAS @ NYG (Thu 11/12 5:15 PM PT)
Prep: `reports/bets/2026-w10-tnf-prep-packet.md`. Build plan waits for Thursday's prop captures and the ~3:45 PM PT inactives.

**Already placed (Andy, Wed 11/11):** FDP Same Game Combo $5 cash at 4.8x: Skattebo ATD / McCarthy O0.5 pass TD / Daniels O0.5 pass TD / Okonkwo O2.5 rec (bankroll-exempt). Paper: the DK Predictions 4-pick (White ATD / Likely ATD / Skattebo 40+ rush / Okonkwo 4+ rec, 25x boosted) that couldn't be placed.
That FDP ticket is the "both offenses move the ball" read; under **C2** it can appear on at most 1-2 more cash tickets.

**Wednesday read (Claude, 11/11 ~1 PM PT; proposals only, prices Thursday):**
- **Side:** no edge. Fair NYG -2.3 vs -2.5. Podcasts tease WAS to +8.5 (Fezzik, Tucker); Sharp or Square bought NYG -1.5 early; one Tier-3 article lean on WAS ML +118 (Cohen). No side ticket.
- **Total:** C4 until McCarthy is confirmed active. Fair 43.2 vs 41 (Over), but podcasts lean Under, rain is forecast and the totals model ran high in W9. No total before inactives; even after, it's a pass unless the price moves.
- **Candidate legs (C3: rushing lanes, defensive tackles and the lowest receiving rungs; leg floor -350):**
  | Leg | Evidence | Gate |
  |---|---|---|
  | Sonny Styles (WAS) 8+ T+A | 13 / 13 / 8 / 13 the last four | price |
  | Arvell Reese (NYG) 7+ T+A | 7+ in 6 of 8; 12 tackles + 3 sacks in W9 | price |
  | Skattebo 40+ rush yds (low rung) | 40+ in 5 of 6; "full go" | active; overlaps Andy's FDP Skattebo read |
  | Nabers receptions, lowest rung (4+/5+) | 5+ in 6 of 8 | McCarthy active |
  | McCarthy sacked 2+ | 13% sack rate; 1 / 3 / 5 sacked; NYG protection #30 | McCarthy active; price |
- **Article lean (Tier 3, unverified):** McCarthy Under 210.5 pass yds (-113, Cohen). His starts: 243 / 252 / 127. Not adopted.
- **Promo (exempt from R9-1, C2-C5):** if a DK/FD boost is available Thursday, the 4-pick from the paper ticket is the template.
Thursday: run the prop captures (`runbkrprops.cmd`, `runbolprops.cmd`, `rundkprops.cmd`), price these legs, then build at most 2 cash tickets (max 6 legs) + promo.

**Wed night update (Claude, 11/11 ~9:50 PM PT; fair prices before the prop captures):**
- **Final injury report (Wed, game statuses set):** McCarthy, Skattebo, Nabers and Abdul Carter have **no designation** (all full Wed). NYG LB Malik Harrison Q (groin). WAS: C Lucas Patrick and TE Yankoff OUT; Burks DNP Wed (ESPN lists him out). WAS DTs Payne, Kinlaw and Jean-Baptiste on IR.
- **C4:** by the TNF packet's own test (McCarthy full on Wednesday = normal-QB game), C4 no longer binds for WAS@NYG. Andy's call; tickets are still built after the ~3:45 PM PT inactives.
- **Market:** BOL 11/11 8:10 PM PT NYG -2 / 41 (ML -135 / +115), down from -2.5. The BOL pregate and DKP captures so far have only game props and TD scorers, so player props need Thursday's captures.
- **Fair prices (W1-9 game logs, shrunk toward the mean; buy only at or better than the "buy at" price):**
  | Leg | Log | Est. hit | Fair | Buy at | Note |
  |---|---|---|---|---|---|
  | Styles 8+ T+A | 4,3,5,8,13,13,8,13 (8+ in each of his last 5) | ~75% | -300 | -250 or better | Every-down role since W4; 13 vs NYG in W5 |
  | Reese 7+ T+A | 5,7,13,9,9,6,7,12 (6 of 8) | ~72% | -257 | -210 or better | Harrison Q helps; McFadden (10, 9) shares |
  | Skattebo 40+ rush | 81,36,60,58,59,124 (5 of 6) | ~68% | -213 | -175 or better | First game back from the hamstring; Singletary had 21 carries in W9 |
  | Nabers 4+ rec | 6,1,5,6,11,12,7,5 (7 of 8) | ~78% | -355 | -300 or better | At the -350 floor; use receptions, not yards (W9 screen: receiving-yards Overs -30.6u) |
  | McCarthy sacked 2+ | 1,3,5 in his starts; NYG allowed 2+ in 8 of 8 | ~68% | -213 | -175 or better | WAS made 2+ in 6 of 8 but lost three DTs to IR |
- **Post-mortem check on these markets:** tackles+assists legs 59.6% placed (n 57) and 16 of 20 unplaced AI legs. The weak "sacks" category (31.6%, n 38) is individual pass-rusher sacks; QB sacks-taken paper legs went 3 of 4, so it doesn't count against the McCarthy leg.
- **Draft structure (prices Thursday):** Cash A = Styles 8+ / Reese 7+ / Skattebo 40+ / McCarthy sacked 2+ (4 legs, est. ~25% before correlation, so it needs about +300 or better). Cash B = Styles 8+ / Reese 7+ / Nabers 4+ rec, only if A misses its price or a book offers a better combo. Promo = the paper DKP 4-pick template (Pick6 or an FDP boost; DKP limit resets Saturday).

**Thu 11:50 AM PT pricing (Claude; proposals only, nothing placed or logged):**
- Prices seen: BOL 11:34 AM capture (main lines only) and BKR read via Claude in Chrome (`data/research-intel/source-evidence/2026-11-12-bkr-tnf-props-chrome.raw.txt`; `runbkrprops.cmd` broke on BKR's new site layout). No book in our captures posts tackles, sacks, or the low rungs (Skattebo 40+, Nabers 4+). Claude in Chrome is blocked on DK Sportsbook. Those legs need Pick6 / FDP prices from Andy.
- Game: BKR NYG -1 / 41 (ML -123 / +108); BOL NYG -2 / 41.
  | Leg | Best price seen | Log (W1-9) | Est. hit | Fair | Verdict |
  |---|---|---|---|---|---|
  | Daniels U37.5 rush yds | BKR -112 (BOL -115) | 31,69,103,10,23,16 (under 4 of 6, last 3 all under) | ~60% | -150 | **Value** |
  | Skattebo O56.5 rush yds | BOL -115 (BKR O60.5 -113) | 81,36,60,58,59,124 (over 56.5 in 5 of 6; over 60.5 in 2 of 6) | ~56% | -127 | Small value at 56.5 only; pass at 60.5 |
  | Nabers O5.5 rec | BOL -130 | 6,1,5,6,11,12,7,5 (6+ in 5 of 8) | ~58% | -138 | Small value |
  | Okonkwo O3.5 rec | BKR/BOL -130 | 2,2,4,7,2,6 (4+ in 3 of 6) | ~52% | -108 | Pass (also on the FDP ticket at O2.5) |
  | Diggs U4.5 rec | BOL -175 | 4,5,4,5,6,3,3 | ~57% | -133 | Pass |
- Rung legs, buy only at or better than: Styles 8+ T+A -250, Reese 7+ T+A -210, Skattebo 40+ rush -175, Nabers 4+ rec -300, McCarthy sacked 2+ -175.
- **Proposed Cash 1 (BOL, 3 legs):** Daniels U37.5 rush / Skattebo O56.5 rush / Nabers O5.5 rec. Est. ~20% (fair about +410) vs about +520 as a straight parlay. NYG pair = same-team stack, allowed now that C4 no longer applies. Post-mortem flag: BOL cash tickets went 0 for 112 and 3-leg tickets 0 for 16.
- **Proposed Cash 2 (FDP or wherever the rungs are posted, 4 legs):** Styles 8+ / Reese 7+ / Skattebo 40+ / McCarthy sacked 2+, only if each leg meets its buy-at price. Est. ~25%, so it needs about +300 or better.
- **Promo (Pick6 / FDP boost, exempt):** Styles 8+ / Reese 7+ / Nabers 4+ / Skattebo 40+ / Daniels U rush.
- C2: Skattebo is on the FDP ticket (ATD), Cash 1 and Cash 2 (3 cash tickets = the cap). Recheck everything after the ~3:45 PM inactives.

**Thu 1:30 PM PT repricing with full ladders (Claude; proposals only, nothing placed or logged):**
Sources: BOL Prop Shop `data/generated/props/bol-ladders-2026-11-12_1238.json` (Skattebo from the 12:28 run: his markets were suspended at 12:38), DKP feed `draftkings-predictions-feed-2026-11-12-was-at-nyg.json` (1:16 PM; reference only, DKP weekly limit until Sat), BKR via Chrome, BOL game-page props (11:34 AM). No book posts "McCarthy sacked": that leg is dropped.
| Leg | BOL Prop Shop | DKP | BKR / BOL main | Est. hit | Fair | Verdict |
|---|---|---|---|---|---|---|
| Styles 8+ T+A | **-209** | -233 | — | ~75% | -300 | **Value** (BOL) |
| Styles 9+ T+A | -127 | -138 | — | ~50% | +100 | Pass |
| Reese 7+ T+A | no rung | -300 | — | ~72% | -257 | Pass |
| Reese 8+ T+A | -173 | -170 | — | ~60% | -150 | Pass |
| Luvu 7+ T+A | — | -233 | — | ~68% | -213 | Pass (thin) |
| Skattebo 40/41+ rush | -400 (41+) | -426 | — | ~68% | -213 | Pass (below -350 floor) |
| Skattebo 50/51+ rush | -209 (51+) | -212 | O56.5 -115 BOL / O60.5 -113 BKR | ~62% (50+) | -163 | Pass |
| Nabers 5+ rec | -295 | — | — | ~72% | -257 | Pass |
| Nabers 6+ rec | -127 | O5.5 -122 | O5.5 -130 BOL | ~58% | -138 | Small value |
| Daniels U rush | (ladder: 38+ -124) | U38.5 -117 | **U37.5 -112 BKR** / -115 BOL | ~60% | -150 | **Value** |
**Proposals:** (1) BKR single Daniels U37.5 rush -112. (2) BOL Prop Shop 2-leg: Styles 8+ T+A + Nabers 6+ rec (~+164 straight; est. 43.5%, fair +130). (3) Promo (Pick6/FDP, exempt): Styles 8+ / Daniels U rush / Nabers 6+. Recheck after the ~3:45 PM inactives.
**Weather (checked 1:35 PM PT; NWS hourly via SI/Covers/DK Network, 11/12):** rain all afternoon (96% at 6 PM ET, locally heavy), 74% light-to-moderate showers at the 8:15 PM ET kickoff, 52 F falling to 49 F, NE wind 11-13 mph with gusts 23-25 mph. Soaked field. Read: run-heavy script and more tackles for LBs (helps Styles 8+), hurts deep passing and long kicks, mild Under lean on the total (the fair-total Over 43.2 is off). **Drop Nabers 6+ receptions** (it was marginal before the rain). Revised: (1) BKR Daniels U37.5 rush -112; (2) BOL Prop Shop Styles 8+ T+A -209 (single, or the promo); (3) promo: Styles 8+ / Daniels U rush.

### Sunday early (NE@DET 6:30 AM + 10:00 AM games)
### Sunday late (1:05 / 1:25 PM)
### SNF PIT @ CIN
### MNF LAC @ BAL
### SuperContest five (needs `data/supercontest/week-10-lines.json`)
### Promo / bonus (7+ legs allowed here only)
