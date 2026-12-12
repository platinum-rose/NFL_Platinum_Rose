# Antigravity Week 14 Pass 3 (Saturday) Podcast Sweep + Article Refresh Report

> **Slate**: NFL 2026 Week 14 (14 Active Games: 13 Sunday + MNF `PIT@JAX`; **TNF `MIN 10–9 NE` FINAL** — all `MIN@NE` picks dropped; Byes: `ARI`, `DAL`)  
> **Run Timestamp**: Saturday 2026-12-12 11:19–11:40 PT  
> **MIA QB Decision Check (Sat 12/12 11:20 AM PT)**: **Still unresolved** — `Malik Willis` is QUESTIONABLE (designated to return from IR, limited practice splitting reps with `Kyle McCord`); Miami has until the Saturday afternoon roster deadline to activate him off IR *(Sports Illustrated / NBC Sports / MiamiDolphins.com)*.  
> **Digest Mode**: Final-TNF (`python scripts/master-intel/youtube_digest_from_staging.py --week 14 --final MIN@NE`); pre-Pass 3 backup saved to `data/podcasts/youtube-extracted-picks-2026-w14.json.bak-20261212-pre-pass3`  
> **Digest Totals**: **185 active picks** (**126 NEW Pass 3** + 59 Pass 1 Sunday/MNF), **59 leans** (**28 NEW Pass 3** + 31 Pass 1), **17 dropped** (10 `MIN@NE` TNF final + 7 Pass 1b Brandon Anderson excluded), **21 context** (3 NEW Pass 3 SGP combos + 18 Pass 1), **24 episodes with picks** (10 Pass 1 + **14 NEW Pass 3**; plus 1 additional Pass 3 episode `vgP2Lfx-zio` reviewed with 2 leans / 0 new standalone picks)  
> **Status**: `pending_andy_review`  
> **Total Paid API Spend**: **$0.00** (Omny API transcripts + local Parakeet GPU ASR; zero Gemini/AssemblyAI/OpenAI/Anthropic API calls)

---

## 1. QB / Injury Availability Caveats (Status as of Sat 12/12 10:45 AM PT)

