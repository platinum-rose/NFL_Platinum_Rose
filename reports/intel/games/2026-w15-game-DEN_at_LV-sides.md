# DEN @ LV — Week 15 game synthesis, pass: sides

- As of: Fri 2026-12-18 ~6:20 PM PT (2026-12-19T02:20Z)
- Kickoff: Sun 12/20 1:25 PM PT (2026-12-20T21:25Z), Allegiant Stadium (dome). Inactives about 11:55 AM PT Sunday.
- Packet built: 2026-12-19T02:13:36Z (scratch/w15-game-synthesis-queue-sides.json) · roster_vet: **PASS** (roster age 1.9 h; slate totals INFO 1 / UNVERIFIED 2)
- missing_inputs: none

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **LV +7 -108** | LEAN | model | LV +6.5 | 0.5 pts | LEAN at +7 (any price to -115). No edge at +6.5. PLAY only at LV +8.5 or better |
| TOTAL | **Over 45 -108** | LEAN | matchup | 46.0 (my view; model fair 47.1 is NOT the reason) | 1.0 pts | LEAN to o45.5. Gone at 46. No PLAY trigger |
| MONEYLINE / SU | PASS (DEN -310 / LV +263) | PASS | model | DEN 72.5% (shrunk) | LV 27.5% shrunk vs 26.7% no-vig (+0.8) = exactly the +263 break-even (27.5%) | n/a |
| SuperContest | LV +7 (contest line = BKR line) | not a candidate | model | — | 0.5 pts | Use only as a 5th-pick filler |
| Pool | SU **DEN** · confidence **10/16** | | | | | |

BKR prices: per-game board `data/generated/props/bookmaker-live-2026-12-18-broncos-at-raiders.json` capturedAt 2026-12-19T02:08:35Z (DEN -7 -108 / LV +7 -108 / o45 -108 / u45 -108 / ML DEN -310 LV +263). This matches the slate paste `bookmaker-gamelines-2026-12-18-week15.raw.txt` (header 2026-12-19T02:02:33Z, line 14).

## Game script

