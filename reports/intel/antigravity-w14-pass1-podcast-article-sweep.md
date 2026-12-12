# Antigravity Week 14 Pass 1 (Tuesday) Podcast Sweep + Article Refresh Report

> **Slate**: NFL 2026 Week 14 (15 Active Games: **TNF `MIN@NE` Thu 12/10 17:15 PT**, 13 Sunday, MNF `PIT@JAX`; Byes: ARI, DAL)  
> **Run Timestamp**: Wednesday 2026-12-09 07:40–07:58 PT  
> **Digest Mode**: Pass 1 (`--week 14`; no prior W14 digest existed, so no `.bak` required)  
> **Digest Totals**: **66 active picks** (11 with explicit units, 7 Best Bets), **30 leans** (incl. Survivor opinions), **0 dropped**, **16 context** (15 Ross Tucker straight-up `pickem_pick` + 1 `CLE AFC North +700` future), **9 extracted episodes**  
> **Status**: `pending_andy_review`  
> **Total Paid API Spend**: **$0.00** (YouTube auto-captions + local Parakeet GPU ASR; zero Gemini/AssemblyAI/OpenAI/Anthropic API calls)

---

## 1. QB / Availability Check (`data/player-availability/latest.json`)

Cross-checked `data/player-availability/latest.json` (`generated_at: 2026-12-08T23:30:02.306Z`) for all 30 active Week 14 teams (ARI, DAL on bye):

### Week 14 Teams with Starting QB OUT / Doubtful / Questionable / Changed
1. **NE (`MIN@NE`, TNF) — Drake Maye (OUT / QUESTIONABLE, fibula) → Tommy DeVito starts**:
   - Maye remains out with a fractured fibula; DeVito is 2-0 as starter (beat BUF 26-24 in W13). All TNF rationales properly account for DeVito.
