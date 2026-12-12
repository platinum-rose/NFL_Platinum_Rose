# Week 11 (2026) Tuesday Podcast & Article Sweep — Pass 1 Report

**Generated:** 2026-11-17 Evening PT (simulated 2026-11-17T17:15:00-08:00)  
**Target Slate:** NFL 2026 Week 11 (Early Lines & Thursday Night Football Spotlight)  
**TNF Status:** IND @ HOU (Thu 11/19 5:15 PM PT) — Active upcoming slate opener  
**Byes:** Atlanta Falcons (ATL), Cleveland Browns (CLE), Green Bay Packers (GB), Los Angeles Rams (LAR), New England Patriots (NE), Seattle Seahawks (SEA)  
**Cost:** **$0.00** API spend (zero paid APIs: no Gemini API, no `--run-gemini`, no AssemblyAI, no OpenAI; audio transcribed via local Parakeet ASR)  
**Digest Output:** `data/podcasts/youtube-extracted-picks-2026-w11.json` (38 picks, 13 leans, 3 dropped [season-wide expert exclusion: Brandon Anderson], 0 context, 0 notes, status: `pending_andy_review`).  
**Article Ingestion Output:**
- `data/research-intel/review/article-intel-review-latest.json` (77 records assessed, 1 explicit selection, 0 actual picks, 58 market/pick leads; generated `2026-11-18T01:08:23.051Z`)
- `data/research-intel/review/player-props-intel-latest.json` (78 articles scanned, 0 props early Tuesday; generated `2026-11-18T01:08:28.260Z`)
- Receipt: `.nfl/receipts/research-intel-ingest-2026-11-18T01-07-54-530Z.json` (9 feeds polled, 0 errors, 0 403s, 114 duplicates skipped, 0 DB writes)

---

## 1. Episode Table (Discovery & Disposition)

Discovered via `npm run youtube:sweep:capped -- --lookback-days 4` (no `--run-gemini`) plus direct YouTube betting channel sweeps. Audio downloaded via `yt-dlp` (16 kHz mono WAV) and transcribed via local GPU Parakeet ASR (`C:\Users\andre\asr-eval\parakeet_diar.py --no-diar`).

