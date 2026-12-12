# Antigravity Week 13 Pass 2 (Thursday) Podcast Sweep + Article Refresh Report

> **Slate**: NFL 2026 Week 13 (14 Active Games; Byes: BAL, IND, LV, NYJ)  
> **Run Timestamp**: Thursday 2026-12-03 14:53–15:21 PT (**Pre-TNF kickoff** — `KC@LAR` kicks off Thu 12/03 17:15 PT)  
> **Digest Mode**: Pre-TNF (`--week 13 --exclude mVe5P5vFac4,G7nfdE2WbTE`, **WITHOUT `--final`** so Claude has all TNF picks before kickoff)  
> **Status**: `pending_andy_review`  
> **Total Paid API Spend**: **$0.00** (100% local Parakeet GPU ASR + free YouTube captions; zero Gemini/AssemblyAI/OpenAI/Anthropic API calls)

---

## 1. QB / Availability Check (`data/player-availability/latest.json`)

Snapshot generated `2026-12-03T22:30:00.896Z` (Thu 14:30 PT). Week 13 teams with starting QB OUT, DOUBTFUL, QUESTIONABLE, or changed since last week:

| Team | Game | QB Status | Details |
|---|---|---|---|
| **ARI** | `PHI@ARI` | **Carson Beck DOUBTFUL** (back); **Kedon Slovis** expected starter | Beck remained absent from Thursday practice; HC Mike LaFleur proceeding as if Kedon Slovis starts over Josh Johnson. Gardner Minshew II on IR. |
| **CIN** | `CIN@CLE` | **Joe Burrow QUESTIONABLE** (ankle) | Listed Questionable (FantasyPros), but was a **full participant** in Thursday practice (ESPN). |
| **CLE** | `CIN@CLE` | **Deshaun Watson IR** (knee); **Shedeur Sanders** named starter | Watson placed on season-ending IR Tuesday; HC Todd Monken confirmed Sanders takes over as starter (Dillon Gabriel QB2). |
| **LAC** | `LAC@TB` | **Justin Herbert QUESTIONABLE** (concussion) | **Full participant** in Thursday practice; HC Jim Harbaugh confirmed DJ Uiagalelei would start if Herbert cannot clear protocol. Trey Lance on IR. |
| **MIA** | `MIA@DEN` | **Malik Willis IR** (groin/core) | Remains on IR; HC Jeff Hafley unsure if Willis will be ready to return after Week 13. (Kyle McCord starting per podcasts.) |
| **NE** | `BUF@NE` | **Drake Maye OUT / QUESTIONABLE** (fibula); **Tommy DeVito** starter | Maye listed OUT (ESPN) / Questionable (FantasyPros); Tommy DeVito started Week 12. |
| **NO** | `GB@NO` | **Tyler Shough OUT** (shoulder); **Spencer Rattler** starter | HC Kellen Moore announced Wed 12/02 Shough is out (uncertain to return this season); Spencer Rattler confirmed starting vs GB. |
| **NYG** | `SF@NYG` | **Jaxson Dart IR**; **Jameis Winston QUESTIONABLE** (hamstring) | Winston was a limited participant Thursday; J.J. McCarthy active on NYG roster. |
| **PHI** | `PHI@ARI` | **Jalen Hurts IR** | Hurts remains on IR; Joe Milton III / Tanner McKee active on PHI roster. |
| **SF** | `SF@NYG` | **Brock Purdy QUESTIONABLE** (ankle); **Mac Jones QUESTIONABLE** (ankle) | Purdy took more reps than Jones early in Thursday practice and *"seems good to go"* for Sunday vs NYG. |

### QB-Assumption Flags on Extracted Picks
1. **`GB@NO` — Matt Perrault (`youtube-hmfuFKSIkKw`, pub Tue 12/01 07:44 PT)**: `GB 1H spread` — rationale states New Orleans *"starts very slowly under Tyler Shough"*. **FLAG**: Recorded prior to Wed 12/02 confirmation that Shough is OUT and **Spencer Rattler** will start.
2. **`SF@NYG` — Stuckey (`youtube-F-RugJfTRgM`, pub Wed 12/02 17:00 PT) & Sharp or Square (`youtube-_3E3tDQYpr0`, pub Thu 12/03 09:29 PT)**: `NYG +6.5` — rationales assume Brock Purdy is 50/50 or uncertain. **FLAG (Monitor)**: Thursday afternoon practice report indicates Purdy *"seems good to go"*.
3. **`CIN@CLE` — All CLE/Under picks (`4UrtOEQ8GbE`, `9HZPyadeNZw`, `BjtczAAJZa0`, `F-RugJfTRgM`, `PYd2E9Emsuw`, `_3E3tDQYpr0`, `f2Yk9I-fL_k`, `nBGuXlGPxqk`)**: Several cite Joe Burrow's ankle injury; note Burrow was a **full participant** Thursday.

