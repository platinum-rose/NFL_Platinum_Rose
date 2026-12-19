# ATL @ WAS — Week 15 game synthesis, pass: sides

As of Fri 12/18 6:20 PM PT (2026-12-19T02:19Z) · Kickoff Sun 12/20 10:00 AM PT (Northwest Stadium, open air) · inactives ~8:30 AM PT Sun · packet built 2026-12-19T02:13:36Z · roster_vet **PASS** (roster 2026-12-18T23:34Z, 1.9 h old at build)

## Recommendation box

- **SPREAD: WAS -5 -108 (BKR) | LEAN | basis: model | fair WAS -5.25 | edge 0.25 pts | play-to:** it stays a LEAN at any number. A PLAY would need WAS -3 (edge 2.25). At -5.5 the lean moves to ATL +5.5.
- **TOTAL: Under 41.5 -108 (BKR) | LEAN | basis: matchup | fair 41.0 | edge 0.5 pts | play-to:** LEAN to 41; no edge at 40.5, and the lean flips to Over at 39.5. It does **not** pass the Under-PLAY gate: wind is 13.4 km/h, and the QB downgrade was already priced.
- **MONEYLINE / SU: PASS.** WAS -233 means 68.3% no-vig against my 67.5%. ATL +208 means 31.7% no-vig against my 32.5%, an edge of 0.8 pts, below any threshold. **SU winner: WAS.**
- **SuperContest (WAS -5.5): not a candidate.** My view equals the line (sim 50/50). The fair line of -5.25 tilts 0.25 pt to **ATL +5.5**: coin-flip territory.
- **Pool: WAS straight up · confidence 9/16** (about 67% win probability, mid-board).
- Parlay leg: **no** (LEANs are never cash parlay legs). Standalone preferred: no.

[Sources: BKR board data/generated/props/bookmaker-live-2026-12-18-falcons-at-commanders.json capturedAt 2026-12-19T02:03:23Z; bookmaker-gamelines-2026-12-18-week15.raw.txt 02:02:33Z; reports/intel/w15-model/fair-lines-w15-fri2.json generated 02:13:26Z]

## Game script

Washington wants to run. In W14 against HOU, Daniels threw only 17 times (79 yds), and Croskey-Merritt carried 17 times for 130 yards. Sharp's worksheet calls it WAS's most run-heavy game, 11% below pass-rate expectation. [Source: packet availability WAS; article_notes Sharp Football worksheet 12/16]

Washington's pass-catcher group is thin:
- McLaurin is on IR.
- Aiyuk is OUT. Quinn confirmed it on 12/18, and it matches Andy's note.
- Dyami Brown is OUT.
- Antonio Williams is Questionable.

That pushes WAS further toward the ground and toward Diggs in the slot. ATL just lost slot CB Billy Bowman Jr. (OUT, severity 1.8, tags slot_wr_boost/inside_seam). [Source: packet secondary_matchups; news_notes PFT 12/18 18:08Z; scratch/w15-qb-confirmations-1218.md]

Atlanta's offense under Dalton is the weakest unit on the field:
- ≤17 points in six straight games.
- League-low 1.36 pts/drive over its last 9.
- 39 points below its implied totals on the season.
- 3rd down 31.8%, and a -13 turnover margin (25 giveaways).

[Source: ATL dossier ESPN log; Sharp worksheet; AN primer stat rows, used as stats only]

The likely shape is a slow, low-possession game, WAS by 6–10, with ATL's backdoor coming through Drake London volume against Quinn's passive zone. That zone gives up underneath volume (secondary tag: underneath_volume_boost).

## QB / availability

