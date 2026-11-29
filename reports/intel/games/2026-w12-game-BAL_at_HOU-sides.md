# Platinum Rose W12 game synthesis: BAL @ HOU (pass: sides)

- As of: Sun 11/29/2026 ~1:00 AM PT
- Kickoff: Sun 11/29 10:00 AM PT (1:00 PM ET), NRG Stadium (retractable roof)
- Packet built: 2026-11-29T08:49:01Z (`scratch/w12-game-synthesis-queue-sides.json`)
- roster_vet: **BLOCK** (blocking items are Brandon Aiyuk SF/WSH only, none in this game). No props are made in this pass.

## Recommendation box

| Market | Pick @ BKR | Status | Basis | Fair | Edge | Play-to |
|---|---|---|---|---|---|---|
| SPREAD | **HOU -7 +100** | LEAN | model | HOU -7.25 (fair-lines script -7.4) | +0.25 pts (script +0.4) | LEAN to -7 at -110 or better; at -7.5 it flips to LEAN BAL +7.5. PLAY only at HOU -5 or better |
| TOTAL | **Over 47.5 -105** | LEAN | news | 48.0 view / 47.4 script | +0.5 view (script -0.1) | LEAN Over to 47.5; at 48.5+ it flips to LEAN Under |
| MONEYLINE / SU | HOU -311 | PASS | market | HOU about 74% (no-vig 73.4%) | none (needs 75.7%) | none |

- **SuperContest (HOU -6.5):** HOU is the side (fair edge about 0.75 to 0.9 vs the contest line, sim 52.7% raw, 51.4% after shrink). `supercontest_candidate: n`. It is too thin for one of the five, but HOU -6.5 is the right side if you need a filler.
- **Pool:** straight-up winner **HOU**, confidence **12/16**. BUK BUK: HOU.
- Card fit: spread and total are not cash parlay legs (LEAN). `standalone_preferred: n`.

[Source: packet market.bkr_current_line_text plus BKR board `data/generated/props/bookmaker-live-2026-11-28-ravens-at-texans.json` capturedAt 2026-11-29T01:14Z; `reports/intel/w12-model/fair-lines-w12.json` row BAL@HOU]

## Game script

Houston's pass game drives this. BAL's defensive front is thinner (DT Nnamdi Madubuike OUT), and so is the middle of the field (S Jaylinn Hawkins OUT, S Jahquez Robinson IR). The Ravens allow 26.7 pts/g and 0.081 EPA/dropback. Houston's passing offense is efficient: 0.168 EPA/db, CPOE +6.9%, only 6 turnovers. [Source: FTN team-defense/team-offense context, `ftn-stats-iq-weekly-synthesis-context-latest.json` 2026-11-24; packet availability BAL]

Houston's run game is poor (-0.183 EPA/att, 33.1% success). Expect C.J. Stroud to throw to Marvin Harrison Jr. and Nico Collins. The secondary file rates both at opportunity 7.5 against BAL's man-heavy, blitz-heavy shell, and WR Kayshon Boutte is OUT. [Source: packet secondary_matchups HOU offense; availability HOU]

Baltimore has Jacoby Brissett (third start for BAL) and Derrick Henry, who is out of concussion protocol with no designation. They will need to stay on schedule against a Houston pass rush that sacks on 8.9% of dropbacks. DE Danielle Hunter is OUT, which leaves Will Anderson Jr. to carry the rush. BAL has given up a 7.1% sack rate and 15 turnovers (2.26%). It has the league's worst second-half point differential (-98) and has allowed a league-worst 54 points off turnovers over its last seven games. Houston has allowed 9 points off turnovers, the fewest in the league. [Source: FTN pass-rush/pass-protection; packet article_notes, Sharp Football worksheet, Rich Hribar, 2026-11-25]

The likely script is HOU leading by one or two scores in the second half and BAL scoring late in garbage-time volume. That backdoor risk is what keeps HOU -7 a LEAN.

## QB / availability