Denver is better on both lines, but its edge is narrower than 10-3 makes it look. Point differential is +37, Pythag expects 7.49 wins against 10 actual, and Denver is 7-0 in one-score games. Its offense is middling: EPA/play -0.018 (#20), 4.79 YPP. [DEN dossier, nflverse through W14] The most likely script is a Denver lead built on the pass rush and the run game against a bad LV defense (EPA/play allowed 0.100, #30; 6.05 YPP allowed). [LV dossier] LV then hangs around through explosive plays. Sharp's worksheet has LV allowing 10+ yard gains on 22.4% of plays (highest) and a TD on 31.9% of opponent possessions (31st). [news_notes/article_notes, Sharp Football worksheet 2026-12-17] That is a backdoor-friendly profile for +7. The drawback is LV's protection: it allowed 6/5/6/7 sacks in W10, W11, W12 and W14. [LV dossier game log] Denver sacks 7.5% of dropbacks with a 34% blitz rate. [FTN through W12, stale]

Week 11 meeting: DEN 38-24 at home. LV scored 24 with 5 sacks allowed. [dossier game logs]

## QB / availability

- QBs: Bo Nix (DEN), Fernando Mendoza (LV). Mendoza is confirmed by Andy. [qb_operator_notes; scratch/w15-qb-confirmations-1218.md]
- **Official Friday report** ([raiders.com, 2026-12-18 2:20 PM PT](https://www.raiders.com/news/raiders-broncos-week-15-injury-report)):
  - DEN: **OLB Jonathon Cooper OUT** (ankle; DNP all week). **LT Garett Bolles DNP Friday (illness), no game designation.** Waddle, Hufanga, Zach Allen, Key and Wattenberg were full participants with no designation.
  - LV: Questionable are WR Jack Bech (concussion/neck, DNP Fri), G Trey Zuhn (illness, DNP Thu/Fri), CB Darrell Luter (FP Fri) and DT JJ Pegues (FP Fri). **TE Brock Bowers has no designation**, and Kubiak says his snaps go up from W14. [news_notes, Rotowire 12/18 22:24Z]
- If Bolles misses Sunday (illness can worsen late), Denver's pass protection drops a tier. That is about +0.5 to LV and strengthens LV +7.
- If Bech and Zuhn sit (likely, since both were DNP Friday), LV loses about 0.25 pts and the read holds.
- Cooper's absence takes away one of the rushers who would attack Mendoza. That partly offsets the sack edge.

## Market

| | AN open (Sun 12/13 5:00 PM PT) | BKR now (12/19 02:08Z) | Move |
|---|---|---|---|
| Spread | DEN -4.5 | DEN -7 -108 | 2.5 pts toward DEN, through 5, 6 and 7 |
| Total | 44.5 | 45 | +0.5 |
| ML | DEN -235 / LV +200 | DEN -310 / LV +263 | toward DEN |

- SuperContest line: DEN -7, the same as BKR, so there is no contest-line gap. [supercontest_line, 2026-12-17T23:31Z]
- Other books: BetOnline LV +7 -114 / o45 -110 (01:49Z), so BKR has the better LV price. DK Predictions DEN -6.5 / 45.5 is reference only. Team TD totals at BetOnline: DEN o2.5 -160, LV o2.5 +165, game o4.5 TDs -155. Those imply about 45-46 points.
- Splits (context only, S13): AN shows DEN at 71% of bets / 74% of money on the spread, Over at 75% / 76%, and DEN ML at 97%. Not a reason either way.

## Quantitative

- Power ratings: DEN SRS +3.26 (#11) vs LV -4.55 (#24). The market rates DEN #5 (implied win total 12.77), well above the model's #11. [power_ratings]
- Fair-lines (fri2, 02:13Z): SRS -7.82, DVOA -8.56, YPP -4.79 (home view), HFA 1.5, no QB adjustments for either team. Model line LV +6.0, fair line LV +6.5, edge 0.5. Base total 48.7, fair total 47.1. [reports/intel/w15-model/fair-lines-w15-fri2.json]
- My adjustments (home-positive): **margin +1.0, total +1.0**.
  - Margin: model view LV +6.0. Cooper OUT is +0.25 LV, Bowers' fuller role is +0.25 LV, and LV's sack problem against a blitz-heavy defense is -0.5 LV. Net +1.0.
  - Total: Bowers' return, LV's explosive-play and TD-rate leaks, dome, and Cooper OUT, partly offset by LV's sack-driven drive failures.
- Simulator (`margin-simulator.mjs`, selftest PASS, home-line +7, total 45; the SC line is the same so one run covers both):

| Run | LV cover (excl push) | push | Over (excl push) | LV win |
|---|---|---|---|---|
| Baseline | 50.0% | 5.6% | 50.0% | 26.1% |
| Adjusted (+1.0 / +1.0) | 52.9% raw → **51.5% shrunk** | 5.6% | 53.1% raw → **51.6% shrunk** | 28.3% raw → 27.5% shrunk (no-vig 26.7%) |

The ML needs 27.5% for LV +263 and 75.6% for DEN -310. The shrunk read sits at break-even, so the ML is a PASS.

## Expert / podcast / article view (all context only under S6; podcast files unapproved by Andy)

- **LV side:**
  - Simon Hunter (Sharp or Square): LV +7 and LV ML +250, plus an underdog round-robin leg.
  - Steve Fezzik and Ross Tucker: LV +6.5 early in the week. Both say the price has since moved to 7.
  - John Jastremski (Action Network): LV +6.5.
  - VSiN's Wes Reynolds and Steve Makinen: LV +7.
  - The fair-lines file counts 4 LV expert votes.
- **DEN side:**
  - PFT: DEN 24-13 score prediction, which also leans Under.
  - Dave Tuley (VSiN): Broncos -1, a teaser leg that is not comparable to the full-game number.
  - Zachary Cohen (VSiN): Broncos -2.5, also a teaser-type number.
- Action Network trends from Evan Abrams cut both ways: LV 14-5 ATS vs DEN in the last decade, DEN 5-12 ATS in its last 17 road games, and Nix 17-0 SU as a favorite against sub-.500 teams. These are informational only.
- PFF (12/18) thinks Mendoza's scrambling can keep it close.
- None of these counts toward the pick.

## Counter-case

- **Spread (LV +7):**
  - LV has allowed 5-7 sacks in each of its last four games, and Denver is a top-10 defense by EPA (#9).
  - DEN won the first meeting by 14.
  - Denver's road one-score run (8 straight, per AN) and LV's 5-18 home record since 2024 argue DEN covers.
  - The model edge is only 0.5. One Denver defensive TD clears the number.
  - The 2.5-point move from the open says the market disagrees with the model.
- **Total (Over 45):**
  - DEN games average 44.2 total points.
  - Denver's offense is #20 by EPA and LV's sack rate kills drives.
  - DEN plays BUF on Friday 12/25 on short rest, which could mean a run-heavy game once ahead.
  - PFT projects 37 points.
- **ML:** DEN is 10-3 with a record of finishing close games. LV +263 needs a turnover-driven upset.

## Ambiguity / missing data

- The AN primer lists total_open 40.5, but the AN openers file says 44.5 (12/14 01:19Z). I used the file.
- secondary_matchups lists LV CB Chigozie Anusiem as IR with a publish time of 2026-12-19T06:50Z, which is after this run. That is a timestamp anomaly and it is not on the Friday report. Unverified, and not used.
- The secondary_matchups coaching names (DCs) and receiver notes ("moved from JAX/MIA") may be stale. Ignored.
- FTN team tables run only through W12. Fair-lines meta still carries a "Tuesday v0" slate label even though the file is fri2.
- The look-ahead/short-rest angle (BUF Fri 12/25, confirmed in nflverse schedules.csv) is situational and has no calibrated weight.

## Pre-kickoff delta checklist

1. **Bolles status** (illness): if he is inactive, LV +7 firms up (about +0.5 LV) and the Over weakens slightly.
2. **Bech/Zuhn inactive**: small LV downgrade (about -0.25). The lean holds.
3. **Price**: LV +7.5 or better keeps the LEAN (PLAY only at +8.5). If BKR moves to DEN -6.5, the spread edge disappears; drop it as a parlay or SC option.
4. **Total**: 46 or higher kills the Over lean. 44.5 or lower makes it stronger, still a LEAN.
5. Mendoza or Nix not active: rerun the whole synthesis.

## Gate notes

- missing_inputs: none. roster_vet PASS (1.9 h). Kickoff has not passed.
- Friday designations were pulled from raiders.com (both teams' tables, 2026-12-18 22:20Z). The packet's availability feed lacked Bolles' Friday illness DNP.
- Podcast and YouTube picks are treated as unapproved context (coordinator note). Splits and expert sides are context only (S6/S13).
- The spread and total are both LEANs. Neither passes a PLAY gate: spread edge 0.5 < 2.0; the Over has no qualifying non-model reason.
- No wagers, Supabase writes, git, or roster-gate reruns.
