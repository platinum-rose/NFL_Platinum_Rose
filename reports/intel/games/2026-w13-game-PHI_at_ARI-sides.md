# PHI @ ARI — Week 13 game synthesis, pass: sides

As of 2026-12-05 ~8:55 PM PT (2026-12-06T04:54Z) · Kickoff Sun 12/06 1:05 PM PT (21:05Z), State Farm Stadium (retractable roof) · packet built 2026-12-06T04:29:56Z · roster_vet PASS (roster 7.8 h old; 6 UNVERIFIED, 1 INFO) · inactives due 11:35 AM PT Sunday.

## Recommendation box

- **SPREAD:** ARI +4 -104 (BKR) | **LEAN** | basis: model | fair PHI -3.75 | edge 0.25 pts | LEAN holds at ARI +4 or better; it becomes a PLAY only at ARI +7.5 or better (2.0-pt fair edge); at +3.5 the lean is a coin flip
- **TOTAL:** Under 38 -108 (BKR) | **LEAN** | basis: news (ARI QB downgrade: Kedon Slovis, first career start) | fair 37.5 | edge 0.5 pts | lean to 37.5; the PLAY gate's named-QB-downgrade condition is technically met, but the 0.5-pt edge and the move already in the price (AN open 38.5) keep it a LEAN
- **MONEYLINE / SU:** PASS on price (PHI -205, no-vig 65.1%; model 62% raw, 63.6% shrunk) | straight-up winner **PHI**
- **SuperContest:** ARI +4.5 (contest line, PHI -4.5): sim cover 52.7% raw, 51.3% shrunk; edge 0.5 pts vs the contest line → `supercontest_candidate: n` (usable only as a filler dog)
- **Pool:** SU PHI, confidence **9/16**

Sim, BKR line (home ARI +4, total 38): baseline ARI cover 50.0% (excl. push), Under 50.0%; adjusted (margin +0.5 home, total -1.0) ARI cover 51.4% raw → 50.2% shrunk to the no-vig 49.1%; Under 53.1% raw (excl. push) → 51.6% shrunk. Push on 4: 2.4%. [Source: scripts/intel/margin-simulator.mjs runs, 2026-12-06T04:5xZ]

## Game script

This is a low-total game between two bottom-six offenses. PHI's offense ranks #30 in EPA/play (-0.120) and ARI's ranks #26 (-0.079). The defenses are #28 (PHI) and #30 (ARI). [Source: team-dossiers/2026-w13/PHI.md, ARI.md, nflverse through W12] I expect PHI to lean on Saquon Barkley, who is playing through a neck injury, and on Joe Milton's off-schedule passing against a zone-match ARI secondary that is missing starting S Andrew Wingard (IR) [Source: packet secondary_matchups, PHI-vs-ARI severity 4.73, medium]. ARI's offense runs through Tyler Allgeier as the workhorse, because Bam Knight is out and Jeremiyah Love won't play until after the bye. Trey McBride is the main target, against a PHI secondary missing CB Jonathan Jones and S Marcus Epps (ARI-vs-PHI severity 6.3, high). ARI's offense has managed 0.85 points per drive over its last four games [Source: news_notes Sharp Football worksheet, 2026-12-02]. The likely shape is PHI 21–17 in a grind. PHI's four wins all came by four points or fewer (24-22, 24-20, 19-16, 39-38) [Source: PHI dossier game log], so a margin near the number is the modal outcome. That is why the spread lean goes to the dog getting +4.

## QB / availability

- **PHI:** Joe Milton III starts. Jalen Hurts is on IR [Source: availability FantasyPros 2026-12-06T07:20Z; news_notes ESPN 2026-12-03]. Milton was PFF's Week 12 offensive player of the week [Source: news_notes PFF 2026-11-30]. Friday report: **Out** TE Dallas Goedert (shoulder), CB Jonathan Jones (ankle), S Marcus Epps (foot). **Doubtful** RB Tank Bigsby (abdomen; still on IR). **Questionable** WR DeVonta Smith (glute/elbow, limited). [Source: philadelphiaeagles.com Week 13 injury report, Fri 12/04; phillyvoice.com, same date] Barkley says he won't be 100% the rest of the season [Source: ESPN injuries API 2026-12-04].
- **ARI:** Kedon Slovis makes his **first career start**. He is ARI's fifth starting QB this season and replaces Carson Beck (back, **Out**) [Source: news_notes ESPN/PFT/Rotowire 2026-12-04]. **Out:** RB Bam Knight (back), LB Cody Simon (shoulder). Jeremiyah Love is out until after the bye. **Questionable:** OLB Zaven Collins (hip), OLB Eku Leota (ribs), OL Jon Gaines II (ankle), CB Max Melton (foot). [Source: same team-site report]
- **If Smith is out:** PHI's passing game thins further (Goedert is already out), which favors ARI +4 and the Under. If Smith plays, the PHI side and the total each tick about 0.5 toward PHI and the Over. If two or more of Collins, Leota and Melton sit, ARI's defensive front cluster risk (already flagged) grows, which favors PHI.

## Market