- **BAL QB: Jacoby Brissett** (packet `projected_starters.BAL.known`; no `qb_operator_notes`). Lamar Jackson is on IR (thumb), and ESPN lists his estimated return as Dec 27. Huntley and Thompson are on IR per the FantasyPros feed (needs_human_review). Kedon Slovis was waived. Brissett went 24/37, 276 yds, 1 TD, 1 INT in the 35-33 loss at CAR. [Source: packet availability BAL; ESPN game page 401873085, fetched 11/29 ~12:50 AM PT]
- **HOU QB: C.J. Stroud** (packet known starter). Graham Mertz is on IR. Stroud has multiple TD passes in five straight games. [Source: packet; article_notes Sharp worksheet]
- **Final designations (ESPN, fetched 11/29):**
  - BAL OUT: G Olaivavega Ioane, DT Madubuike, S Hawkins.
  - BAL Questionable: LB Adisa Isaac (hamstring).
  - BAL active: CB Marlon Humphrey returns from a team benching, role uncertain. Henry, Flowers and Bateman have no designation.
  - HOU OUT: G Keylan Rutledge, DE Hunter, TE Brevin Jordan, WR Boutte.
  - HOU Questionable: LB Jake Hummel.
  - HOU active: RB Woody Marks (no designation, splits work with David Montgomery), Dalton Schultz, Wyatt Teller and Sheldon Rankins (none designated).
- **Scenarios:**
  - If Henry is a late scratch (re-entered protocol Wednesday), BAL loses its best offensive identity. HOU -7 moves closer to a 1-point edge, and the Under gains a little.
  - If Humphrey plays a full role, BAL's coverage improves a little. That is already roughly priced.
- Inactives come out at **8:30 AM PT**.

## Market

- **AN open:** HOU -6.5 / total 46 (Sun 11/22). **BKR now (Sat 5:13 PM PT):** HOU -7 +100 / BAL +7 -116, o47.5 -105 / u47.5 -111, ML HOU -311 / BAL +263.
- **BetOnline (Sat 8:10 PM PT):** HOU -7 -105 / BAL +7 -115, 47.5 -110/-110.
- **DraftKings:** -6.5 per BettingPros and ESPN.
- **Movement:** the spread moved half a point toward HOU, through to the 7. The total rose 1.5 points.
- BKR's juice pushes BAL +7 to -116. Books are shading the dog at 7, so -7 at +100 is the cheap way to own HOU.
- **BKR vs SuperContest:** contest line -6.5, half a point better for HOU.
- **Splits (context only, S13):** 60% of bets and 61% of money on HOU, 63% and 68% on the Over. These are not a reason for either pick.
- **Team totals (BKR):** HOU 27.5 (o +101), BAL 20.5 (o +104).

## Quantitative