---

## 2. Episode Table (Discovered, Extracted, Excluded Duplicates, and Skipped)

Discovery ran via `npm run youtube:sweep:capped -- --lookback-days 4` (no `--run-gemini`) plus direct YouTube RSS checks of all 10 configured channels + VSiN, Lock & Cash, PFF, and Cody Brown. Because YouTube returned `HTTP 429` on direct subtitle downloads for most videos, 14 of 16 staged episodes were transcribed locally via GPU Parakeet TDT 0.6b (`parakeet_local`); 2 used existing `youtube_auto_captions`.

| Video ID | Show / Channel | Title | Published (PT) | Runtime | Source | Status | Picks / Leans |
|---|---|---|---|---|---|---|---|
| `A5OohQYwZSY` | BettingPros (Daily Juice) | 4 BEST BETS for TNF: Rams vs Chiefs & CBB | 12/02 22:27 | 12m (767s) | `parakeet_local` | **Extracted** | 3 NFL picks / 0 leans (CBB skipped) |
| `WPbg5Ccd_gk` | BettingPros | Top NFL Picks for Chiefs vs. Rams: Best Bets & Props (TNF) | 12/02 12:51 | 24m (1472s) | `parakeet_local` | **Extracted** | 6 picks / 2 leans |
| `439s7u8Di9o` | VSiN (Prop Points) | I Analyzed Every Chiefs vs Rams Prop — 7 Props That I LOVE | 12/03 12:30 | 23m (1436s) | `parakeet_local` | **Extracted** | 5 picks / 2 leans |
| `G7nfdE2WbTE` | Action Network | Chiefs vs Rams Picks Tonight! Best Bets & Predictions (TNF) | 12/03 06:45 | 8m (508s) | `parakeet_local` | **Extracted (Excluded from digest)** | 1 pick / 2 leans — standalone clip of `F-RugJfTRgM` TNF segment; excluded via `--exclude` to prevent double-counting |
| `_3E3tDQYpr0` | Sharp or Square | SHARP NFL Week 13 Bets (Thu Show) | 12/03 09:29 | 58m (3496s) | `parakeet_local` | **Extracted** | 15 picks / 2 leans |
| `mVe5P5vFac4` | Sharp or Square | Professional NFL Gamblers Hotline Week 13 | 12/03 13:15 | 8m (498s) | `parakeet_local` | **Extracted (Excluded from digest)** | 12 picks / 2 leans — clipped segment of `_3E3tDQYpr0`; excluded via `--exclude` to prevent double-counting |
| `nBGuXlGPxqk` | The Favorites (Action Network) | FULL NFL WEEK 13 Betting Preview & Picks | 12/03 06:45 | 64m (3856s) | `parakeet_local` | **Extracted** | 13 picks (5 contest) / 12 leans |
| `F-RugJfTRgM` | Action Network | NFL Week 13 Picks & Predictions! Best Bets for EVERY Game | 12/02 17:00 | 88m (5299s) | `parakeet_local` | **Extracted** | 13 picks (6 six-pack) / 15 leans |
| `PYd2E9Emsuw` | BettingPros | 10 BEST BETS for NFL Week 13: Top Picks & Predictions | 12/03 12:13 | 40m (2430s) | `youtube_auto_captions` | **Extracted** | 11 picks / 5 leans |
| `hmfuFKSIkKw` | BettingPros | Early NFL BEST BETS & Survivor Pool Picks: Week 13 | 12/01 07:44 | 22m (1333s) | `parakeet_local` | **Extracted** | 8 picks (2 survivor) / 8 leans |
| `BjtczAAJZa0` | Even Money (Ross Tucker) | 2026 NFL Week 13 PROP BETS & PARLAYS | 12/03 07:12 | 27m (1640s) | `parakeet_local` | **Extracted** | 8 picks / 0 leans |
| `9HZPyadeNZw` | Even Money (Ross Tucker) | 2026 NFL Week 13 BETS! | 12/01 07:14 | 26m (1619s) | `parakeet_local` | **Extracted** | 8 picks / 15 leans |
| `NueaK5xWX9U` | Ross Tucker Football Podcast | 2026 NFL Week 13 PICKS! | 12/01 21:00 | 28m (1689s) | `parakeet_local` | **Extracted** | 14 SU `pickem_pick` / 0 leans |
| `f2Yk9I-fL_k` | VSiN (Beating the Book) | NFL Week 13 Best Bets: Picks, Teasers & Survivor MegaPod | 12/02 14:30 | 59m (3549s) | `parakeet_local` | **Extracted** | 20 picks / 2 leans |
| `4UrtOEQ8GbE` | Lock & Cash Sports | NFL Week 13 Top Picks and Line Analysis for EVERY GAME! | 12/01 10:29 | 65m (3956s) | `parakeet_local` | **Extracted** | 3 picks / 12 leans |
| `ecdBMTnp2Fw` | Warren Sharp (Sharp Football) | NFL Week 13 Preview: Jaguars-Bears, Giants-49ers and More | 12/03 13:37 | 45m (2715s) | `youtube_auto_captions` | **Extracted (0 picks)** | 0 picks / 0 leans (Thu matchup preview; official bets held for Friday show) |
| `Ib0sfqBweHA` | Action Network | NFL Expert Bettors Build A Same Game Parlay For Chiefs vs. Rams | 12/03 12:24 | 20m (1233s) | — | **Skipped** | SGP-only show; core TNF sides/totals/props already covered by 4 TNF episodes |
| `lGzjGBH92xo` | Sharp or Square | NFL WEEK 13 BETS (Tue 12/01) | 12/01 10:45 | 64m (3851s) | — | **Skipped** | Superseded by Thursday 12/03 full episode `_3E3tDQYpr0` |
| `i8xfETlh0nE` / `Ranjg8hmgNc` | Sharp or Square | Early Picks / Betting Spotlight clips (Tue 12/01) | 12/01 | 8–10m | — | **Skipped** | Short clips of Tuesday show; superseded by `_3E3tDQYpr0` |
| `8PvN7b9nHLw` | BettingPros | NFL Week 13 Early Picks & Line Movement (Mon 11/30) | 11/30 13:06 | 54m (3283s) | — | **Skipped** | Early Monday look-ahead; superseded by Tue `hmfuFKSIkKw` and Thu `PYd2E9Emsuw` |
| `RkSmD99v_fE` | VSiN | We Analyzed NFL Week 13 Games to Find Early Betting Value | 12/01 14:00 | 9m (593s) | — | **Skipped** | Short early clip; superseded by Wed 59m MegaPod `f2Yk9I-fL_k` |
| `sHQa527eGGQ` / `Njb5I0FdVso` / `KLgkv4V7hqE` | Sal Vetri / Action Network | Fantasy RB Rankings, Stashes, Fantasy Rankings | 12/01–12/03 | 15–52m | — | **Skipped** | Non-betting fantasy football content |
| `brFbenGMej0` / `5ocHu4G_c1A` / `lY101avt07s` | Ross Tucker | Greg Cosell Preview, Power Rankings, W12 Reaction | 11/30–12/03 | — | — | **Skipped** | Non-betting film/rankings/recap content |
| `RRSPb03nCOk` / `tOmf3DH-Biw` / `fxnGEI8YsHo` | EvanMiya / VSiN / Action Network | CBB / CFB Conference Championships | 12/01–12/03 | — | — | **Skipped** | Non-NFL (CBB/CFB) |

