# JAX @ TEN — Week 10 game synthesis, pass `sides`

As-of: Fri 11/13 ~8:50 PM PT (2026-11-14T04:50Z) · Kickoff: Sun 11/15 10:00 AM PT (Nissan Stadium, outdoor/grass) · Packet built 2026-11-14T04:38:22Z · roster_vet: **PASS** (0.9 h old; 5 UNVERIFIED slate-wide)

## Recommendation box

| Market | Pick @ BKR | Tier | Fair | Edge | Playable to |
|---|---|---|---|---|---|
| SPREAD | **JAX -11 (-103)** | C | JAX -12.5 | 1.5 pts | -11 at -110 or better; -11.5 only at -105 or better; pass at -12 |
| TOTAL | **Under 46.5 (-108)** | C | 45.0 | 1.5 pts | 46 at -110; pass at 45.5 |
| MONEYLINE / SU | PASS (JAX -612 ≈ fair) | PASS | JAX ~-520 (83.9%) | none | — |
| SuperContest | **JAX -10.5**, candidate (B-) | B | JAX -12.5 | 2.0 pts | contest line is locked |
| Pool | SU **JAX**, confidence **16** (largest favorite on the slate) | — | — | — | — |

Card fit: spread `parlay_leg_ok` = no (a double-digit chalk side with edge under 2 points, and the respected dog money makes it a poor correlation anchor); `standalone_preferred` = no (edge is modest). Under `parlay_leg_ok` = yes, only as a low-correlation leg. A JAX ML leg is fine for SU/pool purposes but adds no value.

## Game script

