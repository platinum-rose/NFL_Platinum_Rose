# DAL @ LAR — Week 15 game synthesis, pass `props`

- As of: Fri 2026-12-18 evening PT. Kickoff Sun 12/20 1:25 PM PT, SoFi Stadium (dome; weather moot). Inactives ~11:55 AM PT.
- Packet built_at 2026-12-19T02:13:40Z. roster_vet PASS (age 1.9 h). Prices: Bookmaker per-game board capturedAt 2026-12-19T02:07:32Z [Source: data/generated/props/bookmaker-live-2026-12-18-cowboys-at-rams.json]. Game line context: LAR -3 -122, o/u 51.5 -108 (BKR).

## Recommendation box (props; no PLAYs, six LEANs)

| Player | Market | Line / price | Book, capturedAt | Basis | Status | edge_prob (shrunk) | Parlay leg |
|---|---|---|---|---|---|---|---|
| Matthew Stafford | Pass yds | **Under 233.5 -115** | BKR 02:07Z | usage | LEAN | +3.2 (raw 58%, shrunk 54.8% vs no-vig 51.6%) | n (LEAN) |
| Matthew Stafford | Completions | Under 19.5 -110 | BKR 02:07Z | usage | LEAN | +2.5 | n; same ticket as yds |
| Konata Mumpfield | Receptions (core four) | **Over 3.5 -113** | BKR 02:07Z | usage | LEAN | +3.4 (raw 58%, shrunk 54.6% vs 51.2%) | n as LEAN; first core-four candidate if it reaches PLAY |
| Blake Corum | Rush yds | Under 95.5 -127 | BKR 02:07Z | usage | LEAN | +2.0 | n; flips PASS if Kyren Williams inactive |
| Blake Corum | Carries | Under 19.5 -125 | BKR 02:07Z | usage | LEAN | +2.0 | n; same ticket as rush yds |
| George Pickens | Receptions (core four) | Under 5.5 -136 | BKR 02:07Z | expert | LEAN | +1.5 | n |

Price sensitivity: Stafford yds Under is LEAN at -115 and goes PASS past -125. Mumpfield Over needs about -125 with a 4-point read to become a PLAY; at 4.5 it is PASS. Rushing rung note: for any Corum Over ticket use the lower rung o89.5 -185 or o85.5 -192 (same capture); the o99.5 at -113 is the expert number only. PASS: Dak Prescott yds/cmp/TD/rush, Stafford TDs, Lamb (rec 7.5, yds 91.5), Javonte Williams rush 61.5 and rec, Pickens yds, Corum rec. Javonte Williams carries Under 17.5 -144 is too steep for a thin read.

**Anytime TD candidates (for 7e ATD 7-leg). DraftKings Predictions, REFERENCE ONLY; no BKR/BetOnline ATD row captured, so confirm the executable price.** Cash-eligible under +350 (P6): Corum -223, Javonte Williams -150, Lamb -108, Kyren Williams +108, Pickens +138, Mumpfield +203, Higbee +223, Parkinson +270. [Source: data/generated/props/draftkings-predictions-live-2026-12-18-cowboys-at-rams.json, 01:48Z]. Best 7e fits: Corum (if Kyren is out), Williams, Lamb (status check), Pickens.

**First TD candidates (8a parlay, promo-only, DKP reference):** Corum +376, J. Williams +488, Lamb +809, Kyren Williams +900, Pickens +1011, Mumpfield +1329, Higbee +1329.

## Game script
LAR is run-heavy, slow and defense-led; Dallas has the #2 offense by EPA and the #32 defense; BKR has DAL +3 with total 51.5 and LAR team total 27.5, DAL 23.5 [Source: sides file, DAL/LAR dossiers]. The sides pass leans LAR -3 and Under 51.5, both LEAN. That script favors Rams rushing volume and Stafford under-volume, against a Dallas pass game facing two missing LAR corners (Wallace OUT, Watson IR; McDuffie returning limited).

## QB / availability
Prescott and Stafford start (Andy confirmation file per sides pass; `qb_operator_notes` is empty). Stafford has a right-elbow UCL sprain and practiced fully. LAR: Speights OUT, Wallace OUT, Garrett Q (expected to play), Nacua and Adams on IR. Packet: Mumpfield chest, full Thursday; Kyren Williams toe, full Thursday. DAL: Ferguson Q, Turpin Q, Mingo Q; Lamb and J. Williams were not on the Wednesday report (dossier still lists them Questionable: unresolved). One web search for final Friday reports returned only 2019 and prior-season pages, so DAL final designations are unverified beyond the packet feed.
If Kyren is out: Corum Overs become live and the Unders PASS. If Stafford is limited: yds/cmp Unders move toward PLAY.

## Market / quantitative
Props have no calibrated model; probabilities are my reads shrunk halfway to no-vig. Secondary matchups: DAL offense vs LAR rated high vulnerability (6.49); LAR offense vs DAL medium (4.05). FTN stale (LAR through W12). Splits not used.

## Experts and podcast context
Counted (expert props): Frank Ammirante (Action Network feed) Corum o99.5 -110 and ESPN betting preview Corum o99.5 -100 are on the Over, against my Under lean; Andrew Erickson (BettingPros) Pickens Under 5.5 -130, now -136 at BKR. **Unapproved podcast context (not counted as support):** Chris Welsh (BettingPros) Mumpfield o4 -119 (BKR line is 3.5 -113); Simon Hunter DAL +3.5 spread.

## Counter-case
Stafford Under: DAL's defense is #32 and the Rams may need points. Mumpfield Over: a run-heavy script and a possible Kyren return cut targets. Corum Under: soft DAL run D and two experts on the Over; Under only holds if Kyren plays. Pickens Under: two missing LAR corners and possible Lamb/Ferguson limits funnel targets to him.

## Ambiguity
BetOnline Sunday props are posted only for SEA@PHI, CHI@BUF and CIN@CAR; this game has BOL game lines and specials only. The Bookmaker boards for JAX@HOU (~82 rows) and DEN@LV (~36 rows) are thin. BKR has no ATD/First-TD rows for this game. The BKR file carries duplicate rows per line at different prices; I used the primary two-way row. DAL final designations and Kyren's toe are unresolved.

## Pre-kickoff delta checklist
Inactives at 11:55 AM PT: Kyren, Garrett, Lamb, J. Williams, Ferguson, Stafford limited news. BKR moves: Stafford yds Under past -125, Mumpfield line to 4.5.

## Gate notes
roster_vet PASS. missing_inputs: BetOnline player-prop board thin (22 rows). Kickoff not passed. `youtube_picks_approved` treated as unapproved podcast context. No git, Supabase, ledger or paid calls.