*Direct channel checks confirming 0 Week 13 NFL videos since 11/29*: PFF (`UCI_JF8Qg5nkMAPAAUf_VHeA`), Cody Brown Bets (`UCVWg28a79OMYAnhxxAwH4SQ`), Ed Feng (`UCG-raMW5tCoE9vsm0LppXzA`), TheProsBestBets (`UC97usu7cgbpZeACVScgadcg`). Move the Sticks (`@NFLPodcasts`) returned 404 on handle lookup.

---

## 3. Picks by Game (TNF `KC@LAR` FIRST)

From `data/podcasts/youtube-extracted-picks-2026-w13.json` (**112 active picks**, **75 leans**, **0 dropped**, **15 context** across **13 episodes**).

### `KC@LAR` (Thu 12/03 17:15 PT — **TNF FIRST**) — 24 Picks
- **Sides / Totals / Teasers**:
  - **Matt Perrault** (`A5OohQYwZSY`): `LAR +2` `[-110]`
  - **John Jastremski** (`nBGuXlGPxqk`): `LAR +1.5`
  - **The Favorites (speaker not attributable)** (`nBGuXlGPxqk`): `LAR spread` *(line not stated by speaker)*
  - **Simon Hunter** (`_3E3tDQYpr0`): `KC spread` *(line not stated by speaker; small position)*
  - **Will Hill** (`f2Yk9I-fL_k`): `UNDER 42.5` **[BEST BET]**
  - **Matt Perrault** (`A5OohQYwZSY`): `UNDER 43` `[-110]` `(1.1u)`
  - **BettingPros (both hosts)** (`hmfuFKSIkKw`): `UNDER 43.5` **[BEST BET]**
  - **Ross Tucker** (`9HZPyadeNZw`): `LAR teaser leg` `(2u, paired w/ PIT)`
  - **Stuckey** (`F-RugJfTRgM`): `LAR teaser leg`
  - **Todd Wishnev** (`f2Yk9I-fL_k`): `LAR teaser leg`
  - **VSiN (speaker not attributable)** (`f2Yk9I-fL_k`): `LAR teaser leg` (x2 teasers: paired w/ PIT and SF)