- **ATL QB: Andy Dalton** (Andy-confirmed; Penix IR). In W14 at CLE he went 23/41 for 250 yards and 2 TD. The fair-line model already carries ATL -1.0 for Dalton.
- **WAS QB: Jayden Daniels**, no designation. The team report lists his left elbow as full practice Wed and Thu. The worksheet notes he played through an ankle injury in W14 and ran 9 times for 75 yards. [Source: commanders.com Wed/Thu report, pub 12/16; packet]
- **WAS Out:** Aiyuk (WR), Dyami Brown (WR), Omenihu (DE). **Questionable:** Antonio Williams (WR, knee, DNP Thu) and Sam Cosmi (G). **Final status not confirmed:** Chaisson, Robertson, Settle and Magee (DNP Wed, limited Thu).
- **ATL Out:** Bowman Jr. (slot CB); Turner-Yell (S) is on IR. **Questionable:** LaCale London (DE), Hellams (S), Josh Woods (LB). **No designation:** Pitts, Branch, Henderson, K. Daniels.
- **If Daniels is limited or out** (no sign of it), WAS loses about 6–7 pts and the lean flips to ATL. **If Cosmi and Williams both sit**, that is a small extra WAS downgrade that I have not priced. Inactives come out ~8:30 AM PT Sun.

## Market

| | AN open (Sun 12/13) | BKR now (02:03Z 12/19) | SC locked | BetOnline (01:48Z) |
|---|---|---|---|---|
| Spread | WAS -5.5 (-109) | WAS -5 -108 / ATL +5 -108 | WAS -5.5 | WAS -5.5 -110 |
| Total | 40.5 | 41.5 -108/-108 | — | 41.5 o-113/u-107 |
| ML | WAS -250 / ATL +206 | WAS -233 / ATL +208 | — | -257 / +212 |

- The spread moved 0.5 toward ATL from the open. BKR -5 is the best WAS number on the board, half a point better than both the contest line and BetOnline. The best ATL number is +5.5 (SC, BetOnline).
- The total moved up 1 point from the open.
- Splits (context only, S13): WAS spread 71% of bets / 65% of money; Over 70% / 75% (AN, 12/17 05:19Z). These are not a reason for any pick.
- Other BKR rows: 1H WAS -3 -113 / 1H total 20.5; team totals WAS 23.5 (o-110 / u-103) and ATL 17.5 (o-104 / u-110).

## Quantitative