- **Power ratings:** HOU SRS +2.25 (#13), BAL -6.04 (#26). Model rank: HOU #12, BAL #25. [Source: `team-power-ratings-2026.json` 2026-11-28]
- **Prediction-market win-total medians:** HOU 8.96, BAL 7.04. Context only.
- **Fair-lines script:** model -7.8, fair -7.4, edge +0.4. Components: SRS 8.28, DVOA 3.86, YPP 2.03, HFA 1.5. ADJ: HOU -0.5 (Hunter, Boutte, Rutledge), BAL -1.5 (Brissett vs season, Madubuike). Fair total 47.4. [Source: `fair-lines-w12.json` meta.adjustments, 2026-11-29T06:19Z]
- **My adjustments:** margin +0.5 home. HOU had 10 days of rest (TNF W11) against BAL's normal week, and BAL has turnover and second-half fragility. Total +0.5: three starting defenders are out across the two fronts and secondaries, and HOU's passing efficiency faces a depleted BAL middle.

| Sim run | Home cover (excl push) | Push | Over | HOU win |
|---|---|---|---|---|
| -7 / 47.5 baseline | 50.0% | 5.6% | 50.0% | 72.9% |
| -7 / 47.5, adj +0.5/+0.5 | **51.5%** | 5.5% | **51.5%** | 74.0% |
| SC -6.5, adj +1.0 (same view) | **52.7%** | 0 | 51.5% | 72.9% |

Shrunk halfway to no-vig:
- HOU -7: raw 51.5% vs no-vig 48.2%, stated **49.8%**. At +100 this is roughly breakeven, which is why it stays a LEAN.
- Over: raw 51.5% vs no-vig 49.3%, stated **50.4%** (breakeven at -105 is 51.2%).
- ML: raw 74.0% vs no-vig 73.4%, stated 73.7% (-311 needs 75.7%), so PASS.

The W3-10 backtest went 24-16 on 2+ point edges, which is not yet proven. This edge is well under that and is model-only.

## Expert / article agreement

- **For HOU:** PFT predicts Texans 27-23 (straight-up, context only). Its margin of 4 actually implies BAL +7 covers. VSiN's Wes Reynolds has HOU -0.5 as a teaser leg (context only, not comparable). ESPN's survivor column names HOU as a use-this-week team (context).
- **For the Over:** Andrew Erickson (BettingPros) has Over 47.5 (expert total, **flag_only**). PFT's 50-point projection also leans Over. These flag the total as worth a look but give no support.
- **Against HOU -7:** PFT's 4-point margin. Nobody in the packet has a BAL spread pick.
- I dropped a VSiN "Ravens-Panthers Over 43.5" signal (prior week) and an Ian Undery BAL/DEN/PIT row (not this matchup).
- No expert picks pull, no podcasts and no approved YouTube picks for W12.

## Counter-case

- **BAL +7:** Brissett has moved the offense: 33 points at CAR and 276 yards passing. Houston is 1-4 at home. Houston's run game cannot salt away a lead, so BAL gets back-door chances. Hunter's absence softens the pass rush. A 7-point favorite lands exactly on 7 about 8% of the time (sim m7 8.3%), and BAL owns the hook at -116.
- **Under:** HOU's defense allows 22.2 pts/g with a 39.3% success rate. Brissett for Lamar is a real QB downgrade. HOU's poor run game plus the clock running with a lead could shorten the game, and the roof will likely be closed (no weather boost). The total already rose 1.5 points from the open, so the injury news may be fully priced.

## Ambiguity / missing data

- The W12 team dossiers are not at the packet paths (`data/generated/team-dossiers/2026-w12/` does not exist). I took coach names from news only: Jesse Minter (BAL), DeMeco Ryans (HOU). I ignored the coordinator name in the secondary-matchups note.
- The Action Network primer, the weather file and the YouTube file are missing.
- The ESPN page shows a "6:00 PM" time. That is 18:00 UTC, which matches the packet's 1:00 PM ET.
- ESPN lists the opener as -1.5 / 45.5. That is likely a parse artifact; I used the AN open of -6.5 / 46.
- FTN DVOA is blank in the 11-24 export, so DVOA comes from the 11-20 export via the fair-lines meta.
- The availability feed has the FantasyPros "IR" rows flagged needs_human_review.

## Pre-kickoff delta checklist

- [ ] 8:30 AM PT inactives: Henry, Humphrey's role, Adisa Isaac (BAL); Hummel (HOU).
- [ ] BKR HOU moves to -7.5: flip to LEAN BAL +7.5. Moves to -6.5: HOU stays a LEAN and gets better.
- [ ] BKR HOU -7 price worse than -115: lean stands, but the value is gone.
- [ ] Total 48.5+: flip to LEAN Under. 46.5 or lower: Over lean firms up.
- [ ] Roof: if it is announced open, weather is still benign (65°F).

## Gate notes

1. missing_inputs: Action Network primer. The spread and total are capped at LEAN regardless.
2. roster_vet BLOCK, 0.0 h old. The blocking items are Aiyuk SF/WSH only, none in this game. I treated all players as unverified, and no props were made in this pass.
3. Kickoff has not passed (10:00 AM PT), so this is a forward pick.
4. Starters come from packet `projected_starters`. Final designations were checked with one ESPN fetch.
5. The W12 slate file was drafted by Claude and is not confirmed by Andy. The Supabase pull was rebuilt through the connector (`w12-pull.json` pulled_via). No W12 podcasts were ingested. The weather file and team dossiers are missing.