- **Player Props**:
  - **VSiN Prop Points (speaker not attributable)** (`439s7u8Di9o`): `Travis Kelce O47.5 rec yds` `[-110]` **[BEST BET]**; `Kyren Williams O20.5 rec yds` `[-112]`; `Emmett Johnson O21.5 rush yds` `[-113]`; `Matthew Stafford O0.5 INT` `[-114]`; `Tutu Atwell O25 rec yds` `[+347]`
  - **BettingPros (both hosts)** (`WPbg5Ccd_gk`): `Emmett Johnson O15.5 rec yds` `[-115]` **[BEST BET]**; `Kyren Williams O18.5 rec yds`; `Blake Corum U15.5 rec yds`; `Xavier Worthy O18.5 rec yds` `[-115]`; `Matthew Stafford O0.5 INT`; `Rashee Rice O45.5 rec yds`
  - **Matt Perrault** (`A5OohQYwZSY`): `Blake Corum O16.5 rec yds` `[-110]`

### `DET@ATL` (Sun 10:00 PT) — 5 Picks
- **Sharp or Square (both hosts)** (`_3E3tDQYpr0`): `DET -4.5` **[BEST BET]**
- **The Favorites (both hosts)** (`nBGuXlGPxqk`): `DET -4.5` **[BEST BET]**
- **Las Vegas Chris** (`f2Yk9I-fL_k`): `DET -5.5` **[BEST BET]**
- **Steve Fezzik** (`9HZPyadeNZw`, `BjtczAAJZa0`): `ATL +5.5` `(2u Tue; Splash Top 5 Thu)`

### `JAX@CHI` (Sun 10:00 PT) — 9 Picks
- **The Favorites (both hosts)** (`nBGuXlGPxqk`): `CHI -3.5` **[BEST BET]**
- **The Favorites (speaker not attributable)** (`nBGuXlGPxqk`): `CHI -3`
- **Sharp or Square (both hosts)** (`_3E3tDQYpr0`): `CHI -2.5`
- **Ross Tucker** (`9HZPyadeNZw`): `JAX +3.5` `(2u)`
- **Steve Fezzik** (`BjtczAAJZa0`): `JAX +3.5`
- **Will Hill** (`f2Yk9I-fL_k`): `JAX +3` **[BEST BET]**
- **Las Vegas Chris** (`f2Yk9I-fL_k`): `JAX +3` **[BEST BET]**
- **Steve Fezzik** (`9HZPyadeNZw`): `UNDER 47.5` `(1u)`
- **Lock & Cash (speaker not attributable)** (`4UrtOEQ8GbE`): `1H UNDER 24.5`

### `CIN@CLE` (Sun 10:00 PT) — 10 Picks
- **The Favorites (both hosts)** (`nBGuXlGPxqk`): `CLE +8.5` **[BEST BET]**
- **Lock & Cash (speaker not attributable)** (`4UrtOEQ8GbE`): `CLE +8.5`
- **Sharp or Square (both hosts)** (`_3E3tDQYpr0`): `CLE +7.5` **[BEST BET]**
- **Steve Fezzik** (`BjtczAAJZa0`): `CLE +7.5` **[BEST BET]** (and `CLE +7` `1u` on `9HZPyadeNZw`)
- **Action Network (both hosts)** (`F-RugJfTRgM`): `CLE +7` **[BEST BET]**
- **Andrew Erickson** (`PYd2E9Emsuw`): `CLE +7` **[BEST BET]**
- **Matt Perrault** (`hmfuFKSIkKw`): `CIN -7.5` **[BEST BET]**
- **Todd Wishnev** (`f2Yk9I-fL_k`): `UNDER 42.5` **[BEST BET]**
- **VSiN (speaker not attributable)** (`f2Yk9I-fL_k`): `UNDER 42.5` **[BEST BET]**