- **Fair-lines model (fri2):** SRS 1.31 + DVOA 4.67 + YPP 1.17 + HFA 1.5, with adjustments WAS -0.5 and ATL -1.0. That gives a model line of WAS -4.6 and a fair line of -5.1 (edge vs BKR +0.1 WAS). Base total 43.9, fair total 42.7. The model's fair total is not a reason (rule S20).
- **Power ratings:** WAS model #21 (SRS -2.86, Pythag .462); ATL #27 (SRS -4.18, Pythag .315). Prediction-market median wins: WAS 8.26, ATL 5.03 (context).
- **nflverse EPA/play:** WAS offense +0.005 (#15), defense #20; ATL offense -0.090 (#28), defense #21; ATL CPOE -7.0.
- **FTN** (stale, through W12): WAS rush defense EPA/att -0.086, explosive rate 5.6%. ATL offense INT-worthy rate 6.6%.
- **Weather:** 47°F, 0% precipitation, wind 13.4 km/h, gusts 23.4, materiality low (Open-Meteo, 01:53Z).
- **My adjustments** (margin_adj is home-positive, vs BKR -5):
  - **+0.5 margin:** ATL's chronic offensive shortfall under Dalton (+0.5), plus the ATL slot-CB loss against Diggs (+0.3), minus WAS WR depletion and the Omenihu absence (-0.3).
  - **-1.0 total:** a run-heavy WAS plan with a thin WR room, and ATL ≤17 in six straight.

| Sim run | home cover (ex-push) | ATL cover | push | Over | Under | WAS win (ex-tie) |
|---|---|---|---|---|---|---|
| BKR -5 / 41.5 baseline | 50.0% | 50.0% | 2.5% | 50.0% | 50.0% | 66.3% |
| BKR -5 / 41.5, adj +0.5 / -1.0 | **51.4%** | 48.6% | 2.4% | 47.0% | **53.0%** | 67.5% |
| SC -5.5, view (adj 0) | 50.0% | 50.0% | 0 | — | — | 67.4% |
| SC -5.5, fair-line (adj -0.25) | 49.3% | **50.7%** | 0 | — | — | 66.8% |

Shrunk halfway to no-vig (50% at -108/-108):
- WAS -5: 51.4% raw → **50.7%**.
- Under 41.5: 53.0% raw → **51.5%**.

Backtest note: W3–10 spread edges of 2+ went 24–16. This edge is nowhere near that, and it is mostly judgment.

## Expert / podcast / article views (none counted)

The podcast files are pending Andy's review, so they are treated as unapproved context. Expert spread picks are also context_only under S6.

- **WAS -5.5:**
  - Seth Woolcock (BettingPros YT best bet, -105).
  - Brandon Kravitz (Action Network YT; vetoed from that show's contest card by Kendra Middleton over WAS injuries).
  - Andrew Erickson (BettingPros).
  - ESPN early piece, WAS -6 (12/14).
- **Leaning the other way:**
  - Tuley (VSiN) best bet ATL +5.5.
  - PFT score call WAS 23–20, which would be an ATL cover and an Over at 43.
  - Bet Labs systems "Business Trip" and "Road Dog" on ATL, and "Med-to-High Wind" on the Under (AN, context).

Most experts sit on WAS, at -5.5 or worse. BKR is 0.5 better than their numbers.

## Counter-case

- **Spread (ATL +5):**
  - The pure model says ATL (-4.6).
  - WAS's +12 turnover margin on 9 giveaways should regress, and WAS is 4-4-1 in one-score games.
  - A run-first WAS with no healthy WR3 shortens the game, and that helps the dog.
  - The line drifted toward ATL despite public WAS money.
  - London's target volume (12 targets in W14) against a passive zone gives ATL a backdoor.
- **Under:**
  - The model's fair total is 42.7.
  - ATL allowed 175 rushing yards to CLE, and its slot CB is out against Diggs.
  - Daniels' legs are back.
  - ATL's 25 giveaways create short fields.
  - Dalton threw 41 times when trailing in W14.
  - PFT projects 43.

## Ambiguity / missing data

- The AN primer lists total_open **47.5**, but the AN openers file says **40.5** (12/14 10:50Z). I use 40.5 as the season baseline; 47.5 looks like a pre-QB-change lookahead.
- The WAS dossier's impact digest tags Croskey-Merritt "ir/worsening," but he is a projected starter who ran 17 times for 130 yards in W14. This is likely the known misclassification bug.
- Feed timestamps for Penix and Turner-Yell are dated after now (12/19 07:20Z and 06:50Z), a feed anomaly.
- Daniels' injury appears as left elbow (team report) and as ankle (worksheet). Neither carries a designation.
- FTN data is stale (through W12).

## Pre-kickoff delta checklist

1. **Daniels** gets any designation or late limitation → the spread flips to an ATL lean, and the total drops.
2. **BKR moves to WAS -5.5** → the lean moves to ATL +5.5. **WAS -3 or better** → spread PLAY.
3. **Total 40.5 or lower** → the Under edge is gone. **Wind forecast ≥15 km/h** → re-check for an Under PLAY.
4. **Cosmi or Antonio Williams** inactive → a small WAS downgrade that confirms the Under. **LaCale London or Hellams** out → a small WAS upgrade.
5. Official inactives come out ~8:30 AM PT Sun 12/20.

## Gate notes

- missing_inputs[] is empty. roster_vet is PASS (1.9 h). Kickoff has not passed.
- Friday designations:
  - One web search was done. The commanders.com report (pub 12/16) and atlantafalcons.com show Wed/Thu practice only, with the Friday column blank.
  - The Friday statuses above come from the packet's ESPN-sourced feed (12/18 18:15–23:00Z) and PFT (Aiyuk).
  - The final statuses of WAS's Chaisson, Robertson, Settle and Magee are unconfirmed.
- Podcast and YouTube picks are unapproved (pending Andy's review) and counted nowhere.
- The secondary_matchups coach and coordinator names were ignored, per rule.
- No gate stopped the run.
