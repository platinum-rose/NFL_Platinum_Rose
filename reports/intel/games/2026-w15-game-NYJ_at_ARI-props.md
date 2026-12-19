# NYJ @ ARI: Week 15 game synthesis, pass `props`

As of Fri 2026-12-18 evening PT · Kickoff Sun 12/20 1:05 PM PT (21:05Z), State Farm Stadium (retractable roof, decided game day) · Packet built 2026-12-19T02:13Z · roster_vet **PASS** (roster source 2026-12-18T23:34Z, 1.9 h; 2 UNVERIFIED, 1 INFO) · Inactives due **11:35 AM PT Sun**.

## Recommendation box (props)
No PLAY: nothing beats the no-vig price by 4+ points after shrinking. Five LEANs, Unders first. All prices are real Bookmaker (BKR) rows captured 2026-12-19T02:06:29Z. [Source: data/generated/props/bookmaker-live-2026-12-18-jets-at-cardinals.json]

| Player | Market | Line / price | Book | Basis | Status | edge_prob (shrunk) | Parlay leg |
|---|---|---|---|---|---|---|---|
| Geno Smith (NYJ) | Pass TDs **Under 1.5** | -106 | BKR | matchup | LEAN, core-four | +2.8 (raw 55 / shrunk 52.3 / no-vig 49.5) | y, core-four, price near even |
| Breece Hall (NYJ) | Carries **Under 11.5** | +116 | BKR | usage | LEAN | +2.7 (raw 50 / 47.3 / 44.6) | y |
| Kedon Slovis (ARI) | Pass yds **Under 199.5** | +104 | BKR | matchup | LEAN | +2.4 (raw 52 / 49.6 / 47.2) | n, one game-script leg only |
| Garrett Wilson (NYJ) | Receptions **Over 4.5** | -116 | BKR | usage | LEAN, core-four | +1.6 (raw 55 / 53.4 / 51.8) | y, price at limit |
| Kedon Slovis (ARI) | Pass TDs Under 1.5 | -206 | BKR | matchup | PASS (price) | +1.6 (raw 68 / 66.4 / 64.8) | n, -206 is outside the +300 to +600 window |

Price sensitivity: Geno U1.5 is a LEAN at -106 and drops to PASS at -120 or worse. Hall U11.5 stays LEAN to -105 (the board also shows Hall Over 11.5 at -152 on its ladder, inconsistent with the +116 Under, so re-check before use). Slovis U199.5 is LEAN to -105. Wilson O4.5 is LEAN to -120.
Rung note: Under legs only, so no one-notch-lower rush-yard rung applies.
Probabilities are my reads shrunk halfway to the no-vig price. Props have no calibrated joint model, so none of these are model probabilities.

**Anytime TD candidates** (no BKR or BetOnline ATD rows exist for this game; prices are DraftKings Predictions, **reference only, not executable**, captured 2026-12-19T01:48Z; re-price on a real book before the 7e card). Cash-eligible only under +350 (P6): Breece Hall NYJ +144, Braelon Allen NYJ +156, Garrett Wilson NYJ +163, Tyler Allgeier ARI +150, Trey McBride ARI +150, Adonai Mitchell NYJ +270 (hip, no designation), Omar Cooper Jr. NYJ +317, Jeremiyah Love ARI +138 (**Questionable, unverified**). Over the cutoff: Harrison Wallace III ARI +376, Mason Taylor NYJ +426 (an Action Network TD show names him, unapproved). My lean list for 7e: Hall, Allgeier, Wilson. NYJ converts only 40% of red zone trips into TDs, which trims every NYJ TD price.
**First TD candidates** (promo only, DK Predictions reference): Hall +567, Love +669, Allgeier +733, McBride/Allen/Wilson +809, Mitchell +1150. Pick list for 8a: Hall, Allgeier, Wilson.