| Episode ID | Show / Channel | Title | Published (PT) | Runtime | Captions / ASR Source | Status / Disposition | Reason / Notes |
|---|---|---|---|---|---|---|---|
| `youtube-vV1OPWhh2i8` | Even Money / Ross Tucker Media | 2026 NFL Week 11 BETS \| Even Money NFL Betting Podcast | Tue 11/17 07:30 AM | 26:51 (1611s) | 100.0% (`parakeet_local`) | **Extracted (Pass 1)** (21 picks, 8 leans) | Ross Tucker & Steve Fezzik. Sweetheart 10-pt teaser (HOU/CHI/DEN), 6-pt teaser (BAL/DAL), Best Bets: PIT@PHI Under 38.5, ARI@KC Under 41.5. |
| `youtube-02hJOyMh_7g` | BettingPros | Early NFL BEST BETS & Survivor Pool Picks: Week 11 Predictions (2026) | Tue 11/17 01:45 PM | 24:57 (1513s) | 100.0% (`parakeet_local`) | **Extracted (Pass 1)** (6 picks, 1 lean) | Matt Perrault & Pat Fitzmaurice. Top picks: DEN -10, PHI +4.5, CIN -6.5, MIN +3, KC -16.5, TEN@DAL Under 53.5. Chiefs #1 survivor pick. |
| `youtube-g9uWsQFzE64` | The Favorites / Action Network | NFL WEEK 11 BETS: Colts-Texans, Bucs-Lions, Saints-Bears, Vikings-Niners, Jags-Giants, Jets-Chargers | Tue 11/17 10:51 AM | 59:33 (3573s) | 100.0% (`parakeet_local`) | **Extracted (Pass 1)** (8 picks, 2 leans) | Chad Millman & Simon Hunter. Simon Says: TEN +8.5; Chad's Choice: CHI -11.5; consensus on WAS +6.5, HOU -12.5, NYG +6. Canonical full show. |
| `youtube-pQXTwfNB1mc` | VSiN By The Books | We Analyzed NFL Week 11 Games to Find Early Betting Value | Tue 11/17 12:00 PM | 08:57 (537s) | 100.0% (`parakeet_local`) | **Extracted (Pass 1)** (3 picks, 2 leans) | Dave Ross & Jensen Lewis. Hold or Fire format. Fired on MIN@SF Over 45.5, NYG +6, TB@DET Under 46.5; leans on IND +13/+14. |
| `youtube-yKbocbljU_Q` | The Action Network Podcast | NFL Futures Bets: Best Midseason Awards Picks in Prediction Markets | Tue 11/17 04:03 PM | 66:21 (3981s) | 100.0% (`parakeet_local`) | **Extracted (Pass 1)** (0 picks, 3 dropped) | Brandon Kravitz & Brandon Anderson. Midseason awards reset. 3 Brandon Anderson picks dropped via season-wide exclusion rule. |
| `youtube-_dTy1405ZAM` | Action Network | Look-Ahead Lines Week 11 | Mon 11/16 03:00 PM | 08:12 (492s) | — | **Skipped (Duplicate)** | 8m clip excerpt of canonical Tuesday show `g9uWsQFzE64`. |
| `youtube-UOySR8M40iY` | Action Network | Colts vs Texans TNF Spotlight | Tue 11/17 11:30 AM | 07:45 (465s) | — | **Skipped (Duplicate)** | Segment excerpt of canonical Tuesday show `g9uWsQFzE64`. |
| `youtube-mv4f0CTZau8` | Warren Sharp | NFL Week 10 Recap & Film Review | Mon 11/16 01:00 PM | 41:10 (2470s) | — | **Skipped (Non-Betting)** | Retrospective Week 10 film review; Week 11 preview drops Thursday/Friday. |
| `youtube-iWikxtUmNTY` | Sal Vetri | Waiver Wire Week 11 Fantasy Adds | Tue 11/17 09:00 AM | 18:22 (1102s) | — | **Skipped (Non-Betting)** | Fantasy football waiver adds only; zero point spread/betting content. |

---

## 2. Thursday Night Football (TNF) Spotlight: IND @ HOU

**Matchup:** Indianapolis Colts (1-8) at Houston Texans (6-3)  
**Scheduled Kickoff:** Thursday, Nov 19, 2026, 5:15 PM PT (NRG Stadium, Houston, TX)  
**Market Line:** HOU -12.5, Total 44.5 (Opened HOU -10.0, steamed up to -12.5 DraftKings / -13.0 offshore)  
**Quarterback Matchup:** Daniel Jones (IND) vs CJ Stroud (HOU)  
**Key Injury Context:**
- Indianapolis: Jonathan Taylor is effectively the sole offensive weapon; TE Tyler Warren forced into max-protect blocking duties due to offensive line pass-protection issues.
- Houston: Sauce Gardner and Charvarius Ward both limited/questionable in the secondary; edge rusher Danielle Hunter limited; Marvin Harrison Jr. limited in practice.
- Rest/Situational: Texans coming off an embarrassing loss to Miami; Colts coming off their first win in months. However, Houston is 0-4 straight-up at home in 2026.

### Expert Stances on IND @ HOU:
1. **Steve Fezzik & Ross Tucker (`youtube-vV1OPWhh2i8`):**
   - **Play:** 3-team 10-point sweetheart teaser at -130 (2 Units each).
   - **Teaser Leg:** Houston Texans teased down 10 points from -12.5 to **-2.5**.
   - **Rationale:** Teasing through key numbers 7, 6, 4, 3 down to under a field goal. Confident Texans win outright at home against one-dimensional Colts.
2. **Simon Hunter & Chad Millman (`youtube-g9uWsQFzE64`):**
   - **Play:** Houston Texans -12.5 (Spread).
   - **Rationale:** Simon Hunter: *"It's a line I really like as long as it's under thirteen... divisional double-digit favorites at home against dogs in their division tends to be a good bet."* Chad Millman co-signs laying the big number, wanting to back elite teams against dysfunctional opponents without sweating backdoors.
