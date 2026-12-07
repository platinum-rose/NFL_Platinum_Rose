# Platinum Rose W13 — LAC @ TB — pass: sides

As-of: Sat 12/05 ~21:00 PT (2026-12-06T05:00Z) · Kickoff: Sun 12/06 10:00 PT (18:00Z), Raymond James Stadium, open-air grass · Packet built_at: 2026-12-06T04:29:56Z · roster_vet: PASS (roster 7.8 h old; 6 UNVERIFIED league-wide) · inactives ~08:30 PT Sun.

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair line | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **TB -6 (-108)** | LEAN | model | TB -7.0 | 1.0 pt | LEAN through -7; PLAY only at -4 or shorter; at -7.5+ the lean goes away |
| TOTAL | **Over 41.5 (-108)** | LEAN | news | 42.0 | 0.5 pt | LEAN to 42; at 42.5+ flip to Under lean |
| MONEYLINE / SU | TB -274: **PASS** | PASS | market | TB ~72.5% (shrunk) vs 71.0% no-vig, break-even 73.3% | ~1.5 pts (under 4) | none |
| SuperContest | TB -7 (contest line). Not a candidate. | — | model | TB -7.5 | 0.5 pt | — |
| Pool | SU **TB**, confidence **11/16** | — | — | — | — | — |

Card-fit: `standalone_preferred` n (small edge) · `parlay_leg_ok` n for the cash side (a LEAN is never a cash parlay leg); TB SU is fine as a pool/teaser-style anchor · `supercontest_candidate` n.

## Game script

