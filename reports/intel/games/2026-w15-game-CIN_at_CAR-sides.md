# Platinum Rose W15 — CIN @ CAR — sides pass

- **As of:** Fri 2026-12-18 ~6:25 PM PT · **Kickoff:** Sun 12/20 10:00 AM PT (Bank of America Stadium, open air) · **Inactives:** ~8:30 AM PT Sun
- **Packet built:** 2026-12-19T02:13:36Z (`scratch/w15-game-synthesis-queue-sides.json`) · **roster_vet:** PASS (roster 1.9 h old at build; no CIN/CAR findings)
- **Price source:** BKR per-game board `data/generated/props/bookmaker-live-2026-12-18-bengals-at-panthers.json` capturedAt 2026-12-19T02:04:10Z (6:04 PM PT). It matches the gamelines paste `bookmaker-gamelines-2026-12-18-week15.raw.txt` (02:02:33Z) exactly.

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to / sensitivity |
|---|---|---|---|---|---|---|
| SPREAD | **CAR +3 +103** | LEAN | model | CAR +2.7 | 0.3 pts | LEAN at +3 down to about -110. At +2.5 it is a coin flip. At +3.5 it firms (about 53% raw). A PLAY needs about CAR +6.5 (2.0-pt fair edge), which is not realistic |
| TOTAL | **Under 56 -116** | LEAN | market | 55.5 | 0.5 pts | Better at 56.5/57 or a -110 price. At 55 or lower there is no value either way. PLAY trigger only: sustained wind 15+ km/h or a Burrow downgrade |
| MONEYLINE / SU | PASS (CIN -179 / CAR +163) | PASS | model | CIN ≈ -150 (CAR win 40.2% raw / 38.7% shrunk) | <1 prob pt | none |
| SuperContest | CAR +3.5 (contest line) | n (fringe; 52.9% raw / 51.5% shrunk) | model | CAR +2.95 | 0.55 pts | 5th-pick filler only |
| Pool | SU **CIN**, confidence **5/16** | — | — | — | — | BUK BUK: CIN |

Card flags: `parlay_leg_ok` = no (a LEAN is never a cash leg). `standalone_preferred` = no (edge too small).

## Game script

Cincinnati is pass-first: 66.5% dropback, neutral pass rate 0.633, EPA/play #6, Burrow CPOE 7.74 [Source: data/generated/team-dossiers/2026-w15/CIN.md, nflverse thru W14; FTN thru W12]. They face a Carolina defense ranked #24 in EPA/play. The secondary-matchup board flags that defense "high" vulnerability (severity 6.08) for Chase and Higgins [Source: packet secondary_matchups sec_7809263bc6d376fc]. Carolina is also without its top LB Devin Lloyd and OLB Patrick Jones II (both OUT). The Sharp Football worksheet says CAR has allowed the most passing yards in the league since its coordinator change [Source: packet article_notes 17037]. Expect CIN to move the ball at will.

Carolina answers with a balanced offense: EPA/play #8, 27.8 PPG, a 52-35 win over NO in W14 [Source: CAR.md]. Its weak spot is protection: sack rate allowed 0.077 against a CIN front that pressures 28.4% of dropbacks with a 7.1% sack rate [Source: CIN.md FTN pass-rush]. The most likely result is a one-score CIN win near the number. The simulator puts **8.3% of outcomes on an exact push at 3**.

## QB / availability