Every matching pick and lean in this sweep carries the mandatory Week 14 caveats below, and every player/team affiliation was verified against [espn-full-rosters-latest.json](file:///E:/dev/projects/NFL_Dashboard/data/nfl-rosters/espn-full-rosters-latest.json) and [roster-map-latest.json](file:///E:/dev/projects/NFL_Dashboard/data/nfl-rosters/roster-map-latest.json):

- **`NO@CAR`**: **"Spencer Rattler starts (Shough OUT, shoulder)"** — applies to all `NO@CAR` picks (`Spencer Rattler` U31.5 pass att, `Audric Estime` ATD, `Noah Fant` ATD, `Jalen Coker` ATD, `CAR -5.5`, `CAR teaser leg`).
- **`ATL@CLE`**: **"Andy Dalton starts (Penix IR)"** + **`Quinshon Judkins` OUT (`CLE`)** — applies to all `ATL@CLE` picks (`ATL +3.5/+4`, `Harold Fannin Jr.` ATD, `Drake London` ATD).
- **`CHI@MIA`**: **"MIA QB unresolved: Malik Willis Q (IR activation by Sat) vs Kyle McCord"** + **`D'Andre Swift` Q (`CHI`)**, **`Colston Loveland` OUT (`CHI`)** — applies to all `CHI@MIA` picks (`CHI -17`, `MIA 4Q +3.5`, `Zavion Thomas` ATD, `Salvon Ahmed` Last TD, `Chris Bell` ATD).
- **`TEN@DET`**: **"Gibbs Q (ankle, DNP/DNP/Limited)"** — applies to all `TEN@DET` picks (`TEN +9.5`, `UNDER 54.5`, `Sam LaPorta` ATD, `Cam Ward` ATD, `TEN +15.5 / OVER 48.5` same-game teaser).
- **`BUF@GB`**: **`Josh Jacobs` Q (`GB`)** — applies to all `BUF@GB` picks.
- **`LAC@LV`**: **`Brock Bowers` Q (`LV`)**, **`Kimani Vidal` OUT (`LAC`)** — applies to all `LAC@LV` picks (especially Rich Hribar's `Brock Bowers` O63.5 rec yds, which is conditional on Bowers playing).
- **`LAR@SF`**: **`Deebo Samuel` + `Mike Evans` Q (`SF`)** — applies to all `LAR@SF` picks (especially Chris Welsh's `Mike Evans` O3.5 rec and Grant Neiffer's `Mike Evans` ATD; note `Mike Evans` verified on `SF`).
- **`IND@PHI`**: **`Dallas Goedert` OUT (`PHI`)** — applies to all `IND@PHI` picks (also monitor `Seth McGowan` [IND] hamstring status for Warren Sharp's `Jonathan Taylor` O71.5 rush yds Best Bet).

---

## 2. Episode Table (Pass 3 New Discoveries, Extracted, and Skipped)

Discovery ran via `npm run youtube:sweep:capped -- --lookback-days 4` (no `--run-gemini`), direct YouTube RSS across 14 channels (all 11 configured channels + VSiN, VSiN Podcasts, Lock & Cash Sports), `yt-dlp --flat-playlist` on Action Network's last 40 uploads, and Omny RSS for Action Network, BettingPros, and The Favorites for episodes published Wed 12/9 08:00 PT or later. All 10 Pass 1 episodes remain intact.

| Video ID | Show / Channel | Title | Published (PT) | Runtime | Source | Status | Picks / Leans |
|---|---|---|---|---|---|---|---|
| `C5oERPk5u2I` | Action Network | NFL Week 14 Picks & Predictions! Best Bets for EVERY Game | 12/09 16:12 | 75m (4530s) | `omny_api_transcript` | **Extracted (NEW)** | 10 picks (5 Best Bets) / 12 leans |
| `QXmr71AaHWA` | Action Network | Our Anytime Touchdown Picks for Week 14 of The NFL Season! | 12/10 16:37 | 48m (2921s) | `omny_api_transcript` | **Extracted (NEW)** | 32 TD picks (3 Best Bets) / 0 leans |
| `yqgWTehwYeU` | BettingPros (Ep. 1170) | 10 BEST BETS for NFL Week 14: Top Picks & Predictions to Make NOW (2026) | 12/10 11:12 | 36m (2168s) | `omny_api_transcript` | **Extracted (NEW)** | 8 picks + 1 SGP (4 Best Bets) / 0 leans |
| `2ArYeaeC8J8` | BettingPros (Ep. 1171) | NFL Sunday Night Football Bets & Player Props: Bills vs. Packers Picks (Week 14) | 12/11 07:56 | 18m (1103s) | `omny_api_transcript` | **Extracted (NEW)** | 4 props + 1 SGP / 2 leans |
| `CgQ23IaN6G8` | BettingPros (Ep. 1172) | Top 10 NFL Player Props Picks for Week 14 \| Prop Bets & TD Scorers (2026) | 12/11 13:27 | 37m (2220s) | `omny_api_transcript` | **Extracted (NEW)** | 16 props (2 Best Bets) / 0 leans |
| `s5oTYfX69DI` | BettingPros (Ep. 1173) | NFL Monday Night Football Bets & Player Props: Steelers vs. Jaguars Picks (Week 14) | 12/12 05:00 | 18m (1070s) | `omny_api_transcript` | **Extracted (NEW)** | 4 props + 1 SGP / 2 leans |
| `drupChXqnE0` | Warren Sharp (Sharp Football) | (42-19, 69% Lifetime) NFL Week 14 Best Bets & Player Props 2026: Bills-Packers, Chiefs-Bengals | 12/11 04:00 | 43m (2611s) | `parakeet_local` | **Extracted (NEW)** | 7 picks (1 Best Bet) / 0 leans |
| `vCI3kcP1cy4` | Even Money (Ross Tucker) | 2026 NFL Week 14 PROP BETS & PARLAYS | 12/10 07:07 | 27m (1635s) | `parakeet_local` | **Extracted (NEW)** | 6 active + 1 TNF dropped (1 Best Bet) / 0 leans |
| `t8pR8gLOnP0` | Sharp or Square (Thu) | SHARP NFL Week 14 Bets: Colts-Eagles, Vikings-Patriots, Broncos-Jets, Chiefs-Bengals, Bills-Packers | 12/10 09:27 | 47m (2823s) | `parakeet_local` | **Extracted (NEW)** | 9 picks (3 Best Bets) / 1 lean |
| `vYDh-gnsFyw` | VSiN (Beating the Book MegaPod) | NFL Week 14 Best Bets: Our Favorite Picks, Teasers & Survivor Plays | 12/10 12:00 | 70m (4195s) | `parakeet_local` | **Extracted (NEW)** | 19 active + 1 TNF dropped (1 Best Bet) / 0 leans |
| `gGHEdw1Khdg` | Lock & Cash Sports | NFL Week 14 BEST BETS and PREDICTIONS for EVERY Game! | 12/11 07:18 | 36m (2188s) | `parakeet_local` | **Extracted (NEW)** | 6 picks (4 Best Bets) / 6 leans |
| `mjBFefBEAtk` | VSiN | 8 NFL Week 14 Betting Trends That I Am Betting On This Week | 12/09 14:30 | 7m38s (458s) | `parakeet_local` | **Extracted (NEW)** | 2 active + 1 TNF dropped / 5 leans |
| `u7v8m59v8hM` | The Joe Holka Show | long-term winner just bet $8,400 on one play in Lions vs. Titans | 12/12 02:15 | 7m47s (467s) | `parakeet_local` | **Extracted (NEW)** | 2 picks / 0 leans |
| `omyNgi7aQNg` | The Joe Holka Show | long-term winner just bet $7,000 on one MNF play (Steelers vs. Titans [sic: Jaguars]) | 12/12 07:02 | 7m19s (439s) | `parakeet_local` | **Extracted (NEW)** | 1 pick / 0 leans |
| `vgP2Lfx-zio` | VSiN (A Numbers Game) | Professional Gambler Steve Fezzik's FAVORITE BET in the NFL This Week | 12/11 13:30 | 32m (1913s) | `parakeet_local` | **Reviewed (NEW)** | 0 new standalone NFL picks / 2 leans (mostly CFP + Wong teaser strategy) |
| `KR5hEvArPfM` / `ys7bDAiVmeA` | VSiN (Prop Points) | 11 Props That I LOVE (12/11) & 7 Ladder Props for NFL Week 14 (12/11) | 12/11 12:30–14:30 | — | — | **Blocked (HTTP 403/429)** | YouTube blocked audio download (403) and timedtext captions (429); left unextracted (no paid API) |
| `EdSZWcwkR1I` | Action Network | NFL Week 14 Best Bets: Player Props, SGPs & Longshots \| Brandon's Playground | 12/11 03:00 | 62m (3743s) | — | **Skipped (Excluded)** | Hosted by season-wide excluded expert **Brandon Anderson** |
| `LVqH82QT7k4` | Sharp or Square | FINAL NFL WEEK 14 Bets | 12/11 07:28 | — | — | **Skipped (Excluded)** | Scheduled Sunday livestream AND excluded by rule (NEVER Sunday Sharp or Square episodes) |
| `Zf2MKteDrcM` | BettingPros | Sunday NFL Week 14 Best Bets | 12/11 08:34 | — | — | **Skipped (Upcoming)** | Scheduled Sunday morning livestream |
| `OwMbvB4Qj80` / `hmwvzhVgbmU` / `j77e-hBIaEc` / `CjNbkHblxWU` | Action Network | Standalone 5–8m clips (KC@CIN, LAR@SF, BUF@GB, TNF MIN@NE) | 12/10–12/12 | 5–8m | — | **Skipped (Clips)** | Clips of full-slate show `C5oERPk5u2I` (and TNF finalized) |
| `oTu1KDTZwiU` / `Cd6RvxikKxc` / `eWcSmxYrVJQ` / `-9K_WqNm7vg` | Ross Tucker / Warren Sharp | Greg Cosell Part 1 & 2, Will Parkinson Jets, Matchups Preview | 12/10–12/12 | — | — | **Skipped (Non-betting)** | Film breakdown / team news / TNF reaction |
| `2_BZKyYUIRo` / `fI_696xfCRg` / `PkrjMu9_e7w` / `CITUOKvn1fo` / `fgdI7DnDzso` / `sj50MxOdaJE` / etc. | BettingPros / Action Network / Lock & Cash / Joe Holka | Shorts & <3m clips | 12/09–12/12 | <3m | — | **Skipped (Shorts)** | Short promotional clips of extracted full episodes |
| `_2x45Upk7p8` / FFT uploads | Sal Vetri / Fantasy Football Today | Week 14 Fantasy Rankings / Start-Sit | 12/09–12/12 | — | — | **Skipped (Fantasy)** | Non-betting fantasy lineup content |

*Already extracted in Pass 1 (10 episodes retained in digest)*: `80xTxe9tEzk`, `Fn8l2kBXM0o`, `H5wJrEn56oI`, `SlEDxD6eNos`, `Wpran4uXRvo`, `YnjFzEshkNo`, `gnjNrf-fwFQ`, `kjaSTAvyMfo`, `tvXAXmJco78`, `w_hYCukeT70`.

---

## 3. NEW Pass 3 Picks by Game (126 Active Picks Across 14 New Episodes)

### `LAR@SF` (Sun 13:25 PT) — 13 New Picks *(Caveat: Deebo Samuel + Mike Evans Q [SF])*
- **Stuckey** (`C5oERPk5u2I`): `LAR +6` **[BEST BET]**
- **Sharp or Square (both hosts)** (`t8pR8gLOnP0`): `LAR +6.5` **[BEST BET — Brass Balls]**
- **Steve Fezzik** (`vCI3kcP1cy4`): `LAR +6.5`
- **Lock & Cash (Jeff Nobby)** (`gGHEdw1Khdg`): `LAR +6.5`
- **VSiN (speaker not attributable)** (`mjBFefBEAtk`): `LAR +6.5`
- **Will Hill** (`vYDh-gnsFyw`): `LAR +6`
- **Stormy Buonantony** (`vYDh-gnsFyw`): `SF -6`
- **Gil Alexander** (`vYDh-gnsFyw`): `SF -6`; `SF PK teaser leg`
- **Todd Wishnev** (`vYDh-gnsFyw`): `UNDER 46.5`
- **Chris Welsh** (`CgQ23IaN6G8`): `Mike Evans` (`SF`) `O3.5 receptions` **[BEST BET]** *(Mike Evans Q)*
- **Grant Neiffer** (`QXmr71AaHWA`): `Mike Evans` (`SF`) `Anytime TD` `[+145]` *(Mike Evans Q)*; `Colby Parkinson` (`LAR`) `Anytime TD` `[+440]` **[BEST BET]**

### `PIT@JAX` (Mon 17:15 PT) — 13 New Picks
- **Sharp or Square (both hosts)** (`t8pR8gLOnP0`): `JAX -6.5` **[BEST BET]**
- **Lock & Cash (Jeff Nobby)** (`gGHEdw1Khdg`): `JAX -6.5` **[BEST BET]**
- **Joe Gibbs** (`drupChXqnE0`): `PIT spread` *(line not stated)*
- **Todd Wishnev** (`vYDh-gnsFyw`): `JAX PK teaser leg`
- **Gil Alexander** (`vYDh-gnsFyw`): `JAX -0.5 teaser leg`
- **Joe Holka** (`omyNgi7aQNg`): `OVER 40.5`
- **Scott Bogman** (`s5oTYfX69DI`): `Mason Rudolph` (`PIT`) `O181.5 pass yds` `[+138]`; `Darnell Washington` (`PIT`) `U12.5 rec yds` `[-115]`
- **Chris Welsh** (`s5oTYfX69DI`): `Trevor Lawrence` (`JAX`) `O224.5 pass yds`; `Jaylen Warren` (`PIT`) `O2.5 receptions` `[-112]`
- **Gilles Gallant** (`QXmr71AaHWA`): `Trevor Lawrence` (`JAX`) `Anytime TD` `[+475]`
- **Grant Neiffer** (`QXmr71AaHWA`): `Pat Freiermuth` (`PIT`) `Anytime TD` `[+450]`
- **Sean Koerner** (`QXmr71AaHWA`): `Jaylen Warren` (`PIT`) `Anytime TD` `[+160]`
- *(Context SGP)*: **BettingPros (both hosts)** (`s5oTYfX69DI`): `Trevor Lawrence O Pass Yds / Mason Rudolph O Pass Yds / Jaylen Warren O2.5 Rec` `[+476]`.

### `LAC@LV` (Sun 13:05 PT) — 12 New Picks *(Caveat: Brock Bowers Q [LV]; Kimani Vidal OUT [LAC])*
- **Doug Kezirian** (`C5oERPk5u2I`): `LV -2.5` `[-115]` **[BEST BET]**
- **Steve Fezzik** (`vCI3kcP1cy4`): `LV -2.5` **[BEST BET — Double Pointer]**
- **Gil Alexander** (`vYDh-gnsFyw`): `LV -2.5`
- **Simon Hunter** (`t8pR8gLOnP0`): `LAC ML` `[+130]`
- **Andrew Erickson** (`yqgWTehwYeU`): `OVER 42.5`
- **Rich Hribar** (`drupChXqnE0`): `Brock Bowers` (`LV`) `O63.5 rec yds` *(conditional on Bowers playing)*
- **Andrew Erickson** (`CgQ23IaN6G8`): `Omarion Hampton` (`LAC`) `O69.5 rush yds` `[-113]`; `David Njoku` (`LAC`) `First TD` `[+2000]`
- **Chris Welsh** (`CgQ23IaN6G8`): `Ladd McConkey` (`LAC`) `O54.5 rec yds`; `Omarion Hampton` (`LAC`) `Anytime TD` `[+105]`
- **Sean Koerner** (`QXmr71AaHWA`): `Quentin Johnston` (`LAC`) `Anytime TD` `[+390]`; `Fernando Mendoza` (`LV`) `Anytime TD` `[+350]`
- *(Context SGP)*: **Seth Woolcock** (`yqgWTehwYeU`): `LV -2.5 / Ashton Jeanty O26.5 rec yds` `[+228]`.

### `BUF@GB` (Sun 17:20 PT) — 11 New Picks *(Caveat: Josh Jacobs Q [GB])*
- **Simon Hunter** (`t8pR8gLOnP0`): `BUF -2.5` **[BEST BET]**
- **Joe Gibbs** (`drupChXqnE0`): `GB spread` *(line not stated)*
- **Will Hill** (`vYDh-gnsFyw`): `GB +8.5 teaser leg`
- **Scott Bogman** (`2ArYeaeC8J8`): `Josh Allen` (`BUF`) `O0.5 INT` `[-118]`; `Christian Watson` (`GB`) `O28.5 longest rec` `[-118]`
- **Chris Welsh** (`2ArYeaeC8J8`): `Josh Allen` (`BUF`) `U30.5 rush yds`; `Savion Williams` (`GB`) `O11.5 rec yds`
- **Andrew Erickson** (`CgQ23IaN6G8`): `Jordan Love` (`GB`) `O1.5 pass TDs` `[-150]`
- **Gilles Gallant** (`QXmr71AaHWA`): `DJ Moore` (`BUF`) `Anytime TD` `[+200]`
- **Grant Neiffer** (`QXmr71AaHWA`): `Tucker Kraft` (`GB`) `Anytime TD` `[+240]`
- **Sean Koerner** (`QXmr71AaHWA`): `Khalil Shakir` (`BUF`) `Anytime TD` `[+300]`
- *(Context SGP)*: **BettingPros (both hosts)** (`2ArYeaeC8J8`): `Josh Allen O0.5 INT / Savion Williams O11.5 Rec Yds / Ty Johnson U Receptions` `[~+400]`.

### `DEN@NYJ` (Sun 10:00 PT) — 11 New Picks
- **Evan Abrams** (`C5oERPk5u2I`): `NYJ +3` **[BEST BET]**
- **Stuckey** (`C5oERPk5u2I`): `NYJ +3.5`; `NYJ +8.5 teaser leg`
- **Sharp or Square (both hosts)** (`t8pR8gLOnP0`): `NYJ +3`; `NYJ ML`
- **Seth Woolcock** (`yqgWTehwYeU`): `DEN -2.5` **[BEST BET]**
- **Andrew Erickson** (`yqgWTehwYeU`): `DEN -2.5` **[BEST BET]**
- **Rich Hribar** (`drupChXqnE0`): `RJ Harvey` (`DEN`) `O22.5 rec yds`
- **Sean Koerner** (`QXmr71AaHWA`): `RJ Harvey` (`DEN`) `Anytime TD` `[+350]`; `Braelon Allen` (`NYJ`) `Anytime TD` `[+200]`
- **Chris Welsh** (`CgQ23IaN6G8`): `Pat Bryant` (`DEN`) `Anytime TD` `[+350]`

### `IND@PHI` (Sun 10:00 PT) — 11 New Picks *(Caveat: Dallas Goedert OUT [PHI])*
- **Stuckey** (`C5oERPk5u2I`): `IND +2.5` **[BEST BET]**
- **Sharp or Square (both hosts)** (`t8pR8gLOnP0`): `IND +2.5`
- **Chad Millman** (`t8pR8gLOnP0`): `IND ML`
- **Lock & Cash (Jeff Nobby)** (`gGHEdw1Khdg`): `IND +8.5 teaser leg` **[BEST BET]**
- **Andrew Erickson** (`yqgWTehwYeU`): `OVER 41.5` **[BEST BET]**
- **Seth Woolcock** (`yqgWTehwYeU`): `OVER 41.5` **[BEST BET]**
- **Todd Wishnev** (`vYDh-gnsFyw`): `OVER 41.5` **[BEST BET]**
- **Warren Sharp** (`drupChXqnE0`): `Jonathan Taylor` (`IND`) `O71.5 rush yds` **[BEST BET]** *(conditional on Seth McGowan out)*
- **Andrew Erickson** (`CgQ23IaN6G8`): `Anthony Richardson Sr.` (`IND`) `Anytime TD` `[+200]`
- **Gilles Gallant** (`QXmr71AaHWA`): `Anthony Richardson Sr.` (`IND`) `Anytime TD` `[+250]`; `Joe Milton III` (`PHI`) `Anytime TD` `[+300]`

### `KC@CIN` (Sun 10:00 PT) — 11 New Picks
- **Stuckey** (`C5oERPk5u2I`): `CIN +3` `[-115]`
- **Will Hill** (`vYDh-gnsFyw`): `CIN +2.5`
- **Steve Fezzik** (`vCI3kcP1cy4`): `KC -2.5`
- **Stormy Buonantony** (`vYDh-gnsFyw`): `KC -2.5`
- **Andrew Erickson** (`CgQ23IaN6G8`): `Josh Downs` (`KC`) `O48.5 rec yds`
- **Rich Hribar** (`drupChXqnE0`): `Travis Kelce` (`KC`) `O19.5 longest rec` `[-115]`; `Patrick Mahomes` (`KC`) `O11.5 rush yds` *(bonus pivot)*
- **Gilles Gallant** (`QXmr71AaHWA`): `Tee Higgins` (`CIN`) `Anytime TD` `[+180]` **[BEST BET]**; `Travis Kelce` (`KC`) `Anytime TD` `[+235]`
- **Sean Koerner** (`QXmr71AaHWA`): `Travis Kelce` (`KC`) `Anytime TD` `[+235]` **[BEST BET]**
- **Seth Woolcock** (`yqgWTehwYeU`): `Emmett Johnson` (`KC`) `Anytime TD` `[+470]`

### `HOU@WAS` (Sun 10:00 PT) — 9 New Picks
- **Doug Kezirian** (`C5oERPk5u2I`): `WAS +3` **[BEST BET]**
- **Gil Alexander** (`vYDh-gnsFyw`): `WAS +3`
- **Steve Fezzik** (`vCI3kcP1cy4`): `HOU -2.5`
- **Andrew Erickson** (`yqgWTehwYeU`): `OVER 44.5`
- **Chris Welsh** (`CgQ23IaN6G8`): `C.J. Stroud` (`HOU`) `O1.5 pass TDs`; `Woody Marks` (`HOU`) `O15.5 rec yds`; `Xavier Hutchinson` (`HOU`) `First TD` `[+1500]`
- **Grant Neiffer** (`QXmr71AaHWA`): `Stefon Diggs` (`WAS`) `Anytime TD` `[+230]`; `Dalton Schultz` (`HOU`) `Anytime TD` `[+370]`

### `ATL@CLE` (Sun 10:00 PT) — 7 New Picks *(Caveat: Andy Dalton starts [Penix IR]; Quinshon Judkins OUT [CLE])*
- **Stuckey** (`C5oERPk5u2I`): `ATL +3.5` **[BEST BET]**
- **Lock & Cash (Jeff Nobby)** (`gGHEdw1Khdg`): `ATL +3.5` **[BEST BET]**
- **Steve Fezzik** (`vCI3kcP1cy4`): `ATL +3.5`
- **Will Hill** (`vYDh-gnsFyw`): `ATL +3.5`
- **VSiN (speaker not attributable)** (`mjBFefBEAtk`): `ATL +4`
- **Grant Neiffer** (`QXmr71AaHWA`): `Harold Fannin Jr.` (`CLE`) `Anytime TD` `[+270]`; `Drake London` (`ATL`) `Anytime TD` `[+300]`

### `TEN@DET` (Sun 10:00 PT) — 7 New Picks *(Caveat: Gibbs Q [ankle, DNP/DNP/Limited])*
- **Simon Hunter** (`t8pR8gLOnP0`): `TEN +9.5`
- **Joe Holka** (`u7v8m59v8hM`): `TEN +9.5`; `UNDER 54.5`
- **Stormy Buonantony** (`vYDh-gnsFyw`): `TEN +15.5 teaser leg`; `OVER 48.5 teaser leg` *(same-game 6-pt teaser)*
- **Sean Koerner** (`QXmr71AaHWA`): `Sam LaPorta` (`DET`) `Anytime TD` `[+185]`; `Cam Ward` (`TEN`) `Anytime TD` `[+500]`

### `NO@CAR` (Sun 10:00 PT) — 6 New Picks *(Caveat: Spencer Rattler starts [Shough OUT, shoulder])*
- **Todd Wishnev** (`vYDh-gnsFyw`): `CAR -5.5`; `CAR +0.5 teaser leg`
- **Andrew Erickson** (`CgQ23IaN6G8`): `Spencer Rattler` (`NO`) `U31.5 pass attempts` **[BEST BET]**; `Audric Estime` (`NO`) `Anytime TD` `[+300]`
- **Grant Neiffer** (`QXmr71AaHWA`): `Noah Fant` (`NO`) `Anytime TD` `[+550]`; `Jalen Coker` (`CAR`) `Anytime TD` `[+210]`

### `TB@BAL` (Sun 10:00 PT) — 6 New Picks
- **Andrew Erickson** (`yqgWTehwYeU`): `TB ML`
- **Stuckey** (`C5oERPk5u2I`): `TB +8.5 teaser leg`
- **Will Hill** (`vYDh-gnsFyw`): `TB +8.5 teaser leg`
- **Chris Welsh** (`CgQ23IaN6G8`): `Emeka Egbuka` (`TB`) `O3.5 receptions` `[-120]`
- **Gilles Gallant** (`QXmr71AaHWA`): `Zay Flowers` (`BAL`) `Anytime TD` `[+180]`; `Jalen McMillan` (`TB`) `Anytime TD` `[+750]`

### `CHI@MIA` (Sun 10:00 PT) — 5 New Picks *(Caveat: MIA QB unresolved [Malik Willis Q vs Kyle McCord]; D'Andre Swift Q [CHI]; Colston Loveland OUT [CHI])*
- **Lock & Cash (Jeff Nobby)** (`gGHEdw1Khdg`): `CHI -17`
- **Steve Fezzik** (`vCI3kcP1cy4`): `MIA 4Q +3.5`
- **Sean Koerner** (`QXmr71AaHWA`): `Zavion Thomas` (`CHI`) `Anytime TD` `[+500]`; `Salvon Ahmed` (`CHI`) `Last TD` `[+3000]`; `Chris Bell` (`MIA`) `Anytime TD` `[+700]`

### `NYG@SEA` (Sun 13:25 PT) — 4 New Picks
- **Lock & Cash (Jeff Nobby)** (`gGHEdw1Khdg`): `SEA -1.5 teaser leg` **[BEST BET]**
- **Andrew Erickson** (`CgQ23IaN6G8`): `Malachi Fields` (`NYG`) `U2.5 receptions`
- **Gilles Gallant** (`QXmr71AaHWA`): `Isaiah Likely` (`NYG`) `Anytime TD` `[+310]`; `Emanuel Wilson` (`SEA`) `Anytime TD` `[+550]`

---

## 4. NEW Pass 3 Leans by Game (28 Total)

- **`CHI@MIA`**: `MIA +15.5` conditional on Willis (Doug Kezirian, `C5oERPk5u2I`); `CHI -17` (VSiN, `mjBFefBEAtk`)
- **`NO@CAR`**: `NO +6` (Stuckey, `C5oERPk5u2I`); `NO +5.5` (Lock & Cash, `gGHEdw1Khdg`)
- **`DEN@NYJ`**: `NYJ +3` (Doug Kezirian, `C5oERPk5u2I`; Lock & Cash, `gGHEdw1Khdg`)
- **`KC@CIN`**: `CIN +3` (Evan Abrams, `C5oERPk5u2I`); `KC ML` (Lock & Cash, `gGHEdw1Khdg`); `KC -2.5` (VSiN, `mjBFefBEAtk`)
- **`LAR@SF`**: `LAR +6` (Evan Abrams, Doug Kezirian pick'em, `C5oERPk5u2I`)
- **`TB@BAL`**: `BAL -2.5` (Doug Kezirian, `C5oERPk5u2I`); `UNDER 43.5` (Lock & Cash, `gGHEdw1Khdg`); `TB +8.5` Wong teaser (Steve Fezzik, `vgP2Lfx-zio`)
- **`TEN@DET`**: `OVER` (Doug Kezirian, `C5oERPk5u2I`); `OVER 54.5` (VSiN, `mjBFefBEAtk`)
- **`NYG@SEA`**: `SEA -7/-7.5` (Stuckey, `C5oERPk5u2I`; Simon Hunter pick pool, `t8pR8gLOnP0`)
- **`BUF@GB`**: `GB ML` parlay leg w/ IND ML (Doug Kezirian, `C5oERPk5u2I`); `BUF -2.5` (Scott Bogman, `2ArYeaeC8J8`; Lock & Cash, `gGHEdw1Khdg`); `GB ML` (Chris Welsh, `2ArYeaeC8J8`)
- **`PIT@JAX`**: `JAX -6.5` (Doug Kezirian, `C5oERPk5u2I`; VSiN, `mjBFefBEAtk`); `PIT +6.5` (Scott Bogman, `s5oTYfX69DI`); `OVER 38` (Chris Welsh, `s5oTYfX69DI`)
- **`HOU@WAS`**: `WAS +3` (Evan Abrams, `C5oERPk5u2I`); `OVER 45` (VSiN, `mjBFefBEAtk`)
- **`LAC@LV`**: `LV -3` (Lock & Cash, `gGHEdw1Khdg`)
- **`IND@PHI`**: `UNDER` (Dr. Bob via Gil Alexander, `vgP2Lfx-zio`)

---

## 5. Pass 3 Line-Move Flags ($\ge 1.0$ pt vs `public/schedule.json`)

| Game | Market | Spoken Line | `schedule.json` | Diff | Speaker / Episode |
|---|---|---|---|---|---|
| `TEN@DET` | spread | `TEN +9.5` | `TEN +8.5` | **1.0** | Simon Hunter (`t8pR8gLOnP0`), Joe Holka (`u7v8m59v8hM`) |
| `LAR@SF` | spread | `LAR +6.5` | `LAR +5.5` | **1.0** | Sharp or Square (`t8pR8gLOnP0`), Steve Fezzik (`vCI3kcP1cy4`), Lock & Cash (`gGHEdw1Khdg`), VSiN (`mjBFefBEAtk`) |
| `LAC@LV` | spread | `LV -2.5` | `LV -3.5` | **1.0** | Doug Kezirian (`C5oERPk5u2I`), Steve Fezzik (`vCI3kcP1cy4`), Gil Alexander (`vYDh-gnsFyw`) |
| `LAC@LV` | total | `OVER 42.5` | `43.5` | **1.0** | Andrew Erickson (`yqgWTehwYeU`) |
| `ATL@CLE` | spread | `ATL +3.5` | `ATL +4.5` | **1.0** | Stuckey (`C5oERPk5u2I`), Steve Fezzik (`vCI3kcP1cy4`), Will Hill (`vYDh-gnsFyw`), Lock & Cash (`gGHEdw1Khdg`) |

---

## 6. Verifier Output & Roster-Gate Confirmation

- **Verifier (`scripts/master-intel/verify_staging_quotes.py` across all 14 NEW Pass 3 files)**:
  - Exit code `0`: **132/132 `quote OK`**, **ZERO `quote MISS`** lines.
  - Full log: [verifier_output_pass3.txt](file:///E:/dev/projects/NFL_Dashboard/scratch/parakeet-w14/verifier_output_pass3.txt).
- **Roster Gate (`youtube_digest_from_staging.py`)**: **ZERO team conflicts** across all 185 active picks (`dropped`: strictly 10 `MIN@NE is final` + 7 `Brandon Anderson` season-wide exclusion).

---

## 7. Part B: Local Article & Props Review Summary (Zero Supabase Writes)

Because this run strictly enforces **zero Supabase writes**, `agents/research-intel-ingest.js` was NOT executed. Local review snapshots were already refreshed today at `10:00 AM PT`:
- **`article-intel-review-latest.json`** (`generated_at: 2026-12-12T18:00:01.833Z`): `468` article records assessed, `149` explicit analyst selection mentions (`100` unique), `6` actual picks, `25` unresolved pick-oriented records.
- **`player-props-intel-latest.json`** (`generated_at: 2026-12-12T18:00:20.674Z`): `10` Sunday/MNF props across 5 games:
  - `ATL@CLE`: `Bijan Robinson` — Adam Burke (VSiN) *(Andy Dalton starts [Penix IR])*
  - `IND@PHI`: `Tyler Warren` — Adam Burke (VSiN) *(Dallas Goedert OUT [PHI])*
  - `LAC@LV`: `Justin Herbert` — Adam Burke (VSiN); `Omarion Hampton` — Josh Shepardson (Sharp Football); `Brock Bowers` — ESPN NFL panel *(Brock Bowers Q [LV]; Kimani Vidal OUT [LAC])*
  - `TEN@DET`: `Jameson Williams` — Josh Shepardson (Sharp Football) *(Gibbs Q [ankle])*
  - `KC@CIN`: `Josh Downs` — Josh Shepardson (Sharp Football) & ESPN NFL panel
  - `BUF@GB`: `Matthew Golden` — Zachary Cohen (VSiN); `Savion Williams` — ESPN NFL panel *(Josh Jacobs Q [GB])*

---

## 8. Cost & Guardrails Confirmation

- **API Spend**: **$0.00** (Omny API transcripts + local Parakeet GPU ASR only; zero Gemini/AssemblyAI/OpenAI/Anthropic API calls).
- **Supabase**: **Zero writes** (did not run `research-intel-ingest.js` or any Supabase mutator).
- **Git / Promotion**: Zero git operations, zero promotions, digest status remains `pending_andy_review`.
- **Remaining / Blocked Items**: 2 Friday VSiN Prop Points YouTube videos (`KR5hEvArPfM` and `ys7bDAiVmeA`) returned HTTP 403/429 on audio and captions download and were not extracted.
