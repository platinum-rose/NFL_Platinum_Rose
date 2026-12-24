# Platinum Rose W16 - BUF @ DEN - sides/totals pass

- **As of:** Wed 2026-12-23 ~4:50 PM PT. **Kickoff:** Fri 12/25 1:30 PM PT, Empower Field (open air). **Inactives:** about 12:00 PM PT Fri. **Final designations:** Thu 12/24.
- **Packet built_at:** 2026-12-24T00:37:49Z (scratch/w16-game-synthesis-queue-sides.json). **roster_vet:** missing. Named players checked against data/nfl-rosters/espn-full-rosters-latest.json (2026-12-24T00:35Z).
- **Price source:** Bookmaker (BKR) per-game board, captured 12/23 1:23 PM PT (`bookmaker-live-2026-12-23-bills-at-broncos.json`, 21:23:22Z); it matches the 1:22 PM paste. DraftKings (DK) check 4:33 PM PT (`reports/intel/w16-model/dk-lines-2026-12-23-1633.json`).

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| **SPREAD** | **BUF -3 -107** | **LEAN** | model + news | BUF -4.05 | +1.05 pts | LEAN to -3 -115; PLAY only at -2.5 with the Denver injuries confirmed |
| **TOTAL** | **Over 52.5 -107** | **LEAN** | news | 53.2 | +0.7 pts | LEAN to 52.5 -112; no interest at 53.5 |
| **MONEYLINE / SU** | BUF -166 | **PASS** (SU winner: BUF) | model | 62.4% shrunk vs 62.4% break-even | 0 | needs -155 or better |

- **SuperContest:** no line yet; not a candidate.
- **Pool:** BUF straight up; confidence **7 of 16** (11th-largest BKR moneyline favorite on the slate, moved up slightly for the adjusted fair line).
- **DK differences:** BUF -3 is -112 at DK against -107 at BKR, so BKR is better for the pick. DEN +3 is -107 at both. Total 52.5 at both (DK o-108 / u-111). DK moneyline BUF -176 / DEN +148.

## Game script
Buffalo has the clearly better offense: 6.09 yards per play against Denver's 4.89, and 2.84 points per drive against 2.15 [Source: team dossiers BUF.md, DEN.md, through W15]. Denver's route is to stay within one score and win late; it is 8-0 in one-score games and 6-0 at home. Buffalo is 7-2 in one-score games. I expect Cook and Allen to lean on a depleted Denver front, with Nix throwing more than Denver would like from behind. Working score: BUF 28.5, DEN 24.5.

## QB / availability
Official practice report, Tue/Wed [Source: denverbroncos.com/team/injury-report, read 12/23; game statuses not posted]:

| Player | Issue | Tue | Wed |
|---|---|---|---|
| DEN RT McGlinchey | ankle (high sprain) | LP | LP |
| DEN LB Singleton | ankle | DNP | DNP |
| DEN OLB Cooper | ankle | DNP | DNP |
| DEN DTs D.J. Jones, Roach, Onyedim | illness | not listed | DNP |
| DEN DL Uwazurike, S Skinner | illness | DNP | FP |
| BUF edge Rousseau | knee | LP | LP |
| BUF DT Gaines / DE L. Jackson / TE Latu | ankle / concussion / thumb | DNP | DNP |

- QBs: Josh Allen and Bo Nix, neither on the report [Source: qb_operator_notes].
- McGlinchey played 17% of snaps in W15 after 98%+ in every earlier game; Singleton played 49% [Source: scratch/w16/nflverse/snap_counts_2026.csv]. Pelissero called the ankle often multi-week, but Denver has not ruled him out (Yahoo, 12/23). Palczewski is the likely replacement (Heavy, 12/21).
- Rousseau missed W14 and W15. Buffalo's pressure rate is 39.3% with him and 31.7% without (Sharp Football worksheet, 12/23).
- Buffalo CB Alford is on IR. DT Durant is listed on IR in the packet but practised in full both days, so he may be activated.

**In/out scenarios (fair line vs BUF -3)**

| Scenario | Home adj | Fair | Edge | Status |
|---|---|---|---|---|
| Base: McGlinchey limited or out, Singleton/Cooper doubtful | -1.0 | BUF -4.05 | +1.05 | LEAN |
| McGlinchey, Singleton, Cooper and the three DTs out; Rousseau in | -2.4 | BUF -4.75 | +1.75 | LEAN at -3, PLAY at -2.5 |
| All Denver questionables play; Rousseau out | +0.8 | BUF -3.15 | +0.15 | bare LEAN, pass in practice |

No single designation turns Denver +3 into the pick at this number.

## Market
- Action Network (AN) open, 12/20: BUF -3.5, total 50.5. Now BUF -3, 52.5: half a point toward Denver and two points up on the total. The AN primer lists an earlier total open of 47.5.
- DK's spread and total did not move between 12:37 PM and 4:33 PM PT, a window that covers the Wednesday practice report. The market either expected the Denver absences or rates them lightly.
- BetOnline, 2:10 PM PT: BUF -3 -116 / DEN +3 -104, total 52.5 -110 both ways [Source: betonline-live-2026-12-23-week16.pregate.raw.txt].
- DK Predictions (reference only): BUF -3.5 at 47%, BUF win 63%.
- Splits (context only): BUF spread 55% of bets, 43% of money; Over 68% of bets, 77% of money.