The official Friday report was pulled from panthers.com on 12/18 ([REG-15 injury report](https://panthers.com/team/injury-report/week/REG-15)):

- **CIN**
  - Joe Burrow (ribs): LP Thu/Fri, **no designation**. Andy-confirmed "cleared" [Source: scratch/w15-qb-confirmations-1218.md; PFT 12/18 17:53Z].
  - Oren Burks (ILB): DOUBTFUL.
  - Samaje Perine (RB, hip): QUESTIONABLE, DNP Fri.
  - DTs Jonathan Allen, B.J. Hill (illness, DNP Fri) and Dexter Lawrence: rest days, no designation.
- **CAR**
  - OUT: Devin Lloyd (LB), Patrick Jones II (OLB), Feleipe Franks (TE).
  - DOUBTFUL: Darren Waller (TE).
  - QUESTIONABLE: Damien Lewis (G, LP Fri, trending in), Jaycee Horn (CB, LP all week, returning from IR), Ikem Ekwonu (T, LP all week).
  - Derrick Brown (DT) and Bryce Young (foot, FP) carry no designation.
- **Feed corrections:**
  - `player-availability/latest.json` lists Ekwonu as OUT. The official status is Q.
  - Per panthers.com (12/11), Ekwonu has not played in 2026 (patellar tendon) and opened his 21-day window in W14. His absence is already in CAR's season numbers, so it is **not** a new negative.
  - Horn has also been out most of the season (IR since W3).
- **Scenarios:**
  - If Horn and/or Ekwonu are active, that is upside for CAR against its season baseline: about +0.3 each to my CAR view. It also mildly helps the Under.
  - If both are out, my view is about CIN by 2.7 (margin-adj +0.3). That is still a CAR lean, but a thinner one.
  - If Burrow is limited or a late scratch (unlikely), the Under becomes a PLAY (named QB downgrade) and CAR firms.

## Market

- **Spread:** AN open CIN -3.5 (CAR +3.5 -115; Sun 12/13) → BKR CIN -3 -118 / CAR +3 +103. That is half a point toward CAR on the number, but the -118 tax means the market center is still about CIN -3.25. The ML barely moved: no-vig CIN went from 62.0% (-184/+152) to 62.8% (-179/+163).
- **Total:** AN open 52.5 → BKR 56 (+3.5). BKR now shades the Under (o56 +100 / u56 -116), so 56 looks like the ceiling.
- **Contest line:** SuperContest CIN -3.5 (captured 12/17 23:31Z) gives CAR the hook over the BKR number.
- **Team totals (BKR 02:04Z):** CIN 29.5 (o -125), CAR 26.5 (o -101).
- **Splits (context only, S13):** AN 12/17 had CAR 43% of bets / 40% of money and the Over 63/68. The primer shows CIN 62/66 and the Over 72/80. These are not a reason for any pick.

## Quantitative

- **Power:** CIN SRS 5.38 (#7) vs CAR -0.08 (#17). Market-implied ranks are CIN #7 and CAR #13 [Source: team-power-ratings-2026.json].
- **Fair-lines model** (`reports/intel/w15-model/fair-lines-w15-fri2.json`, 02:13Z):
  - Model line CAR +1.9 (SRS -5.45, DVOA -2.76, YPP -0.41, HFA +1.5). Fair line +2.7, model side CAR.
  - Base total 51.7, fair total 53.6.
  - The model priced off DK 3.5/55.5, not BKR.
- **My adjustments** (home-positive, vs BKR +3): `margin_adj +0.6`, `total_adj -1.0`.
  - Starting view: model CAR +1.9.
  - Lloyd and Jones OUT: -0.5 to CAR.
  - Waller doubtful: -0.2.
  - Possible returns of Horn and Ekwonu: +0.2 net expected.
  - Net view CIN by 2.4. Fair line is the halfway point, CAR +2.7, an edge of 0.3.
  - Total view 55.0: Waller out and possible Horn/Ekwonu returns, plus a +3.5 move that already prices the shootout. The model total is direction-only by rule.

| Sim run | CAR cover (ex-push) | CIN cover | Push | Over | Under | CAR win |
|---|---|---|---|---|---|---|
| Baseline BKR +3 / 56 | 50.0% | 50.0% | 8.3% | 50.0% | 50.0% | 38.7% |
| Adjusted BKR +3 / 56 (+0.6 / -1.0) | **51.7%** | 48.3% | 8.3% | 46.9% | **53.1%** | 40.2% |
| Both Horn+Ekwonu out (+0.3 / -0.5) | 50.9% | 49.1% | 8.3% | 48.4% | 51.6% | 39.5% |
| SC line +3.5 (+1.1 / -1.0) | **52.9%** | 47.1% | 0 | 46.9% | 53.1% | 37.5% |

Shrunk halfway to no-vig:

- CAR +3: 49.7% vs 49.3% breakeven at +103.
- Under: 52.5% vs 53.7% breakeven at -116. Thin; this is a direction, not value.
- CAR ML: 38.7% vs 38.0%.
- SC CAR +3.5: 51.5%.

## Expert / podcast / article agreement

All of the following are context or flag-only per the source policy (S6). None of them supports a pick.

- **CAR side:**
  - Chad Millman (Sharp or Square, CAR +3.5)
  - Simon Hunter (CAR ML round-robin leg)
  - Brandon Kravitz (Action Network, CAR +3.5)
  - Dave Tuley (VSiN, CAR +3.5 best bet)
  - ESPN early picks (CAR +3.5 -108)
  - Evan Abrams (publisher transcript, pending review: CAR +3.5, "host makes CIN ~-2")
- **CIN side:**
  - John Jastremski (Action Network, CIN -3.5)
  - PFT (CIN 28-20 SU)
  - Mike Maher's row is unparseable ("volume", -3.5): see Ambiguity.
- **Totals (flag-only):**
  - Over side: Andrew Erickson Over 55.5 -112 (BettingPros best bet; the YouTube and publisher-transcript entries count as ONE opinion), Josh Shepardson CAR team total Over 25.5, and Caesars sharp action on Over 53 (X bookmark, 12/17).
  - PFT's 28-20 implies about 48.
- **Analyst lines vs BKR now:** analysts priced the side at CAR +3.5, and BKR has since moved to +3 (half a point worse for CAR backers). Erickson's 55.5 is now 56 at BKR.
- **AN trends** (context only): Zac Taylor 8-0 ATS vs the NFC South; Burrow 12-3 ATS in December; Canales 18-5 to the Over at home; Young 6-0 to the Over at home; CAR 6-10 ATS off a SU win (it is off a win).

## Counter-case

- **Spread (CAR):**
  - CIN holds a 5.5-pt SRS edge and the best QB on the field.
  - CAR's defense is #24 and missing two starting LBs against an offense with 30 TDs through W12.
  - CIN team total is juiced to Over 29.5 -125.
  - If Horn isn't activated, CIN by 7+ is very live, and CAR is 6-10 ATS after a SU win.
- **Total (Under):**
  - Both offenses rank top-8 in EPA, the weather is benign (51°F, 0% precip, 12 km/h wind, gusts 22).
  - CAR's home games are 6-0 to the Over, and CAR's secondary and LB corps are depleted.
  - A 31-28 type game clears 56 easily.
  - The Under carries a -116 tax, and its shrunk probability sits below breakeven.
- **ML PASS:** a CAR outright win (≈40%) is plausible at +163, but the edge is under 1 point after shrink.

## Ambiguity / missing data

1. The AN primer shows `total_open` 46.5, but the AN openers file shows 52.5 (12/14 02:27Z). I used 52.5 and suspect the primer figure is a lookahead line.
2. The Mike Maher article selection is unparseable ("volume", -3.5). I ignored it.
3. FTN tables run only through W12. Dossier availability is from 12/15 and is superseded by the official Friday report.
4. The fair-lines file uses DK 3.5/55.5, not BKR. I re-centred on BKR +3/56.
5. The packet field is labelled `youtube_picks_approved`, but the operator says the podcast files are pending review. I treated them as unapproved context.
6. Horn needs activation off IR. That status is unconfirmed at capture.
7. The "Todd Wash" coordinator reference comes from an article note only. Coach names in `secondary_matchups` (Evero/Anarumo) were ignored per rule.

## Pre-kickoff delta checklist

- Horn activated and active → CAR view +0.3; keep or firm the CAR and Under leans.
- Ekwonu active → protection boost for CAR. Lewis active (LP Fri) is expected.
- Burrow on any limitation or scratch → Under becomes a PLAY and CAR firms. Any Perine/B.J. Hill news is minor.
- BKR moves to CAR +3.5 → lean firms (about 53%). CAR +2.5 → near coin flip. CIN -3 juice past -125 signals a move to 3.5.
- Total 57+ → Under lean firms. 55 or lower → no value. Forecast wind of 15+ km/h sustained → Under PLAY trigger.
- Inactives Sun about 8:30 AM PT.

## Gate notes

- missing_inputs: none.
- roster_vet: PASS (queue totals INFO 1 / UNVERIFIED 2; the file now shows UNVERIFIED 3; no CIN/CAR items).
- Kickoff is in the future, so this is a forward pick.
- The availability feed misclassifies Ekwonu (OUT vs official Q). The CIN DT rows (Allen/Hill/Lawrence) carry UNKNOWN status in the feed; the official Bengals list confirms them as CIN DTs with no designation.
- Splits are stale (12/17) and context-only.
- FTN is stale (W12).
- Friday injury web check completed: panthers.com REG-15 report, both teams.