2. **ATL (`ATL@CLE`) — Michael Penix Jr. (OUT, shoulder/back) → Andy Dalton starts**:
   - HC Kevin Stefanski ruled Penix out Monday for Week 14; Andy Dalton is in line to start (changed from last week's Penix start).
   - **Flagged rationale**: Ross Tucker (`Wpran4uXRvo`, Wed 04:22 PT) wondered aloud `"Is Andy Dalton again? Is it Penix? Is it Daniel Jones?"` — and ALSO misspoke that `"for the Browns, we know Jacoby Brissett is playing quarterback"` (Shedeur Sanders is CLE's QB; Brissett is BAL's QB).
3. **WAS (`HOU@WAS`) — Jayden Daniels (QUESTIONABLE, left ankle) / Marcus Mariota**:
   - Daniels left W13 vs TEN on the opening drive; Monday MRI came back clean and HC Dan Quinn said Daniels will practice this week.
   - **Flagged picks**: Even Money (`kjaSTAvyMfo`, Tue 07:20 PT) `WAS +8.5 teaser leg` — Fezzik's rationale says `"with Washington clearly having their quarterback Daniels"` (Daniels is still QUESTIONABLE, not confirmed active). Gil Alexander (`gnjNrf-fwFQ`, `WAS +3.5`) and Lock & Cash (`H5wJrEn56oI`, `WAS +8.5 teaser`) explicitly account for Daniels/Mariota uncertainty.
4. **CHI (`CHI@MIA`) — Caleb Williams (QUESTIONABLE, right middle finger mallet sprain)**:
   - Williams said after W13 vs JAX it hasn't been bothersome and he will continue wearing a splint/tape. Monitor practice reports.
5. **LAR (`LAR@SF`) — Matthew Stafford (QUESTIONABLE, right shoulder)**:
   - Did not undergo tests/evaluations after TNF loss to KC, but VSiN (`YnjFzEshkNo`) and Lock & Cash (`H5wJrEn56oI`) flag his shoulder + depleted WR room (Davante Adams unlikely).
6. **MIA (`CHI@MIA`) — Malik Willis (IR, core — designated for return) / Kyle McCord**:
   - HC Jeff Hafley said Monday Willis is designated to return from IR this week but uncertain if ready for W14; McCord started W13. All `CHI -16.5` rationales assume McCord (and note Willis returning wouldn't flip the pick).
7. **NO (`NO@CAR`) — Tyler Shough (OUT, shoulder) → Spencer Rattler starts**:
   - Shough remains out; Rattler started W13 vs GB. All W14 rationales properly assume Rattler.
8. **Ongoing IR / Backup Starters (unchanged from W13)**:
   - **BAL (`TB@BAL`)**: Lamar Jackson (IR, thumb) → **Jacoby Brissett** starts.
   - **CLE (`ATL@CLE`)**: Deshaun Watson (IR, knee) → **Shedeur Sanders** starts. *(Flag: Ross Tucker `Wpran4uXRvo` accidentally said Jacoby Brissett for CLE.)*
   - **PHI (`IND@PHI`)**: Jalen Hurts (IR, blood clots) → **Joe Milton III** starts.
   - **NYG (`NYG@SEA`)**: Jaxson Dart (IR, knee) → **J.J. McCarthy** starts.
   - **PIT (`PIT@JAX`)**: **Mason Rudolph** starts (post-Aaron Rodgers).
   - **IND (`IND@PHI`)**: **Anthony Richardson Sr.** confirmed by HC Shane Steichen Monday as starter for rest of season.
   - **MIN (`MIN@NE`)**: **Kirk Cousins** starts (Kyler Murray active backup; Carson Wentz emergency 3rd QB).

---

## 2. Episode Table (Discovered, Extracted, and Skipped)

Discovery ran via `npm run youtube:sweep:capped -- --lookback-days 4` (no `--run-gemini`) plus direct YouTube RSS / `yt-dlp` checks across all 11 configured channels plus VSiN, VSiN Podcasts, Lock & Cash Sports, ProFootballFocus, Cody Brown Bets, and Move the Sticks for videos published since Sat 12/5 00:00 PT.

| Video ID | Show / Channel | Title | Published (PT) | Runtime | Captions | Source | Status | Picks / Leans |
|---|---|---|---|---|---|---|---|---|
| `w_hYCukeT70` | The Joe Holka Show | [long-term winner just bet $1,800 on one TNF play (Vikings vs. Patriots)](https://www.youtube.com/watch?v=w_hYCukeT70) | 12/08 16:23 | 6m28s (388s) | Yes (auto) | `youtube_auto_captions` | **Extracted** | 1 TNF pick / 0 leans |
| `kjaSTAvyMfo` | Even Money (Ross Tucker) | [2026 NFL Week 14 BETS](https://www.youtube.com/watch?v=kjaSTAvyMfo) | 12/08 07:20 | 28m24s (1704s) | Yes (429) | `parakeet_local` | **Extracted** | 11 picks (11 w/ units, 1 Best Bet) / 5 leans |
| `Wpran4uXRvo` | Ross Tucker Football Pod | [2026 NFL Week 14 PICKS!](https://www.youtube.com/watch?v=Wpran4uXRvo) | 12/09 04:22 | 29m30s (1770s) | Yes (auto) | `youtube_auto_captions` | **Extracted** | 15 `pickem_pick` (context) / 0 leans |
| `tvXAXmJco78` | BettingPros | [Early NFL BEST BETS & Survivor Pool Picks: Week 14 Predictions (2026)](https://www.youtube.com/watch?v=tvXAXmJco78) | 12/08 06:47 | 23m03s (1383s) | Yes (429) | `parakeet_local` | **Extracted** | 4 picks (1 Best Bet) / 4 leans (2 Survivor) |
| `80xTxe9tEzk` | BettingPros | [NFL Week 14 Early Picks & Line Movement Predictions (2026)](https://www.youtube.com/watch?v=80xTxe9tEzk) | 12/07 15:20 | 66m55s (4015s) | Yes (429) | `parakeet_local` | **Extracted** | 17 picks (2 Best Bets) / 7 leans |
| `Fn8l2kBXM0o` | Sharp or Square (Tue) | [NFL WEEK 14 BETS: Vikings-Patriots, Titans-Lions, Rams-49ers, Bears-Dolphins, Chiefs-Bengals](https://www.youtube.com/watch?v=Fn8l2kBXM0o) | 12/08 10:58 | 65m35s (3935s) | Yes (429) | `parakeet_local` | **Extracted** | 13 picks (2 Best Bets) / 5 leans |
| `YnjFzEshkNo` | VSiN | [We Found Value in NFL Week 14. Which Lines Should You Bet NOW?](https://www.youtube.com/watch?v=YnjFzEshkNo) | 12/08 13:00 | 14m01s (841s) | Yes (429) | `parakeet_local` | **Extracted** | 11 game picks + 1 future (context) / 3 leans |
| `gnjNrf-fwFQ` | VSiN Podcasts (Beating The Book) | [Beating The Book: 2026 NFL Week 14 Guessing Lines Show](https://www.youtube.com/watch?v=gnjNrf-fwFQ) | 12/07 10:00 | 102m54s (6174s) | Yes (auto) | `youtube_auto_captions` | **Extracted** | 2 picks / 0 leans |
| `H5wJrEn56oI` | Lock & Cash Sports | [NFL Week 14 Top Picks and Line Analysis for EVERY Game!](https://www.youtube.com/watch?v=H5wJrEn56oI) | 12/08 09:50 | 67m28s (4048s) | Yes (429) | `parakeet_local` | **Extracted** | 7 picks (1 Best Bet) / 6 leans |
| `fACth98HGxQ` | Sharp or Square | [NFL WEEK 14 BETTING SPOTLIGHT: Colts-Eagles, Bears-Dolphins](https://www.youtube.com/watch?v=fACth98HGxQ) | 12/08 13:45 | 10m18s (618s) | Yes | — | **Skipped (Clip)** | Verified verbatim clip of `Fn8l2kBXM0o` `[31:14]–[41:34]` |
| `SlEDxD6eNos` | Action Network | [NFL Week 14 Prediction Markets: Playoff Picks, Futures & Best Trades](https://www.youtube.com/watch?v=SlEDxD6eNos) | 12/08 16:03 | 66m51s (4011s) | Yes | — | **Flagged / Deferred** | Futures-only show co-hosted by excluded expert **Brandon Anderson** + Brandon Kravitz; no W14 game lines (flagged for Pass 2 if Kravitz futures wanted) |
| `bDe7O9wvKm4` / `fxB9hqhm8Zk` / `2XBoI6DBZIM` | PFF NFL Show | Vikings-Patriots (10m), Bills-Packers (17m), Rams-49ers (13m) Previews | 12/08 | 10–17m | — | — | **Skipped (Non-betting)** | Matchup film/PFF-grade previews (no betting card) |
| `MzpRCkp2C4c` / `aAW4B7coK-E` / `f5aYW14dfVA` / `WCZlOpUFCpk` | Warren Sharp / Ross Tucker / The Favorites / Sharp or Square | Week 13 Takeaways / Power Rankings / W13 Recap + MNF DAL@SEA | 12/06–12/08 | — | — | — | **Skipped (W13 Recap)** | Last-week recaps / MNF W13 shows; no W14 betting card (Action Network look-ahead & Warren Sharp W14 Matchups not yet published by Wed 07:40 PT) |
| `ySEstLQX8jA` / `F-3ndvda0jU` / `KH0Qj7UM3hM` / `-WfSy8rkfBY` / `1dwhOR1Fzaw` / `bfzUUSglCaU` / `i6HTDArNnKQ` | Action Network / Sharp or Square / BettingPros | Shorts & <2m clips of full episodes | 12/07–12/09 | 0m43s–1m24s | — | — | **Skipped (Shorts)** | Short promotional clips of extracted full episodes |
| `_Ild-lzeom8` | Sharp or Square | FINAL NFL WEEK 13 Bets | 12/06 08:39 | — | — | — | **Skipped (Excluded)** | Week 13 AND excluded by rule (NEVER Sunday Sharp or Square episodes) |
| `2y7MBMhl2jc` / `iQNMThP19Q4` / `fiF4fonBbnc` / `oGy33nVuQbg` / FFT | Sal Vetri / Action Network / Fantasy Football Today | Week 14 Fantasy Waiver Wire / Stash / Rankings | 12/07–12/09 | — | — | — | **Skipped (Fantasy)** | Non-betting fantasy content |
| `HBu-whoEJUA` / `FZi2jCFoqnE` / `V20AzIPBeec` / `9QSmvxioWKI` / etc. | BettingPros / Action Network / Evan Miyakawa / VSiN | NBA / CBB / NHL / MLB / CFB shows | 12/06–12/08 | — | — | — | **Skipped (Non-NFL)** | Non-NFL sports |

*Note on channels with zero W14 uploads yet*: Action Network (Sean Koerner / look-ahead), The Favorites (Week 14 bets), Warren Sharp (Week 14 Matchups/Best Bets), Cody Brown Bets (no YouTube videos tab), Move the Sticks (no W14 betting episode), Ed Feng, TheProsBestBets.

---

## 3. Active Picks by Game (66 Picks — TNF `MIN@NE` FIRST)

### TNF `MIN@NE` (Thu 12/10 17:15 PT) — 7 Active Picks *(1.0 pt spread move: 5.5 → 4.5)*
- **Ross Tucker** (`kjaSTAvyMfo`): `NE +5.5` **(2u, [BEST BET])** *(line-move flag: sched NE +4.5)*
- **Steve Fezzik** (`kjaSTAvyMfo`): `NE +5.5` **(1u)** *(line-move flag)*
- **Matt Perrault** (`tvXAXmJco78`): `NE +5.5` *(line-move flag)*
- **Lock & Cash (speaker not attributable)** (`H5wJrEn56oI`): `NE +5.5` *(line-move flag)*
- **Joe Holka** (`w_hYCukeT70`): `MIN -5.5` *(line-move flag: sched MIN -4.5)*
- **VSiN (speaker not attributable)** (`YnjFzEshkNo`): `OVER 39.5`
- **Ryan Warmly** (`80xTxe9tEzk`): `UNDER 39.5`

### `HOU@WAS` (Sun 10:00 PT) — 6 Active Picks *(QB flag: Jayden Daniels Q ankle)*
- **Gil Alexander** (`gnjNrf-fwFQ`): `WAS +3.5` *(line-move flag: sched WAS +2.5)*
- **Even Money (both hosts)** (`kjaSTAvyMfo`): `WAS +8.5 teaser leg` **(1u RR)** *(QB flag: Fezzik assumed Daniels playing)*
- **Lock & Cash (speaker not attributable)** (`H5wJrEn56oI`): `WAS +8.5 teaser leg`
- **BettingPros (both hosts)** (`80xTxe9tEzk`): `HOU -3.5` *(line-move flag: sched HOU -2.5)*
- **Simon Hunter** (`Fn8l2kBXM0o`): `HOU -2.5`
- **Andrew Erickson** (`80xTxe9tEzk`): `OVER 44.5`

### `LAC@LV` (Sun 13:05 PT) — 6 Active Picks
- **BettingPros (both hosts)** (`80xTxe9tEzk`): `LV -3.5` **[BEST BET]**
- **Gil Alexander** (`gnjNrf-fwFQ`): `LV -3` `[-120]`
- **Chad Millman** (`Fn8l2kBXM0o`): `LV -3.5`
- **Ross Tucker** (`kjaSTAvyMfo`): `LAC +3.5` **(1u)**
- **Simon Hunter** (`Fn8l2kBXM0o`): `LAC +3.5`
- **Ryan Warmly** (`80xTxe9tEzk`): `UNDER 43.5`

### `LAR@SF` (Sun 13:25 PT) — 6 Active Picks *(QB flag: Stafford Q shoulder)*
- **Sharp or Square (both hosts)** (`Fn8l2kBXM0o`): `SF -3.5` *(Sun night bet; 2.0 pt move vs sched SF -5.5)*; `LAR +6.5` *(Tue current-number/middle play; 1.0 pt move vs sched LAR +5.5)*
- **Ryan Warmly** (`80xTxe9tEzk`): `SF -4` *(1.5 pt move vs sched SF -5.5)*
- **VSiN (speaker not attributable)** (`YnjFzEshkNo`): `SF -6`
- **Jensen Lewis** (`YnjFzEshkNo`): `SF -6`
- **Ross Tucker** (`kjaSTAvyMfo`): `LAR +5.5` **(1u)**

### `BUF@GB` (Sun 17:20 PT) — 6 Active Picks
- **Even Money (both hosts)** (`kjaSTAvyMfo`): `GB +8.5 teaser leg` **(1u RR)**
- **VSiN (speaker not attributable)** (`YnjFzEshkNo`): `GB ML` `[+122]`; `OVER 50`
- **VSiN (both hosts)** (`YnjFzEshkNo`): `GB +2.5`
- **BettingPros (both hosts)** (`80xTxe9tEzk`): `OVER 49.5`
- **Simon Hunter** (`Fn8l2kBXM0o`): `BUF -2.5`

### `DEN@NYJ` (Sun 10:00 PT) — 5 Active Picks
- **Steve Fezzik** (`kjaSTAvyMfo`): `NYJ +3` **(1u)**
- **Sharp or Square (both hosts)** (`Fn8l2kBXM0o`): `NYJ +3`
- **Lock & Cash (speaker not attributable)** (`H5wJrEn56oI`): `NYJ +3`
- **BettingPros (both hosts)** (`80xTxe9tEzk`): `DEN -3.5`
- **Andrew Erickson** (`80xTxe9tEzk`): `UNDER 41.5` *(line-move flag: sched 42.5)*

### `KC@CIN` (Sun 10:00 PT) — 5 Active Picks
- **VSiN (speaker not attributable)** (`YnjFzEshkNo`): `KC -2.5` `[-113]`
- **Jensen Lewis** (`YnjFzEshkNo`): `KC -2.5`
- **Simon Hunter** (`Fn8l2kBXM0o`): `CIN +3`
- **BettingPros (both hosts)** (`tvXAXmJco78`): `UNDER 48.5` *(line-move flag: sched 47.5)*
- **Andrew Erickson** (`80xTxe9tEzk`): `OVER 46.5` *(line-move flag: sched 47.5)*

### `CHI@MIA` (Sun 10:00 PT) — 4 Active Picks *(QB flags: Caleb Williams Q finger; Malik Willis IR-return)*
- **BettingPros (both hosts)** (`80xTxe9tEzk`): `CHI -16.5`
- **Chad Millman** (`Fn8l2kBXM0o`): `CHI -16.5`
- **Lock & Cash (speaker not attributable)** (`H5wJrEn56oI`): `CHI -16.5`
- **VSiN (speaker not attributable)** (`YnjFzEshkNo`): `UNDER 43` `[-108]`

### `IND@PHI` (Sun 10:00 PT) — 4 Active Picks
- **Sharp or Square (both hosts)** (`Fn8l2kBXM0o`): `IND +3` **[BEST BET — Chad's Choice]**
- **Ryan Warmly** (`80xTxe9tEzk`): `PHI -3.5`
- **VSiN (speaker not attributable)** (`YnjFzEshkNo`): `OVER 41.5`
- **Andrew Erickson** (`80xTxe9tEzk`): `OVER 42.5` *(line-move flag: sched 41.5)*

### `TEN@DET` (Sun 10:00 PT) — 4 Active Picks
- **Even Money (both hosts)** (`kjaSTAvyMfo`): `DET -2.5 teaser leg` **(1u RR)**
- **VSiN (speaker not attributable)** (`YnjFzEshkNo`): `TEN +9` `[-113]`
- **Simon Hunter** (`Fn8l2kBXM0o`): `TEN +8.5`
- **Pat Fitzmaurice** (`tvXAXmJco78`): `OVER 54.5`

### `TB@BAL` (Sun 10:00 PT) — 3 Active Picks
- **BettingPros (both hosts)** (`80xTxe9tEzk`): `UNDER 43.5` **[BEST BET]**
- **Even Money (both hosts)** (`kjaSTAvyMfo`): `TB +8.5 teaser leg` **(1u RR)**
- **Lock & Cash (speaker not attributable)** (`H5wJrEn56oI`): `TB +8.5 teaser leg`

### `NYG@SEA` (Sun 13:25 PT) — 3 Active Picks
- **Ross Tucker** (`kjaSTAvyMfo`): `NYG +7` **(1u)**
- **Chad Millman** (`Fn8l2kBXM0o`): `NYG +7.5`
- **Lock & Cash (speaker not attributable)** (`H5wJrEn56oI`): `SEA -1 teaser leg`

### `PIT@JAX` (Mon 17:15 PT) — 3 Active Picks
- **Sharp or Square (both hosts)** (`Fn8l2kBXM0o`): `JAX -6.5` **[BEST BET — Simon Says]**
- **Lock & Cash (speaker not attributable)** (`H5wJrEn56oI`): `JAX -6.5` **[BEST BET]**
- **Ross Tucker** (`kjaSTAvyMfo`): `PIT +6.5` **(1u)**

### `ATL@CLE` (Sun 10:00 PT) — 2 Active Picks *(QB flag: Penix OUT → Andy Dalton)*
- **BettingPros (both hosts)** (`tvXAXmJco78`): `CLE -4` **[BEST BET]**
- **BettingPros (both hosts)** (`80xTxe9tEzk`): `ATL +4`

### `NO@CAR` (Sun 10:00 PT) — 2 Active Picks
- **Andrew Erickson** (`80xTxe9tEzk`): `CAR -6.5` *(line-move flag: sched CAR -5.5)*
- **Ryan Warmly** (`80xTxe9tEzk`): `OVER 45.5`

### Context Items (16 Total — Stored in Digest `context[]`)
- **Future (`YnjFzEshkNo`)**: **VSiN (speaker not attributable)** — `CLE AFC North Division Winner` `[+700]` (`game: null`).
- **Straight-Up Pick'em (`Wpran4uXRvo`, Ross Tucker)**: `MIN` (20-17/19-16), `BAL` (24-19), `CAR` (24-16), `CLE` (23-17; *QB slip: said Brissett instead of Sanders*), `DET` (31-27), `CHI` (34-17), `DEN` (23-20), `PHI` (27-23), `HOU` (24-20), `KC` (27-24), `LV` (23-19), `SEA` (20-19), `SF` (24-21), `BUF` (31-27), `JAX` (23-20).

---

## 4. Leans by Game (30 Total — Incl. Survivor Opinions)

- **TNF `MIN@NE`**: NE +5.5 (Pat Fitzmaurice `tvXAXmJco78`; VSiN both hosts `YnjFzEshkNo`); OVER 39.5 (Andrew Erickson `80xTxe9tEzk`)
- **`ATL@CLE`**: ATL +4.5 (Ross Tucker `kjaSTAvyMfo`; Lock & Cash `H5wJrEn56oI`)
- **`CHI@MIA`**: MIA +16.5 (Even Money both hosts `kjaSTAvyMfo`); **Survivor: CHI** (BettingPros both hosts `tvXAXmJco78`)
- **`NO@CAR`**: NO +5.5 (Ross Tucker `kjaSTAvyMfo`; Simon Hunter `Fn8l2kBXM0o`; Lock & Cash `H5wJrEn56oI`)
- **`TB@BAL`**: TB +2 (BettingPros both hosts `80xTxe9tEzk`)
- **`HOU@WAS`**: HOU -2.5 (Chad Millman `Fn8l2kBXM0o`)
- **`IND@PHI`**: OVER 41.5 (Lock & Cash `H5wJrEn56oI`)
- **`TEN@DET`**: DET spread (Matt Perrault `tvXAXmJco78`); DET -8.5 conditional on Gibbs (Chad Millman `Fn8l2kBXM0o`); OVER 54.5 (Ryan Warmly `80xTxe9tEzk`; Lock & Cash `H5wJrEn56oI`)
- **`KC@CIN`**: OVER 47.5 (Jensen Lewis `YnjFzEshkNo`); KC -1.5 (Ryan Warmly `80xTxe9tEzk`); CIN +2.5 pending Higgins (Chad Millman `Fn8l2kBXM0o`); KC -2.5 pending rain (Lock & Cash `H5wJrEn56oI`)
- **`LAC@LV`**: LV -3.5 (Steve Fezzik `kjaSTAvyMfo`); **Survivor: LV** (BettingPros both hosts `tvXAXmJco78`)
- **`LAR@SF`**: OVER 46.5 (VSiN `YnjFzEshkNo`); UNDER 47.5 (Andrew Erickson `80xTxe9tEzk`)
- **`NYG@SEA`**: NYG +7 (Andrew Erickson `80xTxe9tEzk`); SEA -7 (Simon Hunter `Fn8l2kBXM0o`)
- **`BUF@GB`**: BUF -2.5 pending Rousseau (Lock & Cash `H5wJrEn56oI`)
- **`PIT@JAX`**: UNDER 40.5 (Steve Fezzik `kjaSTAvyMfo`); JAX -3.5 (Andrew Erickson `80xTxe9tEzk` — *moved 3.0 pts to -6.5*)

---

## 5. Line-Move Flags ($\ge 1.0$ pt vs `public/schedule.json`)

| Game | Market | Spoken Line | `schedule.json` | Diff | Speaker / Episode |
|---|---|---|---|---|---|
| `LAR@SF` | spread | `SF -3.5` | `SF -5.5` | **2.0** | Sharp or Square (both hosts) (`Fn8l2kBXM0o`) |
| `LAR@SF` | spread | `SF -4` | `SF -5.5` | **1.5** | Ryan Warmly (`80xTxe9tEzk`) |
| `LAR@SF` | spread | `LAR +6.5` | `LAR +5.5` | **1.0** | Sharp or Square (both hosts) (`Fn8l2kBXM0o`) |
| `MIN@NE` | spread | `NE +5.5` / `MIN -5.5` | `NE +4.5` / `MIN -4.5` | **1.0** | Fezzik & Tucker (`kjaSTAvyMfo`), Perrault (`tvXAXmJco78`), Lock & Cash (`H5wJrEn56oI`), Joe Holka (`w_hYCukeT70`) |
| `HOU@WAS` | spread | `HOU -3.5` / `WAS +3.5` | `HOU -2.5` / `WAS +2.5` | **1.0** | BettingPros both hosts (`80xTxe9tEzk`), Gil Alexander (`gnjNrf-fwFQ`) |
| `NO@CAR` | spread | `CAR -6.5` | `CAR -5.5` | **1.0** | Andrew Erickson (`80xTxe9tEzk`) |
| `DEN@NYJ` | total | `UNDER 41.5` | `42.5` | **1.0** | Andrew Erickson (`80xTxe9tEzk`) |
| `IND@PHI` | total | `OVER 42.5` | `41.5` | **1.0** | Andrew Erickson (`80xTxe9tEzk`) |
| `KC@CIN` | total | `OVER 46.5` / `UNDER 48.5` | `47.5` | **1.0** | Andrew Erickson (`80xTxe9tEzk`), BettingPros both hosts (`tvXAXmJco78`) |

*(Lean line-move note: Andrew Erickson's `JAX -3.5` lean in `80xTxe9tEzk` has moved **3.0 pts** to `JAX -6.5`.)*

---

## 6. Unattributed Speakers, Spot-Reads & Verifier Output

- **Show-level / unattributed speakers (Hard Rule 4)**: `BettingPros (both hosts)`, `Even Money (both hosts)`, `Sharp or Square (both hosts)`, `VSiN (both hosts)`, `VSiN (speaker not attributable)`, `Lock & Cash (speaker not attributable)`.
- **Verifier (`scripts/master-intel/verify_staging_quotes.py` across all 9 W14 staging JSONs)**:
  - Exit code `0`: **82/82 `quote OK`**, **ZERO `quote MISS`** lines.
  - Full log saved to [verifier_output_pass1.txt](file:///E:/dev/projects/NFL_Dashboard/scratch/parakeet-w14/verifier_output_pass1.txt).
  - Spot-reads confirmed at timestamps across episodes (`w_hYCukeT70 @72s`, `kjaSTAvyMfo @941s/974s/1672s`, `tvXAXmJco78 @116s/289s/663s`, `YnjFzEshkNo @0s/88s/578s`, `Fn8l2kBXM0o @854s/1886s/3565s`, `H5wJrEn56oI @587s/1920s/3928s`, `80xTxe9tEzk @633s/2938s/3574s`, `gnjNrf-fwFQ @4611s/5182s`, `Wpran4uXRvo @421s/656s/1719s`).

---

## 7. Part B: Article Refresh & Review Summary

- **B1 (`node agents/research-intel-ingest.js`)**: **9/9 feeds polled**, **0 failures / 0 403s**; `101` candidate notes (**1 new inserted**, `100` duplicates skipped), `19` candidate signals (**1 new inserted**). Receipt: [research-intel-ingest-2026-12-09T15-42-24-310Z.json](file:///E:/dev/projects/NFL_Dashboard/.nfl/receipts/research-intel-ingest-2026-12-09T15-42-24-310Z.json).
- **B2 (`data/research-intel/review/article-intel-review-latest.json`)**: `generated_at: 2026-12-09T15:42:51.592Z` (confirmed fresh). `522` records assessed, `190` explicit analyst selection mentions (`161` unique), `19` actual picks, `36` unresolved pick-oriented records.
  - **Fresh Week 14 article selections by game**:
    - **TNF `MIN@NE`**:
      - **Zachary Cohen (VSiN)**: `Over 39.5`; `Tommy DeVito Over 179.5 Passing Yards` `[-114]`
      - **Walter Football**: `Vikings -4.5`; `Under 39.5`
    - **Futures / Excluded**:
      - **Brandon Anderson (Action Network)** published a 12/09 futures article (`Texans AFC South`, `Packers Miss Playoffs`, `Josh Allen MVP`) — **excluded** per `data/expert-tracking/excluded-experts-2026.json`.
- **B3 (`data/research-intel/review/player-props-intel-latest.json`)**: `generated_at: 2026-12-09T15:43:01.004Z` (confirmed fresh). `1` Week 14 prop (`1` Tier 1, `1` game):
  - **TNF `MIN@NE`**: **Tommy DeVito (NE)** `Over 179.5 Passing Yards` `[-114]` — Zachary Cohen (VSiN, OptaAI projection 190.20 yds).

---

## 8. Cost & Guardrails Confirmation

- **API Spend**: **$0.00** (no Gemini API, no `--run-gemini`, no AssemblyAI, no OpenAI, no Anthropic API; 100% YouTube auto-captions + local Parakeet GPU ASR).
- **Git / Promotion**: Zero git commits, zero promotions, zero hand-edits to digest or review JSONs.
- **Supabase**: Only B1 (`research-intel-ingest.js`) wrote to Supabase (1 new note, 1 new signal, deduplicated); zero other Supabase writes.