### `WAS@TEN` (Sun 10:00 PT) — 20 Picks
- **Sides / Totals**:
  - **The Favorites (both hosts)** (`nBGuXlGPxqk`): `TEN +5.5` **[BEST BET]**
  - **Pat Fitzmaurice** (`hmfuFKSIkKw`): `TEN +5.5` **[BEST BET]**
  - **Action Network (both hosts)** (`F-RugJfTRgM`): `TEN +4.5` **[BEST BET]**
  - **Steve Fezzik** (`BjtczAAJZa0`): `TEN +4.5`
  - **Sharp or Square (both hosts)** (`_3E3tDQYpr0`): `TEN +3.5` and `TEN ML`
  - **Doug** (`F-RugJfTRgM`): `TEN ML`; **The Favorites (speaker not attributable)** (`nBGuXlGPxqk`): `TEN ML`
  - **Evan** (`F-RugJfTRgM`): `TEN team total OVER` *(line not stated)*
  - **Andrew Erickson** (`PYd2E9Emsuw`): `WAS -3.5` **[BEST BET]**, `OVER 44.5` **[BEST BET]**, `WAS ML + OVER 37.5` **[BEST BET]**
  - **Gil Alexander** (`f2Yk9I-fL_k`): `WAS -4` **[BEST BET]**
  - **Todd Wishnev** (`f2Yk9I-fL_k`): `OVER 45` **[BEST BET]**
  - **Matt Perrault** (`hmfuFKSIkKw`): `OVER 49`
- **Player Props**:
  - **Seth Woolcock** (transcribed *Seth Wilcox*, `PYd2E9Emsuw`): `Gunnar Helm O19.5 rec yds` `[-114]` `(1.5u)` **[BEST BET]**, `O40 rec yds` `[+390]` `(0.1u)` **[BEST BET]**, `O50 rec yds` `[+680]` `(0.5u)` **[BEST BET]**
  - **Steve Fezzik** (`BjtczAAJZa0`): `Jayden Daniels U44.5 1Q pass yds`, `Cam Ward U37.5 1Q pass yds`

### `GB@NO` (Sun 10:00 PT) — 7 Picks
- **Andrew Erickson** (`PYd2E9Emsuw`): `GB -5.5` **[BEST BET]**
- **Las Vegas Chris** (`f2Yk9I-fL_k`): `GB -6` **[BEST BET]**
- **Sharp or Square (both hosts)** (`_3E3tDQYpr0`): `GB -6`
- **Matt Perrault** (`hmfuFKSIkKw`): `GB 1H spread` *(line not stated; **QB FLAG: Shough -> Rattler**)* **[BEST BET]**
- **Doug** (`F-RugJfTRgM`): `GB 1H spread` *(line not stated)*
- **Stuckey** (`F-RugJfTRgM`): `NO ML`
- **Lock & Cash (speaker not attributable)** (`4UrtOEQ8GbE`): `UNDER 45.5`

### `SF@NYG` (Sun 10:00 PT) — 7 Picks
- **Stuckey** (`F-RugJfTRgM`): `NYG +6.5` **[BEST BET]** *(QB monitor: Purdy)*
- **Sharp or Square (both hosts)** (`_3E3tDQYpr0`): `NYG +6.5` *(QB monitor: Purdy)* and `NYG ML`
- **Steve Fezzik** (`9HZPyadeNZw`): `NYG +6` `(2u)`
- **Gil Alexander** (`f2Yk9I-fL_k`): `SF -6.5` **[BEST BET]**
- **VSiN (speaker not attributable)** (`f2Yk9I-fL_k`): `SF teaser leg`
- **Evan** (`F-RugJfTRgM`): `J.J. McCarthy O13.5 rush yds`

### `LAC@TB` (Sun 10:00 PT) — 2 Picks
- **Sharp or Square (both hosts)** (`_3E3tDQYpr0`): `TB -6.5`
- **Las Vegas Chris** (`f2Yk9I-fL_k`): `TB teaser leg`

### `MIA@DEN` (Sun 13:05 PT) — 3 Picks
- **Stuckey** (`F-RugJfTRgM`): `DEN -16.5` **[BEST BET]**
- **Matt Perrault** (`hmfuFKSIkKw`): `DEN` *(Survivor)*
- **The Favorites (speaker not attributable)** (`nBGuXlGPxqk`): `Jaylen Waddle Anytime TD`

