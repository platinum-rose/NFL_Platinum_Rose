# Platinum Rose — 2026 W13 — CIN @ CLE — pass: sides

As of: Sat 12/05 ~8:55 PM PT (2026-12-06T04:55Z) · Kickoff: Sun 12/06 10:00 AM PT (Huntington Bank Field, open-air, grass) · Packet built_at: 2026-12-06T04:29:56Z · roster_vet: PASS (roster 2026-12-05T20:43Z, 7.8h, 6 UNVERIFIED / 1 INFO) · Inactives expected ~8:30 AM PT Sunday.

## Recommendation box

- **SPREAD:** CLE +7 -107 (BKR) | **LEAN** | basis: model (weather compression + Burrow ankle) | fair CIN -6.75 | edge 0.25 pts | LEAN only at +7 or better; at +6.5 the edge is zero; PLAY would need CLE +10.5.
- **TOTAL:** Under 40.5 -114 (BKR) | **PLAY** (gate: wind 15+ km/h forecast + QB downgrade Watson → Shedeur Sanders) | basis: news (weather/QB) | fair 39.75 | edge 0.75 pts | PLAY to 40.5 at -115; **LEAN at 40 or lower / worse than -115**. Price warning: shrunk Under prob 52.9% is below -114 break-even (53.3%); the play rests on the weather gate, not the number.
- **MONEYLINE / SU:** PASS (CIN -346 / CLE +290; shrunk CLE win 26.0% vs no-vig 24.8%, +290 break-even 25.6%). SU winner **CIN**.
- **SuperContest:** CIN -6.5 locked → **not a candidate** (0.0-pt edge at the contest line; my number is the contest number).
- **Pool:** SU **CIN**, confidence **10/16** (~73% win prob; Burrow ankle + weather variance keep it out of the top tier).

[Source: data/generated/props/bookmaker-live-2026-12-05-bengals-at-browns.json, capturedAt 2026-12-06T04:00:54.710Z; same capture as packet market.bkr_current_line_text]

## Game script

