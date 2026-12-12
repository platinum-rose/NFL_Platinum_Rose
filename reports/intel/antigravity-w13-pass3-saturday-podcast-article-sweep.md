# Antigravity Week 13 Pass 3 (Saturday) Podcast Sweep + Article Refresh Report

> **Slate**: NFL 2026 Week 13 (13 Active Games: 12 Sunday + MNF `DAL@SEA`; **TNF `KC 17–10 LAR` FINAL**; Byes: BAL, IND, LV, NYJ)  
> **Run Timestamp**: Saturday 2026-12-05 13:16–13:41 PT  
> **Digest Mode**: Final-TNF (`--week 13 --exclude mVe5P5vFac4,G7nfdE2WbTE --final KC@LAR`); pre-Pass 3 backup saved to `data/podcasts/youtube-extracted-picks-2026-w13.json.bak-20261205-pre-pass3`  
> **Digest Totals**: **157 active picks** (69 NEW Pass 3 + 88 Pass 2 Sunday/MNF), **94 leans** (19 NEW Pass 3), **24 dropped** (all 24 `KC@LAR` TNF picks), **15 context**, **21 episodes** (all 13 Pass 2 + 8 NEW Pass 3)  
> **Status**: `pending_andy_review`  
> **Total Paid API Spend**: **$0.00** (100% local Parakeet GPU ASR; zero Gemini/AssemblyAI/OpenAI/Anthropic API calls)

---

## 1. QB / Injury Availability Check (Purdy, Burrow, Penix First)

Cross-checked `data/player-availability/latest.json` (`2026-12-04T23:30:02Z`) against Saturday 12/5 breaking news (RotoWire / Fantasy4Casts):

### Priority QB Flags
1. **SF (`SF@NYG`) — Brock Purdy (QUESTIONABLE, personal — DID NOT TRAVEL to NY); Mac Jones (QUESTIONABLE, ankle)**:
   - Friday's report (`latest.json`) had Kyle Shanahan saying Purdy would start, **now superseded by Saturday 12/5 news that Purdy did NOT travel to New York**.
   - **ALL `SF@NYG` picks flagged**:
     - *Pass 3*: Gil (`T-8gkNJ0SVM`, Fri 13:30 PT) `SF -5.5` (assumed Purdy starts); Lock & Cash (`Yro3M0t0-bs`, Fri 09:06 PT) `NYG +6.5` (explicitly anticipated Mac Jones start); John Hansen (`eiAdSJD39SA`, Fri 12:30 PT) `George Kittle O51.5 rec yds` (SF QB uncertainty) & `J.J. McCarthy O14.5 rush yds`; Chris Welsh (`z28ZFQKD0ko`, Fri 08:41 PT) `Malik Nabers Anytime TD (+180)` (**Nabers Q, heel**); VSiN (`jR2Y9ddg1xc`, Fri 14:30 PT) `Keelan Black O32 rush yds` (note: NYG RBs **Skattebo OUT**, **Tracy OUT**; `Keelan Black` not in roster map — needs human/roster check).
     - *Pass 2*: Gil Alexander (`f2Yk9I-fL_k`, Wed) `SF -6.5`, VSiN (`f2Yk9I-fL_k`) `SF teaser leg`, Stuckey (`F-RugJfTRgM`, Wed) `NYG +6.5`, Sharp or Square (`_3E3tDQYpr0`, Thu) `NYG +6.5` & `NYG ML`, Fezzik (`9HZPyadeNZw`, Tue) `NYG +6`, Evan (`F-RugJfTRgM`) `J.J. McCarthy O13.5 rush yds`.
