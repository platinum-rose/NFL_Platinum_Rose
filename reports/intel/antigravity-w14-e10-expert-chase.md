# Week 14 E10 Expert Chase Report (Podcasts & Articles)

- **Generated**: `2026-12-12T11:33:00-08:00` (Saturday Week 14)
- **Active 14-Game Slate**: `TEN@DET`, `DEN@NYJ`, `NO@CAR`, `KC@CIN`, `CHI@MIA`, `ATL@CLE`, `IND@PHI`, `HOU@WAS`, `TB@BAL`, `LAC@LV`, `NYG@SEA`, `LAR@SF`, `BUF@GB` (SNF), `PIT@JAX` (MNF). **TNF `MIN@NE` FINAL: MIN 10–9 NE** (excluded). Byes: `ARI`, `DAL`.
- **Window**: Content published `2026-12-07` or later clearly referring to NFL 2026 Week 14.
- **MIA QB Check (Sat 12/12 11:20 AM PT)**: **Still unresolved** — `Malik Willis` is QUESTIONABLE (designated to return from IR, limited practice splitting reps with `Kyle McCord`); Miami has until the Saturday afternoon roster deadline to activate him off IR. *(Sources: Sports Illustrated / NBC Sports / MiamiDolphins.com Week 14 injury reports.)*
- **Output File Created**: [reviewed-podcast-picks.json](file:///E:/dev/projects/NFL_Dashboard/data/intel/articles/2026-w14/reviewed-podcast-picks.json) (did not previously exist; created with `sources[]` schema matching `data/intel/articles/2026-w11/reviewed-podcast-picks.json` — 9 verified source blocks across 7 analysts).
- **Roster Verification**: Every player name and team affiliation below verified against [espn-full-rosters-latest.json](file:///E:/dev/projects/NFL_Dashboard/data/nfl-rosters/espn-full-rosters-latest.json) and [roster-map-latest.json](file:///E:/dev/projects/NFL_Dashboard/data/nfl-rosters/roster-map-latest.json) (e.g., `Mike Evans` = `SF`, `Josh Downs` = `KC`, `David Njoku` = `LAC`, `Anthony Richardson Sr.` = `IND`, `Joe Milton III` = `PHI`, `Stefon Diggs` = `WAS`/`WSH`, `DJ Moore` = `BUF`, `Isaiah Likely` = `NYG`).
- **Mandatory Caveats Applied (Sat 12/12 10:45 AM PT)**:
  - `NO@CAR`: **"Spencer Rattler starts (Shough OUT, shoulder)"**
  - `ATL@CLE`: **"Andy Dalton starts (Penix IR)"**; `Quinshon Judkins` OUT (`CLE`)
  - `CHI@MIA`: **"MIA QB unresolved: Malik Willis Q (IR activation by Sat) vs Kyle McCord"**; `D'Andre Swift` Q (`CHI`), `Colston Loveland` OUT (`CHI`)
  - `TEN@DET`: **"Gibbs Q (ankle, DNP/DNP/Limited)"**
  - `BUF@GB`: `Josh Jacobs` Q (`GB`)
  - `LAC@LV`: `Brock Bowers` Q (`LV`), `Kimani Vidal` OUT (`LAC`)
  - `LAR@SF`: `Deebo Samuel` + `Mike Evans` Q (`SF`)
  - `IND@PHI`: `Dallas Goedert` OUT (`PHI`)
- **Total Paid API Spend**: **$0.00** (Omny API transcripts + local Parakeet GPU ASR + public RSS/web checks).

---

## Executive Summary Table (All 17 Missing Preferred Experts)

| # | Preferred Expert | Status | Standalone Picks Found | Non-Standalone / Context Items Found | Action Taken / Gate Disposition |
|---|---|---|---|---|---|
| 1 | **Doug Kezirian** | **CARD FOUND** | **2** (`LV -2.5 -115` [Bowers Q / Vidal OUT], `WAS +3`) | 1 **parlay leg** (`GB ML` w/ Stuckey's `IND ML`, `+380`); leans (`NYJ +3`, `BAL -2.5`, `JAX -6.5`, `TEN@DET OVER`, `LAR +6` pick'em) | Added to `reviewed-podcast-picks.json` (Omny timestamps) |
| 2 | **Collin Wilson** | **NO WEEK 14 CARD FOUND** | 0 | 0 (100% NCAAF Bowl Season articles Dec 4–7) | Move to `experts_no_card` |
| 3 | **Jason Radowitz** | **NO WEEK 14 CARD FOUND** | 0 | 0 (latest BettingPros article `2026-11-17` NCAAF MACtion; last NFL `2026-11-09` W10) | Move to `experts_no_card` |
| 4 | **Rich Hribar** | **CARD FOUND** | **4** (`Travis Kelce` O19.5 longest rec `-115`, `RJ Harvey` O22.5 rec yds, `Brock Bowers` O63.5 rec yds [Q], `Patrick Mahomes` O11.5 rush yds [bonus pivot]) | 15 Week 14 Fantasy Football Worksheet articles on Sharp Football (paywalled / fantasy) | Added to `reviewed-podcast-picks.json` (Parakeet ASR timestamps) |
| 5 | **Scott Bogman** | **CARD FOUND** | **4** (`Josh Allen` O0.5 INT `-118`, `Christian Watson` O28.5 longest rec `-118`, `Mason Rudolph` O181.5 pass yds `+138`, `Darnell Washington` U12.5 rec yds `-115`) | 2 SGPs (BettingPros SNF & MNF), leans (`BUF -2.5`, `PIT +6.5`, `UNDER` SNF/MNF), score forecasts (`BUF 24-21`, `JAX 20-17`) | Added to `reviewed-podcast-picks.json` (Omny timestamps) |
| 6 | **Kendra Middleton** | **CONTEST CARD ONLY (0 standalone)** | **0** *(mentioned "1 play logged" at `01:43` without naming it)* | 5 **contest card** picks (`BUF -2.5` [her nomination], `IND +2.5`, `CIN +2.5`, `NYG +7.5`, `NYJ +3.5`); vetoed `NYJ +3.5` initially; nominated `LAR +5.5` (vetoed) | Recorded as `evidence_only` in `reviewed-podcast-picks.json`; move to `experts_no_card` if gate requires standalone pick |
| 7 | **Chris Welsh** | **CARD FOUND** | **12** (SNF: `Josh Allen` U30.5 rush yds, `Savion Williams` O11.5 rec yds; Props: `Emeka Egbuka` O3.5 rec `-120`, `C.J. Stroud` O1.5 pass TDs, `Woody Marks` O15.5 rec yds, `Mike Evans` O3.5 rec [Q], `Ladd McConkey` O54.5 rec yds, `Xavier Hutchinson` 1st TD `+1500`, `Omarion Hampton` ATD `+105`, `Pat Bryant` ATD `+350`; MNF: `Trevor Lawrence` O224.5 pass yds, `Jaylen Warren` O2.5 rec `-112`) | 2 SGPs (SNF & MNF), leans (`GB ML`, `PIT@JAX OVER`), score forecasts (`GB 23-21`, `JAX 24-23`) | Added to `reviewed-podcast-picks.json` (Omny timestamps) |
| 8 | **Seth Woolcock** | **CARD FOUND** | **3** (`DEN -2.5`, `IND@PHI OVER 41.5` [Goedert OUT], `Emmett Johnson` ATD `+470`) | 2 **parlay legs** (Parlay of the Week `+228`: `LV -2.5 +100` + `Ashton Jeanty` O26.5 rec yds `-114`) | Added to `reviewed-podcast-picks.json` (Omny timestamps) |
| 9 | **Brandon Kravitz** | **CARD FOUND** | **1** (`NO@CAR`: `CAR 1Q Moneyline / Lead after 1Q +100` [Spencer Rattler starts]) | 1 **team total** (`TEN Team Total Over 23.5` [Gibbs Q]); 5 **contest card** picks (`CIN +2.5`, `IND +2.5`, `NYG +7.5`, `BUF -2.5`, `NYJ +3.5`); 1 dropped TNF bet (`NE +5.5`) | Added to `reviewed-podcast-picks.json` (Omny timestamps) |
| 10 | **Joe Madden** | **NO WEEK 14 CARD FOUND** | 0 | 0 (0 articles on BettingPros/RSS/`article-intel-review-latest.json`; historical repo citations were an Aug 2026 preseason ASR artifact for Matt Modi) | Move to `experts_no_card` |
| 11 | **John Ewing** | **NO WEEK 14 CARD FOUND** | 0 | BetMGM PR/betting-splits analyst (`@johnewing`, `twitter`-only in registry); no Action Network author page or public Week 14 pick card | Move to `experts_no_card` |
| 12 | **Ed Feng** | **NO WEEK 14 CARD FOUND (PAYWALLED)** | 0 | Public **winner forecasts** / power ratings on `thepowerrank.com/predictions/` (e.g., `SF` by 3.1, `BUF` by 3.4, `HOU` by 0.9, `KC` 0.0); betting picks/props **paywalled (not readable)**; 0 YouTube uploads since Dec 9 | Move to `experts_no_card` |
| 13 | **Sal Vetri** | **NO WEEK 14 CARD FOUND** | 0 | YouTube (`UC6oJruhkkXrws3HWqPfMHJw`) published fantasy-only videos Dec 8–10 (RB rankings, stashes, waivers); `@salbets_` on X not publicly readable without login/API | Move to `experts_no_card` |
| 14 | **Cody Brown** | **NO WEEK 14 CARD FOUND** | 0 | `https://bets.codybrownbetting.com/` is a JS-rendered app shell (not readable statically); `@CodyBrownBets` on X not publicly readable without login/API; 0 YouTube uploads | Move to `experts_no_card` |
| 15 | **The Prop Dealer** | **NO WEEK 14 CARD FOUND** | 0 | `twitter`/Discord/Whop-only (`@thepropdealer`); no public readable Week 14 card outside gated social/VIP channels | Move to `experts_no_card` |
| 16 | **The Prop Guru** | **NO WEEK 14 CARD FOUND** | 0 | `twitter`/Discord-only (`@thepropguru_`); no public readable Week 14 card outside gated social/VIP channels | Move to `experts_no_card` |
| 17 | **Marc Gartenberg** | **NO WEEK 14 CARD FOUND** | 0 | `twitter`-only (`@GBERGFF`); no public readable Week 14 card outside gated X feed | Move to `experts_no_card` |

---

## Detailed Expert-by-Expert Findings

### 1. Doug Kezirian — **CARD FOUND** (2 standalone picks, 1 parlay leg)
- **Source**: *The Action Network Sports Betting Podcast* — **"NFL Week 14 Betting Preview"** (with Stuckey & Evan Abrams)
- **URL**: https://omny.fm/shows/the-action-network-sports-betting-podcast/nfl-week-14-betting-preview-4 (YouTube: https://www.youtube.com/watch?v=C5oERPk5u2I)
- **Published**: `2026-12-10T00:12:04Z`
- **Verified Items**:
  1. **`LAC@LV` — Las Vegas Raiders -2.5 (-115)** — **Label: standalone pick** (`962s` / `16:02`, recapped `4512s` / `01:15:12`). Caveat: **Brock Bowers Q (LV); Kimani Vidal OUT (LAC)**. Quote: *"it's two and a half minus 115. So yeah, we can get you two and a half. I think it's a great bet."*
  2. **`HOU@WAS` — Washington Commanders +3** — **Label: standalone pick** (`4350s` / `01:12:30`, recapped `4512s` / `01:15:12`). Quote: *"Got yeah commanders plus three here um It's a flat three, you know, solid three here at DraftKings."*
  3. **`BUF@GB` — Green Bay Packers Moneyline** — **Label: parlay leg** (`3669s` / `01:01:09`, recapped `4097s` / `01:08:17`; `evidence_only: true`). Paired with Stuckey's `IND ML` for DraftKings Moneyline Underdog Parlay (`+380`). Caveat: **Josh Jacobs Q (GB)**.
  4. **Leans / Pick'em (not standalone)**: `NYJ +3` (`1935s`), `LAR +6` pick'em (`2714s`), `BAL -2.5` (`2903s`), `TEN@DET OVER` (`3139s`, Gibbs Q), `JAX -6.5` (`4053s`), `MIA +15.5` conditional on Willis (`393s`, MIA QB unresolved).

### 2. Collin Wilson — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - Action Network Author Page (`__NEXT_DATA__`): https://www.actionnetwork.com/article/author/collin-wilson — Every Dec 2026 article is College Football Bowl Season (`2026-12-07T12:20:00Z` *College Football Bowl Season Betting Power Ratings*; `2026-12-07T11:31:56Z` *Wilson's Early Bet for Bowl Season*; `2026-12-06T16:56:22Z` *NCAAF Betting Power Ratings for Bowl Season*; `2026-12-04T23:39:29Z` *Texas Tech vs. Utah: 3 Bets for Big 12 Championship*).
  - Action Network Podcast RSS (`https://www.omnycontent.com/d/playlist/e73c998e-6e60-432f-8610-ae210140c5b1/390f52fb-437c-4290-bdaa-b3ec011d3fc8/2d9ae039-d4b2-4a37-8a77-b3ec011d3fce/podcast.rss`) — 0 NFL Week 14 appearances (only *Big Bets On Campus* CFB shows).
  - Local `article-intel-review-latest.json` (`2026-12-12T18:00:01Z`) — 0 NFL Week 14 articles.

### 3. Jason Radowitz — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - BettingPros Author Page: https://www.bettingpros.com/articles/author/jason-radowitz/ — Latest published date is `2026-11-17` (NCAAF Week 12 Tuesday MACtion); last NFL article was `2026-11-09` (Week 10).
  - BettingPros Full RSS Feed (`https://www.bettingpros.com/feed/`) — Checked all 12 NFL items published Dec 7–12, 2026: 0 authored by Jason Radowitz.
  - Local `article-intel-review-latest.json` (`2026-12-12T18:00:01Z`) — 0 articles.

### 4. Rich Hribar — **CARD FOUND** (4 standalone props)
- **Podcast Source**: *Sharp Football Analysis* — **"(42-19, 69% Lifetime) NFL Week 14 Best Bets & Player Props 2026: Bills-Packers, Chiefs-Bengals"**
- **URL**: https://www.youtube.com/watch?v=drupChXqnE0 (Published `2026-12-11T12:00:07Z`; local Parakeet ASR verified)
- **Verified Items**:
  1. **`KC@CIN` — `Travis Kelce` (`KC`) Over 19.5 Longest Reception (-115)** — **Label: standalone pick** (`979s` / `16:19`, https://www.youtube.com/watch?v=drupChXqnE0&t=979s).
  2. **`DEN@NYJ` — `RJ Harvey` (`DEN`) Over 22.5 Receiving Yards** — **Label: standalone pick** (`1091s` / `18:11`, https://www.youtube.com/watch?v=drupChXqnE0&t=1091s; notes `20.5` at BetMGM).
  3. **`LAC@LV` — `Brock Bowers` (`LV`) Over 63.5 Receiving Yards** — **Label: standalone pick** (`1284s` / `21:24`, https://www.youtube.com/watch?v=drupChXqnE0&t=1284s). Caveat: **Brock Bowers Q (LV) — conditional on active status; Kimani Vidal OUT (LAC)**.
  4. **`KC@CIN` — `Patrick Mahomes` (`KC`) Over 11.5 Rushing Yards** — **Label: standalone pick** (bonus pivot if Bowers sits, `1448s` / `24:08`, https://www.youtube.com/watch?v=drupChXqnE0&t=1448s).
- **Articles Checked**: 15 Week 14 *Fantasy Football Worksheet* articles on `sharpfootballanalysis.com` (`2026-12-09` to `2026-12-10`, captured in `article-intel-review-latest.json`) — paywalled / fantasy matchup notes, no betting card.

### 5. Scott Bogman — **CARD FOUND** (4 standalone props)
- **Source 1**: *BettingPros Podcast Ep. 1171 (SNF Preview)* — https://omny.fm/shows/bettingpros-podcast/nfl-week-14-snf-best-bets-can-the-packers-upset-the-bills-ep-1171 (YouTube: `2ArYeaeC8J8`, Published `2026-12-11T18:01:08Z`)
  1. **`BUF@GB` — `Josh Allen` (`BUF`) Over 0.5 Interceptions (-118)** — **Label: standalone pick** (`400s` / `06:40`). Caveat: **Josh Jacobs Q (GB)**.
  2. **`BUF@GB` — `Christian Watson` (`GB`) Over 28.5 Longest Reception (-118)** — **Label: standalone pick** (`594s` / `09:54`). Caveat: **Josh Jacobs Q (GB)**.
  - *Non-standalone*: Leans `BUF -2.5` & `UNDER 48.5` (`239s`, explicitly passed on sides/totals); **winner forecast** `BUF 24-21` (`1017s`); co-built 3-leg SGP (`868s`).
- **Source 2**: *BettingPros Podcast Ep. 1173 (MNF Preview)* — https://omny.fm/shows/bettingpros-podcast/nfl-monday-night-football-predictions-steelers-vs-jaguars-best-bets-player-props-ep-1173 (YouTube: `s5oTYfX69DI`, Published `2026-12-12T17:00:00Z`)
  3. **`PIT@JAX` — `Mason Rudolph` (`PIT`) Over 181.5 Passing Yards (+138)** — **Label: standalone pick** (`397s` / `06:37`).
  4. **`PIT@JAX` — `Darnell Washington` (`PIT`) Under 12.5 Receiving Yards (-115)** — **Label: standalone pick** (`622s` / `10:22`).
  - *Non-standalone*: Leans `PIT +6.5` & `UNDER` (`86s`); **winner forecast** `JAX 20-17` (`965s`); co-built 3-leg SGP (`847s`).

### 6. Kendra Middleton — **CONTEST CARD ONLY (0 standalone picks named)**
- **Source**: *The Favorites Sports Betting Podcast* — **"Head Coach Hot Seats & Kumbaya Picks | NFL Week 14 Preview"** (with Brandon Kravitz, Emerson Lotzia, Evan Abrams, Dr. David Chao)
- **URL**: https://omny.fm/shows/the-favorites-sports-betting-podcast/head-coach-hot-seats-kumbaya-picks-nfl-week-14-preview (Published `2026-12-10T18:00:05Z`)
- **Findings**:
  - At `01:43` (`103s`), Middleton stated she had only **"one"** personal play logged on the week, hating the slate, and never named which single game was her personal wager.
  - **Contest Card (DraftKings Final Five — Label: contest card, `evidence_only: true`)**:
    - `BUF@GB`: `BUF -2.5` (`3661s` / `01:01:01` — explicitly finalized as **"Kendra's play"** at `4241s`; Caveat: **Josh Jacobs Q (GB)**)
    - `IND@PHI`: `IND +2.5` (`2693s` / `44:53`, consensus; Caveat: **Dallas Goedert OUT (PHI)**)
    - `KC@CIN`: `CIN +2.5` (`4241s`, Kravitz nomination)
    - `NYG@SEA`: `NYG +7.5` (`4241s`, Lotzia nomination)
    - `DEN@NYJ`: `NYJ +3.5` (`4241s`, Kravitz nomination via Evan tiebreak; Middleton had vetoed it at `2235s`)
  - Also nominated `LAR +5.5` (`3264s`, vetoed by Kravitz; Caveat: **Deebo Samuel + Mike Evans Q (SF)**).

### 7. Chris Welsh — **CARD FOUND** (12 standalone props)
- **Source 1**: *BettingPros Ep. 1171 (SNF Preview)* (`2ArYeaeC8J8`, Published `2026-12-11T18:01:08Z`)
  1. **`BUF@GB` — `Josh Allen` (`BUF`) Under 30.5 Rushing Yards** — **Label: standalone pick** (`462s` / `07:42`). Caveat: **Josh Jacobs Q (GB)**.
  2. **`BUF@GB` — `Savion Williams` (`GB`) Over 11.5 Receiving Yards** — **Label: standalone pick** (`868s` / `14:28`). Caveat: **Josh Jacobs Q (GB)**.
- **Source 2**: *BettingPros Ep. 1172 (Top 10 Player Props)* — https://omny.fm/shows/bettingpros-podcast/nfl-week-14-best-player-prop-bets-10-expert-picks-anytime-first-touchdown-scorers-ep-1172 (YouTube: `CgQ23IaN6G8`, Published `2026-12-12T00:00:00Z`)
  3. **`TB@BAL` — `Emeka Egbuka` (`TB`) Over 3.5 Receptions (-120)** — **Label: standalone pick** (`422s`).
  4. **`HOU@WAS` — `C.J. Stroud` (`HOU`) Over 1.5 Passing Touchdowns** — **Label: standalone pick** (`681s`).
  5. **`HOU@WAS` — `Woody Marks` (`HOU`) Over 15.5 Receiving Yards** — **Label: standalone pick** (`972s`).
  6. **`LAR@SF` — `Mike Evans` (`SF`) Over 3.5 Receptions** — **Label: standalone pick** (`1369s`, favorite of the week). Caveat: **Deebo Samuel + Mike Evans Q (SF)**.
  7. **`LAC@LV` — `Ladd McConkey` (`LAC`) Over 54.5 Receiving Yards** — **Label: standalone pick** (`1622s`). Caveat: **Brock Bowers Q (LV); Kimani Vidal OUT (LAC)**.
  8. **`HOU@WAS` — `Xavier Hutchinson` (`HOU`) First Touchdown (+1500)** — **Label: standalone pick** (`1932s`).
  9. **`LAC@LV` — `Omarion Hampton` (`LAC`) Anytime Touchdown (+105)** — **Label: standalone pick** (`2094s`). Caveat: **Brock Bowers Q (LV); Kimani Vidal OUT (LAC)**.
  10. **`DEN@NYJ` — `Pat Bryant` (`DEN`) Anytime Touchdown (+350)** — **Label: standalone pick** (`2094s`).
- **Source 3**: *BettingPros Ep. 1173 (MNF Preview)* (`s5oTYfX69DI`, Published `2026-12-12T17:00:00Z`)
  11. **`PIT@JAX` — `Trevor Lawrence` (`JAX`) Over 224.5 Passing Yards** — **Label: standalone pick** (`593s`).
  12. **`PIT@JAX` — `Jaylen Warren` (`PIT`) Over 2.5 Receptions (-112)** — **Label: standalone pick** (`801s`).

### 8. Seth Woolcock — **CARD FOUND** (3 standalone picks, 2 parlay legs)
- **Source**: *BettingPros Ep. 1170 (10 Best Bets)* — https://omny.fm/shows/bettingpros-podcast/nfl-week-14-betting-guide-best-bets-spreads-game-totals-player-props-ep-1170 (YouTube: `yqgWTehwYeU`, Published `2026-12-10T19:12:04Z`)
- **Verified Items**:
  1. **`DEN@NYJ` — Denver Broncos -2.5** — **Label: standalone pick** (`818s` / `13:38`, recapped `2106s`).
  2. **`IND@PHI` — Over 41.5** — **Label: standalone pick** (`1983s` / `33:03`, recapped `2106s`). Caveat: **Dallas Goedert OUT (PHI)**.
  3. **`KC@CIN` — `Emmett Johnson` (`KC`) Anytime Touchdown (+470)** — **Label: standalone pick** (`1756s` / `29:16`, recapped `2106s`).
  4. **`LAC@LV` — Las Vegas Raiders -2.5 (+100) + `Ashton Jeanty` (`LV`) Over 26.5 Receiving Yards (-114)** — **Label: parlay leg** (`1508s` / `25:08`, Parlay of the Week `+228`; `evidence_only: true`). Caveat: **Brock Bowers Q (LV); Kimani Vidal OUT (LAC)**.
- **Articles Checked**: BettingPros author page (`https://www.bettingpros.com/articles/author/seth-woolcock/`) and BettingPros RSS (`https://www.bettingpros.com/feed/`) — 0 Week 14 written articles.

### 9. Brandon Kravitz — **CARD FOUND** (1 standalone pick, 1 team total, 5 contest card picks)
- **Source**: *The Favorites Sports Betting Podcast* — **"Head Coach Hot Seats & Kumbaya Picks | NFL Week 14 Preview"** (https://omny.fm/shows/the-favorites-sports-betting-podcast/head-coach-hot-seats-kumbaya-picks-nfl-week-14-preview, Published `2026-12-10T18:00:05Z`)
- **Verified Items**:
  1. **`NO@CAR` — Carolina Panthers 1Q Moneyline / Lead after 1Q (+100 / even money)** — **Label: standalone pick** (`2620s` / `43:40`). Caveat: **Spencer Rattler starts (Shough OUT, shoulder)**. Quote: *"you can get the Panthers at even money to just have a lead in the first quarter. I think that's the way to bet into this game."*
  2. **`TEN@DET` — Tennessee Titans Team Total Over 23.5** — **Label: team total** (`2019s` / `33:39`; `evidence_only: true`). Caveat: **Gibbs Q (ankle, DNP/DNP/Limited)**.
  3. **DraftKings Final Five** — **Label: contest card** (`evidence_only: true`): `CIN +2.5`, `IND +2.5` (Goedert OUT), `NYG +7.5`, `BUF -2.5` (Jacobs Q), `NYJ +3.5`.
  4. **Dropped (TNF FINAL)**: `MIN@NE` `NE +5.5` (`1823s` — MIN 10–9 NE FINAL).

### 10. Joe Madden — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - `https://www.bettingpros.com/articles/author/joe-madden/` (0 articles), BettingPros RSS `https://www.bettingpros.com/feed/` (0 items), `article-intel-review-latest.json` (0 items), web search `"Joe Madden" NFL Week 14 picks December 2026` (returns only Madden NFL 27 video game sims). Historical repo entries traced to Aug 26, 2026 preseason ASR mis-transcription of BettingPros host Matt Modi.

### 11. John Ewing — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - `preferred-experts-2026.json` tracks John Ewing as BetMGM (`@johnewing`, `"channels": ["twitter"]`).
  - `https://www.actionnetwork.com/article/author/john-ewing` returned HTTP 404.
  - Web search `"John Ewing" BetMGM NFL Week 14 December 2026` and `article-intel-review-latest.json` (`2026-12-12T18:00:01Z`) returned 0 standalone Week 14 pick cards (Ewing publishes BetMGM public betting splits/handle PR data on X, which is not readable without X API/login).

### 12. Ed Feng (The Power Rank) — **NO WEEK 14 CARD FOUND (PAYWALLED)**
- **Where We Looked**:
  - YouTube RSS (`UCG-raMW5tCoE9vsm0LppXzA`): 0 uploads published since Dec 9, 2026.
  - `https://thepowerrank.com/predictions/` and web search `"Ed Feng" OR "The Power Rank" NFL Week 14 December 2026`: Public algorithm page shows only **winner forecasts** / projected margins (`KC@CIN` 0.0, `SF` by 3.1 over `LAR`, `BUF` by 3.4 over `GB`, `HOU` by 0.9 over `WAS`, `NE` by 1.3 over `MIN` [TNF]). Actual betting picks and prop recommendations are behind The Power Rank's paid subscriber paywall (**not readable**).

### 13. Sal Vetri (Sal Bets) — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - YouTube RSS (`UC6oJruhkkXrws3HWqPfMHJw`): Published 3 fantasy-only videos Dec 8–10 (`My Week 14 Running Backs Rankings and Tiers` `2026-12-10`, `7 Players You Need to Stash Now` `2026-12-09`, `10 Must Add Players` `2026-12-08`) — 0 betting pick videos.
  - `@salbets_` (`preferred-experts-2026.json` channel: `twitter`): X feed not publicly readable without login/API; web search `"Sal Vetri" OR "Sal Bets" NFL Week 14 picks December 2026` returned 0 public Week 14 betting cards.

### 14. Cody Brown — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - `https://bets.codybrownbetting.com/` (returned 16.4 KB JS-rendered app shell with 0 static Week 14 pick text).
  - `@CodyBrownBets` (`preferred-experts-2026.json` channel: `twitter`): X feed not publicly readable without login/API; no YouTube uploads; web search `"CodyBrownBets" OR "bets.codybrownbetting.com" Week 14 December 2026` returned no readable Week 14 picks.

### 15. The Prop Dealer — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - `preferred-experts-2026.json` tracks `@thepropdealer` exclusively under `"channels": ["twitter"]`.
  - Web search `"The Prop Dealer" NFL Week 14 picks OR props December 2026` and `"thepropdealer" NFL Week 14 December 2026`: Picks are distributed via gated X/Discord/Whop channels (**not readable** publicly).

### 16. The Prop Guru — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - `preferred-experts-2026.json` tracks `@thepropguru_` exclusively under `"channels": ["twitter"]`.
  - Web search `"The Prop Guru" NFL Week 14 picks OR props December 2026` and `"thepropguru_" NFL Week 14 December 2026`: Picks are distributed via gated X/Discord channels (**not readable** publicly).

### 17. Marc Gartenberg — **NO WEEK 14 CARD FOUND**
- **Where We Looked**:
  - `preferred-experts-2026.json` tracks `@GBERGFF` exclusively under `"channels": ["twitter"]`.
  - Web search `"GBERGFF" OR "Marc Gartenberg" NFL Week 14 picks OR props December 2026` and `article-intel-review-latest.json`: 0 public readable Week 14 picks outside gated X feed.