- **BKR current:** PHI -4 -112 / ARI +4 -104, o/u 38 -108/-108, ML PHI -205 / ARI +178. The game-lines paste was captured 2026-12-06T04:00:54Z and the per-game BKR board (2026-12-06T04:03:51Z) shows the same numbers [Source: bookmaker-gamelines-2026-12-05-week13.raw.txt; bookmaker-live-2026-12-05-eagles-at-cardinals.json]. BKR team totals: PHI 21.5 (o -101 / u -113), ARI 16.5 (o -110 / u -104). BKR 1H: PHI -3, total 19.5.
- **BetOnline:** PHI -4 -107 / ARI +4 -113, total 38 -110 each, ML -205/+177 [Source: betonline-live-2026-12-06-eagles-at-cardinals.json, 04:10Z].
- **AN open** (Sun 11/29 5 PM PT): PHI -3.5, total 38.5, ML -185/+157. Since then the side has moved 0.5 toward PHI and the total 0.5 down. The AN primer lists a total open of 43.5, which looks like a pre-QB-news lookahead number, so the total has fallen 5.5 points from that look. [Source: packet market.an_opener; an_primer.game.total_open]
- **SuperContest:** PHI -4.5. That is 0.5 pts more for ARI than BKR's +4.
- **Splits (context only, S13):** PHI has 79% of spread bets and money, 92% of ML bets and 99% of ML money; the Over has 80% of bets and 82% of money. Not used as a reason.

## Quantitative

- **Power:** PHI SRS -5.75 (#27), net PPG -6.27; ARI SRS -8.74 (#30), net PPG -11.83 (#32). After roughly 1.5 points for ARI's home field, these imply PHI -1.5 (SRS) to PHI -4 (net PPG). Net EPA per play is close to even (PHI -0.181, ARI -0.168).
- **My view:** PHI by 3.5. That is the rating blend (about -2.5) adjusted for Slovis versus ARI's season-average QB play (about +1.75 toward PHI) and for PHI's missing pieces, Goedert, Jones, Epps and a limited Smith (about -0.75). **margin_adj +0.5 (home-positive)** vs the BKR line and +1.0 vs the contest line. **total_adj -1.0:** ARI's 0.85 pts/drive over the last four games with a first-start QB, PHI's 1.73 pts/drive, a domed game with no weather effect, and PHI's 4.54 YPP offense.
- **Prediction markets:** win-total medians are PHI 6.75 and ARI 5.08, consistent with PHI as the better team. They are context only.
- **FTN** (through W10/W11, stale): PHI offense sack rate 8.7%, success rate 34.7%. ARI defense allows 62.3% open targets and 0.309 EPA per dropback, the soft spot Milton can attack.

## Expert / podcast agreement vs disagreement (all side and total opinions are context only under S6)

- **ARI side:** Stuckey (Action Network, ARI +4.5, six-pack best bet), Simon Hunter (Sharp or Square, ARI second half), Las Vegas Chris (VSiN, ARI teaser leg to +10.5), and a VSiN pick-signal on ARI +4.5.
- **PHI side:** Pro Football Talk projects a PHI win, 27-13 (14-point margin, total 40).
- **Props noted for the props pass only:** John Hansen, Allgeier over 63.5 rush yards -114; The Favorites, Milton over 209.5 passing yards.
- Several packet `article_selections` (ARI +7.5 vs WAS, Brissett pass attempts, McBride vs WAS) are from prior weeks and were dropped.

## Counter-case

- **ARI +4 (lean):** ARI has lost 12 straight home games [PFT 2026-12-05]. It has turned the ball over 16 times, including six last week, and it is starting its fifth QB. A Slovis-led offense could stall completely while PHI's offense wins 24-10. Milton's recent form (39 points at Dallas) suggests PHI's season numbers understate the current offense.
- **Under 38 (lean):** Indoor conditions, two bad defenses (#28 and #30 in EPA), and secondaries missing starters on both sides (severity high and medium) can create explosive plays. ARI is 22-8 to the Over at home over four seasons (AN trend, context). A defensive or special-teams score breaks a 38 total quickly.
- **PHI SU:** A first-start QB covering against a flat PHI team, and an ARI team facing elimination with a loss or tie, could steal it. That is roughly a 36–38% outcome.

## Ambiguity / missing data

- `projected_starters.ARI` still lists Jacoby Brissett at QB (stale). ARI's actual QB room per the news is Slovis starting, Beck out and Josh Johnson as backup. The PHI list repeats Milton under two names.
- The secondary-matchup coverage note names a stale coach ("Gannon"); that name was ignored per rule 7. Stuckey says LB Baun is out; that is not on the Friday report and is unverified.
- The AN-primer total open (43.5) conflicts with the AN opener record (38.5).
- FTN data is stale (W10/W11). Kalshi has no rows for this game.

## Pre-kickoff delta checklist

1. **DeVonta Smith inactive** (11:35 AM PT): strengthens ARI +4 and the Under. **Smith active and full go:** both leans are close to a coin flip.
2. **BKR moves to PHI -4.5 or worse:** the ARI lean strengthens. **BKR moves to ARI +3.5:** the lean is a coin flip; keep it as a minimal LEAN.
3. **Total moves to 37 or lower:** the Under edge is gone; downgrade to a minimal lean. **Total moves to 39 or higher:** the Under lean strengthens.
4. **Collins, Leota and Melton:** two or more ruled out moves the view about 0.5 toward PHI.
5. Any surprise ARI QB change (Johnson for Slovis) or a Milton injury flips the analysis; rerun.

## Gate notes

- missing_inputs: none. roster_vet PASS (7.8 h); 6 UNVERIFIED rows were not needed for the sides pass.
- Kickoff has not passed. Friday injury reports were checked once via philadelphiaeagles.com and phillyvoice.com (both dated 12/04).
- `expert_picks_pull` is empty. All side and total expert inputs are context or flag only, so neither pick has an expert basis.
- The total PLAY gate (named QB downgrade) is met by Slovis's first start, but the edge is only 0.5 pts, so the total is held at LEAN.
- The run was interrupted once by an API error and resumed; no other gate issues.