2. **CIN (`CIN@CLE`) — Joe Burrow (QUESTIONABLE, ankle — left Friday practice early, limited)**:
   - HC Zac Taylor expects Burrow to play, but leaving Friday practice early introduces re-aggravation risk.
   - **Flagged picks**:
     - *Pass 3*: Warren Sharp via Gil (`T-8gkNJ0SVM`, Fri 13:30 PT) `Joe Burrow U23.5 completions` & Gil `UNDER 42.5` (aligned with Burrow limitation/weather, monitor void risk if inactive); Lock & Cash (`Yro3M0t0-bs`, Fri 09:06 PT) `CLE +8.5` (recorded before Friday practice).
     - *Pass 2 (all pre-Friday)*: Matt Perrault (`hmfuFKSIkKw`, Tue) `CIN -7.5` (**high risk if Burrow limited/out**), plus CLE +7/+7.5/+8.5 & Under 42.5 (`4UrtOEQ8GbE`, `9HZPyadeNZw`, `BjtczAAJZa0`, `F-RugJfTRgM`, `PYd2E9Emsuw`, `_3E3tDQYpr0`, `f2Yk9I-fL_k`, `nBGuXlGPxqk`).
3. **ATL (`DET@ATL`) — Michael Penix Jr. (QUESTIONABLE, back — DNP Friday)**:
   - **Flagged Pass 3 picks**:
     - Andrew Erickson (`z28ZFQKD0ko`, Fri 08:41 PT): `Michael Penix Jr. O31.5 pass attempts (-110)` (**CRITICAL FLAG — DNP Fri**), `Bijan Robinson O29.5 rec yds`, `Drake London Anytime TD (+115)`.
     - Steve Fezzik (`T-8gkNJ0SVM`, Fri 13:30 PT): `DET@ATL OVER 54.5` **[BEST BET]** (monitor Penix status).
     - John Hansen (`eiAdSJD39SA`, Fri 12:30 PT) & VSiN (`jR2Y9ddg1xc`, Fri 14:30 PT): `Bijan Robinson O30.5 / O31.5 rec yds`.
     - *Pass 2*: Fezzik `ATL +5.5` (`9HZPyadeNZw`, `BjtczAAJZa0`) recorded pre-Friday DNP.