## Game script
NYJ favored by 5.5 over an ARI team (SRS -8.5, #31) starting Slovis for the second straight game. Expect FG-heavy drives for NYJ (40% red zone TD rate) and a run-leaning ARI plan (Allgeier 29 carries last time). That favors Geno TD Under, Hall carry Under (Allen taking the larger half) and a modest Slovis yardage Under. [Source: reports/intel/games/2026-w15-game-NYJ_at_ARI-sides.md; NYJ dossier]

## QB / availability
QBs (Andy-confirmed, qb_operator_notes): NYJ Geno Smith, ARI Slovis. Packet projected_starters lists Brissett/Beck for ARI; the operator note overrides it. Beck is the Questionable backup (back). If Slovis is pulled, Slovis Unders hit more and ARI Overs are void.
Friday final reports [Source: sides file citing azcardinals.com and newyorkjets.com injury reports; web search 12/18 confirmed Love "uncertain", LaFleur "we'll see today"]: NYJ out DE Baron, G Cooper; Questionable LB McCrary-Ball, OT Max Mitchell. ARI Questionable Beck, RB Love (ankle, LP all week), S Wydett Williams Jr. (DNP Friday); S Wingard on IR. If Love plays, Allgeier's carries and ATD price weaken. If Love sits, Allgeier ATD improves.

## Market
BKR game lines NYJ -5.5, total 43.5 (AN open NYJ -3.5 / 45.5; SuperContest NYJ -4.5). Sides pass: ARI +5.5 and Over 43.5 are LEANs. Team totals BKR: NYJ 24.5 (-106/-108), ARI 18.5 (-112/-102). Splits are context only (S13).

## Expert / podcast context
**Unapproved podcast context** (the packet field `youtube_picks_approved` is mislabeled this week and holds picks still pending Andy's review; none counts as approved expert support): Andrew Erickson (BettingPros) Hall U11.5 carries -113 (cited Allen's carry line rising and Hall unders in 3 of 4; same direction as my LEAN, but I did not count it). Steve Fezzik NYJ -4.5 spread is context_only.
Counted expert props (articles): Kyle Murray (Action Network) Wallace O4.5 rec +134 (BKR now +133; I PASS, Under is -157 and unattractive); Frank Ammirante McBride O66.5 rec yds (no BKR row, no pick); Zachary Cohen (VSiN) Slovis O1.5 pass TD +162 (disagrees with my Slovis Under; BKR now +174); BettingPros Allen U1.5 rec (no BKR row).

## Counter-case
- Geno U1.5 TD: ARI defense allows 2.94 pts/drive at home and Wingard is out, so deep passes may score.
- Hall carries U: NYJ is a favorite and could run late with a lead, lifting Hall's carries.
- Slovis yards U: he threw 309 yards, 3 TD last game and NYJ has a thin defensive front.
- Wilson Over: a lead means fewer targets; Wilson was at a 4.5 line with Mitchell possibly returning.

## Ambiguity / missing data
- BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR; this game's BetOnline board has 22 rows (game lines, specials, TD totals), no player props. Bookmaker boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin.
- No BKR rows for Allgeier, Love, Allen yards ladder only, McBride, Taylor TDs: no pick on those; ATD and First-TD exist only as DK Predictions reference.
- ARI dossier lists Love on IR; ESPN/Rotowire report him Questionable. Treat Love as unverified.
- FTN context stale (NYJ through W12, ARI through W13). Slovis has a single start of sample.
- Hall carry board is inconsistent (O/U pair vs ladder).

## Pre-kickoff delta checklist
Inactives 11:35 AM PT: Love in or out (Allgeier ATD, Hall script), Beck active (QB backup), Wydett Williams Jr., Max Mitchell. Roof closed or open (dome assumed). Re-price Geno U1.5 -106 and Hall U11.5 +116. Re-price ATDs at a real book.

## Gate notes
roster_vet PASS (2 UNVERIFIED). missing_inputs: BetOnline player-prop board thin (22 rows), so all prop picks rest on BKR only. Kickoff has not passed. Friday injury reports confirmed via team-site report in the sides file and one web search (search returned Love uncertain only). Spread and total are not repeated here; see the sides file.