### `PHI@ARI` (Sun 13:05 PT) — 4 Picks
- **Stuckey** (`F-RugJfTRgM`): `ARI +4.5` **[BEST BET]**
- **Simon Hunter** (`_3E3tDQYpr0`): `ARI 2H spread` *(line not stated)* **[BEST BET]**
- **Las Vegas Chris** (`f2Yk9I-fL_k`): `ARI teaser leg`
- **The Favorites (speaker not attributable)** (`nBGuXlGPxqk`): `Joe Milton III O209.5 pass yds`

### `CAR@MIN` (Sun 13:25 PT) — 7 Picks
- **Simon Hunter** (`_3E3tDQYpr0`): `CAR +7.5` **[BEST BET]** and `CAR ML` `[+265]`
- **Evan** (`F-RugJfTRgM`): `CAR +7` **[BEST BET]**
- **Steve Fezzik** (`BjtczAAJZa0`): `MIN -6.5`
- **Todd Wishnev** (`f2Yk9I-fL_k`): `MIN teaser leg`
- **Seth Woolcock** (`PYd2E9Emsuw`): `Chuba Hubbard Anytime TD + O72.5 rush yds SGP` `[+150]` **[BEST BET]**
- **The Favorites (speaker not attributable)** (`nBGuXlGPxqk`): `Chuba Hubbard OVER rush attempts` *(line not stated)*

### `BUF@NE` (Sun 13:25 PT) — 5 Picks
- **BettingPros (both hosts)** (`hmfuFKSIkKw`): `BUF -9.5` **[BEST BET]**
- **Kendra Middleton** (`nBGuXlGPxqk`): `BUF -10.5`
- **Pat Fitzmaurice** (`hmfuFKSIkKw`): `BUF` *(Survivor)*
- **Ross Tucker** (`9HZPyadeNZw`): `NE +9.5` `(1u)`
- **Seth Woolcock** (`PYd2E9Emsuw`): `OVER 43` `[-108]` **[BEST BET]**

### `HOU@PIT` (Sun 17:20 PT) — 8 Picks
- **The Favorites (both hosts)** (`nBGuXlGPxqk`): `HOU -2.5` **[BEST BET]**
- **Simon Hunter** (`_3E3tDQYpr0`): `PIT +2.5`; **Sharp or Square (both hosts)** (`_3E3tDQYpr0`): `PIT ML`
- **Ross Tucker** (`9HZPyadeNZw`): `PIT teaser leg` `(2u)`
- **Stuckey** (`F-RugJfTRgM`): `PIT teaser leg`; **VSiN (speaker not attributable)** (`f2Yk9I-fL_k`): `PIT teaser leg`
- **Todd Wishnev** (`f2Yk9I-fL_k`): `UNDER 39` **[BEST BET]**; **VSiN (speaker not attributable)** (`f2Yk9I-fL_k`): `UNDER` *(line not stated)* **[BEST BET]**

### `DAL@SEA` (Mon 17:15 PT) — 1 Pick
- **Seth Woolcock** (`PYd2E9Emsuw`): `DAL 1H +3.5` **[BEST BET]**

### Context (Pick'em / Parlays — 15 items in `context[]`)
- **Ross Tucker Straight-Up Pick'em** (`NueaK5xWX9U`, 14/14): `KC`, `DET`, `CHI`, `CIN`, `GB`, `SF`, `TB`, `WAS`, `PHI`, `DEN`, `MIN`, `BUF`, `HOU`, `SEA`.
- **Steve Fezzik Weather Under Parlay** (`BjtczAAJZa0`, `+600`): `JAX@CHI U45.5 / WAS@TEN U44.5 / HOU@PIT U38.5`.

---

## 4. Leans by Game (75 Total in `leans[]`)