### Other Week 13 QB & Skill-Player Availability
- **LAC (`LAC@TB`)**: Justin Herbert **QUESTIONABLE** (concussion) — full practice Friday.
- **ARI (`PHI@ARI`)**: Carson Beck **OUT** (back) -> **Kedon Slovis** starts. (PHI Jalen Hurts on IR.)
- **NE (`BUF@NE`)**: Drake Maye **OUT** (fibula) -> **Tommy DeVito** starts.
- **NO (`GB@NO`)**: Tyler Shough **OUT** (shoulder) -> **Spencer Rattler** starts. (Pass 2 flag: Perrault's `GB 1H` on Tue assumed Shough.)
- **JAX (`JAX@CHI`)**: RB Bhayshul Tuten **OUT**, WR Parker Washington **OUT**, TE Brenton Strange **OUT** (boosts Pass 3 props on `Jakobi Meyers`, `Josh Cameron`).
- **CHI (`JAX@CHI`)**: TE Colston Loveland **OUT** (boosts Pass 3 prop on TE `Sam Roush O23.5 rec yds`).
- **NYG (`SF@NYG`)**: RB Cam Skattebo **OUT**, RB Tyrone Tracy Jr. **OUT**, WR Malik Nabers **QUESTIONABLE** (heel).

---

## 2. Episode Table (Pass 3 New Discoveries, Extracted, and Skipped)

Discovery ran via `npm run youtube:sweep:capped -- --lookback-days 3` (no `--run-gemini`) plus direct YouTube RSS checks across all 10 configured channels + VSiN, Lock & Cash, PFF, and Cody Brown for videos published after Thu 12/3 14:00 PT. **Pass 2 misses**: 0 (all 13 Pass 2 episodes remain intact in staging and digest; `mVe5P5vFac4` & `G7nfdE2WbTE` remain excluded).

| Video ID | Show / Channel | Title | Published (PT) | Runtime | Source | Status | Picks / Leans |
|---|---|---|---|---|---|---|---|
| `Si2U6KRfy2A` | Warren Sharp (Sharp Football) | (42-18, 70%) NFL Week 13 Best Bets & Player Props 2026 | 12/04 04:00 | 45m (2749s) | `parakeet_local` | **Extracted (NEW)** | 6 picks (1 best bet) / 0 leans |
| `T-8gkNJ0SVM` | VSiN (A Numbers Game) | Professional Gambler Steve Fezzik's FAVORITE BET in the NFL This Week | 12/04 13:30 | 39m (2373s) | `parakeet_local` | **Extracted (NEW)** | 10 NFL picks (2 futures, 1 best bet) / 1 lean |
| `z28ZFQKD0ko` | BettingPros | Top 10 NFL Player Props Picks for Week 13 \| Prop Bets & TD Scorers | 12/04 08:41 | 41m (2485s) | `parakeet_local` | **Extracted (NEW)** | 16 picks (2 best bets) / 1 lean |
| `DSdeXeSRsQ4` | BettingPros | NFL Sunday Night Football Bets & Player Props: Texans vs. Steelers | 12/04 12:50 | 18m (1135s) | `parakeet_local` | **Extracted (NEW)** | 5 picks (1 best bet, 1 SGP) / 2 leans |
| `UQdAifJKm2g` | BettingPros | NFL Monday Night Football Bets & Player Props: Cowboys vs. Seahawks | 12/05 05:00 | 17m (1046s) | `parakeet_local` | **Extracted (NEW)** | 6 picks (1 SGP) / 2 leans |
| `eiAdSJD39SA` | VSiN (Prop Points) | I Analyzed Every NFL Week 13 Game — Here's 13 Props That I LOVE | 12/04 12:30 | 18m (1132s) | `parakeet_local` | **Extracted (NEW)** | 13 picks / 2 leans |
| `jR2Y9ddg1xc` | VSiN | I Bet These 5 Ladder Props with MAXIMAL VALUE for NFL Week 13 | 12/04 14:30 | 15m (943s) | `parakeet_local` | **Extracted (NEW)** | 5 ladder props / 6 leans |
| `Yro3M0t0-bs` | Lock & Cash Sports | NFL Week 13 BEST BETS and PREDICTIONS for EVERY Game! | 12/04 09:06 | 28m (1733s) | `parakeet_local` | **Extracted (NEW)** | 8 picks (3 best bets) / 5 leans |
| `yXsFvjHaloQ` | Action Network | NFL Betting Picks LIVE: Best Bets, Player Props & Parlays for Week 13 | 12/05 09:36 | — | — | **Skipped (Upcoming)** | Scheduled Sunday morning livestream (begins in 18h; not yet aired) |
| `jAE2zjlmj28` | BettingPros | Sunday NFL Week 13 Best Bets \| Expert Picks, Predictions & Props | 12/04 09:48 | — | — | **Skipped (Upcoming)** | Scheduled Sunday morning livestream (begins in 19h; not yet aired) |
| `_Ild-lzeom8` | Sharp or Square | FINAL NFL WEEK 13 Bets | 12/04 07:40 | — | — | **Skipped (Excluded)** | Scheduled Sunday morning livestream (begins in 18h) AND excluded by rule (NEVER Sunday Sharp or Square episodes) |
| `wvVDw96Xjt0` / `5DF6ZU_lRdM` | Action Network | SNF Steelers-Texans (6m) & MNF Seahawks-Cowboys (5m) | 12/04–12/05 | 5–6m | — | **Skipped (Clips)** | Short standalone clips of Action Network's full-slate show `F-RugJfTRgM` already extracted in Pass 2 |
| `UZZ_JocpkI4` | Ross Tucker | Steve Fezzik's NFL Week 13 Best Bet ATS | 12/04 07:32 | 23s | — | **Skipped (Short)** | 23s Short clip of `BjtczAAJZa0` already extracted in Pass 2 |
| `b-s_4VfkKQY` / `bQxOQoxLc08` / `rYdAQfMfdx0` / `STysRVCEpPY` | Action Network | TD Challenge (2m) & Shorts | 12/04–12/05 | 1–2m | — | **Skipped (Shorts)** | Short novelty/TD-challenge clips |
| `ypdMj5mYNSY` / `2P-92A6u28E` | Ross Tucker | Greg Cosell Preview Part 2 + TNF Reaction; Nick Wilson Browns | 12/04 | — | — | **Skipped (Non-betting)** | Film breakdown / team news / TNF recap |
| `ekMA_GUOH9o` / `6_SUNVdCCkU` / `oKAyjbh9J-k` / `Hn0zrDnJ5y8` / `uxS4tvz_hNM` / `Rh_2hiMqH1w` | BettingPros / Lock & Cash / Action Network | CFB Championship / NBA / UFC shows | 12/03–12/05 | — | — | **Skipped (Non-NFL)** | Non-NFL sports |
| `BlAJEDnQz9g` / `6q3QQDPHz7E` / `J9ObCDMkm74` / etc. | Fantasy Football Today | Week 13 Fantasy Lineup / Start-Sit | 12/03–12/05 | — | — | **Skipped (Fantasy)** | Non-betting fantasy lineup content |

*Already extracted in Pass 2 (retained in digest)*: `439s7u8Di9o`, `4UrtOEQ8GbE`, `9HZPyadeNZw`, `A5OohQYwZSY`, `BjtczAAJZa0`, `F-RugJfTRgM`, `NueaK5xWX9U`, `PYd2E9Emsuw`, `WPbg5Ccd_gk`, `_3E3tDQYpr0`, `f2Yk9I-fL_k`, `hmfuFKSIkKw`, `nBGuXlGPxqk`.

---

## 3. NEW Pass 3 Picks by Game (69 Active Picks Across 8 New Episodes)

### `DET@ATL` (Sun 10:00 PT) — 7 New Picks
- **Steve Fezzik** (`T-8gkNJ0SVM`): `OVER 54.5` **[BEST BET]** *(QB flag: Penix Q)*
- **Rich Hribar** (`Si2U6KRfy2A`): `Jameson Williams O23.5 longest_reception` `[-120]`
- **Andrew Erickson** (`z28ZFQKD0ko`): `Michael Penix Jr. O31.5 pass attempts` `[-110]` *(CRITICAL QB FLAG: DNP Fri)*; `Bijan Robinson O29.5 rec yds`; `Drake London Anytime TD` `[+115]`
- **John Hansen** (`eiAdSJD39SA`): `Bijan Robinson O30.5 rec yds` `[-114]`
- **VSiN (speaker not attributable)** (`jR2Y9ddg1xc`): `Bijan Robinson O31.5 rec yds` `[-113]` (ladder 32+ to 60+)

### `JAX@CHI` (Sun 10:00 PT) — 9 New Picks
- **Joe Gibbs** (`Si2U6KRfy2A`): `CHI spread` *(line not stated)*
- **Steve Fezzik** (`T-8gkNJ0SVM`): `UNDER 49.5`
- **Lock & Cash (speaker not attributable)** (`Yro3M0t0-bs`): `1H UNDER` *(line not stated)*
- **Warren Sharp** (`T-8gkNJ0SVM`): `Trevor Lawrence 1+ INT` `[-156]`
- **John Hansen** (`eiAdSJD39SA`): `Jakobi Meyers Anytime TD` `[+225]`; `Sam Roush O23.5 rec yds` `[-109]`; `Rome Odunze O52.5 rec yds`
- **Chris Welsh** (`z28ZFQKD0ko`): `Josh Cameron O3.5 receptions` `[+110]`; `Josh Cameron First TD` `[+1600]`

### `CIN@CLE` (Sun 10:00 PT) — 3 New Picks
- **Lock & Cash (speaker not attributable)** (`Yro3M0t0-bs`): `CLE +8.5`
- **Gil** (`T-8gkNJ0SVM`): `UNDER 42.5`
- **Warren Sharp** (`T-8gkNJ0SVM`): `Joe Burrow U23.5 completions` *(QB flag: Burrow Q ankle)*

### `WAS@TEN` (Sun 10:00 PT) — 6 New Picks
- **Gil** (`T-8gkNJ0SVM`): `WAS -4`
- **Warren Sharp** (`T-8gkNJ0SVM`): `Tony Pollard O17.5 rush attempts`
- **John Hansen** (`eiAdSJD39SA`): `Stefon Diggs Anytime TD` `[+185]`
- **Andrew Erickson** (`z28ZFQKD0ko`): `Treylon Burks O22.5 rec yds` `[-114]`; `Jayden Daniels First TD` `[+1800]`
- **Chris Welsh** (`z28ZFQKD0ko`): `Carnell Tate O51.5 rec yds`

### `GB@NO` (Sun 10:00 PT) — 5 New Picks
- **Lock & Cash (speaker not attributable)** (`Yro3M0t0-bs`): `NO +6.5` **[BEST BET]**; `UNDER 45.5`
- **Rich Hribar** (`Si2U6KRfy2A`): `Christian Watson O26.5 longest_reception` `[-114]`
- **Chris Welsh** (`z28ZFQKD0ko`): `Travis Etienne O10.5 rec yds` *(roster-check flag: `NOT_FOUND` under GB/NO — verify player/team!)*; `Josh Jacobs U15.5 rush attempts`

### `SF@NYG` (Sun 10:00 PT) — 6 New Picks *(ALL FLAGGED FOR PURDY DID-NOT-TRAVEL)*
- **Gil** (`T-8gkNJ0SVM`): `SF -5.5`
- **Lock & Cash (speaker not attributable)** (`Yro3M0t0-bs`): `NYG +6.5`
- **John Hansen** (`eiAdSJD39SA`): `J.J. McCarthy O14.5 rush yds` `[-110]`; `George Kittle O51.5 rec yds` `[-110]`
- **Chris Welsh** (`z28ZFQKD0ko`): `Malik Nabers Anytime TD` `[+180]` *(Nabers Q, heel)*
- **VSiN (speaker not attributable)** (`jR2Y9ddg1xc`): `Keelan Black O32 rush yds` `[-114]` *(roster-check flag: `NOT_FOUND`)*

### `LAC@TB` (Sun 10:00 PT) — 1 New Pick
- **John Hansen** (`eiAdSJD39SA`): `Bucky Irving O90.5 rush yds` `[-115]`

### `MIA@DEN` (Sun 13:05 PT) — 6 New Picks
- **Lock & Cash (speaker not attributable)** (`Yro3M0t0-bs`): `DEN -16.5` **[BEST BET]**
- **John Hansen** (`eiAdSJD39SA`): `Jaylen Waddle O37.5 rec yds` `[-114]`; `Caleb Douglas O38.5 rec yds` `[-109]`
- **VSiN (speaker not attributable)** (`jR2Y9ddg1xc`): `Ollie Gordon O13.5 rec yds`; `Jonah Coleman O76.5 rush yds` `[-114]` (ladder 77+ to 100+)
- **Chris Welsh** (`z28ZFQKD0ko`): `Greg Dulcich Anytime TD` `[+700]`

### `PHI@ARI` (Sun 13:05 PT) — 1 New Pick
- **John Hansen** (`eiAdSJD39SA`): `Tyler Allgeier O63.5 rush yds` `[-114]`

### `CAR@MIN` (Sun 13:25 PT) — 3 New Picks
- **Lock & Cash (speaker not attributable)** (`Yro3M0t0-bs`): `CAR +7` **[BEST BET]**
- **John Hansen** (`eiAdSJD39SA`): `Jordan Mason O52.5 rush yds` `[-120]`
- **Andrew Erickson** (`z28ZFQKD0ko`): `Darren Waller U2.5 receptions` `[-150]`

### `BUF@NE` (Sun 13:25 PT) — 3 New Picks
- **Rich Hribar** (`Si2U6KRfy2A`): `Rhamondre Stevenson O2.5 receptions` `[-150]`
- **John Hansen** (`eiAdSJD39SA`): `DJ Moore O52.5 rec yds` `[-115]`
- **VSiN (speaker not attributable)** (`jR2Y9ddg1xc`): `Hunter Henry O24.5 rec yds` `[-114]` (ladder 25+ to 60+)

### `HOU@PIT` (Sun 17:20 PT) — 10 New Picks
- **Joe Gibbs** (`Si2U6KRfy2A`): `HOU spread` *(line not stated)*
- **Lock & Cash (speaker not attributable)** (`Yro3M0t0-bs`): `PIT +8.5 teaser leg`
- **Andrew Erickson** (`z28ZFQKD0ko`): `David Montgomery U44.5 rush yds` `[-114]` **[BEST BET]**; `Woody Marks Anytime TD` `[+350]`
- **Chris Welsh** (`z28ZFQKD0ko`, `DSdeXeSRsQ4`): `C.J. Stroud O32.5 pass attempts` **[BEST BET]**; `Pat Freiermuth O14.5 rec yds`
- **Scott Bogman** (`DSdeXeSRsQ4`): `Tank Dell O34.5 rec yds`; `DK Metcalf Anytime TD` `[+390]`
- **BettingPros (both hosts)** (`DSdeXeSRsQ4`): 3-leg SGP (`Stroud O32.5 Pass Att + Tank Dell O34.5 Rec Yds + Jaylen Warren O15.5 Rec Yds`)

### `DAL@SEA` (Mon 17:15 PT) — 7 New Picks
- **Warren Sharp** (`Si2U6KRfy2A`): `Jaxon Smith-Njigba O30.5 longest_reception` **[BEST BET]**
- **BettingPros (both hosts)** (`UQdAifJKm2g`): `OVER 51.5`; 3-leg SGP `[+425]` (`Kupp O23.5 Rec Yds + Darnold O0.5 INT + Prescott O1.5 Pass TDs`)
- **Scott Bogman** (`UQdAifJKm2g`): `Dak Prescott O1.5 pass TDs` `[-107]`; `Zach Charbonnet O68.5 rush yds` `[-114]`
- **Chris Welsh** (`UQdAifJKm2g`): `Cooper Kupp O23.5 rec yds`; `Sam Darnold O0.5 INT` `[-137]`

### Futures (in `youtube-T-8gkNJ0SVM.json`, `game: null`)
- **Gil** (`T-8gkNJ0SVM`): `SF Super Bowl Winner` `[+400]`; `SF over CIN Super Bowl Exact` `[+2000]`

---

## 4. NEW Pass 3 Leans by Game (19 Total)

- **`DET@ATL`**: OVER 54.5 (Lock & Cash, `Yro3M0t0-bs`)
- **`JAX@CHI`**: CHI -2.5 (-110 conditional, Lock & Cash, `Yro3M0t0-bs`); Josh Cameron Anytime TD (John Hansen, `eiAdSJD39SA`)
- **`CIN@CLE`**: Samaje Perine OVER usage (Warren Sharp via Fezzik, `T-8gkNJ0SVM`); Harold Fannin Jr. OVER rec yds (VSiN, `jR2Y9ddg1xc`, pending concussion protocol)
- **`WAS@TEN`**: Stefon Diggs O4.5 rec (John Hansen, `eiAdSJD39SA`); Gunnar Helm O19.5 rec yds (VSiN, `jR2Y9ddg1xc`); Chig Okonkwo Anytime TD (Andrew Erickson, `z28ZFQKD0ko`)
- **`LAC@TB`**: LAC +6.5 (Lock & Cash, `Yro3M0t0-bs`)
- **`CAR@MIN`**: Jordan Mason O54.5 rush yds (VSiN, `jR2Y9ddg1xc`)
- **`BUF@NE`**: BUF -9 (Lock & Cash, `Yro3M0t0-bs`)
- **`HOU@PIT`**: HOU -1.5 & UNDER 38.5 (BettingPros both hosts, `DSdeXeSRsQ4`); Woody Marks O12.5 rec yds & David Montgomery O9.5 rec yds (VSiN, `jR2Y9ddg1xc`)
- **`DAL@SEA`**: DAL ML (Scott Bogman, `UQdAifJKm2g`); DAL +6.5 (Chris Welsh, `UQdAifJKm2g`; Lock & Cash, `Yro3M0t0-bs`); Zach Charbonnet O68.5 rush yds (VSiN, `jR2Y9ddg1xc`)

---

## 5. Line-Move Flags ($\ge 1.0$ pt vs Saturday DK `dk-lines-2026-12-05-1225.json`)

| Game | Market | Spoken Line | Sat DK Line | Diff | Pass / Speaker / Episode |
|---|---|---|---|---|---|
| `WAS@TEN` | total | Over 49 / 45 / 44.5 | **42.5** | **6.5 / 2.5 / 2.0** | [P2] Perrault (`hmfuFKSIkKw`), Wishnev (`f2Yk9I-fL_k`), Erickson (`PYd2E9Emsuw`) |
| `JAX@CHI` | total | Under 49.5 / 47.5 | **43.5** | **6.0 / 4.0** | **[P3]** Fezzik (`T-8gkNJ0SVM`), [P2] Fezzik (`9HZPyadeNZw`) |
| `HOU@PIT` | total | Under 39.0 | **36.5** | **2.5** | [P2] Wishnev (`f2Yk9I-fL_k`) |
| `CIN@CLE` | total | Under 42.5 | **40.5** | **2.0** | **[P3]** Gil (`T-8gkNJ0SVM`), [P2] Wishnev & VSiN (`f2Yk9I-fL_k`) |
| `DET@ATL` | spread | DET -4.5 / -5.5; ATL +5.5 | **DET -6.5** | **2.0 / 1.0** | [P2] Sharp or Square, The Favorites, LV Chris, Fezzik |
| `WAS@TEN` | spread | TEN +5.5 / +4.5 | **TEN +3.5** | **2.0 / 1.0** | [P2] Fitzmaurice, The Favorites, Fezzik, Action Network |
| `GB@NO` | total / spread | Under 45.5; NO +6.5 | **43.5 / NO +5.5** | **2.0 / 1.0** | **[P3]** Lock & Cash (`Yro3M0t0-bs`), [P2] Lock & Cash (`4UrtOEQ8GbE`) |
| `BUF@NE` | spread / total | BUF -10.5 / -9.5; NE +9.5; O43 | **BUF -8.5 / 44.5** | **2.0 / 1.5 / 1.0** | [P2] Kendra, BettingPros, Tucker, Woolcock |
| `CIN@CLE` | spread | CLE +8.5 | **CLE +7.0** | **1.5** | **[P3]** Lock & Cash (`Yro3M0t0-bs`), [P2] Lock & Cash & The Favorites |
| `DET@ATL` | total | Over 54.5 | **53.5** | **1.0** | **[P3]** Fezzik (`T-8gkNJ0SVM`) |
| `SF@NYG` | spread | SF -5.5 | **SF -6.5** | **1.0** | **[P3]** Gil (`T-8gkNJ0SVM`) |
| `HOU@PIT` | spread | PIT +2.5 / HOU -2.5 | **HOU -1.5** | **1.0** | [P2] Simon Hunter, The Favorites |
| `PHI@ARI` | spread | ARI +4.5 | **ARI +3.5** | **1.0** | [P2] Stuckey (`F-RugJfTRgM`) |

---

## 6. Unattributed Speakers, Roster-Gate Notes & Verifier Output

- **Pass 3 unattributed / show-level speakers (Hard Rule 4)**: `BettingPros (both hosts)`, `Lock & Cash (speaker not attributable)`, `VSiN (speaker not attributable)`.
- **Roster-gate flags (`NOT_FOUND` in `roster-map-latest.json`)**: `Tank Dell` (`DSdeXeSRsQ4`), `Ollie Gordon` (`jR2Y9ddg1xc`), `Keelan Black` (`jR2Y9ddg1xc`, `SF@NYG`), `Travis Etienne` (`z28ZFQKD0ko`, tagged `GB@NO` — likely JAX/NO mismatch or roster-map naming; flag for Claude's roster gate).
- **Verifier (`verify_staging_quotes.py` across all 8 NEW Pass 3 files)**:
  - Exit code `0`, **ZERO `quote MISS`** lines (`Si2U6KRfy2A`: 6/6, `T-8gkNJ0SVM`: 11/11, `z28ZFQKD0ko`: 16/16, `DSdeXeSRsQ4`: 5/5, `UQdAifJKm2g`: 6/6, `eiAdSJD39SA`: 15/15, `jR2Y9ddg1xc`: 5/5, `Yro3M0t0-bs`: 13/13 -> **77/77 `quote OK`**).
  - Full log: `scratch/parakeet-w13/verifier_output_pass3.txt`.
  - Spot-reads confirmed at timestamps (`Si2U6KRfy2A @2708s`, `T-8gkNJ0SVM @442s`, `Yro3M0t0-bs @855s`, `UQdAifJKm2g @900s`).

---

## 7. Part B: Article Refresh & Review Summary (Sunday / MNF Only)

- **B1 (`node agents/research-intel-ingest.js`)**: 9/9 feeds polled, 0 failures/403s; `99` candidate notes (`1` newly inserted, `98` duplicates skipped), `30` candidate signals (`0` inserted). Receipt: `.nfl/receipts/research-intel-ingest-2026-12-05T21-17-11-507Z.json`.
- **B2 (`article-intel-review-latest.json`)**: `generated_at: 2026-12-05T21:17:46.448Z` (confirmed fresh). `943` records assessed, `195` explicit analyst selection mentions (`166` unique), `6` actual picks, `44` unresolved pick-oriented records.
  - **Fresh Fri/Sat Sunday/MNF analyst selections**:
    - **VSiN — Matt Youmans**: `Patriots +8.5` (`BUF@NE`), 6-pt teaser `TB PK / DET -0.5` (`LAC@TB`, `DET@ATL`).
    - **VSiN — Zachary Cohen**: `Over 42.5`, `Joe Milton O1.5 pass TDs` (`PHI@ARI`), `Kyle Pitts O3.5 rec` (`DET@ATL`).
    - **VSiN — Adam Burke**: `Longest Rush Over 17.5 Yards`.
    - **Sharp Football — Josh Shepardson**: `Packers -5.5` (`GB@NO`), `Bears -3` (`JAX@CHI`), `Jahmyr Gibbs O20.5 longest rush` (`DET@ATL`), `Jordan Love O258.5 pass yds` (`GB@NO`), `Greg Dulcich O22.5 rec yds` (`MIA@DEN`).
    - **BettingPros — Andrew Erickson (Primer)**: `Bears -3` (`JAX@CHI`), `Browns +7` (`CIN@CLE`), `Commanders -3.5` (`WAS@TEN`), `Panthers +7` (`CAR@MIN`), `Travis Hunter O1.5 rec`, `Over 46.5`, `Over 43.5`, `Over 51.5`.
    - **Action Network — Ian Undery**: `49ers spread` combo (`SF@NYG`).
- **B3 (`player-props-intel-latest.json`)**: `generated_at: 2026-12-05T21:18:00.080Z` (confirmed fresh). `3` Sunday props (`2` Tier 1, `3` games): `GB@NO` Jordan Love O258.5, `MIA@DEN` Greg Dulcich O22.5, `DET@ATL` Jahmyr Gibbs O20.5 (all Josh Shepardson, Sharp Football).

---

## 8. Cost & Guardrails Confirmation

- **API Spend**: **$0.00** (no Gemini API, no `--run-gemini`, no AssemblyAI, no OpenAI, no Anthropic API).
- **Git / Promotion**: Zero git commits, zero promotions, no hand-edits to digest or review JSONs.
- **Supabase**: Only B1 (`research-intel-ingest.js`) wrote to Supabase (1 new note, deduplicated); zero other Supabase writes.