JAX is the best team in the league by every power number (SRS 10.57 #1, net PPG +13.5 #1, Pythag .819 #1) and goes to face a 1-7 TEN team (SRS -9.52 #31) [Source: packet.power_ratings]. The expected path: JAX's pass offense (EPA/dropback 0.292, FTN pass DVOA 44.0%) beats a TEN pass defense the model ranks 28th, builds a two-score lead by the half (BKR 1H JAX -7), then runs ~59 plays at 30.3 sec/play and shortens the game [Source: JAX.md dossier; reports/intel/w10-model/fair-lines-w10.json intel_notes]. TEN scores 1.68 pts/drive against JAX's 2.76, and its run game (19th) goes into JAX's #3 run defense (FTN rush DVOA -31.1%) [Source: TEN.md, JAX.md]. Liam Coen is 2-0 SU/ATS against Cam Ward, 66-10 combined [Source: packet.an_primer, Evan Abrams 11/11]. The backdoor risk is a garbage-time TEN touchdown against a JAX defense resting two new acquisitions.

## QB / availability

- QBs: Trevor Lawrence (JAX) and Cam Ward (TEN), no designations [Source: reports/intel/w10-qb-news-check-2026-11-13.md, Andy-confirmed]. The packet's `qb_operator_notes` is empty; the QB file is authoritative.
- **TEN Friday report (official)**: OUT LB Cody Barton (concussion), LB Anthony Hill Jr. (neck), G Peter Skoronski (hamstring), WR Carnell Tate (shoulder), P Tommy Townsend (knee/Achilles). QUESTIONABLE RB Tyjae Spears (knee, full Friday). Not listed: Pollard, Latham, Franklin-Myers, Jaylon Jones, Harris, Winston [Source: tennesseetitans.com "Week 10 Injury Report: Titans vs Jaguars", updated 11/13]. TEN is also missing safeties Hooker (traded to BUF) and Brooks/Williams (IR) [Source: packet.secondary_matchups]. Both starting LBs out plus a backup punter is a real downgrade beyond the model's -0.5 for Tate.
- **JAX**: Coen said S Jessie Bates III and DT Jordan Davis (both acquired at the deadline) **will not play**, a planned rest week [Source: availability feed, O'Halloran 11/13 16:23Z; ESPN 11/13]. Tuten, Meyers and Rodriguez carry no designation (DiRocco 11/13 ~21:50Z). The team site's JAX Friday column was blank: status is **unverified** for C Hainsey (concussion, limited Thu), G Cleveland, LB Combs, DE Travon Walker (rib), S Antonio Johnson. The feed's "B.J. Green II OUT" conflicts with his full Thursday practice (return-from-IR designation), so treat it as unverified.
- If Walker or Hainsey is out: no change to the pick (depth). If Lawrence were somehow out: JAX -11 → pass.

## Market

- AN open (Sun 11/8 5:00 PM PT): JAX -9.5 / 45.5, ML -545/+400 → BKR now (paste and prop-board game rows both captured 2026-11-14T03:37Z): **JAX -11 -103 / TEN +11 -113, 46.5 -108/-108, ML -612/+480**. Movement: +1.5 toward JAX, total +1 [Source: data/odds/actionnetwork-openers-2026-w10.json; data/generated/props/bookmaker-live-2026-11-13-jaguars-at-titans.json].
- SuperContest locked JAX -10.5 (captured 11/12 19:22Z): **0.5 point cheaper than BKR** [Source: data/supercontest/week-10-lines.json].
- Splits: spread JAX 92% bets / 95% money (8/5 on TEN); total Over 47% bets / 53% money; ML 99/98 JAX [Source: packet.splits, AN 11/12 23:23Z]. Primer snapshot: Over 51% bets / 59% money. **No 10-point sharp flag**: the money is as one-sided as the tickets. BetMGM reports 83% of money on JAX -10.5 [Source: news_notes, X bookmark]. The move to -11 looks driven by the public; respected handicappers lean TEN (below).
- BKR team totals: JAX 29.5 (o-102/u-112), TEN 17.5 (o+117/u-135). The juice on the TEN under shows the book expects a low TEN score.

## Quantitative

- Model baseline (fair-lines-w10, re-run 11/13 on BKR 7:36 PM lines): model line TEN +16.2, shrunk **fair TEN +13.6** (edge 2.6 to JAX), **fair total 44.8**; sim at market: JAX cover 57.7%, Under 55.3%, TEN win 13.7%; SC line: JAX 58.9% [Source: reports/intel/w10-model/fair-lines-w10.json, meta 04:42:51Z]. The model already carries TEN -0.5 (Tate, deadline trades).
- FTN (through W8, stale 1 wk): JAX D EPA/play -0.121, DVOA -17.5%; TEN O DVOA -9.9%, 17.0 pts/g; TEN D DVOA +17.4% [Source: dossiers].
- Secondary: TEN's coverage is a medium vulnerability for JAX boundary and deep throws (Brian Thomas Jr. score 3.6) [Source: packet.secondary_matchups; the stale coach names in its coverage notes are ignored].

**My adjustments on top of the market** (home-positive): margin **-1.5** at 11 (-2.0 at 10.5), total **-1.5**.
Reasons: model fair 13.6 is 2.6 points past the market, but I keep about 60% of that because (a) TEN is off a bye while JAX rests two new defenders, and (b) double-digit road favorites are historically 42% ATS. TEN's added LB/OL/punter losses offset part of that. On the total: TEN's offense is missing its WR1 and LG, and a big lead points to a run-heavy JAX second half; I trimmed toward the model's 44.8.

| Run | Cover (away / home) | Over / Under | TEN win |
|---|---|---|---|
| BKR 11 / 46.5 baseline | 48.7 / 48.7 (push 2.6) | 50.0 / 50.0 | 18.8% |
| BKR 11 adj -1.5 / -1.5 | **53.1** / 44.4 | 45.5 / **54.5** | 16.1% |
| SC 10.5 baseline | 50.0 / 50.0 | — | 19.6% |
| SC 10.5 adj -2.0 | **55.8** / 44.2 | 45.5 / 54.5 | 16.0% |

ML check: the sim's 83.9% for JAX is about -521, close to BKR's no-vig 83.3%, so there's no edge at -612.

## Expert / podcast / article agreement

- **JAX**: Sharp or Square (Chad and Simon, -9.5; one opinion across the YouTube and expert pulls), BettingPros (Erickson aside; several videos, all -9.5), PFT predicted score 24-13, Action Network early look (ML). Trends: Lawrence 13-4 ATS in his last 17; JAX 15-5 ATS in division vs TEN 4-16; Saleh 8-18 ATS from Week 10 on; Coen 17-9 ATS [Source: an_primer, expert_picks_pull, youtube_picks_approved].
- **TEN**: Ross Tucker show (Tucker and Fezzik best bet, 2u at +10.5; **one opinion**), Andrew Erickson (best bet at +11), VSiN Tuley (best bet at +10.5), VSiN Zachary Cohen (+10.5 -108), John Ewing / Bet Labs (teams off a bye are 13-1 SU and 10-4 ATS this year), Bet Labs (double-digit road favorites 58-81-1 ATS since 2003), Fade Covering Teams system (623-525-32) [Source: pick_signals, news_notes, an_primer]. The model file counts expert votes at JAX 2 / TEN 3 (dissent flag).
- Lock & Cash W10 video: "Pass; initial lean TEN +10.5" [Source: data/twitter/twitter-video-picks-2026-w10.json]. Brandon Anderson: none present; excluded anyway.
- Repricing: the JAX analysts were priced at -9.5, and the line is now -11. That is 1.5 points worse, and it crosses 10. Their stated edges barely survive.

## Counter-case

- **Spread**: the respected handicappers are on TEN. The bye spot and rest advantage are real; JAX's two new defenders sit; 10 and 11 sit in a dead zone of the margin distribution, so a 10-point JAX win is a plausible landing spot. TEN scored 24 and 36 in its last two games before the bye.
- **Total**: TEN's defense is missing both starting LBs and three safeties, and JAX scores 28.6 PPG. A 31-17 game goes over. The last two TEN games went 51 and 79 total.

## Ambiguity / missing data

Weather source is missing (`2026-w10-weather-venue.json`), and the venue is outdoor in mid-November. JAX Friday designations are not published on the team site. The fair-lines file's `opener_home_line` 10.5 / `opener_total` 46.5 disagrees with the AN opener 9.5 / 45.5; I used AN as the baseline. FTN is through W8. Davon Godchaux's (acquired 11/9) role is unverified.

## Pre-kickoff delta checklist

- Inactives at **8:30 AM PT Sun**: check JAX Walker, Hainsey, Cleveland and TEN Spears.
- Spread: JAX -11.5 at -110 or worse → downgrade to PASS; -12 → PASS. TEN +12 or better → re-evaluate as a JAX-only SC play.
- Total: 45.5 or lower → pass the under; a wind forecast of 15+ mph strengthens the under.
- Any late news that Bates or Davis plays is a small boost for JAX.

## Gate notes

1. missing_inputs[]: empty, but the weather source is flagged missing, so the total is capped at C.
2. Roster: PASS, 0.9 h old. The dossiers still say "roster_gate: failed / availability missing" (a build-time artifact); availability came from the packet plus the official site.
3. Kickoff has not passed.
4. QBs come from the Andy-confirmed QB file; `qb_operator_notes` is empty.
5. FantasyPros statuses (Green OUT, Nazeeh Johnson suspension) are unverified.
6. One Friday injury web search was done: TEN is complete, JAX's Friday column is blank.
7. The secondary-matchup coverage notes carry stale DC names; ignored.