Rain and a wind ramp (fresh Open-Meteo: 14 km/h at kickoff hour rising to 21–30 km/h, gusts 45–63 km/h by 21Z) push both teams toward the run and short game. Cincinnati (EPA/play #4, Burrow 8.1 Y/A, 30 TD, 1.5% INT on FTN) is a pass-first offense (neutral pass rate 0.632) whose edge shrinks most in a sloppy second half. Cleveland's offense (EPA/play #23, 18.3 PPG, sack rate allowed 0.111) changes QB to Shedeur Sanders in his first start since Watson's season-ending tibial plateau fracture; expect a run-heavy plan with Quinshon Judkins and a conservative pass tree to Jeudy/Fannin. Likeliest shape: CIN builds a 7–14 point lead on early-window drives, then the wind turns the second half into a field-position game. That shape favors the Under more clearly than it favors either side. [Source: team dossiers data/generated/team-dossiers/2026-w13/{CIN,CLE}.md; FTN data/research-intel/review/ftn-stats-iq-weekly-synthesis-context-latest.json, generated 2026-12-06T00:56Z; Open-Meteo pull 2026-12-06T04:49Z]

## QB / availability

- **CIN:** Joe Burrow **Questionable (ankle)**, limited Wed, full Thu; Zac Taylor "feels good" about him playing. Sean Clifford elevated from the practice squad Saturday (insurance). Tee Higgins **Questionable (hamstring)**, full Friday; he was inactive last week partly because of rain. LB Demetrius Knight Jr. downgraded to **OUT** Saturday. [Source: packet availability CIN, 2026-12-05T20:57–21:59Z; news_notes ESPN 12/04 21:01Z, PFT 12/03 21:55Z, Rotowire 12/04]
- **CLE:** Deshaun Watson IR (season). **Shedeur Sanders starts** (Monken, 11/30); Dillon Gabriel QB2. OUT: WR Malachi Corley, DE Derek Barnett, DT Kalia Davis. Questionable: WR Denzel Boston (quad). TE Harold Fannin cleared concussion protocol with no designation (Rotowire/PFT 12/05 18:19–18:22Z; FantasyPros still shows Q, older and less specific). Jeudy and KC Concepcion carry no designation. CB Damarri Mathis IR.
- **If Burrow is out (inactive):** Clifford/backup starts → CIN becomes a ~1–2 pt favorite at most. Spread flips to a CLE PLAY at +7, the Under strengthens, and CLE ML becomes live. **If Higgins is out:** −0.5 pt to CIN, nudges the Under; no change in direction.

## Market

- Spread: AN open CIN -5.5 (11/29 5:00 PM PT, before Watson's injury that night) → BKR CIN -7 -109 / CLE +7 -107. That is 1.5 pts toward CIN on the QB change. Several approved shows report grabbing CLE +8.5 earlier in the week, so the line peaked near -8.5 and came back to -7. [Source: packet market.an_opener; youtube_picks_approved]
- Total: AN open 45.5 (AN primer lists 43.5) → 40.5. That is a 3–5 pt drop for Watson plus weather, so most of the weather move is already priced.
- BKR vs SuperContest: CIN -7 vs contest -6.5 (captured 12/03). The contest gives CIN half a point, but it does not create an edge for me on either side.
- Team totals (BKR): CIN 23.5 (o -116), CLE 15.5 (o -108 / u -106). 1H: CIN -4, total 20.5.
- Splits (context only, S13): spread bets 62% CIN / money 52%; total 65% Over bets / 50% money. Not used.

## Quantitative

- Power: CIN SRS +6.97 (#4), net +8.5 PPG; CLE SRS -4.33 (#24), net -3.2 PPG. Raw neutral gap 11.3 → CIN ~-9.8 at CLE before regression. Regressed ~25% it lands at -7, the market number. CLE's Pythag is 4.47 expected wins against 6 actual (one-score 6-3), which says they are worse than their record. Weather compression and Burrow's ankle pull the other way. [Source: packet power_ratings; dossiers]
- Prediction markets (context): CIN make-playoffs 97%, median wins 12.9; CLE make-playoffs 27%, median 8.8.
- FTN (W13 file): Burrow EPA/DB 0.289, CPOE 4.5%, sack 4.8%. Watson's CLE profile was EPA/DB 0.013, sack 10.1% (#1 pressured), so the Sanders swap is not a big drop from a low baseline. The book still treats it as a downgrade.
- Secondary matchups: both "watch" (severity 1.35). CIN targets Chase vs CLE man/single-high with Mathis out; CLE gets seam/post looks vs CIN with Ja'Sir Taylor out. Coach names in that block are ignored (rule 7).
- **Simulator** (`margin-simulator.mjs`, selftest PASS; calibration 2018–2025, sdMargin 12.77):

| Run | home-line | total | margin_adj | total_adj | CLE cover | CIN cover | push | Over | Under | CLE win |
|---|---|---|---|---|---|---|---|---|---|---|
| Baseline | +7 | 40.5 | 0 | 0 | 47.2% | 47.2% | 5.6% | 50.0% | 50.0% | 27.1% |
| Adjusted | +7 | 40.5 | +0.5 | -1.5 | 48.6% | 45.8% | 5.6% | 45.5% | 54.5% | 28.2% |
| SC line | +6.5 | 40.5 | 0 | 0 | 50.0% | 50.0% | 0 | — | — | 29.4% |

Adjustment reasons: margin +0.5 CLE = weather compresses expected margin in a sub-41 total, plus Burrow ankle/Higgins hamstring uncertainty, partly offset by CLE's Pythag regression. Total -1.5 = wind 18 mph / gusts 38 mph and rain in the packet forecast, plus a first start by a 2nd-year QB behind a line allowing an 11.1% sack rate.
Stated probabilities (shrunk halfway to no-vig): CLE +7 cover excl. push 51.5% raw → **50.6%** (no-vig 49.8%); Under 54.5% raw → **52.9%** (no-vig 51.3%); CLE ML 27.2% raw → **26.0%** (no-vig 24.8%).

## Expert / podcast agreement (source policy applied)

- Spread (context only, not counted): CLE side from Steve Fezzik (Ross Tucker, +7/+7.5), Lock & Cash (+8.5), Action Network (Stuckey/Doug, +7), Andrew Erickson (BettingPros, +7), Sharp or Square (+7.5) and The Favorites (+8.5). CIN side from Matt Perrault (BettingPros, -7.5). The crowd is heavily on CLE; my lean happens to match but does not rely on it.
- Total (flag_only): Todd Wishnev and a second VSiN voice on Under 42.5, Gil (VSiN) on Under 42.5. All were priced at 42.5, and the line has since dropped 2 pts. AN trend: Burrow 7-0 to the Under vs CLE (context).
- Prior-week or other-game article selections in the packet (LV@CLE unders, NO/IND items) were dropped as off-matchup.

## Counter-case

- **CLE +7 (LEAN):** CIN is far better on every efficiency measure. Favorites are 36-20-2 ATS over the last 4 weeks. CLE's 6-3 one-score record is luck that regresses, and Shedeur behind a sack-prone line could give away short fields. A two-score CIN lead in good first-half conditions holds easily.
- **Under 40.5 (PLAY):** The total already fell 5 pts, so the weather may be over-priced. The fresh forecast keeps wind under 15 km/h at kickoff hour (the worst wind comes after halftime). Wet, slippery conditions favor offenses on crossers and broken plays. Short fields from Shedeur turnovers or sacks could hand CIN 28+ on their own.
- **ML PASS / CIN SU:** A Burrow ankle re-aggravation or a late scratch puts CLE in a coin-flip spot.

## Ambiguity / missing data

- Packet weather (29.6 km/h, 100% rain at 18Z) vs fresh Open-Meteo (14.2 km/h, 53% at 18Z; 21–30 km/h by 20–21Z). The packet value looks like a 4-hour window maximum. The Under gate is met for the second half and borderline for the first.
- Opening total: AN opener file 45.5 vs AN primer total_open 43.5.
- Power-rating attribution note mentions "prior-season results" while showing 2026 11-game records.
- qb_operator_notes is empty, so QB facts come from availability/news only (no Andy-confirmed note).
- No Shedeur Sanders 2026 sample in FTN; his effect is judged from the Watson baseline plus market movement.

## Pre-kickoff delta checklist

1. **Burrow inactive** (~8:30 AM PT list): CLE +7 → PLAY, Under stays, revisit CLE ML.
2. Higgins inactive: no change of direction; Under slightly stronger.
3. Wind forecast drops below 15 km/h for the full window → Under becomes LEAN.
4. Total 40 or lower, or Under worse than -115 → Under LEAN.
5. Spread moves to CLE +6.5 → LEAN holds (edge 0); +7.5 or better → stronger LEAN (PLAY needs +10.5).
6. Boston/Fannin surprise inactive → small extra Under/CIN support.

## Gate notes

- missing_inputs[]: none.
- Roster: PASS, 7.8h old; the 6 UNVERIFIED entries are not itemized per game. No props in this pass.
- Kickoff not passed (forward pick).
- QB facts: Burrow Q (ankle) and Clifford elevation from the packet availability (ESPN/FantasyPros, 12/05); Shedeur as CLE starter from Rotowire/ESPN 11/30–12/02. No Andy operator note.
- Final injury search: one Firecrawl web search (2026-12-06 ~04:48Z) was consistent with the packet (Burrow/Higgins Q, Knight out). No official nfl.com injury page was fetched.
- Fannin designation conflict resolved in favor of the newer Rotowire/PFT "cleared" report.
- secondary_matchups coach names (Schwartz/Anarumo) ignored per rule 7. Dossier header calls FTN "through W9, stale", but the selector file is the W13 build (2026-12-06T00:56Z); the newer file was used.
- Source policy: all expert spreads/ML and splits are context only, and expert totals are flag only. None counted.