Tampa Bay runs the offense through Bucky Irving (No. 1 rushing offense per AP preview; 15-144-2 on MNF) against a Chargers defense that allowed 109 rushing yards to Rhamondre Stevenson in W12 [Source: packet.news_notes 2026-12-01; youtube_picks_approved / John Hansen]. Herbert returns behind a line that allows sacks on 11.5% of dropbacks (#32 EPA/play offense) and faces a blitz-heavy Bowles defense [Source: LAC.md nflverse W12; secondary_matchups LAC vs TB]. Most likely path: TB leads by one or two scores at the half and keeps running the ball. LAC's 22 giveaways (TO margin -7) give TB short fields. LAC's backdoor path is Herbert vs a TB secondary missing Winfield, Morrison and Hayes.

## QB / availability

- **Justin Herbert (LAC QB): cleared concussion protocol, will start** (ESPN/NFL Network sources, 12/05 18:26Z; full practice Thu–Fri). The official Friday report still said Questionable [Source: news_notes 2026-12-05T17:47–18:26Z; chargers.com injury report, Dec 4]. *If Herbert is a surprise inactive*, DJ Uiagalelei starts (Harbaugh confirmed). In that case add ~2.5 pts to TB, move the spread lean to PLAY range only if BKR has not already moved to -8 or more, and switch the total lean to Under.
- LAC Out: G Logan Taylor (concussion), LB Daiyan Henley (knee), RB Kimani Vidal (knee), WR Derius Davis, WR Brenen Thompson. Questionable: T Travis Burke, OLB Bud Dupree, WR Tre' Harris, TE David Njoku, CB Tarheeb Still. S Derwin James on IR (elite absence) [Source: chargers.com Friday report; secondary_matchups TB vs LAC].
- TB Out: S Antoine Winfield Jr. (ankle), CB Josh Hayes. CB Benjamin Morrison on IR. Questionable: WR Jalen McMillan (activated from IR Saturday). Baker Mayfield starts; Bowles confirmed him as QB1 with Zac Robinson calling plays [Source: chargers.com report; news_notes 12/01, 12/05].
- Two Chargers OL in question (Taylor out, Burke questionable) is a cluster risk per the availability summary (offensive_line cluster_risk true).

## Market

- AN open TB -6.5 (-113), total 40.5 (11/30) → BKR TB -6 -108, o/u 41.5 -108 (paste and board capture 2026-12-06T04:02Z, identical). The line moved 0.5 toward LAC and the total rose 1.0. BetOnline (04:10Z): TB -6 -105 / LAC +6 -115, 41.5 -110 both ways, TB -285 [Source: prop_boards].
- The SuperContest line TB -7 is 1 pt above BKR and sits on the key number (5.5% push in the sim).
- BKR team totals: TB 23.5 (o -119) and LAC 17.5 (u -118). Both are juiced toward TB. Together they imply about TB 23.8–17.2, a margin of ~6.6. 1H: TB -3.5, total 20.5 (u -121).
- Splits (context only, S13): TB 78% of bets / 83% of money; Over 68% / 64%. No sharp flag is used.

## Quantitative

- Power: TB SRS +0.75 (#16) vs LAC -10.28 (#31). Net PPG -0.4 vs -11.2. Pythag 0.490 vs 0.224. Raw SRS gap plus home field is ~12 points, double the market [Source: power_ratings].
- Efficiency (nflverse W12): LAC off EPA -0.182 (#32), def +0.027 (#21). TB off -0.076 (#25), def -0.084 (#6). Both teams are unlucky in one-score games (LAC 1-4, TB 1-6). TB's pythag delta of -2.39 is the league's worst, so TB is better than its 3-8 record [Source: dossiers].
- Prediction markets (context): TB implied median wins 7.03 vs LAC 3.28.
- Secondary matchups: both are tier "high" (LAC pass offense vs TB 6.98; TB pass offense vs LAC 7.58). Both are manual-review and not picks.
- **Adjustments:** margin_adj **+2.0** (home-positive; soft cap) because SRS, net PPG and EPA all point to a double-digit gap. I regressed hard toward the market, because LAC's 10-35 W12 loss came without Herbert and the market prices a Herbert-led LAC above its results. total_adj **+1.0** because elite safeties are out on both sides (Winfield, Derwin James), TB's secondary also lacks Morrison and Hayes, and Herbert's return lifts LAC's floor.

| Run | Line | Home cover (excl push) | Over |
|---|---|---|---|
| Baseline | TB -6, 41.5 | 50.0% | 50.0% |
| Adjusted (+2.0 / +1.0) | TB -6, 41.5 | **55.6%** raw → **52.8%** stated | **53.0%** raw → **51.5%** |
| SC baseline | TB -7 | 50.0% (push 5.6%) | — |
| SC adjusted (+1.0) | TB -7 | 52.9% raw → 51.5% | — |

Model view TB -8.0 / 42.5 → fair TB -7.0 / 42.0. The edges (1.0 / 0.5) are below the 2.0 PLAY bar. This is a model-only edge, and the W3–10 2+ backtest (24-16) is not yet proven.

## Expert / podcast / article agreement

- TB side: Sharp or Square (Chad and Simon; TB -6.5, plus teasers), Las Vegas Chris (VSiN; TB teaser leg to -0.5), PFT (TB 23-7 predicted, SU). LAC side: VSiN best bet Chargers +6.5 (pool notes 60/40 LAC ATS). **All expert spreads, ML, teasers and best bets are context only (S6) and count nowhere in the pick.** The roughly 0.5-pt move from the -6.5 analysts posted to -6 does not change their side.
- Expert prop context (for the props pass): John Hansen, Irving o90.5 rush yds -115 (BetMGM). He cites Kenny Gainwell on IR opening 20–25 carries.
- AN primer trends (context): TB 12-29-1 ATS at home over 5 years. NFC South home teams are 3-18 ATS this year. LAC is 5-0 ATS off 20+ point losses. The Mayfield/Clay Martin Under is 8-2. The LAC–TB series is 10-0-1 to the Over. None of these is used as a reason.
- Prior-week (W12 CAR@TB) articles and signals in the packet were dropped.

## Counter-case

- **Spread (LAC +6):** The market has priced LAC above its results all year, and TB has been just as bad lately: TB lost the last three, allowed 8.5 YPP to Carolina, is 1-5 at home with a "horrible" home field, and Bowles is on the hot seat. The NFC South home-favorite record is historically awful. A TB win with a late field goal covers nothing at -6. Herbert vs a secondary missing three starters is a real backdoor.
- **Total (Under):** Two bottom-8 offenses by EPA. TB is run-first and the clock keeps running. LAC sacks and three-and-outs kill drives. The wind forecast of 15.0 km/h (gusts 26) sits exactly at the Under threshold. The 1H Under is juiced at -121.
- **ML pass:** If the view is right (TB -8), TB is ~74–75% raw and -274 is roughly fair. There is no 4-point edge.

## Ambiguity / missing data

- The AN primer lists total_open 46.5, but the AN openers file shows 40.5 (11/30 01:48Z). The movement above uses the openers file.
- Availability feed misclassifications: Herbert still shows QUESTIONABLE there. Herbert's start rests on the news reports, not on an official upgrade.
- FTN team tables in the dossiers are through W10 (stale). The 12/06 FTN regeneration holds player-level rows only.
- Power ratings attribution text mentions prior-season derivation while showing 2026 records. Treated as current.

## Pre-kickoff delta checklist

1. Herbert inactive (inactives ~08:30 PT) → view TB -10.5. Spread lean holds (PLAY only if BKR stays ≤ -6.5). Total flips to Under lean.
2. BKR moves to TB -7.5 or worse → drop the TB lean to neutral and take LAC at -8 or worse. At -5 or shorter → re-check (PLAY at -4).
3. Total 42.5+ → flip to Under lean. 40.5 or lower → Over lean strengthens, still LEAN.
4. Wind at kickoff 20+ km/h sustained → Under lean.
5. Njoku/Harris/Burke all out → shade LAC team total down and the total lean to neutral.
6. TB WR Jalen McMillan inactive: minor.

## Gate notes

- missing_inputs: none. expert_picks_pull empty.
- Roster: PASS (7.8 h). Players named come from the packet plus the official report.
- Kickoff not passed (~13 h out).
- Final injury report: one web search plus a fetch of chargers.com (12/04 Friday report, includes the TB list). Herbert designation Questionable, superseded by 12/05 clearance reports.
- Wind 15.0 km/h technically meets the Under-PLAY wind gate, but the model lean is Over and the pipeline marks materiality "none". No Under PLAY.
- Margin adj is at the 2.0 soft cap (within hard cap 3.0).
- Coaching names taken from dossiers/primer (Harbaugh, Bowles); none taken from secondary_matchups notes.