- **`KC@LAR` (8)**: LAR +2.5 (Lock & Cash, Stuckey, BettingPros both hosts), KC (Kendra Middleton), Under (Doug), Over 42.5 (BettingPros both hosts), Cyrus Allen O12.5 rec yds & Tutu Atwell O7.5 rec yds (VSiN Prop Points).
- **`DET@ATL` (5)**: DET -5.5 (Lock & Cash), DET (Kendra Middleton), ATL +5.5 (Ross Tucker, Stuckey), Over 52.5 (Lock & Cash).
- **`JAX@CHI` (3)**: CHI -3.5 (Lock & Cash), CHI -3 (Doug), JAX +3.5 (Steve Fezzik).
- **`CIN@CLE` (3)**: Under (Doug), CLE ML (Seth Woolcock), CIN -7.5 conditional (Pat Fitzmaurice).
- **`WAS@TEN` (5)**: Under 47.5 (Steve Fezzik), Over 44.5 (Seth Woolcock), Gunnar Helm O2.5 rec (Seth Woolcock), WAS TT Over & WAS -5.5 (Matt Perrault).
- **`GB@NO` (6)**: NO +7 (Lock & Cash, Steve Fezzik, Ross Tucker), NO +6 (Stuckey), Under (Doug), GB (John Jastremski).
- **`SF@NYG` (5)**: NYG +6.5 (Lock & Cash, Evan, Las Vegas Chris), NYG +6 (Ross Tucker), SF (The Favorites).
- **`LAC@TB` (2)**: LAC +7 (Ross Tucker), TB -6.5 (Stuckey).
- **`MIA@DEN` (6)**: Under 35.5 (Steve Fezzik), MIA TT U10.5 (Stuckey), MIA TT U9.5 (The Favorites), MIA +14.5 (Pat Fitzmaurice), MIA +16.5 (Kendra Middleton), DEN -14.5 (Matt Perrault).
- **`PHI@ARI` (3)**: PHI -4.5 (Ross Tucker), Over 38 (Doug), PHI 1H (Chad Millman).
- **`CAR@MIN` (7)**: CAR +7.5 (The Favorites), CAR +7 (Lock & Cash), CAR +6.5 (Steve Fezzik), MIN (The Favorites), Over 42.5 (Lock & Cash), Over 43.5 (Steve Fezzik), Chuba Hubbard rush yds ladder (Seth Woolcock).
- **`BUF@NE` (8)**: NE +10.5 (The Favorites), NE +10 (Stuckey), NE +9.5 (Steve Fezzik, Doug), BUF -9.5 (Lock & Cash), Under 42.5 (Steve Fezzik), Over 43 (Andrew Erickson), James Cook Anytime TD (The Favorites).
- **`HOU@PIT` (5)**: PIT +3 (Lock & Cash), PIT +2.5 (Steve Fezzik, Doug), Over 40.5 (Lock & Cash), Chris Boswell O1.5 FG (Todd Wishnev).
- **`DAL@SEA` (6)**: DAL +7 (Lock & Cash), DAL +6.5 (Steve Fezzik), DAL (Evan Abrams), SEA -6.5 (Chad Millman), SEA (The Favorites), JSN O109.5 rec yds (Doug).
- **Survivor Leans (3)**: MIN, SEA (BettingPros both hosts), GB (Pat Fitzmaurice).

---

## 5. Line-Move Flags ($\ge 1.0$ pt vs `public/schedule.json`)

| Game | Market | Spoken Line | `schedule.json` | Diff | Speaker / Episode |
|---|---|---|---|---|---|
| `WAS@TEN` | total | Over 44.5 / 45 / 49 | 47.5 | **3.0 / 2.5 / 1.5** | Erickson (`PYd2E9Emsuw`), Wishnev (`f2Yk9I-fL_k`), Perrault (`hmfuFKSIkKw`) |
| `WAS@TEN` | spread | WAS -3.5 / -4; TEN +3.5 / +4.5 | WAS -5.5 / TEN +5.5 | **2.0 / 1.5 / 1.0** | Erickson, Sharp or Square, Gil Alexander, Fezzik, Action Network |
| `MIA@DEN` | spread | DEN -16.5 | DEN -14.5 | **2.0** | Stuckey (`F-RugJfTRgM`) |
| `CIN@CLE` | spread | CLE +8.5 | CLE +7.0 | **1.5** | Lock & Cash (`4UrtOEQ8GbE`), The Favorites (`nBGuXlGPxqk`) |
| `GB@NO` | spread | GB -5.5 / -6.0 | GB -7.0 | **1.5 / 1.0** | Erickson (`PYd2E9Emsuw`), Sharp or Square, Las Vegas Chris |
| `HOU@PIT` | total | Under 39.0 | 40.5 | **1.5** | Todd Wishnev (`f2Yk9I-fL_k`) |
| `KC@LAR` | spread / total | LAR +1.5; Under 42.5 | LAR +2.5; 43.5 | **1.0** | John Jastremski (`nBGuXlGPxqk`), Will Hill (`f2Yk9I-fL_k`) |
| `BUF@NE` | spread | BUF -10.5 | BUF -9.5 | **1.0** | Kendra Middleton (`nBGuXlGPxqk`) |
| `CAR@MIN` | spread | CAR +7.5 | CAR +6.5 | **1.0** | Simon Hunter (`_3E3tDQYpr0`) |
| `CIN@CLE` | total | Under 42.5 | 43.5 | **1.0** | Todd Wishnev, VSiN (`f2Yk9I-fL_k`) |
| `DET@ATL` | spread | DET -4.5 | DET -5.5 | **1.0** | Sharp or Square (`_3E3tDQYpr0`), The Favorites (`nBGuXlGPxqk`) |
| `GB@NO` | total | Under 45.5 | 44.5 | **1.0** | Lock & Cash (`4UrtOEQ8GbE`) |
| `JAX@CHI` | spread | CHI -2.5 | CHI -3.5 | **1.0** | Sharp or Square (`_3E3tDQYpr0`) |