## Quantitative
- Power: BUF SRS +8.9 (#2), DEN +2.7 (#13). EPA per play: BUF offense #2, defense #15; DEN offense #19, defense #10.
- Fair-line model: raw BUF -4.1, blended BUF -3.6, edge 0.6, with **no team adjustment** for either side. Model total 50.7; it is not used as a reason (S22).
- **My adjustments, all to Denver:** McGlinchey -0.5 (limited at best on a high ankle sprain, five days after the injury); Singleton and Cooper together -0.5 (no practice either day). Total -1.0, which moves the raw line to -5.1 and the blended fair to -4.05. The DT illness is scored 0 until designations, because Uwazurike and Skinner returned after one day. Rousseau is 0 if active: he played most of the season Buffalo's numbers are built on.
- **Total adjustment:** +1.4 for Denver's missing front seven, halved to +0.7.
- External (context only): Koerner's rating makes it BUF -2.9; the luck score gives no lean.

| Simulator run (BUF -3, 52.5) | BUF cover | DEN cover | Push | BUF ex-push | Over | BUF win (ex-tie) |
|---|---|---|---|---|---|---|
| Baseline (0 / 0) | 45.9% | 45.9% | 8.3% | 50.0% | 50.0% | 61.3% |
| Mine (-1.05 / +0.7) | 48.6% | 43.1% | 8.2% | 53.0% | 52.1% | 63.9% |
| All Denver out (-1.75 / +1.2) | 50.5% | 41.3% | 8.2% | 55.0% | 53.6% | 65.7% |
| Denver healthy, Rousseau out (-0.15 / +0.3) | 46.3% | 45.5% | 8.3% | 50.4% | 50.9% | 61.7% |

Shrunk halfway to the no-vig price: BUF cover 51.5% (raw 53.0%), Over 51.0% (raw 52.1%), BUF win 62.4% (raw 63.9%).

- Matchup: Denver allows 0.62 yards before contact (2nd) but 5.2 yards per carry on man/gap runs (30th), and Cook leads the league in yards on those runs (Sharp worksheet). Statyx has Denver blitzing on 50.9% of dropbacks over W11-15, with Shakir 21 of 24 for 346 against two-high looks. In Cover 3, Buffalo has allowed 10.51 yards per attempt.

## Expert / podcast agreement and disagreement
Context only under S6; none of it counts toward the picks.
- **BUF side:** Zachary Cohen (VSiN) -3 -110; Eric Moody (ESPN) -3.
- **DEN side:** Brandon Kravitz (AN) +3; Kyle Murray (AN) first half +3.5; and, *pending Andy's review*, Simon Hunter +3.5 (his best bet) and a Sharp or Square early pick +3.5. Those +3.5s are half a point better than today's number.
- **Over (flag only),** *pending Andy's review*: Jensen (VSiN) at 49, Lock & Cash at 50.5, Tara Roberts and Scott Bogman at 52.5. No named Under. The first two bought 2 to 3.5 points better than the current price.

## Counter-case
- **BUF -3:** Denver is 6-0 at home, has not lost a one-score game, and beat Buffalo here 33-30 in overtime in January (ESPN). Buffalo has turned it over 22 times, and Allen has an interception in eight straight. A 3-point win is only a push, and Buffalo has won three of its last five by six or fewer.
- **Over 52.5:** the number is up two points since the AN open. Denver ranks 2nd in completion rate allowed, its offense goes three-and-out on 25.9% of drives, and a backup right tackle hurts it further. The model's 50.7 disagrees.
- **BUF ML pass:** if all the Denver absences land, -166 becomes a thin positive.

## Ambiguity / missing data
- roster_vet and SuperContest lines are missing. The BKR price is over three hours old and predates the DT illness news.
- The packet's secondary notes carry stale staff and slot-corner names for Buffalo; ignored.
- FTN has Denver's season blitz rate at 35.6%; Statyx has 50.9% for W11-15. Different window and probably a different definition, so neither drives a pick.

## Pre-kickoff delta checklist
1. Thu 12/24 designations: McGlinchey, Singleton, Cooper, D.J. Jones, Roach, Onyedim, Rousseau. Apply the scenario table.
2. BUF -2.5 at -120 or better with McGlinchey, both linebackers and the three DTs out: LEAN becomes PLAY. BUF -3.5: edge falls to about 0.8, so leave it.
3. Total: if Singleton, Cooper and at least two DTs are out and the number is still 52.5 or lower, the Over has a named reason and can be raised to PLAY. At 53.5 or higher, drop it.
4. Wind: forecast 12.6 km/h, 46F, dry. At 15+ km/h the Under gate opens; recheck Friday morning.
5. Recapture BKR before acting.

## Gate notes
- roster_vet missing: advisory; players verified through the ESPN roster file.
- SuperContest line missing: candidate set to false.
- No final designations yet, so injury adjustments are provisional.
- Spread edge is under 2.0 in every scenario at -3, so no PLAY. Total: injury reason exists but is unconfirmed, so LEAN.
