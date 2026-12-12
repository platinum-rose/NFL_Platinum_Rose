import json
d = json.load(open('reports/intel/w09-model/fair-lines-w09.json'))
G = {g['game']: g for g in d['games']}
def proj(gid):
    g = G[gid]; a, h = gid.split('@'); T, L = g['fair_total'], g['fair_line']
    hp, ap = (T - L) / 2, (T + L) / 2
    return f"projection: {h} {round(hp)}, {a} {round(ap)}"
def sims(gid):
    g = G[gid]; s = g['sim_market']; c = g['components']
    return (f"Model line {g['model_line']:+g} (SRS {c['srs']:+.1f}, FTN DVOA {c['dvoa_pts']:+.1f}, yards/play {c['ypp_pts']:+.1f} in home points), "
            f"fair {g['fair_line']:+g} against the {g['market_home_line']:+g} market; simulated home cover {s['home_cover']:.1%}, over {s['over']:.1%} at {g['market_total']}.")
T = {
'CIN@ATL': ("Neutral site in Madrid. Cincinnati's offense ranks #3 by FTN DVOA and Atlanta's defense #9; Atlanta's offense is #26. The model makes Cincinnati about a four-point better team on a neutral field, close to the market.",
            "No side edge (CIN 51.8%). The total is the play: the scoring baseline puts it at 50.5, and the market agrees, with 90% of tickets and 92% of money on the Under. Under 52.5 is a C recommendation. Three podcast picks back ATL; the model's slight CIN lean is too small to call it dissent.",
            "Cincinnati's top-three offense can carry the Over alone. Neutral-site pace and travel are unmodeled. Brian Robinson Jr. is out for Atlanta."),
'NYG@PHI': ("Two below-average defenses (DVOA #21 and #23) and two struggling offenses. Philadelphia plays McKee (Hurts on IR) and carries a -1 point adjustment for the five Hurts starts in its season numbers; Barkley and DeVonta Smith are limited.",
            "Side is a coin flip (NYG 51.0%). The scoring baseline (41.1) sits above the 38.5 market, so Over 38.5 is a C recommendation at 57.9%. The total fell from 40 despite 75% Over tickets.",
            "Philadelphia's offense ranks #31; if Barkley and Smith sit, scoring can stall. The totals model is the weaker half of this build."),
'DEN@CAR': ("Close game on paper: Denver's defense #10 against Carolina's #14 offense. Power ratings and DVOA have the teams within about a point on a neutral field.",
            "A lean on CAR +2.5 (52.9%, fair +1.4), not elevated. 73% of tickets are on Denver; three podcast picks back Carolina.",
            "A Denver win by a field goal beats +2.5; the edge is about one point."),
'DET@MIA': ("Detroit's run game (rush DVOA #4) faces Miami's #26 run defense; Gibbs has 23-29 carries in his last three. Miami's offense ranks #25.",
            "No edge: the model matches the 6.5 market exactly. Pass on the side and total. Three podcast picks take Miami +7.",
            "St. Brown (rib) is limited. A slow game script favors Miami covering."),
'NYJ@KC': ("Kansas City's offense (#4 DVOA) against a #26 Jets defense; the Jets play without Garrett Wilson. The model has KC about nine points better at home, close to market.",
            "Side: no edge (NYJ 51.3%). Total: the baseline (45.7) sits below 48, and the total rose from 46 on Over tickets. Under 48 is a C recommendation at 57.2%.",
            "Kansas City can score in bunches; a Jets pick-six or short field can break the Under. The totals model is the weaker half of this build."),
'CLE@NO': ("New Orleans' defense ranks #31 by DVOA (16.1%), and its offense #28. Cleveland starts Shedeur Sanders (Watson in protocol), with a one-point downgrade applied.",
            "CLE +3.5 is a B recommendation: the model has Cleveland favored by about a point on a neutral-adjusted basis, fair NO -1.3, simulated cover 55.7%.",
            "The line opened NO -2.5 and moved to -3.5 against 64% Cleveland tickets, a market signal the other way. Rookie-start variance is real. Pass at +2.5."),
'LAR@WAS': ("Los Angeles brings a #6 offense and #5 defense by DVOA; Washington's offense is #19 with a +7 turnover margin.",
            "A lean on LAR -4.5 (52.8%, fair -5.5), not elevated. Two podcast picks back Washington. The SuperContest WAS +5.5 now simulates at 50.1%, so it left the five.",
            "Washington's turnover margin can produce a cover on its own."),
'DAL@IND': ("Dallas's offense (#8) meets an Indianapolis defense ranked #27; Indianapolis's offense is #27 too. The model has Dallas about three points better on the road.",
            "A lean on IND +5 (53.0%, fair +3.9). The line fell from +6 to +5 against 79% Dallas money, a sharp-Indianapolis hint. IND +5.5 is in the SuperContest five at 54.3%.",
            "Pickens and Ferguson are limited for Dallas; a healthy passing game widens the margin."),
'HOU@LAC': ("Los Angeles's offense ranks #32 by DVOA and allows the most pressure; Houston comes off a bye. Montgomery is out, so Woody Marks leads Houston's backfield.",
            "Market moved to HOU -6, near the model's -6.9, so there is no edge at the current number (HOU 51.2%). The SuperContest HOU -4.5 keeps 1.5 points of value (55.2%).",
            "A low total (40.5) keeps any game close."),
'LV@SF': ("San Francisco's offense is #1 by DVOA against a #30 Las Vegas defense, even without Evans and Deebo (both out).",
            "A lean on SF -9.5 (54.1%, fair -10.9), not elevated; also the first SuperContest alternate.",
            "McCaffrey's hamstring and the thin receiving group cap San Francisco's ceiling; double-digit spreads invite a backdoor."),
'ARI@SEA': ("Seattle's defense ranks #2 by DVOA, but Drew Lock starts for Darnold (-2.5 adjustment). Arizona starts Minshew (Brissett traded to Baltimore) and loses Bam Knight.",
            "Side at the market: no edge (SEA 50.8%). At the SuperContest line, ARI +12.5 simulates at 60.8%, the best number on the board, because the market moved to -8.5. The scoring baseline says Over 39.5 (58.6%), but it is not elevated: the total fell six points and 72% of tickets carry only 37% of money on the Over, a sharp-Under flag.",
            "Seattle's defense can hold Arizona to 10 and win by two touchdowns. Four podcast picks back Seattle."),
'GB@NE': ("New England loses A.J. Brown, Hunter Henry and TreVeyon Henderson. Green Bay's defense ranks #4 by DVOA; its run offense is last (#32).",
            "Side: no edge (GB 51.2%). The under 44.5 is a lean only (53.8%). Public money backs Green Bay at 72/74.",
            "Green Bay's offense can still win through the air; New England's injuries cut both ways on the total."),
'TB@CHI': ("Tampa Bay's defense ranks #1 by DVOA (rush D #4) and gets Mayfield back after a stretch with no passing game (zero completions in Week 8); a +1 point adjustment reflects the return. Chicago's offense is #10.",
            "TB +6.5 is a B recommendation: fair CHI -3.7 against -6.5, simulated cover 57.7%, the largest market edge on the slate. The public is on Chicago (68% of tickets, 76% of money); four podcast picks agree with TB.",
            "Tampa Bay's pass protection ranks #31 and Wirfs (toe) did not practice Thursday. Without the Mayfield adjustment the edge shrinks to about two points."),
'BUF@MIN': ("Buffalo's offense ranks #2; Minnesota's defense #3 with the league's best pressure rate. Wentz starts for the injured Murray (-1.5 adjustment).",
            "No edge at +3 (MIN 50.7%). The SuperContest MIN +3.5 simulates at 52.0%, so it left the five. Podcast picks split 2-2.",
            "Monday-night prop boards are thin (17 posted at Bookmaker)."),
}
L = ['# Master Intel narratives, 2026 Week 9 — Friday analytics-first edition', '',
     'Written 2026-11-06 ~10:45 PM PT from the analytics-first model (reports/intel/w09-model/fair-lines-w09.json): power ratings through Week 8, FTN through Week 8, net yards/play, QB/injury adjustments, calibrated simulator. Market = Action Network consensus Friday ~6:40 PM PT. Experts carry no weight in these numbers; podcast picks appear only as a dissent count. No Bookmaker capture this build. Projected scores are the fair line and fair total, rounded; illustrative, not calibrated exact-score forecasts. JAX@BAL is FINAL (JAX 33-10).', '']