---

## 6. Unattributed / Show-Level Speakers & Quote Verifier Output

- **Show-level / unattributed speakers (per Hard Rule 4)**: `Action Network (both hosts)`, `BettingPros (both hosts)`, `Lock & Cash (speaker not attributable)`, `Sharp or Square (both hosts)`, `The Favorites (both hosts)`, `The Favorites (speaker not attributable)`, `VSiN (speaker not attributable)`, `VSiN Prop Points (speaker not attributable)`.
- **Verifier (`verify_staging_quotes.py` across all 16 Week 13 staging files)**:
  - Exit code `0`, **ZERO `quote MISS` lines** across all 16 files.
  - Full log saved to `scratch/parakeet-w13/verifier_output.txt`.
  - Spot-reads confirmed at caption timestamps (`nBGuXlGPxqk @2952s`, `F-RugJfTRgM @5233s`, `_3E3tDQYpr0 @595s`, `f2Yk9I-fL_k @1380s`) and all 22 player props verified against `data/nfl-rosters/roster-map-latest.json` (zero team conflicts).

---

## 7. Part B: Article Refresh & Review Summary

- **B1 (`node agents/research-intel-ingest.js`)**:
  - **Feeds polled**: 9/9 available (`Action Network`, `BettingPros`, `Walter Football`, `ESPN NFL`, `VSiN`, `Sharp Football`, `Pro Football Talk`, `PFF`, `Rotowire NFL`), **0 failures / 0 403s**.
  - **Counts**: `115` candidate notes (`9` newly inserted, `106` existing duplicates skipped), `24` candidate signals (`0` inserted). Receipt: `.nfl/receipts/research-intel-ingest-2026-12-03T22-56-53-463Z.json`.
- **B2 (`node scripts/build-article-intel-review.js --since 2026-11-29T08:00:00.000Z`)**:
  - `generated_at`: `2026-12-03T22:57:02.231Z` (confirmed fresh).
  - Summary: `734` records assessed, `156` explicit analyst selection mentions (`135` unique), `6` actual picks, `28` unresolved pick-oriented records.
  - Notable Week 13 selections: Steve Makinen (VSiN — `CHI -3`, `DET -5.5`, `DAL +6.5`), Sam Farley (Action Network TNF props — `Patrick Mahomes O9.5 rush yds`, `Konata Mumpfield O44.5 rec yds`, `Blake Corum O69.5 rush yds`), Frank Ammirante (Action Network — `Kenneth Walker O62.5 rush yds`).
- **B3 (`node scripts/build-player-props-intel.js`)**:
  - `generated_at`: `2026-12-03T22:57:10.339Z` (confirmed fresh).
  - Summary: `14` player props (`12` Tier 1, `1` parlay card), all currently for `KC@LAR` TNF (Action Network: `Josh Downs O36.5`, `Blake Corum O70.5/O69.5`, `Colby Parkinson O21.5 & Anytime TD`, `Patrick Mahomes O9.5`, `Konata Mumpfield O44.5`; BettingPros: `Noah Gray 2+`, `Emmett Johnson 15+`, `Cyrus Allen 10+`, `Tyler Higbee U3.5`, `Matthew Stafford U1.5`, `Blake Corum Anytime TD`, `Travis Kelce Anytime TD`).

---

## 8. Cost & Guardrails Confirmation

- **API Spend**: **$0.00** (no Gemini API, no `--run-gemini`, no AssemblyAI, no OpenAI, no Anthropic API).
- **Git / Promotion**: Zero git commits, zero promotions, no hand-edits to digest or review JSONs.
- **Supabase**: Only B1 (`research-intel-ingest.js`) wrote to Supabase (9 new notes, deduplicated); zero other Supabase writes.
