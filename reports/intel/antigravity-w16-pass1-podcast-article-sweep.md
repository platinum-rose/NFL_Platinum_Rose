# Antigravity Week 16 Pass 1 (Tuesday) Podcast Sweep + Article Refresh Report

> **Slate**: NFL 2026 Week 16 (16 Games, No Byes — **TNF**: `HOU@PHI` Thu 12/24 17:15 PT; **Christmas Fri 12/25**: `GB@CHI` 10:00, `BUF@DEN` 13:30, `LAR@SEA` 17:15 PT; **Sat 12/26**: `CIN@IND` 13:30, `WAS@MIN` 17:00 PT; 9 Sunday + MNF `NYG@DET`)  
> **Run Timestamp**: Tuesday 2026-12-22 18:05–18:20 PT  
> **Digest Command**: `python scripts/master-intel/youtube_digest_from_staging.py --week 16` (no pre-existing W16 digest; no `.bak` required)  
> **Digest Totals**: **60 active picks** (7 Best Bets, 12 with explicit units), **49 leans**, **0 dropped**, **0 context**, **7 extracted episodes** (`youtube-2xbnTEPLXqo`, `youtube-Dnh-y5-phCM`, `youtube-GpLGrasd-DM`, `youtube-XiciyEEhQ5U`, `youtube-as8SSWSG2SA`, `youtube-iccEuikOTqY`, `youtube-xudHRMLEE6Y`)  
> **Status**: `pending_andy_review`  
> **Total Paid API Spend**: **$0.00** (YouTube auto-captions via `youtube_transcript_api`; zero Gemini/AssemblyAI/OpenAI/Anthropic API calls)

---

## 1. QB / Availability Check (from `data/player-availability/latest.json`, `2026-12-22T23:30:02Z`)

