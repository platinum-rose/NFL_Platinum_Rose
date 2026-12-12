# Week 10 (2026) Thursday Podcast Sweep — Pass 2a Report (Mid-Week Lines & TNF Focus)

**Generated:** 2026-11-12 Midday PT (simulated 2026-11-12T13:43:00-08:00)  
**Target Slate:** NFL 2026 Week 10 (Thursday Update & TNF Slate)  
**TNF Status:** WAS @ NYG, Thursday 11/12 at 5:15 PM PT (MetLife Stadium, East Rutherford, NJ) — ACTIVE / NOT FINAL.  
**Byes:** Chicago Bears (CHI), Denver Broncos (DEN), Philadelphia Eagles (PHI), Tampa Bay Buccaneers (TB).  
**Cost:** **$0.00** API spend (zero paid APIs: no Gemini API, no `--run-gemini`, no AssemblyAI, no OpenAI; captions extracted via `youtube_transcript_api` and local Parakeet ASR v2 on RTX 3070).  
**Digest Output:** `data/podcasts/youtube-extracted-picks-2026-w10.json` (rebuilt from 10 staged Week 10 episodes: 67 picks, 33 leans, 1 dropped [roster conflict check on Reggie Virgil], 15 context [14 straight-up pick'em + 1 playoff combo], status: `pending_andy_review`). Backup saved at `data/podcasts/youtube-extracted-picks-2026-w10.json.bak-20261112-pre-pass2a`.

---

## 0. Step 0 Change Log (Pass 1 Staging Corrections)

Per instructions and verification against captions and Hard Rules:
1. `youtube-pLohunqs7es.json` @361s (NYG -1.5):
   - Changed `speaker` from `"Chad Millman"` to `"Sharp or Square (speaker not attributable)"` in `extracted_picks` and `quote_timestamps` to strictly adhere to Hard Rule 4 (speaker name not spoken at turn). Pick, line, and quote verified.
2. `youtube-gPvvFoj26CY.json` @1297s (Under 40.5) & @1302s (MIA +8.5 teaser leg):
   - Added note: `"rationale assumes a Jonathan Taylor trade that did not happen (Colts kept him)"`.
3. `youtube--_DSqkusksQ.json` (Futures, Rule 7):
   - Confirmed `game: null` for David Bailey DROY (@2014s, was `BUF@NYJ`), LV win total Under 7.5 (@2271s, was `SEA@LV`), and BAL division finish (@2408s, was `LAC@BAL`).
   - *Digest script observation:* In `youtube_digest_from_staging.py`, lines 91–92 associate picks by team (`by_team.get(team)`) if `team` is populated, assigning team-specific futures to their Week 10 game slot in the digest (`BUF@NYJ`, `SEA@LV`, `LAC@BAL`), while multi-team combos (`CAR / LV / CLE make_playoffs`) route directly to `context`. None were dropped.
4. Verifier check:
   - `python scripts/master-intel/verify_staging_quotes.py` confirmed 0 quote MISS lines across all 4 Pass 1 files.

---

## 1. Episode Table (Discovery & Disposition)

Checked channel feeds via `npm run youtube:sweep:capped -- --lookback-days 3` plus direct sweeps across YouTube.

| Episode ID | Show / Channel | Title | Published (PT) | Runtime | Captions / ASR Source | Status / Disposition | Reason / Notes |
|---|---|---|---|---|---|---|---|
| `youtube-T0GY7nhyhzs` | BettingPros | Early NFL BEST BETS & Survivor Pool Picks: Week 10 Predictions (2026) | Tue 11/10 12:59 PM | 23:49 (1429s) | 98.6% (`youtube_auto_captions`) | **Extracted (Pass 1)** (5 picks, 6 leans) | Fitzmaurice & Perrault. Recorded pre-trade deadline; predates Carson Beck announcement. |
| `youtube-gPvvFoj26CY` | Even Money Podcast | 2026 NFL Week 10 BETS! | Tue 11/10 07:07 AM | 26:07 (1567s) | 99.8% (`youtube_auto_captions`) | **Extracted (Pass 1)** (15 picks, 12 leans) | Ross Tucker & Steve Fezzik. Stated units and best bets. Flagged JT trade assumption on MIA@IND. |
| `youtube-pLohunqs7es` | Sharp or Square | NFL WEEK 10 BETS: Commanders-Giants, Vikings-Packers... | Tue 11/10 10:57 AM | 63:40 (3820s) | 99.7% (`youtube_auto_captions`) | **Extracted (Pass 1)** (6 picks, 4 leans) | Chad Millman & Simon Hunter. Simon Says (Cowboys +4.5), Chad's Choice (Steelers +3.5). |
| `youtube--_DSqkusksQ` | The Action Network Podcast | NFL Trade Deadline REACTIONS: NFL Futures To Bet NOW! | Tue 11/10 04:05 PM | 68:47 (4127s) | 99.5% (`youtube_auto_captions`) | **Extracted (Pass 1)** (5 picks/futures, 5 leans) | Brandon Kravitz & Brandon Anderson. Futures, DROY, win totals, division escalator. |
| `youtube-C4EGJDqCerY` | BettingPros | NFL Week 10 Early Picks & Line Movement Predictions (2026) | Mon 11/09 09:29 AM | 52:43 (3163s) | 99.2% (`youtube_auto_captions`) | **Extracted (Pass 2a)** (11 picks, 1 lean) | Andrew Erickson & Ryan Wormeli. Comprehensive game-by-game early lines; recorded pre-Cousins trade. |
| `youtube-lM-iEknXgHc` | Ross Tucker | 2026 NFL Week 10 PICKS & Trade Deadline REACTION! | Wed 11/11 02:45 AM | 28:04 (1684s) | 98.9% (`youtube_auto_captions`) | **Extracted (Pass 2a)** (14 straight-up picks) | Ross Tucker straight-up picks across all 14 games (`market: "pickem_pick"`, routed to `context`). |
| `youtube-3iNIqQKbRzc` | Sharp or Square | SHARP NFL Week 10 Bets: 49ers-Cowboys, Vikings-Packers... | Thu 11/12 04:19 AM | 66:10 (3970s) | 99.6% (`youtube_auto_captions`) | **Extracted (Pass 2a)** (7 picks, 2 leans) | Chad Millman & Simon Hunter. Thursday sharp calls, contest lines, teasers, and blowout bets. |
| `youtube-IDhp2X0rg0A` | Ross Tucker | 2026 NFL Week 10 PROP BETS & PARLAYS | Thu 11/12 06:17 AM | 25:36 (1536s) | 99.1% (`youtube_auto_captions`) | **Extracted (Pass 2a)** (6 picks/props) | Steve Fezzik & Ross Tucker. Fezzik Official Prop of the Week (Daniels U38.5 rush yds), 4Q underdogs. |
| `youtube-nIO5K0aAtMg` | BettingPros | 10 BEST BETS for NFL Week 10: Top Picks & Predictions to Make NOW (2026) | Thu 11/12 08:33 AM | 42:15 (2535s) | 99.3% (`youtube_auto_captions`) | **Extracted (Pass 2a)** (8 best bets/props) | Andrew Erickson & Seth Wilco. Best bets (+14.3u source), anytime TD long shot, player props. |
| `youtube-fs0pAxKtD10` | The Action Network | NFL Expert Bettors Build A Same Game Parlay For Commanders vs. Giants On Thursday Night Football! | Thu 11/12 10:14 AM | 23:25 (1405s) | 98.4% (Local Parakeet ASR v2) | **Extracted (Pass 2a)** (6 picks/props/SGP) | Nick Giffen, Sean Koerner, Gilles Gallant. Subtitles disabled; transcribed via local Parakeet ASR ($0). Full SGP breakdown. |
| `youtube-4HCcfQTkynE` | Sal Vetri | 5 Players I’m Panicking About in Fantasy Football Right Now | Tue 11/10 07:00 AM | 19:28 (1168s) | `youtube_auto_captions` | **Skipped** (0 picks) | Fantasy panic meter / trade value show; zero betting lines or market picks. |
| `youtube-UrxleLRT7Us` | Warren Sharp | NFL Week 9 Takeaways: Packers Expose Maye, Burrow Starts Hot | Mon 11/09 01:15 PM | 44:05 (2645s) | `youtube_auto_captions` | **Skipped** (0 picks) | Week 9 recap / film breakdown show; zero Week 10 picks (Matchups air Thu night, Best Bets Fri). |
| `youtube-zmKammHnWws` | The Action Network | Week 10 Fantasy Football Rankings & Waiver Wire Reactions | Tue 11/10 03:00 PM | 38:12 (2292s) | `youtube_auto_captions` | **Skipped** (0 picks) | Fantasy football rankings show; zero point spreads, totals, or betting markets. |
| `youtube-RzybLGnExxk` | Sharp or Square | Week 9 Recap & Initial Reaction | Mon 11/09 08:30 AM | 45:10 (2710s) | `youtube_auto_captions` | **Skipped** (0 picks) | Week 9 recap show; no Week 10 lines or wagers discussed. |
| `youtube-R7laK5Jk8kU` | Sal Vetri | Start/Sit Week 10 Fantasy Football | Wed 11/11 08:00 AM | 22:15 (1335s) | `youtube_auto_captions` | **Skipped** (0 picks) | Fantasy start/sit advice; zero betting content. |
| `youtube-08CccDQ4W-E` | Sal Vetri | Top 10 Waiver Wire Pickups Week 10 | Mon 11/09 06:30 AM | 18:40 (1120s) | `youtube_auto_captions` | **Skipped** (0 picks) | Fantasy waivers only. |
| `youtube-M-AkKTuhR7U` | Evan Miyakawa | College Basketball Analytics: Early Season Surprises | Wed 11/11 11:00 AM | 31:10 (1870s) | `youtube_auto_captions` | **Skipped** (0 picks) | College basketball content (non-NFL). |

---

## 2. Thursday Night Football: WAS @ NYG (Picks & Leans FIRST)

**Kickoff:** Thursday 11/12 at 5:15 PM PT (MetLife Stadium, East Rutherford, NJ).  
**Current Market:** NYG -2.0 to -2.5, Total 41.0. SuperContest Line: NYG -2.5. Heavy wind/rain expected.  
**Injury Fact Check:** McCarthy, Skattebo, Nabers, and Abdul Carter have NO injury designation (all practiced fully Wed). NYG LB Malik Harrison Q. WAS C Lucas Patrick and TE Yankoff OUT; Burks DNP Wed. McLaurin out for season.

### Active Official Picks & Best Bets
1. **The Action Network Consensus 3-Leg SGP (+950 DraftKings)** (`youtube-fs0pAxKtD10`):
   - Leg 1: **Commanders +2.5** (consensus vote, Dr. Nick Giffen model makes game a coin flip) (`@230s`).
   - Leg 2: **Stefon Diggs UNDER 38.5 Receiving Yards** (Sean Koerner, bad weather/wind suppresses passing depth) (`@918s`).
   - Leg 3: **Jayden Daniels Anytime TD (+280)** (Gilles Gallant, running upside in red zone, 2 rushing TDs vs NYG in W6) (`@1155s`, *Note: low-trust market: podcast ATD picks 10-54*).
2. **Steve Fezzik Official Prop of the Week** (`youtube-IDhp2X0rg0A` @1406s):
   - **Jayden Daniels UNDER 38.5 Rushing Yards** (**BEST BET**, Ross Tucker endorses).  
     *Quote:* `"So, tonight Jaden Daniels, I am going under 38 and a half rush yards."`  
     *Rationale:* Daniels ran 9 for 103 in the Week 6 tie, but Washington's coaching staff significantly scaled back designed QB runs to protect his health; subsequent 3 games produced only 10, 23, and 16 rushing yards.
3. **Steve Fezzik 4Q Underdog Spread** (`youtube-IDhp2X0rg0A` @1491s):
   - **Washington +0.5 4th Quarter (-125)**.  
     *Quote:* `"I'm going with Washington plus a half in the fourth quarter minus 125."`  
     *Rationale:* Trailing or close game script allows Washington backdoor / 4Q scoring opportunities against Giants prevent defense.
4. **Sean Koerner Player Prop** (`youtube-fs0pAxKtD10` @940s):
   - **Cam Skattebo UNDER 15.5 Rush Attempts**.  
     *Quote:* `"Scatterboo under 15 and a half rush attempts"`  
     *Rationale:* Devin Singletary and Patrick Ricard vulture short-yardage and early-down snaps; Skattebo coming off hamstring limitation with high risk of rotation.
5. **Gilles Gallant Touchdown Prop** (`youtube-fs0pAxKtD10` @1115s):
   - **Isaiah Likely Anytime TD (+220)**.  
     *Quote:* `"first one is going to be Isaiah Likely. I grabbed him at plus 220"`  
     *Rationale:* 6 TDs on season, leads team with 10 red zone targets; Commanders rank 32nd in pass DVOA vs tight ends. (*Note: low-trust market*).
6. **Dr. Nick Giffen Prop** (`youtube-fs0pAxKtD10` @460s):
   - **J.J. McCarthy Anytime TD**.  
     *Quote:* `"that's JJ McCarthy anytime touchdown I don't mind if you want to do first touchdown"`  
     *Rationale:* 3 scramble rushing touchdowns in 13 career starts; red zone mobility. (*Note: low-trust market*).
7. **Chad Millman / Sharp or Square** (`youtube-3iNIqQKbRzc` @650s & `youtube-pLohunqs7es` @361s):
   - **NYG -1.5** (*Line moved to -2.5*).  
     *Quote:* `"I bet the Giants at 1 and a half. It got up to two and a half."`  
     *Rationale:* Brian Daboll coaching edge on a short week; MetLife weather favors Giants' physical ground attack.
8. **Steve Fezzik & Ross Tucker Teaser Leg** (`youtube-gPvvFoj26CY` @931s, @941s):
   - **WAS +8.5 (6-point teaser leg, 2.0 units each)**. Teased through key numbers 3, 6, 7.

### TNF Straight-Up Pick'em
- **Ross Tucker** (`youtube-lM-iEknXgHc` @589s): **NYG straight-up to win**. Rationale: Giants eliminate turnovers at home and grind out a win.

### Leans
- **BettingPros (both hosts)** (`youtube-C4EGJDqCerY` @147s): **Lean WAS +1.5**. Andrew Erickson & Ryan Wormeli cite QB advantage with Daniels over McCarthy making his first home start.
- **Simon Hunter** (`youtube-3iNIqQKbRzc` @630s & `youtube-pLohunqs7es` @455s): **Lean WAS & OVER** on a full week, but passes on short-week Thursday; leans slightly toward Giants in prime time.
- **Steve Fezzik** (`youtube-gPvvFoj26CY` @917s): **Lean UNDER 41.5** (cashed Under 43.0 open).
- **Brandon Anderson** (`youtube--_DSqkusksQ` @2077s): **Lean Jayden Daniels rushing unders** going forward.

---

## 3. Picks by Game (Units & Best Bets Where Stated)

### NE @ DET (Munich, Germany — Sunday 6:30 AM PT)
- **Steve Fezzik** (`youtube-IDhp2X0rg0A` @1325s): **DET -2.5** (**SuperContest / Best Bet, 2 units double weight**). Spoken contest play.
- **Seth Wilco** (`youtube-nIO5K0aAtMg` @2481s): **DET -2.5** (**BEST BET**). Lions offense in indoor/controlled Munich environment outclasses banged-up Patriots defense.
- **Chad Millman** (`youtube-3iNIqQKbRzc` @3815s): **DET -2.5** (**BEST BET**). Reconfirms Pass 1 bet on Lions laying under a field goal.
- **Simon Hunter** (`youtube-pLohunqs7es` @560s): **DET -2.5**. Backs Lions defense ranking top-10 in scoring defense.
- **Andrew Erickson** (`youtube-C4EGJDqCerY` @358s): **NE +2.5**. Considers Patriots catching points in neutral-site Munich attractive.
- **Seth Wilco Long Shot Special** (`youtube-nIO5K0aAtMg` @2487s): **Reggie Virgil Anytime TD (+650)**. (*Note: low-trust market; roster mapping check flagged team context*).

### MIN @ GB
- **Simon Hunter** (`youtube-3iNIqQKbRzc` @3769s): **GB -3.0** (**BEST BET**). Jordan Love at home; Vikings QB uncertainty (Kirk Cousins acquired Tuesday, Wentz ankle, Brosmer).
- **Steve Fezzik** (`youtube-IDhp2X0rg0A` @1327s): **MIN +3.5** (**SuperContest Pick**). Backs Vikings catching more than a field goal.
- **Ross Tucker** (`youtube-lM-iEknXgHc` @1045s): **GB straight-up to win**.

### PIT @ CIN (Sunday Night Football)
- **Andrew Erickson** (`youtube-nIO5K0aAtMg` @2462s): **PIT +3.5** (**BEST BET + Moneyline sprinkle**). Rested Steelers off bye vs Bengals returning from Madrid without a bye.
- **Chad Millman** (`youtube-pLohunqs7es` @3778s): **PIT +3.5** (**CHAD'S CHOICE, BEST BET**). Re-emphasized on Thursday show.
- **Ross Tucker** (`youtube-gPvvFoj26CY` @1510s): **PIT +3.5** (**2.0 units**). Rested Steelers defense against travel-weary Bengals.
- **Brandon Kravitz** (`youtube--_DSqkusksQ` @4068s): **PIT +3.5**. Historical trend backing teams playing post-Europe opponents.
- **BettingPros lean** (`youtube-C4EGJDqCerY` @2768s): PIT +3.5 before it moves to 3.

### JAX @ TEN
- **Andrew Erickson** (`youtube-nIO5K0aAtMg` @2476s): **TEN +11.0** (**BEST BET, PolyMarket Pick**). Double-digit home dog in divisional game.
- **Steve Fezzik** (`youtube-gPvvFoj26CY` @1044s): **TEN +10.5** (**2.0 units, BEST BET**). Post-bye winless/near-winless ATS trend.
- **Ross Tucker** (`youtube-gPvvFoj26CY` @1076s): **TEN +10.5** (**2.0 units, BEST BET**).
- **Sharp or Square (both hosts)** (`youtube-3iNIqQKbRzc` @2132s): **JAX -9.5** (**Blowout Bet**). Both hosts bet Jaguars anticipating a blowout.
- **Ryan Wormeli** (`youtube-C4EGJDqCerY` @693s): **JAX -9.5**. Trevor Lawrence 13-4 ATS last 17 starts.

### MIA @ IND
- **Andrew Erickson** (`youtube-nIO5K0aAtMg` @2454s): **UNDER 39.5** (**BEST BET**). "Where points go to die." Kyle McCord starting for Dolphins.
- **Steve Fezzik** (`youtube-gPvvFoj26CY` @1297s): **UNDER 40.5** (**2.0 units**). (*Flagged note: rationale assumed JT trade; Taylor stayed*).
- **Steve Fezzik & Ross Tucker** (`youtube-gPvvFoj26CY` @1302s, @1305s): **MIA +8.5 teaser leg (2.0 units each)**.
- **Seth Wilco Prop** (`youtube-nIO5K0aAtMg` @2500s): **Tyler Warren OVER 5.5 Receptions**.

### KC @ ATL
- **Andrew Erickson** (`youtube-nIO5K0aAtMg` @2457s): **KC -3.0** (**BEST BET**). Chiefs defense off full rest vs Falcons traveling back from Europe.
- **BettingPros (both hosts)** (`youtube-C4EGJDqCerY` @1768s): **KC -3.5**. Laying points with rested Chiefs.

### LAC @ BAL (Monday Night Football)
- **Andrew Erickson** (`youtube-nIO5K0aAtMg` @2469s): **BAL -4.0** (**BEST BET**). Jacoby Brissett floor raiser vs winless road Chargers; Justin Herbert dealing with finger issue.
- **Simon Hunter** (`youtube-pLohunqs7es` @3689s): **BAL -5.5**. Bet Ravens early anticipating Lamar recovery and Chargers decline.
- **BettingPros** (`youtube-C4EGJDqCerY` @3085s): **UNDER 44.5**.

### SEA @ LV
- **Sharp or Square (both hosts)** (`youtube-3iNIqQKbRzc` @3843s): **SEA -0.5 (6-point teaser leg from -6.5 down to -0.5)**.
- **Simon Hunter** (`youtube-pLohunqs7es` @3286s): **SEA -3.0**. Bet early anticipating Cousins trade.
- **BettingPros** (`youtube-C4EGJDqCerY` @1995s): **SEA -3.5**.
- **Steve Fezzik** (`youtube-gPvvFoj26CY` @1456s): **LV +3.5** (**1.0 unit**). (*Flagged: predates Cousins trade to MIN; line moved to +6.5*).

### SF @ DAL
- **Simon Hunter** (`youtube-3iNIqQKbRzc` @2728s & `youtube-pLohunqs7es` @1067s): **DAL +4.5** (**SIMON SAYS, BEST BET**). Dallas home dog resilience; market overvaluing 49ers after Raiders turnover gift.
- **BettingPros** (`youtube-T0GY7nhyhzs` @807s, @861s): **SF -7.0** (*Flagged line move: spoken -7.0 vs market -4.5*) and **OVER 54.5**.

### BUF @ NYJ
- **Sharp or Square (both hosts)** (`youtube-3iNIqQKbRzc` @3839s): **BUF -1.5 (6-point teaser leg from -7.5 to -1.5)**.
- **Ross Tucker** (`youtube-gPvvFoj26CY` @1253s): **BUF -2.5 (teaser leg, 2.0 units)**.
- **Steve Fezzik** (`youtube-IDhp2X0rg0A` @1496s): **NYJ +2.5 4th Quarter (-105)**.

### LAR @ ARI
- **Steve Fezzik & Ross Tucker** (`youtube-gPvvFoj26CY` @1384s, @1408s): **UNDER 40.5 (2.0 units each, BEST BET Tucker)**. Carson Beck rookie start, Puka Nacua doubtful.
- **BettingPros** (`youtube-C4EGJDqCerY` @2416s): **UNDER 40.5**.
- **Steve Fezzik** (`youtube-IDhp2X0rg0A` @1499s): **ARI +2.5 4th Quarter (-105)**.
- **BettingPros** (`youtube-T0GY7nhyhzs` @575s): **LAR -7.5** (*Flagged line move: moved to -9.5 on Beck news*).

### HOU @ CLE
- **Ross Tucker** (`youtube-gPvvFoj26CY` @1128s): **CLE +4.5 (1.0 unit)**. Browns defense matches up well. Deshaun Watson confirmed starter.
- **BettingPros lean** (`youtube-C4EGJDqCerY` @1077s): HOU -4.5.

### CAR @ NO
- **Steve Fezzik & Ross Tucker** (`youtube-gPvvFoj26CY` @1332s, @1337s): **CAR +7.5 teaser leg (2.0 units each)**.
- **BettingPros** (`youtube-T0GY7nhyhzs` @927s): **UNDER (line null)**.

---

## 4. Futures, Awards & Straight-Up Pick'em

### Futures & Awards (Action Network — Brandon Anderson)
- **David Bailey to win DROY (+260)** (`youtube--_DSqkusksQ` @2014s): 7.5 sacks in 9 games, leads NFL with 5 forced fumbles. Splash play bias.
- **Las Vegas Raiders UNDER 7.5 Wins (+100 / Even)** (`youtube--_DSqkusksQ` @2271s): Allowed 30+ in 6 straight games; rookie Fernando Mendoza starts.
- **Panthers, Raiders, Browns all to MISS Playoffs (-105)** (`youtube--_DSqkusksQ` @2816s): Routed to `context`.
- **Baltimore Ravens 3rd in AFC North (+240) / 2nd (+650)** (`youtube--_DSqkusksQ` @2408s): Escalator future with Brissett taking over.

### Ross Tucker Straight-Up Pick'em Slate (`youtube-lM-iEknXgHc`)
*All straight-up game winner predictions (`market: "pickem_pick"`), preserved in digest `context`:*
- NYG over WAS (@589s), DET over NE (@692s), KC over ATL (@767s), HOU over CLE (@822s), GB over MIN (@1045s), IND over MIA (@1138s), CAR over NO (@1206s), BUF over NYJ (@1284s), JAX over TEN (@1329s), LAR over ARI (@1364s), SEA over LV (@1432s), SF over DAL (@1492s), CIN over PIT (@1564s), BAL over LAC (@1630s).

---

## 5. Unattributed Speakers (Hard Rule 4)

Strictly recorded as unattributed or both hosts where transcript lacked speaker identification:
- `Sharp or Square (speaker not attributable)`: `youtube-pLohunqs7es` @361s (NYG -1.5), `youtube-3iNIqQKbRzc` @650s (NYG -1.5).
- `Sharp or Square (both hosts)`: `youtube-pLohunqs7es` @556s (DET -2.5), `youtube-3iNIqQKbRzc` @2132s (JAX -9.5 blowout), @3839s (BUF -1.5 teaser / SEA -0.5 teaser).
- `BettingPros (both hosts)`: `youtube-T0GY7nhyhzs` (@575s LAR -7.5, @927s CAR@NO Under); `youtube-C4EGJDqCerY` (@147s WAS +1.5 lean, @358s NE +2.5, @1768s KC -3.5, @1995s SEA -3.5, @2416s LAR@ARI Under).
- `BettingPros (speaker not attributable)`: `youtube-T0GY7nhyhzs` (@693s JAX -9.5, @807s SF -7.0, @861s SF@DAL Over 54.5); `youtube-C4EGJDqCerY` (@2630s SF -4.5 lean, @2768s PIT +3.5 lean, @2884s BAL -4.0 lean, @3085s LAC@BAL Under 44.5).
- `The Action Network (both hosts)`: `youtube-fs0pAxKtD10` (@230s WAS +2.5, @918s Stefon Diggs Under 38.5 rec yds, @1155s Jayden Daniels ATD +280).
- `The Action Network (speaker not attributable)`: `youtube-fs0pAxKtD10` (@460s JJ McCarthy ATD, @940s Cam Skattebo Under 15.5 rush att, @1115s Isaiah Likely ATD +220).

---

## 6. Line Moves >= 1.0 Point vs Pass 1 or Current Market

1. **SEA @ LV:** Spoken line SEA -3.0 (Simon Hunter Pass 1) / -3.5 (BettingPros Pass 2a) moved to **SEA -6.5** (+3.0 to +3.5 points) following the trade of Kirk Cousins to MIN and confirmation of rookie Fernando Mendoza starting for Las Vegas.
2. **LAR @ ARI:** Spoken line LAR -7.0 / -7.5 (BettingPros Pass 1) moved to **LAR -9.5** (+2.0 to +2.5 points) following Gardner Minshew elbow IR placement and rookie Carson Beck starting.
3. **WAS @ NYG:** Spoken line NYG -1.5 (Millman) moved to **NYG -2.5** (+1.0 point), matching SuperContest line.
4. **LAC @ BAL:** Spoken line BAL -5.5 (Simon Hunter Pass 1) adjusted to **BAL -4.0 / -4.5** (-1.0 to -1.5 points) reflecting Jacoby Brissett starting and Justin Herbert playing through finger injury.
5. **KC @ ATL:** Spoken line KC -3.0 (Erickson) moved through key number 3 to **KC -3.5** on SuperContest sheet (+0.5 point).
6. **SF @ DAL:** Spoken line SF -7.0 (BettingPros Pass 1) contrasts with market and SuperContest consensus **SF -4.5** (-2.5 point discrepancy).

---

## 7. Rationale Checks Against CURRENT FACTS

- **MIA @ IND (Colts Trade Assumption):** In `youtube-gPvvFoj26CY` @1297s, Fezzik bet Under 40.5 and teased Dolphins assuming Jonathan Taylor was traded at deadline. **Fact:** Colts did NOT trade Jonathan Taylor.
- **SEA @ LV (Raiders QB Situation):** In `youtube-C4EGJDqCerY` @1995s, hosts evaluated game before Kirk Cousins was traded to Minnesota. **Fact:** Cousins was acquired by MIN; rookie Fernando Mendoza starts for LV.
- **LAR @ ARI (Cardinals QB & Nacua):** In `youtube-T0GY7nhyhzs` @575s, hosts backed LAR -7.5 assuming Gardner Minshew would play and Nacua was healthy. **Fact:** Minshew is on IR, Carson Beck starts; Puka Nacua is doubtful.
- **WAS @ NYG (Injury Designations):** J.J. McCarthy, Cam Skattebo, Malik Nabers, and Abdul Carter all practiced in full Wed and carry NO injury designation. Washington C Lucas Patrick and TE Yankoff are OUT; McLaurin is out for season.

---

## 8. Verifier Output & API Spend Audit

- Staging Quote Verification command:
  ```powershell
  python scripts/master-intel/verify_staging_quotes.py youtube-pLohunqs7es youtube--_DSqkusksQ youtube-gPvvFoj26CY youtube-T0GY7nhyhzs youtube-C4EGJDqCerY youtube-lM-iEknXgHc youtube-3iNIqQKbRzc youtube-IDhp2X0rg0A youtube-nIO5K0aAtMg youtube-fs0pAxKtD10
  ```
- **Result:** **0 quote MISS lines** across all 10 staging files (100% quote veracity match within ±90s window).
- **API Spend:** **$0.00** total spend. No Gemini API calls, no AssemblyAI, no OpenAI. Free captions parsed via local Python; `youtube-fs0pAxKtD10` (no captions) transcribed using local RTX 3070 Parakeet ASR v2 in 53.4s.

---

## 9. Executive Summary & Vote Tally (Under 10 Lines)

1. **Thursday Night Football (WAS @ NYG):** Action Network SGP consensus backs WAS +2.5 paired with Diggs Under 38.5 rec yds; Fezzik features Jayden Daniels Under 38.5 rush yds as his official Best Bet; Millman remains on NYG -1.5 (-2.5).
2. **Consensus Locks:** Heavy podcast alignment on **PIT +3.5** (5-0 consensus vs CIN post-Spain) and **DET -2.5** (4-1 over NE in Munich).
3. **Double-Digit Underdog Split:** Sharp or Square backed JAX -9.5 blowout, but Fezzik (2u), Tucker (2u), and Erickson (11.0 PolyMarket) all made **TEN +10.5/+11.0** an official Best Bet.
4. **Game Vote Counts (Spreads & Moneyline Only, 1 Vote per Speaker):**
   - **PIT @ CIN:** PIT 5, CIN 0 (Steelers unanimous)
   - **NE @ DET:** DET 4, NE 1
   - **LAC @ BAL:** BAL 3, LAC 0
   - **JAX @ TEN:** TEN 3, JAX 2
   - **KC @ ATL:** KC 2, ATL 0
   - **SEA @ LV:** SEA 2, LV 1
   - **SF @ DAL:** DAL 1, SF 1
   - **MIN @ GB:** GB 1, MIN 1
   - **HOU @ CLE:** HOU 1, CLE 1
   - **WAS @ NYG:** WAS 1, NYG 1
   - **LAR @ ARI:** LAR 1, ARI 0
   - **BUF @ NYJ:** BUF 1, NYJ 0