for gid in ['CIN@ATL','NYG@PHI','DEN@CAR','DET@MIA','NYJ@KC','CLE@NO','LAR@WAS','DAL@IND','HOU@LAC','LV@SF','ARI@SEA','GB@NE','TB@CHI','BUF@MIN']:
    a, b, c = T[gid]
    L += [f'## {gid}', proj(gid), '', '### Game script', a + ' ' + sims(gid), '', '### Why the card leans this way', b, '', '### What breaks it', c, '']
L += ['## TICKETS',
 '- Single TB +6.5: B recommendation, $20. Fair CHI -3.7, simulated cover 57.7%. Price not captured (no Bookmaker board); playable to +5.5, pass at +5.',
 '- Single CLE +3.5: B recommendation, $20. Fair NO -1.3, simulated cover 55.7%. The move from -2.5 to -3.5 against Cleveland tickets is the main counter-signal. Playable to +3 -115.',
 '- Single NYJ@KC Under 48: C, $20. Scoring baseline 45.7, simulated 57.2%. Totals model is the weaker half of this build.',
 '- Single NYG@PHI Over 38.5: C, $20. Baseline 41.1, simulated 57.9%.',
 '- Single CIN@ATL Under 52.5: C, $20. Baseline 50.5, simulated 56.1%; 92% of money agrees.',
 '- Sunday prop parlays (S1 rushing early, S2 rushing late, S3 CAR/ATL/GB teaser, optional S4): see reports/bets/2026-w09-sunday-card-proposals.md; rungs and prices set after Saturday captures.', '',
 '## SUPERCONTEST',
 '- ARI: ARI +12.5. Simulated cover 60.8% at the contest line; market moved to SEA -8.5 after Darnold. Seattle\'s #2 defense is the failure path.',
 '- TB: TB +6.5. 57.7%; fair CHI -3.7. Depends partly on the Mayfield adjustment; pass protection #31.',
 '- HOU: HOU -4.5. 55.2%; market now HOU -6, so the contest number is 1.5 points cheap. Low total keeps it close.',
 '- CLE: CLE +3. 54.7%; New Orleans defense #31 by DVOA. Market moved to NO -3.5 against Cleveland tickets.',
 '- IND: IND +5.5. 54.3%; line fell from +6 to +5 against Dallas money.',
 '- Alternates: SF -9.5 (54.1%), CIN -3 (53.3%), CAR +2.5 (52.9%). WAS +5.5 (50.1%) and MIN +3.5 (52.0%) from the morning five are dropped.', '',
 '## GAPS',
 '- No Bookmaker capture: the site moved to /sportsbook and the session logged out mid-capture. Prices read "check book"; Saturday capture replaces the placeholder.',
 '- Final Gate RED (9 required items): Master Intel pull could not reach Supabase from the VM (articles, X signals, expert picks empty); Grok X-threads and the Twitter media queue not run; no per-game synthesis sessions.',
 '- Totals use a points-for/against baseline with QB adjustments; weaker than the side model. ARI@SEA Over is held back for the sharp-Under signal.',
 '- QB/injury adjustments are Claude judgment (listed in w09-fair-lines-summary.md); the TB edge depends on the Mayfield +1.',
 '- Anytime TD boards not yet posted at Bookmaker; BEO Sunday props not captured.']
open('reports/intel/master-intel-narratives-2026-w09.md', 'w').write('\n'.join(L) + '\n')
print(len(L))