### Week 16 Teams with Starting QB OUT, Doubtful, Questionable, or Changed Since Last Week
- **`PHI` (`HOU@PHI`, TNF)**: **Tanner McKee starts** — `Jalen Hurts` (IR), `Joe Milton III` (DOUBTFUL/Q, high ankle sprain, on rolling scooter Mon). Nick Sirianni confirmed Tuesday on 94WIP that McKee starts Thursday.
- **`PIT` (`CAR@PIT`, Sun)**: **Will Howard starts** — `Mason Rudolph` **OUT** (Grade 3 hamstring tear, expected to miss rest of regular season). `Drew Allar` is backup.
- **`ATL` (`TB@ATL`, Sun)**: **Daniel Jones starts** — `Michael Penix Jr.` (IR); `Andy Dalton` moved to backup as Falcons promote Daniel Jones from practice squad to start Week 16 (Adam Schefter).
- **`ARI` (`ARI@NO`, Sun)**: **Carson Beck starts** — `Gardner Minshew II` (IR); `Kedon Slovis` QUESTIONABLE (abdomen, won't start). Head coach Mike LaFleur confirmed Monday Beck starts.
- **`NO` (`ARI@NO`, Sun)**: **Spencer Rattler starts** — `Tyler Shough` **OUT** (shoulder, ruled out Monday by Kellen Moore).
- **`NE` (`NE@NYJ`, Sun)**: **Tommy DeVito starts** — `Drake Maye` **OUT** (fibula, Week 18 best-case return).
- **`BAL` (`CLE@BAL`, Sun)**: **Jacoby Brissett starts** — `Lamar Jackson` (IR), `Tyler Huntley` (IR), `Skylar Thompson` (IR). Jesse Minter confirmed Brissett remains starter.
- **`CLE` (`CLE@BAL`, Sun)**: **Shedeur Sanders starts** — `Deshaun Watson` (IR).
- **`NYG` (`NYG@DET`, MNF)**: **J.J. McCarthy starts** — `Jaxson Dart` (IR).
- **`JAX` (`JAX@DAL`, SNF)**: **Trevor Lawrence QUESTIONABLE** (concussion) — Jaguars optimistic he returns to practice this week; `Quinn Ewers` started Week 15.
- **`CIN` (`CIN@IND`, Sat)**: **Joe Burrow QUESTIONABLE** (general soreness; Zac Taylor said Tuesday Burrow will be limited in practice throughout Week 16).
- **`MIA` (`LAC@MIA`, Sun)**: `Malik Willis` active (groin; activated from IR in Week 15, `Kyle McCord` backup).
- **`MIN` (`WAS@MIN`, Sat)**: `Kirk Cousins` starts (`Carson Wentz` QUESTIONABLE, back).

### QB Flags on Extracted Picks & Leans (Rationale Assumed Different QB)
1. **`TB@ATL` — `Simon Hunter` (`youtube-as8SSWSG2SA`, pub Tue 12/22 10:45 PT)**: Pick `TB -2.5` referenced `"with Andy Dalton"` at `[42:34]`, before news that **Daniel Jones** is being promoted to start over Dalton.
2. **`TB@ATL` — `Even Money Podcast (both hosts)` (`youtube-2xbnTEPLXqo`, pub Tue 12/22 07:06 PT)**: Lean `ATL +3` referenced `"Atlanta and Andy Dalton"` at `[21:19]` (Daniel Jones starting).
3. **`TB@ATL` — `Lock & Cash (Jeff Nobby)` (`youtube-xudHRMLEE6Y`, pub Tue 12/22 13:13 PT)**: Lean `TB -3` referenced `"another Andy Dalton start here"` at `[29:02]` (Daniel Jones starting).
4. **`TB@ATL` — `Andrew Erickson` (`youtube-iccEuikOTqY`, pub Mon 12/21 11:19 PT)**: Lean `TB -2.5` referenced `"Andy Dalton"` (recorded Sunday night before Daniel Jones promotion).
5. **`CAR@PIT` — `Ryan Wormeli` (`youtube-iccEuikOTqY`, pub Mon 12/21 11:19 PT)**: Leans `PIT +2` and `UNDER 43.5` discussed `Mason Rudolph` as Pittsburgh's starter (recorded Sunday night before Rudolph was ruled out and **Will Howard** named starter).
6. **`CAR@PIT` — `Simon Hunter` (`youtube-Dnh-y5-phCM`, pub Mon 12/21 07:40 PT)**: Lean `PIT +1.5` recorded Sunday night before `Mason Rudolph` ruled out / **Will Howard** named starter.

*(Ongoing Q-status caveats also attached to all `JAX@DAL` picks [Trevor Lawrence Q, concussion] and `CIN@IND` picks [Joe Burrow Q, limited practice soreness].)*

---

## 2. Episode Table (Discovered, Extracted, and Skipped)

Discovery ran via `npm run youtube:sweep:capped -- --lookback-days 4` (no `--run-gemini`), direct YouTube RSS across all 11 configured channels, and `yt-dlp --flat-playlist` across Action Network (videos + streams), BettingPros (streams), VSiN (`@VSiNLive`), Lock & Cash Sports (`@LockandCashSports`), and ProFootballFocus (`@ProFootballFocus`).

| Video ID | Show / Channel | Title | URL | Published (PT) | Runtime | Captions | Status | Picks / Leans |
|---|---|---|---|---|---|---|---|---|
| `GpLGrasd-DM` | The Joe Holka Show | long-term winner (38.46% ROI) just bet $1,400 on Christmas Eve (Texans vs. Eagles) | https://www.youtube.com/watch?v=GpLGrasd-DM | 12/22 12:39 | 4m43s (283s) | Yes (auto, 99.6%) | **Extracted** | 1 pick / 0 leans |
| `XiciyEEhQ5U` | VSiN | We Found Value in NFL Week 16. Which Lines Should You Bet NOW? | https://www.youtube.com/watch?v=XiciyEEhQ5U | 12/22 14:00 | 8m07s (487s) | Yes (auto, 98.6%) | **Extracted** | 6 picks / 4 leans |
| `as8SSWSG2SA` | Sharp or Square (Tue) | NFL WEEK 16 BETS: Packers-Bears, Bills-Broncos, Rams-Seahawks, Browns-Ravens, Niners-Chiefs | https://www.youtube.com/watch?v=as8SSWSG2SA | 12/22 10:45 | 63m27s (3807s) | Yes (auto, 99.8%) | **Extracted** | 10 picks (2 BB) / 7 leans |
| `Dnh-y5-phCM` | Sharp or Square (Mon) | EARLY NFL WEEK 16 PICKS: Packers-Bears, Bills-Broncos, Browns-Ravens, Chiefs-49ers, Titans-Raiders | https://www.youtube.com/watch?v=Dnh-y5-phCM | 12/21 07:40 | 9m02s (542s) | Yes (auto, 99.1%) | **Extracted** | 3 picks / 3 leans |
| `2xbnTEPLXqo` | Even Money (Ross Tucker) | NFL Week 16 Bets: Steve Fezzik's Best Bets \| Even Money Podcast | https://www.youtube.com/watch?v=2xbnTEPLXqo | 12/22 07:06 | 26m51s (1611s) | Yes (auto, 99.8%) | **Extracted** | 16 picks (2 BB, 12 w/ units) / 7 leans |
| `xudHRMLEE6Y` | Lock & Cash Sports | NFL Week 16 Top Picks and Line Analysis for EVERY Game! | https://www.youtube.com/watch?v=xudHRMLEE6Y | 12/22 13:13 | 44m32s (2672s) | Yes (auto, 99.9%) | **Extracted** | 5 picks (1 BB) / 14 leans |
| `iccEuikOTqY` | BettingPros | NFL Week 16 Early Picks & Line Movement Predictions (2026) | https://www.youtube.com/watch?v=iccEuikOTqY | 12/21 11:19 | 65m02s (3902s) | Yes (auto, 99.5%) | **Extracted** | 19 picks (2 BB) / 14 leans |
| `CRYsX8LUbfc` | Sharp or Square | CHRISTMAS DAY NFL BEST BETS - Packers vs. Bears, Bills vs. Broncos, Rams vs. Seahawks | https://www.youtube.com/watch?v=CRYsX8LUbfc | 12/22 14:44 | 14m23s (863s) | Yes (auto, 99.7%) | **Skipped (Duplicate Clip)** | Verbatim excerpt of `as8SSWSG2SA` (`[06:30]`–`[20:51]`); extracted once in full episode |
| `22p79y3G87E` | Action Network (The Favorites) | NFL Week 15 Recap & Reactions PLUS Patriots vs. Chiefs Picks | https://www.youtube.com/watch?v=22p79y3G87E | 12/21 21:02 | 51m34s (3094s) | Yes (auto, 99.2%) | **Skipped (W15 Recap)** | Checked transcript: zero Week 16 picks (Week 16 show airs Thursday) |
| `54Iv5AzIUXw` | BettingPros | BEST BETS for Holiday Football: NFL Picks & Predictions for Christmas Eve and Christmas Day | https://www.youtube.com/watch?v=54Iv5AzIUXw | 12/22 13:41 | — | N/A | **Skipped (Upcoming)** | Scheduled upcoming livestream (not yet aired) |
| `s1u77r322AI` | BettingPros | Sunday NFL Week 16 Best Bets \| Expert Picks, Predictions & Player Props (2026) | https://www.youtube.com/watch?v=s1u77r322AI | 12/22 14:08 | — | N/A | **Skipped (Upcoming)** | Scheduled upcoming Sunday livestream |
| `v1LPA2OUpNY` | Sharp or Square | Back Bo & Broncos vs. Bills on Christmas Day | https://www.youtube.com/watch?v=v1LPA2OUpNY | 12/22 11:17 | 1m10s (70s) | Yes | **Skipped (Short/Clip)** | 70s clip of `as8SSWSG2SA` |
| `2XC7k6h6UFA` | Sharp or Square | FINAL NFL WEEK 15 Bets | https://www.youtube.com/watch?v=2XC7k6h6UFA | 12/20 08:28 | — | — | **Skipped (Excluded)** | Week 15 + Sunday Sharp or Square episode (NEVER extract Sunday S/S) |
| `oR4Xhghoeus` | Warren Sharp | NFL Week 15 Takeaways: Steelers Tie Blunder, Panthers Clinch | https://www.youtube.com/watch?v=oR4Xhghoeus | 12/21 13:43 | 38m10s (2290s) | — | **Skipped (W15 Recap)** | Week 15 recap only; no Week 16 betting preview published yet |
| `1eKSeDbof5c` / `2DHHljw-qTI` | Ross Tucker | NFL Week 16 Power Rankings / Week 15 Reaction | https://www.youtube.com/watch?v=1eKSeDbof5c | 12/21–12/22 | — | — | **Skipped (Non-betting)** | Power rankings / Week 15 reaction |
| `HM0-pDFcZ6Y` / `g-pdysGThf0` / FFT uploads | Action Network / Sal Vetri / FFT | Week 16 Fantasy Rankings / Waiver Wire / Start-Sit | https://www.youtube.com/watch?v=HM0-pDFcZ6Y | 12/21–12/22 | — | — | **Skipped (Fantasy)** | Non-betting fantasy content |
| `i9ylvpuXMOQ` / `Hy_NlfV7Rsc` | BettingPros | Week 16 Shorts (`#shorts`) | https://www.youtube.com/watch?v=i9ylvpuXMOQ | 12/22 | <1m | — | **Skipped (Shorts)** | Short clips of `iccEuikOTqY` |
| *Other preferred channels* | Action Network (W16 Preview), PFF NFL Show, Move the Sticks, Cody Brown | — | — | — | — | — | **No W16 betting ep yet** | Action Network W16 full preview & The Favorites W16 air Wed/Thu; PFF latest is 2027 Draft QBs; Cody Brown / MTS had no W16 YouTube betting upload |

---

## 3. Picks by Game (60 Active Picks Across 7 Episodes — TNF & Christmas FIRST)

### `HOU@PHI` (TNF — Thu 12/24 17:15 PT) — 5 Picks *(PHI QB: Tanner McKee confirmed; Joe Milton III D/Q ankle)*
- **Steve Fezzik** (`2xbnTEPLXqo`): `PHI +7` **[2u]**
- **Ross Tucker** (`2xbnTEPLXqo`): `PHI +7` **[2u]**
- **BettingPros Podcast (both hosts)** (`iccEuikOTqY`): `UNDER 37.5` *(line-move flag: 1.0 pt vs 36.5)*
- **Joe Holka** (`GpLGrasd-DM`): `HOU ML` `[-300]`
- **Simon Hunter** (`as8SSWSG2SA`): `HOU 2H` *(line not stated; live/2H fade of Eagles)*

### `GB@CHI` (Christmas — Fri 12/25 10:00 PT) — 4 Picks
- **Ross Tucker** (`2xbnTEPLXqo`): `GB +3.5` **[2u]**
- **Jensen (VSiN)** (`XiciyEEhQ5U`): `GB +4.5` *(line-move flag: 1.0 pt vs +3.5)*; `GB ML`; `OVER 48.5` *(line-move flag: 1.0 pt vs 49.5)*

### `BUF@DEN` (Christmas — Fri 12/25 13:30 PT) — 4 Picks
- **Simon Hunter** (`as8SSWSG2SA`): `DEN +3.5` **[BEST BET — Simon Says]**
- **Sharp or Square (speaker not attributable)** (`Dnh-y5-phCM`): `DEN +3.5` *(early Mon lookahead)*
- **Lock & Cash (Jeff Nobby)** (`xudHRMLEE6Y`): `OVER 50.5` **[BEST BET — Favorite Play]** *(line-move flag: 2.0 pts vs 52.5)*
- **Jensen (VSiN)** (`XiciyEEhQ5U`): `OVER 49` *(line-move flag: 3.5 pts vs 52.5)*

### `LAR@SEA` (Christmas — Fri 12/25 17:15 PT) — 5 Picks
- **Ross Tucker** (`2xbnTEPLXqo`): `LAR +3.5` **[2u]**
- **Jensen (VSiN)** (`XiciyEEhQ5U`): `LAR +3.5`; `LAR ML`
- **Ryan Wormeli** (`iccEuikOTqY`): `UNDER 40.5` **[BEST BET]**
- **Andrew Erickson** (`iccEuikOTqY`): `UNDER 40.5`

### `CIN@IND` (Sat 12/26 13:30 PT) — 6 Picks *(Caveat: Joe Burrow Q, limited practice soreness)*
- **Sharp or Square (both hosts)** (`as8SSWSG2SA`): `IND +7.5`
- **Steve Fezzik** (`2xbnTEPLXqo`): `OVER 53.5`; `CIN -1 teaser leg`
- **Ross Tucker** (`2xbnTEPLXqo`): `CIN -1 teaser leg` **[2u]**
- **Lock & Cash (Jeff Nobby)** (`xudHRMLEE6Y`): `CIN Team Total OVER 30.5`
- **Ryan Wormeli** (`iccEuikOTqY`): `UNDER 53.5`

### `WAS@MIN` (Sat 12/26 17:00 PT) — 3 Picks
- **Ryan Wormeli** (`iccEuikOTqY`): `MIN -6.5`; `UNDER 43`
- **Andrew Erickson** (`iccEuikOTqY`): `UNDER 43`

### `JAX@DAL` (Sun 12/27 17:20 PT) — 8 Picks *(Caveat: Trevor Lawrence Q, concussion)*
- **Ross Tucker** (`2xbnTEPLXqo`): `DAL +3.5` **[2u]**
- **Lock & Cash (Jeff Nobby)** (`xudHRMLEE6Y`): `DAL +3.5`
- **Simon Hunter** (`as8SSWSG2SA`): `JAX -3.5`
- **Andrew Erickson** (`iccEuikOTqY`): `JAX -3.5`; `OVER 54`
- **Ryan Wormeli** (`iccEuikOTqY`): `JAX -3.5`; `OVER 54`
- **Steve Fezzik** (`2xbnTEPLXqo`): `OVER 54.5` **[2u]**

### `TEN@LV` (Sun 12/27 13:05 PT) — 6 Picks
- **Steve Fezzik** (`2xbnTEPLXqo`): `LV -2.5`
- **Simon Hunter** (`as8SSWSG2SA`): `LV -2.5`
- **Sharp or Square (speaker not attributable)** (`Dnh-y5-phCM`): `LV -2.5`
- **Andrew Erickson** (`iccEuikOTqY`): `LV -2.5`
- **Ross Tucker** (`2xbnTEPLXqo`): `TEN +8.5 teaser leg` **[2u]**
- **Lock & Cash (Jeff Nobby)** (`xudHRMLEE6Y`): `OVER 51.5`

### `CLE@BAL` (Sun 12/27 10:00 PT) — 5 Picks
- **Steve Fezzik** (`2xbnTEPLXqo`): `CLE +3` **[2u, BEST BET]**
- **Ross Tucker** (`2xbnTEPLXqo`): `CLE +3` **[2u, BEST BET]**
- **Ryan Wormeli** (`iccEuikOTqY`): `CLE +2.5`; `UNDER 40.5`
- **Sharp or Square (both hosts)** (`as8SSWSG2SA`): `BAL -2.5`

### `NE@NYJ` (Sun 12/27 10:00 PT) — 5 Picks *(NE QB: Tommy DeVito; Drake Maye OUT)*
- **Andrew Erickson** (`iccEuikOTqY`): `UNDER 40.5` **[BEST BET]**; `NE ML`
- **Ryan Wormeli** (`iccEuikOTqY`): `NE +3` *(line-move flag: 1.5 pts vs +1.5; pre-MNF)*
- **Steve Fezzik** (`2xbnTEPLXqo`): `NE +7.5 teaser leg`
- **Ross Tucker** (`2xbnTEPLXqo`): `NE +7.5 teaser leg` **[2u]**

### `SF@KC` (Sun 12/27 13:25 PT) — 5 Picks
- **Steve Fezzik** (`2xbnTEPLXqo`): `SF -3` **[2u]**
- **Andrew Erickson** (`iccEuikOTqY`): `SF -2.5` *(pre-MNF)*
- **Ryan Wormeli** (`iccEuikOTqY`): `SF -2.5` *(pre-MNF)*
- **Sharp or Square (both hosts)** (`as8SSWSG2SA`): `KC +3.5` `[-120]`
- **Sharp or Square (speaker not attributable)** (`Dnh-y5-phCM`): `KC +3` *(pre-MNF)*

### `CAR@PIT` (Sun 12/27 10:00 PT) — 1 Pick *(PIT QB: Will Howard starts; Mason Rudolph OUT)*
- **Lock & Cash (Jeff Nobby)** (`xudHRMLEE6Y`): `PIT +3`

### `LAC@MIA` (Sun 12/27 10:00 PT) — 1 Pick
- **Chad Millman** (`as8SSWSG2SA`): `MIA +4.5`

### `ARI@NO` (Sun 12/27 10:00 PT) — 1 Pick *(ARI QB: Carson Beck; NO QB: Spencer Rattler)*
- **Chad Millman** (`as8SSWSG2SA`): `ARI +6` **[BEST BET — Chad's Choice]** *(advises shopping for +6.5)*

### `TB@ATL` (Sun 12/27 10:00 PT) — 1 Pick *(QB FLAG: Daniel Jones starts for ATL, not Andy Dalton)*
- **Simon Hunter** (`as8SSWSG2SA`): `TB -2.5` *(QB FLAG: referenced Andy Dalton)*

### `NYG@DET` (MNF — Mon 12/28 17:15 PT) — 0 Picks *(leans only)*

---

## 4. Leans by Game (49 Total)

- **`GB@CHI`**: `GB +3.5` (Dave VSiN `XiciyEEhQ5U`; Steve Fezzik `2xbnTEPLXqo`; Lock & Cash `xudHRMLEE6Y`); `OVER 48.5/49.5` (Ryan Wormeli `iccEuikOTqY`; Lock & Cash `xudHRMLEE6Y`); `CHI -3/-3.5/-4.5` (Chad Millman & Simon Hunter `as8SSWSG2SA`; Sharp or Square `Dnh-y5-phCM`; BettingPros both hosts `iccEuikOTqY`)
- **`BUF@DEN`**: `DEN +3.5` conditional on +3.5 (Lock & Cash `xudHRMLEE6Y`); `UNDER 49.5` (BettingPros both hosts `iccEuikOTqY`)
- **`LAR@SEA`**: `LAR +3.5` (Steve Fezzik `2xbnTEPLXqo`; Lock & Cash `xudHRMLEE6Y`; Chad Millman `as8SSWSG2SA`); `SEA -3` waiting for -3 (Simon Hunter `as8SSWSG2SA`); `OVER 40` (Dave VSiN `XiciyEEhQ5U`)
- **`CIN@IND`**: `CIN -7/-7.5` (Dave VSiN `XiciyEEhQ5U`; BettingPros both hosts `iccEuikOTqY`); `IND +7` (Jensen VSiN `XiciyEEhQ5U`); `OVER 53.5` & `CIN -1 teaser leg` (Lock & Cash `xudHRMLEE6Y`)
- **`WAS@MIN`**: `MIN -7` (Steve Fezzik `2xbnTEPLXqo`); `WAS +7.5` conditional & `UNDER 42.5` (Lock & Cash `xudHRMLEE6Y`)
- **`CAR@PIT`**: `PIT +1.5/+2/+3/+3.5` (Ross Tucker `2xbnTEPLXqo`; Sharp or Square both hosts `as8SSWSG2SA`; Simon Hunter `Dnh-y5-phCM` **[QB FLAG]**; Ryan Wormeli `iccEuikOTqY` **[QB FLAG]**); `UNDER 43.5` (Ryan Wormeli `iccEuikOTqY` **[QB FLAG]**)
- **`CLE@BAL`**: `BAL -1.5/-2.5` (Sharp or Square `Dnh-y5-phCM`; Lock & Cash `xudHRMLEE6Y`); `CLE +2.5` (Andrew Erickson `iccEuikOTqY`)
- **`LAC@MIA`**: `UNDER 41.5` (Andrew Erickson `iccEuikOTqY`); `LAC -4` (Ryan Wormeli `iccEuikOTqY`)
- **`ARI@NO`**: `NO -4.5/-6` (Even Money both hosts `2xbnTEPLXqo`; Andrew Erickson `iccEuikOTqY`)
- **`TB@ATL`**: `ATL +3` (Even Money both hosts `2xbnTEPLXqo` **[QB FLAG]**); `TB -2.5/-3` (Lock & Cash `xudHRMLEE6Y` **[QB FLAG]**; Andrew Erickson `iccEuikOTqY` **[QB FLAG]**)
- **`NE@NYJ`**: `NYJ -2` waiting (Sharp or Square both hosts `as8SSWSG2SA`); `OVER 40.5` (Lock & Cash `xudHRMLEE6Y`)
- **`TEN@LV`**: `LV -2.5` (Lock & Cash `xudHRMLEE6Y`)
- **`SF@KC`**: `UNDER 48.5` (Andrew Erickson `iccEuikOTqY`)
- **`NYG@DET`**: `OVER 49.5` (Steve Fezzik `2xbnTEPLXqo`; Lock & Cash `xudHRMLEE6Y`); `NYG +6/+6.5` (Lock & Cash `xudHRMLEE6Y`; Ryan Wormeli `iccEuikOTqY`); `UNDER 50` (Ryan Wormeli `iccEuikOTqY`); `DET teaser leg` (Simon Hunter `as8SSWSG2SA`)

---

## 5. Line-Move Flags ($\ge 1.0$ pt vs `public/schedule.json`)

| Game | Market | Spoken Line | `schedule.json` | Diff | Speaker / Episode |
|---|---|---|---|---|---|
| `BUF@DEN` | total | `OVER 49` | `52.5` | **3.5** | Jensen (VSiN) (`XiciyEEhQ5U`) |
| `BUF@DEN` | total | `OVER 50.5` | `52.5` | **2.0** | Lock & Cash (Jeff Nobby) (`xudHRMLEE6Y`) |
| `NE@NYJ` | spread | `NE +3` | `NE +1.5` | **1.5** | Ryan Wormeli (`iccEuikOTqY`, pre-MNF) |
| `HOU@PHI` | total | `UNDER 37.5` | `36.5` | **1.0** | BettingPros Podcast (both hosts) (`iccEuikOTqY`) |
| `GB@CHI` | spread | `GB +4.5` | `GB +3.5` | **1.0** | Jensen (VSiN) (`XiciyEEhQ5U`) |
| `GB@CHI` | total | `OVER 48.5` | `49.5` | **1.0** | Jensen (VSiN) (`XiciyEEhQ5U`) |

---

## 6. Unattributed Speakers Log

Per Hard Rule 4, speakers were only named when the transcript explicitly named them at that turn (self-intro or direct address). The following items remain show-level:
- **`youtube-Dnh-y5-phCM`** (`Sharp or Square` Mon lookahead clip): 3 picks (`DEN +3.5`, `KC +3`, `LV -2.5`) and 2 leans (`CHI -4.5`, `BAL -1.5`) attributed to `"Sharp or Square (speaker not attributable)"` because neither host is named until `[05:09]` (`"me and Chad"`).

---

## 7. Verifier Output & Digest Integrity Confirmation

- **`verify_staging_quotes.py` across all 7 staging JSONs**:
  - Exit code `0`: **65/65 `quote OK`**, **ZERO `quote MISS`**.
  - Price check: only 2 spoken prices recorded (`Joe Holka` `HOU ML -300` and `Sharp or Square` `KC +3.5 -120`); all other 58 picks have `price: null` (zero fabricated `-110`).
- **Digest (`data/podcasts/youtube-extracted-picks-2026-w16.json`)**:
  - Exit code `0`: `picks=60`, `leans=49`, `dropped=0`, `context=0`, `episodes=7` (strictly Week 16 staging files).
  - Confirmed preserved: `units` (12 picks), `best_bet` (7 picks), `leans[]` (49 leans). No hand edits.

---

## 8. Part B: Article & Player Props Refresh Summary

### B1: `node agents/research-intel-ingest.js`
- **Receipt**: `.nfl/receipts/research-intel-ingest-2026-12-23T02-09-08-330Z.json`
- **Feeds polled**: `9` total — **8 available** (BettingPros, Walter Football, ESPN NFL, VSiN, Sharp Football, Pro Football Talk, PFF, Rotowire NFL), **1 failed/unavailable** (`Action Network` via `r.jina.ai`: `"Response is not a parseable RSS/Atom feed"`, causing exit code `1`).
- **Counts**: `84` candidate notes (`1` new inserted, `83` duplicates skipped), `13` candidate signals (`0` inserted).

### B2 & B3: Local Review Snapshots (Confirmed Fresh `generated_at`, No Hand Edits)
- **`data/research-intel/review/article-intel-review-latest.json`** (`generated_at: 2026-12-23T02:09:08.554Z`, `--since 2026-12-18T08:00:00.000Z`): `687` records assessed, `267` explicit analyst selection mentions (`210` unique), `32` actual picks, `52` unresolved pick-oriented records.
- **`data/research-intel/review/player-props-intel-latest.json`** (`generated_at: 2026-12-23T02:09:18.542Z`, Week 16 window): `9` Action Network expert-feed props across `5` games (`1` Tier 1, `0` unresolved).

### B4: Week 16 Analyst Selections & Props by Game
- **`HOU@PHI` (TNF)**:
  - Articles: **Zachary Cohen** (VSiN) — `PHI +7.5 (-120)`, `PHI ML (+300)`, `C.J. Stroud Under 225.5 Pass Yds (-112)`
  - Props: **Grant Neiffer** (0.25u) & **Gilles Gallant** (0.3u) (Action Network) — `Marvin Harrison Jr.` (`HOU`) Anytime TD `+390`
- **`BUF@DEN` (Christmas)**:
  - Props: **Grant Neiffer** (0.5u) & **Gilles Gallant** (0.5u) (Action Network) — `Pat Bryant` (`DEN`) Anytime TD `+205`
- **`CIN@IND` (Sat)** *(Caveat: Joe Burrow Q, limited practice soreness)*:
  - Props: **Gilles Gallant** (0.8u, `+185`) & **Grant Neiffer** (0.5u, `+170`) (Action Network) — `Anthony Richardson Sr.` (`IND`) Anytime TD; **Gilles Gallant** (0.15u) — `Anthony Richardson Sr.` 2+ TDs `+1400`
- **`WAS@MIN` (Sat)**:
  - Props: **Grant Neiffer** (0.5u) (Action Network) — `T.J. Hockenson` (`MIN`) Anytime TD `+200`
- **`JAX@DAL` (SNF)** *(Caveat: Trevor Lawrence Q, concussion)*:
  - Props: **Derek Carty** (1u, Tier 1, Action Network) — `Brenton Strange` (`JAX`) Over 2.5 Receptions `+110`

*(Note: Other selections in the `since 12/18` article window are Week 15 MNF `NE@KC` articles and Rotowire stat-table snippets.)*

---

## 9. Cost & Guardrails Confirmation

- **API Spend**: **$0.00** (YouTube auto-captions only; zero Gemini/AssemblyAI/OpenAI/Anthropic calls).
- **Supabase**: Only B1 (`agents/research-intel-ingest.js`, deduped: +1 note, 0 signals) wrote to Supabase. Nothing else touched Supabase.
- **Git / Promotion**: Zero git commits, zero promotions; digest status is `pending_andy_review`.