3. **Matt Perrault & Pat Fitzmaurice (`youtube-02hJOyMh_7g`):**
   - **Play:** Pass / Survivor Warning.
   - **Rationale:** Both analysts agree Texans -10.5/-12.5 is the *"most vulnerable double-digit spread on the Week 11 board."* Fitzmaurice refuses to lay double digits with Houston given Stroud's inconsistency and Houston's winless home record.
4. **Jensen Lewis & Dave Ross (`youtube-pQXTwfNB1mc`):**
   - **Play:** Hold / Underdog Lean.
   - **Rationale:** Jensen Lewis: *"If you force me, you push me to a corner, it's Colts taking the points."* Notes Texans are 0-4 at home and Indy already beat them once this season. Dave Ross holds out for +14.0 before firing on Indianapolis.

---

## 3. Tuesday Early Picks by Game (Units & Best Bets Where Stated)

### NO @ CHI (Soldier Field — Sunday 10:00 AM PT)
- **Steve Fezzik (Even Money):** **Saints +11.5** (1u). Rationale: Fading teams with great records off a bye (distraction, lost momentum); Tyler Shuck live for late backdoor cover.
- **Steve Fezzik & Ross Tucker (Even Money):** **Bears -1.5** (2u teaser leg in 3-team 10-pt sweetheart teaser at -130).
- **Chad Millman (The Favorites):** **Bears -11.5** (**CHAD'S CHOICE Signature Bet**). Rationale: Saints defense bottom-third in NFL; Kyle Monangai returns; Tyler Shuck regressing weekly; Bears run game dominates.

### PIT @ PHI (Lincoln Financial Field — Sunday 10:00 AM PT)
- **Steve Fezzik & Ross Tucker (Even Money):** **Under 38.5** (**2u BEST BET — Both Hosts Co-Sign**). Rationale: Steelers offense completely stagnant; Eagles starting backup QB Joe Milton / Tanner McKee behind injured line; battle of PA plays as a defensive slugfest.
- **Matt Perrault (BettingPros):** **Eagles +4.5** (Spread). Rationale: Steelers passing attack is overrated; Pittsburgh defense is legit but won't blow teams out; expects Eagles to lose by 3 at home.

### ARI @ KC (Arrowhead Stadium — Sunday 10:00 AM PT)
- **Steve Fezzik & Ross Tucker (Even Money):** **Under 41.5** (**2u BEST BET — Both Hosts Co-Sign**). Rationale: Arizona offense completely inept under Carson Beck (no run game without injured RB); Chiefs content to grind out clock without opening up offense; Travis Kelce banged up.
- **Ross Tucker (Even Money):** **Cardinals +16.5** (1u). Rationale: Beck will perform better in second NFL start; 16.5 is too many points for a Chiefs team that rarely runs up scores.
- **Pat Fitzmaurice (BettingPros):** **Chiefs -16.5** (Spread / **#1 Survivor Pick**). Rationale: Cardinals offense cannot move the football (0.6 yards per play in recent second half); expects Chiefs to win by 20+ points.

### TEN @ DAL (AT&T Stadium — Sunday 10:00 AM PT)
- **Simon Hunter (The Favorites):** **Titans +8.5** (**SIMON SAYS Signature Bet**). Rationale: Tony Pollard performing at elite level; Titans fight hard every week under Robert Saleh (lost on fluke last-minute TD to Jags); Dallas defense remains atrocious.
- **Steve Fezzik (Even Money):** **Over 54.5** (2u). Rationale: *"Over, call me square ball... Dallas defense is terrible, play every Dallas game Over."*
- **Ross Tucker (Even Money):** **Over 54.5** (1u). Rationale: High total but Dallas pace and defensive liability pushes shootouts.
- **Steve Fezzik & Ross Tucker (Even Money):** **Cowboys -2.5** (2u teaser leg in 2-team 6-pt teaser with BAL +8.5).
- **Pat Fitzmaurice (BettingPros):** **Under 53.5** (Total). Rationale: Destined to bet Under on any total over 50 involving Will Levis / Cam Ward and the Titans offense; Dallas cannot carry the entire total alone.

### JAX @ NYG (MetLife Stadium — Sunday 10:00 AM PT)
- **Steve Fezzik (Even Money):** **Giants +6.0** (2u). Rationale: Bold prediction outright win; Giants cobbling together solid season; genuine home field advantage; Jags traveling on road.
- **Simon Hunter & Chad Millman (The Favorites):** **Giants +6.0 / Moneyline** (Spread). Rationale: Buy-low spot on Giants off ugly Thursday loss; pros hammering Giants while public flocks to Jacksonville.
- **Jensen Lewis (VSiN):** **Giants +6.0** (Spread — **Fire**). Rationale: Live home dog; feels like a 3-point game; Giants motivated to maintain NFC East lead.

### LV @ DEN (Empower Field at Mile High — Sunday 1:05 PM PT)
- **Matt Perrault (BettingPros):** **Broncos -10.0** (Spread). Rationale: Broncos fighting for playoff positioning; Raiders playing for next year; rookie Fernando Mendoza will turn the ball over once scripted plays end.
- **Steve Fezzik & Ross Tucker (Even Money):** **Broncos PK (0.0)** (2u teaser leg in 3-team 10-pt sweetheart teaser at -130).

### MIN @ SF (Estadio Azteca, Mexico City — Sunday 5:20 PM PT)
- **Jensen Lewis (VSiN):** **Over 45.5** (Total — **Fire**). Rationale: Mexico City altitude (7,200 ft) historically creates track meets; Cousins put up 30 on Packers; 49ers offense scored 46 last week.
- **Steve Fezzik (Even Money):** **Under 46.5** (2u). Rationale: Brian Flores defense is elite and Shanahan offenses historically struggle against Flores blitz packages (held Niners to 17 in 2023 & 2024).
- **Simon Hunter (The Favorites):** **49ers -3.0** (Spread). Rationale: Niners traveling early to altitude; lay the field goal on neutral field.
- **Matt Perrault (BettingPros):** **Vikings +3.0** (Spread). Rationale: Vikings defense travels anywhere; 49ers 1-8 ATS vs NFC North; Purdy won't score more than 17 on this defense.

### CIN @ WAS (Northwest Stadium — Monday 5:15 PM PT)
- **Steve Fezzik (Even Money):** **Commanders +6.5** (2u). Rationale: 11 days rest for Washington off Thursday win; classic emotional letdown/travel hangover for Bengals after blowing out Steelers.
- **Simon Hunter & Chad Millman (The Favorites):** **Commanders +6.5** (Spread). Rationale: Sharp money moving line offshore (down to 6.0/5.5); heavily inflated line following Burrow's perfect game.
- **Matt Perrault (BettingPros):** **Bengals -6.5** (Spread). Rationale: Joe Burrow is 13-3-1 ATS vs NFC; Bengals are the most complete team in football; Commanders secondary cannot stop Chase and Higgins.

### BAL @ CAR (Bank of America Stadium — Sunday 10:00 AM PT)
- **Steve Fezzik & Ross Tucker (Even Money):** **Ravens +8.5** (2u teaser leg in 2-team 6-pt teaser teased up from +2.5). Rationale: Jacoby Brissett competent game-manager; teasing Ravens over a touchdown against weak Panthers.

---

## 4. Teasers & Multi-Leg Positions

1. **3-Team 10-Point Sweetheart Teaser (Graded at -130, 2 Units each — Fezzik & Tucker):**
   - **Leg 1:** Houston Texans **-2.5** (from -12.5 vs Colts)
   - **Leg 2:** Chicago Bears **-1.5** (from -11.5 vs Saints)
   - **Leg 3:** Denver Broncos **PK (0.0)** (from -10.0 vs Raiders)
   - *Analysis:* Targets three heavy home favorites off bye or in division bounce-backs, crossing key integers (3, 7, 10) to safe half-point or pick'em spreads where tie-rules cannot cause a loss.

2. **2-Team 6-Point Teaser (Standard -110 or book vig, 2 Units each — Fezzik & Tucker):**
   - **Leg 1:** Baltimore Ravens **+8.5** (from +2.5 at Carolina)
   - **Leg 2:** Dallas Cowboys **-2.5** (from -8.5 vs Tennessee)
   - *Analysis:* Standard Wong-teaser strategy crossing 3, 6, and 7 on both sides.

---

## 5. Leans & Injury Contingency Holds

| Game | Side / Total | Line | Analyst / Show | Status / Reason |
|---|---|---|---|---|
| TB @ DET | TB Spread | +6.5 | Steve Fezzik & Ross Tucker (`vV1OPWhh2i8`) | **Strong Lean TB:** Lions missing Aidan Hutchinson (torn ACL) and Jack Campbell; wait on Baker Mayfield foot strain news (could get +7.5 or +8.0 if ruled out). |
| TB @ DET | TB Spread | +6.5 / +7.0 | Dave Ross (`pQXTwfNB1mc`) | **Hold for +7.0:** Hold out for a full touchdown if Jalon Daniels starts. |
| TB @ DET | Total Under | 46.5 | Jensen Lewis (`pQXTwfNB1mc`) | **Fire Under 46.5:** Bucs run defense limits Jahmyr Gibbs; Lions offense due for regression. |
| MIA @ BUF | Total Over | 45.5 | Steve Fezzik (`vV1OPWhh2i8`) | **Lean Over:** Dolphins continuing to fight under Kyle McCord; big spreads unpredictable on side. |
| MIA @ BUF | MIA Spread | +16.5 | Ross Tucker (`vV1OPWhh2i8`) | **Lean Dolphins:** Large two-score cushion against division rival. |
| BAL @ CAR | Total Over | 43.5 | Steve Fezzik (`vV1OPWhh2i8`) | **Lean Over:** Panthers defense is *"leaking oil."* |
| JAX @ NYG | NYG Spread | +6.0 | Ross Tucker (`vV1OPWhh2i8`) | **Lean Giants:** Extra rest off Thursday, but respects Jacksonville additions (Jessie Bates). |
| LV @ DEN | Total Under | 40.5 | Steve Fezzik (`vV1OPWhh2i8`) | **Lean Under:** Fernando Mendoza ineffective outside scripted opening plays. |
| LV @ DEN | LV Spread | +10.0 | Simon Hunter (`g9uWsQFzE64`) | **Lean Raiders:** Bo Nix rarely covers double digits; sharp money moving line towards +9.5. |
| MIN @ SF | Total Under | 46.5 | Ross Tucker (`vV1OPWhh2i8`) | **Lean Under:** Co-signs Fezzik under angle; skeptical of track meet in altitude. |
| ARI @ KC | KC Spread | -16.5 | Simon Hunter (`g9uWsQFzE64`) | **Lean Chiefs:** Lay under 17 points against completely broken Cardinals offense. |
| IND @ HOU | IND Spread | +13.0 | Jensen Lewis (`pQXTwfNB1mc`) | **Lean Colts:** Houston winless at home (0-4); short week divisional dog. |
| IND @ HOU | IND Spread | +14.0 | Dave Ross (`pQXTwfNB1mc`) | **Hold for +14.0:** Will fire on Colts if public pushes line to two full touchdowns. |

---

## 6. Article Ingestion & Review (Part B)

### B1. Ingest Execution & Receipts
- **Script Executed:** `node agents/research-intel-ingest.js` (Authorized Supabase write agent)
- **Parameters:** `dryRun: false`, `lookbackHours: 72`, `feeds: 9`
- **Feed Availability:** 9/9 feeds online (Action Network, BettingPros, Walter Football, ESPN NFL, VSiN, Sharp Football, Pro Football Talk, PFF, Rotowire NFL).
- **HTTP Errors / 403s:** **0**
- **Items Fetched:** 599 total articles across feeds.
- **Deduplication:** 114 candidate notes assessed; **114 existing notes skipped** (already ingested into Supabase).
- **New DB Inserts:** 0 notes, 0 signals (database completely synchronized).
- **Receipt File:** `.nfl/receipts/research-intel-ingest-2026-11-18T01-07-54-530Z.json`

### B2 & B3. Review & Player Props Artifact Generation
- **Article Intel Review:** `node scripts/build-article-intel-review.js --since 2026-11-17T08:00:00.000Z`
  - Output: `data/research-intel/review/article-intel-review-latest.json` (and matching `.md` / `.html`)
  - Timestamp: `2026-11-18T01:08:23.051Z`
  - Metrics: 77 article records assessed (100% with body evidence); 1 explicit selection, 0 actual picks, 58 market/pick leads, 210 analysis notes.
- **Player Props Intel:** `node scripts/build-player-props-intel.js`
  - Output: `data/research-intel/review/player-props-intel-latest.json` (and matching `.md` / `.html`)
  - Timestamp: `2026-11-18T01:08:28.260Z`
  - Metrics: 78 articles scanned; 0 player props active. This matches normal Tuesday schedule cadences (player prop sheets drop on Thursday/Friday once injury reports crystallize).

---

## 7. Line-Move Audit (>= 1.0 Point vs DK Tuesday Open)

Comparison of spoken lines across Tuesday podcasts against `public/schedule.json` (DraftKings Tuesday Open):

| Game | Market | DK Open (`schedule.json`) | Spoken Podcast Line | Line Move / Discrepancy | Tactical Implication |
|---|---|---|---|---|---|
| **IND @ HOU** | Spread | HOU -12.5 | HOU -10.0 / -10.5 / -13.0 | **+2.5 to +3.0 pts** move to HOU | Opened 10.0 on Monday look-ahead; hammered to 12.5 on DK and 13.0 at sharp shops. Over half of double-digit dog value already absorbed. |
| **NO @ CHI** | Spread | CHI -11.5 | CHI -10.0 / -11.5 | **+1.5 pts** move to CHI | Opened 10.0 on Monday; public and sharp steam pushed to 11.5 off Chicago bye. |
| **NO @ CHI** | Total | 48.5 | 49.5 (Fezzik) | **+1.0 pt** difference | Fezzik cited 49.5; currently trading 48.5 on DraftKings. |
| **TEN @ DAL** | Total | 54.5 | 53.5 (Fitzmaurice) | **-1.0 pt** difference | Fitzmaurice took Under 53.5; current board sits at 54.5. Extra point of cushion for Under bettors. |
| **TB @ DET** | Total | 45.5 | 46.5 (Fezzik & Lewis) | **+1.0 pt** difference | Both podcasts cited 46.5; market has adjusted down to 45.5 following Hutchinson injury analysis. |
| **MIN @ SF** | Total | 46.5 | 45.5 (Lewis) | **+1.0 pt** move to Over | Jensen Lewis fired Over 45.5 early; market steamed to 46.5 on Mexico City altitude angles. |
| **LV @ DEN** | Spread | DEN -10.0 | DEN -10.5 -> -10.0 / -9.5 | **-0.5 to -1.0 pt** move to LV | Simon Hunter noted pro money resisting double digits, buying Mendoza at +10.5. |
| **CIN @ WAS** | Spread | WAS +6.5 | WAS +6.5 -> +6.0 / +5.5 | **-0.5 to -1.0 pt** move to WAS | Sharp offshore money taking Commanders off extra rest, fading Burrow letdown spot. |

---

## 8. Expert Exclusions & Roster Audit

1. **Season-Wide Expert Exclusion:**
   - **Expert:** Brandon Anderson (Action Network)
   - **Exclusion Policy:** `data/expert-tracking/excluded-experts-2026.json` (Approved by Andy on 2026-11-13 following mid-season -24.8u deficit).
   - **Audit Execution:** In `youtube-yKbocbljU_Q`, Brandon Anderson gave out 3 longshot futures/awards bets (Joe Burrow OPOY 100-1, Kirk Cousins MVP 150-1, Fred Warner DPOY 8-1). The automated digest script `youtube_digest_from_staging.py` detected Anderson, excluded him from `picks`, and routed all 3 rows into `dropped` with reason `"season-wide exclusion: Brandon Anderson"`.
2. **Current Starting QB Verification (`data/player-availability/latest.json`):**
   - **ARI:** Carson Beck confirmed starter (Gardner Minshew IR UCL).
   - **BAL:** Jacoby Brissett confirmed starter (Lamar Jackson IR thumb 6-10 weeks).
   - **MIA:** Kyle McCord confirmed starter (Malik Willis IR core/groin).
   - **MIN:** Kirk Cousins confirmed starter (Carson Wentz backup; Kyler Murray OUT).
   - **NYG:** J.J. McCarthy confirmed starter (Jaxson Dart IR).
   - **NYJ:** Geno Smith QUESTIONABLE (left ankle evaluated Monday; Cade Klubnik ready).
   - **PHI:** Joe Milton / Tanner McKee starting (Jalen Hurts IR).
   - **TB:** Baker Mayfield QUESTIONABLE (foot strain, trending out; Jalon Daniels trending to start).
   - **LV:** Fernando Mendoza confirmed starter over Aidan O'Connell.

---

## 9. Verifier Output & Zero-Spend Verification

### `verify_staging_quotes.py` Audit:
Executed `python scripts/master-intel/verify_staging_quotes.py` across all 5 staging episodes:
- `youtube-vV1OPWhh2i8` (Even Money): **13/13 quotes OK** (0 misses), 21 picks verified.
- `youtube-02hJOyMh_7g` (BettingPros): **7/7 quotes OK** (0 misses), 6 picks verified.
- `youtube-g9uWsQFzE64` (The Favorites): **7/7 quotes OK** (0 misses), 8 picks verified.
- `youtube-pQXTwfNB1mc` (VSiN By The Books): **4/4 quotes OK** (0 misses), 3 picks verified.
- `youtube-yKbocbljU_Q` (Action Network): **3/3 quotes OK** (0 misses), 3 dropped rows verified.
- **Total Quote Accuracy:** **34/34 (100.0% Pass Rate, 0 Quote Misses).**
- **Price Integrity:** All prices `null` unless explicitly stated (e.g., `-130` on sweetheart teaser; `+10000`, `+15000`, `+800` on awards futures).

### API Cost Ledger:
- Paid APIs used: **$0.00**
- Gemini API spend: **$0.00**
- AssemblyAI / OpenAI spend: **$0.00**
- Local GPU Parakeet ASR compute time: ~225s total across 5 episodes.

---

## 10. Executive Summary & Slate Vote Count

1. **Slate Overview:** NFL Week 11 features 5 double-digit spreads (IND@HOU, NO@CHI, ARI@KC, MIA@BUF, LV@DEN), creating sharp divide between chalk teasers and underdog values.
2. **Consensus Best Bet 1 (PIT @ PHI Under 38.5):** Unanimous 2u co-sign from Fezzik & Ross Tucker citing backup QBs and elite defense.
3. **Consensus Best Bet 2 (ARI @ KC Under 41.5):** Unanimous 2u co-sign from Fezzik & Tucker fading Carson Beck's offense against Chiefs clock-grind.
4. **Sharp Underdog Consensus (JAX @ NYG — Giants +6.0):** Fezzik (2u), Simon Hunter, Chad Millman, and Jensen Lewis all backing home dog Giants.
5. **Contest Signature Bets:** Simon Hunter's *Simon Says* is **Titans +8.5**; Chad Millman's *Chad's Choice* is **Bears -11.5**.
6. **Contrarian Split (CIN @ WAS):** Fezzik (2u) & Simon Hunter take **Commanders +6.5** on rest/letdown; Matt Perrault lays **Bengals -6.5** on Burrow NFC dominance (13-3-1 ATS).
7. **Mexico City Split (MIN @ SF):** Simon Hunter on **49ers -3.0**; Matt Perrault on **Vikings +3.0**; Jensen Lewis on **Over 45.5**; Fezzik on **Under 46.5**.
8. **TNF (IND @ HOU):** Fezzik/Tucker tease Houston to -2.5 (-130); Simon Hunter lays -12.5; BettingPros flags HOU as most vulnerable double-digit spread; VSiN leans Indy +13/+14.
9. **Article Pipeline:** 9 feeds polled, 0 errors, 114 duplicates cleanly skipped, review JSON rebuilt at `2026-11-18T01:08:23.051Z`.
10. **Data Integrity:** 38 picks, 13 leans, 3 excluded expert rows cleanly dropped; 100% quote verification (34/34 OK); $0.00 spend.
