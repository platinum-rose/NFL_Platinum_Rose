import json
SRC={"1":"scratch/w14-game-synthesis-queue-sides.json — per-game packet (rebuilt Sat 12/12 11:55 AM PT: availability, splits snapshot 12/6, expert pull, weather)",
"2":"data/generated/props/bookmaker-gamelines-2026-12-12-week14.raw.txt + betonline-live-2026-12-12-week14.json — BKR/BEO boards Sat 12/12",
"3":"data/supercontest/week-14-lines.json — contest lines",
"4":"reports/intel/w14-model/fair-lines-w14-wed-ftn14.json — fair line + simulator, Wed 12/10 (pre-Friday injuries)",
"5":"Action Network opener (packet market.an_opener) — Sun 12/6 5:00 PM PT",
"6":"data/generated/team-dossiers/2026-w14/<team>.md — nflverse/ESPN through Week 13",
"7":"data/intel/articles/2026-w14/bookmark-text-intelligence-digest.md — @PatrickE_Vegas Caesars sharp action (12/10), VSiN Tuley dog-or-pass (12/10), @lockandcash (12/9)",
"8":"data/generated/master-intel/w14-expert-verified.json — matchup-verified expert rows (Sat 12/12)",
"9":"RotoWire 12/12 'Malik Willis Injury: Not activated from IR' (rotowire.com/football/headlines/malik-willis-injury-not-activated-from-ir-652825); Field Level Media 12/9 McCord starter line"}
def P(t,r): return {"text":t,"ref":r}
picks={
"DET":{"game":"TEN@DET","pick":"DET -9.5","pitch":[
P("The contest number is DET -9.5, the same as Bookmaker Saturday (-115), against a Wednesday fair line of DET -11.9 (raw model -15.2 before shrink). That is 2.4 points of cushion, and a 10-point win still cashes. The Wednesday simulator had Detroit covering 59.5% at that week's number with a mean margin of 13.0.",[4,3,2]),
P("Tennessee is 2-10 with a -103 point differential, 31st in defensive EPA per play and 21st on offense, and it gave up 51 at Dallas and 37 at Jacksonville in Weeks 11-12. Detroit is 5th in offensive EPA, 6-1 at home and has 343 points. The Titans' front is thin: DE Truman Jones is out, DE John Franklin-Myers and CB Micah Robinson are questionable.",[6,1]),
P("Caesars reported sharp money on Detroit at -8 and -8.5 on 12/10, and the line has since moved back to -9.5 from a -10 Sunday opener. The 12/6 splits had 70% of spread tickets and 64% of the money on Detroit (context only).",[7,5,1])],
"pushback":[
P("Jahmyr Gibbs (DNP, DNP, limited) and Isiah Pacheco are both questionable, so Detroit could be without its top two backs. The defense is 21st in EPA with DE Tyler Lacy, DT Taki Taimani and LB Joe Bachie out and CB Ennis Rakestraw questionable. Tennessee just beat Washington 27-20 with 391 yards, and Detroit's last two results were a 35-39 loss to Chicago and a 20-12 win at Atlanta.",[1,6]),
P("Dave Tuley put TEN +9.5 on his 12/10 dog-or-pass card, and VSiN segments list Titans +9.5. The fair line predates Friday's Gibbs report, so the 2.4-point edge shrinks if he sits, and double-digit favorites leave a late backdoor open.",[7,8,4])]},
"MIA":{"game":"CHI@MIA","pick":"MIA +16.5","pitch":[
P("The contest gives Miami +16.5, matching the Sunday opener and BetOnline (+100) Saturday morning; Bookmaker moved from +15.5 to +17 at 5:14 PM after Willis was not activated, so the market is now half a point past the contest number. Against a Wednesday fair line of +14.5 (raw model +12.5), that is two points of cushion with the 14 and 16 protected. The Wednesday simulator had Miami covering 56% at that week's number, with Chicago's mean margin 14.7.",[3,2,4]),
P("Chicago is 10-2, but its point differential is +87, about 7.3 per game; covering 16.5 takes more than double its average margin. Its last three wins were 21-13, 39-35 and 27-9, the offense ranks 11th in EPA per play, TE Colston Loveland is out and RB D'Andre Swift is questionable. The forecast at Miami calls for 25 km/h wind.",[6,1]),
P("Three separate voices are on Miami plus the points: Caesars sharp action at +17 and +16.5, Tuley at +15.5 on his dog-or-pass card, and a verified VSiN best bet at +15.5. Only 12% of spread tickets were on Miami in the 12/6 snapshot (context only).",[7,8,1])],
"pushback":[
P("Kyle McCord makes his fifth start because Malik Willis was not activated from injured reserve by Saturday's deadline; McCord is 0-4 with 691 yards, two touchdowns and three interceptions. Miami is 1-11 (-135), 0-5 at home, 30th in offensive EPA with a -6.05 CPOE, and lost 10-41 at Denver and 9-26 at Buffalo. RB Ollie Gordon is doubtful.",[9,6,1]),
P("Chicago has won seven straight, ranks 8th in defensive EPA, and three tracked experts sit on the Bears in the fair-line tally, which flags this game as a model-versus-expert dissent. The Wednesday fair line did not know Willis would miss, so part of the two-point edge may already be gone.",[4,1])]},
"CAR":{"game":"NO@CAR","pick":"CAR -5.5","pitch":[
P("The contest has Carolina -5.5; Bookmaker is -6 (-103), BetOnline -5.5 and the Sunday opener was -6.5. The Wednesday fair line is CAR -7.4 (raw model -9.2), 1.9 points better than the contest number, with a 6-point win covering. The simulator gave Carolina a 55.1% cover at that week's number and an 8.0-point mean margin.",[3,2,5,4]),
P("New Orleans starts Spencer Rattler with Tyler Shough out about six weeks; the Saints rank 24th in offensive EPA and scored 13, 9 and 20 in their last three. CB Martin Emerson and WR Barion Brown are out, DE Carl Granderson is questionable. Carolina's offense is 10th in EPA and put up 35 and 38 points in Weeks 11-12.",[1,6]),
P("Sharp Football and Josh Shepardson both list Panthers -5.5 as best bets, Shepardson noting Rattler 'hasn't been that guy.' The 12/6 splits had 69% of tickets and 76% of the money on Carolina (context only).",[8,1])],
"pushback":[
P("Carolina is only 6-6 with a -10 differential, 23rd in defensive EPA and 2-3 at home, and it lost 17-30 at Minnesota last week. TEs Darren Waller and Feleipe Franks are both questionable.",[6,1]),
P("Several VSiN segments, including Tuley's dog-or-pass card, back Saints +5.5; they are one show, not independent votes. This side stays in the contest only: Andy's pending DK Predictions tickets already hold Panthers player legs, so it is kept off the cash SuperContest tickets.",[8,7])]},
"TB":{"game":"TB@BAL","pick":"TB +2.5","pitch":[
P("The contest gives Tampa Bay +2.5; Bookmaker has +2 and BetOnline +2.5 (-110), from a Sunday opener of +1.5. The Wednesday fair line has Baltimore by only 0.8 (the raw model leans Tampa by 0.8), so the contest number sits 1.7 points inside fair. The simulator had Tampa covering 54.4% at that week's number.",[3,2,5,4]),
P("Baltimore is down to Jacoby Brissett with Lamar Jackson, Tyler Huntley and Skylar Thompson all on injured reserve. The Ravens rank 26th in defensive EPA, DE Trey Hendrickson is out, CB Bilhal Kone is questionable, WR Rashod Bateman is doubtful, and they are 1-4 at home. Tampa's defense ranks 6th in EPA and held the Chargers to 12 points last week.",[1,6]),
P("VSiN lists Buccaneers +2.5 as a best bet, four staged YouTube and podcast picks use Tampa as a teaser leg, and the 12/6 splits had 63% of tickets and money on Tampa (context only).",[8,1])],
"pushback":[
P("Tampa Bay is 4-8, 25th in offensive EPA with a -2.40 CPOE, lost 20-38 at home to Carolina two weeks ago, and plays without S Antoine Winfield Jr. with Chris Godwin questionable. Baltimore's offense still ranks 15th in EPA and lost its last three by two or three points each.",[6,1]),
P("The market has moved toward Baltimore since the Sunday opener (-1.5 to -2/-2.5), no tracked expert voted this game in the fair-line tally, and a 1.7-point edge on a near pick'em is a modest one.",[5,4,1])]},
"LV":{"game":"LAC@LV","pick":"LV -3","pitch":[
P("Las Vegas is -3 in the contest and at both Bookmaker (-107) and BetOnline Saturday, down from a -3.5 opener. The Wednesday fair line is LV -4.3 (raw model -5.6), 1.3 points past the 3, with a 4-point win covering. The simulator had Las Vegas covering 53.8% with a 4.5-point mean margin.",[3,2,5,4]),
P("The Chargers are 1-11 (-131), dead last in offensive EPA per play with a -5.71 CPOE, and scored 10 and 12 in their last two. RB Kimani Vidal and LB Daiyan Henley are out. The Raiders' passing game gets a HIGH secondary-matchup rating against this coverage (deep and seam boosts).",[6,1]),
P("VSiN lists Raiders -3 and -2.5 as best bets, and the fair-line tally has three experts on Las Vegas against two. The 12/6 splits had 77% of tickets and 59% of the money on Las Vegas (context only).",[8,4,1])],
"pushback":[
P("Las Vegas is 5-7 with a -49 differential, 30th in defensive EPA and 1-4 at home, and lost 13-21 at home to Seattle. Brock Bowers is questionable, CB Darrell Luter Jr. and DT JJ Pegues are out.",[6,1]),
P("Caesars reported sharp money on LAC +3.5 (12/10), two tracked experts are on the Chargers, and the line has come down half a point against Las Vegas. A 1.3-point edge is small and a 3-point result is a push.",[7,4,5])]},
"CLE":{"game":"ATL@CLE","pick":"CLE -3.5","pitch":[
P("Alternate 1. The contest has Cleveland -3.5, equal to the Sunday opener, but Bookmaker (-113) and BetOnline have dropped to -3, so the contest number is half a point worse than the market. The Wednesday fair line is CLE -4.7 (raw model -4.8), still 1.2 points inside, with the simulator showing a 5.7-point mean margin.",[3,2,5,4]),
P("Atlanta starts Andy Dalton with Michael Penix Jr. on injured reserve; the Falcons rank 28th in offensive EPA with a -6.89 CPOE and scored 13, 14 and 12 in their last three. DT LaCale London and WR Beaux Collins are out, Kyle Pitts is questionable. Cleveland's defense ranks 11th in EPA, the Browns are 5-1 at home and beat Cincinnati 27-10 last week.",[6,1]),
P("The Browns averaged 6.8 yards per play in last week's 27-10 win over Cincinnati, and the 12/6 splits had 73% of tickets and 80% of the money on Cleveland (context only).",[6,1])],
"pushback":[
P("Cleveland's offense ranks 23rd in EPA with Shedeur Sanders at quarterback, Deshaun Watson on injured reserve and RB Quinshon Judkins out, and it lost 13-16 at home to Las Vegas in Week 12.",[6,1]),
P("This is a fallback because the sharpest voices are on Atlanta: Caesars sharp money at ATL +4.5 and +4, Tuley's ATL +3, @lockandcash's ATL +4 (wind and rain in Cleveland), plus Andrew Erickson and a VSiN best bet at Falcons +3. The contest number is also half a point worse than every book.",[7,8])]},
"JAX":{"game":"PIT@JAX","pick":"JAX -6.5","pitch":[
P("Alternate 2. Jacksonville is -6.5 in the contest, at both books and at the Sunday opener. The Wednesday fair line is JAX -7.6 (raw model -8.7), 1.1 points inside with the 7 protected. The simulator had the Jaguars covering 53% with an 8.1-point mean margin.",[3,2,5,4]),
P("Jacksonville is 8-4 with a +119 differential, 7th in offensive EPA and 3rd on defense, and 5-1 at home. Pittsburgh is 22nd in offensive EPA with Mason Rudolph at quarterback and only 2-4 away.",[6,1]),
P("Andrew Erickson lists Jaguars -6.5 as a best bet and VSiN also has Jaguars -6.5; the 12/6 splits had 70% of the money on Jacksonville (context only).",[8,1])],
"pushback":[
P("Pittsburgh's defense ranks 7th in EPA and allowed 5 points to Denver and 10 to Houston in its last two games. Jacksonville lost 9-27 at Chicago last week, and Bhayshul Tuten, Parker Washington and Jakobi Meyers are all questionable.",[6,1]),
P("This is a fallback: the edge is only 1.1 points, and the Monday night forecast calls for a 92% chance of rain with about 31 mm, which tends to shrink margins. It is also the last game of the week, after every other pick has locked.",[1,4])]},
"KC":{"game":"KC@CIN","pick":"KC -2.5","pitch":[
P("Alternate 3. Kansas City is -2.5 in the contest, at Bookmaker (-110) and at BetOnline, after the market moved a point from a -1.5 Sunday opener. The Wednesday fair line is KC -3.3 (raw model -4.0), so the contest number sits under the 3 and a field-goal win covers. The simulator had the Chiefs covering 52%.",[3,2,5,4]),
P("Kansas City ranks 3rd in offensive EPA and 5th on defense with a +112 differential; Cincinnati's defense is 16th and lost 10-27 at Cleveland last week. Caesars reported sharp money on KC at -1.5 and -2.5, and the fair-line tally has two experts on the Chiefs against one.",[6,7,4])],
"pushback":[
P("Cincinnati is 4-1 at home and 6th in offensive EPA, with the league's best team CPOE (+8.03). Kansas City is without CB L'Jarius Sneed and DT Omarr Norman-Lott and is 4-3 away, including a 10-13 loss at Buffalo.",[6,1]),
P("Matt Youmans lists Bengals +3 as a best bet and VSiN segments also back Cincinnati +3. At 0.8 points this is the smallest edge of the eight, and the 73% rain forecast adds variance, which is why it is the third alternate.",[8,1])]}}
for v in picks.values(): v["sources"]=SRC
out={"schema":"supercontest_pitch_v1","season":2026,"week":14,"as_of":"2026-12-12T17:20:00-08:00",
 "method":"Dashboard AI five + 3 alternates from the Saturday synthesis (spread sides only; fair line vs contest line, Saturday boards, verified expert rows); tracked separately from Andy and Amanda's official five.","picks":picks}
json.dump(out,open('reports/intel/supercontest-pitches-2026-w14.json','w'),indent=2)
import re
bad=[(r'(?i)\bmoney ?lines?\b'),(r'\bML\b'),(r'(?i)\b(?:over|under) \d'),(r'\b[ou]\d{2}(?:\.5)?\b'),(r'(?i)\breceptions?\b'),(r'(?i)rushing yards|passing yards|receiving yards'),(r'(?i)anytime|touchdown scorer|first td|player props?'),(r'(?i)\bteam totals?\b|\bgame totals?\b|\bthe total\b')]
for k,v in picks.items():
    for sec in ('pitch','pushback'):
        for i,p in enumerate(v[sec]):
            for b in bad:
                if re.search(b,p['text']): print('FORBIDDEN',k,sec,i,b)
            if len(p['text'])<120: print('SHORT',k,sec,i,len(p['text']))
    if len(v['pitch'])<2 or len(v['pushback'])<2: print('COUNT',k)
print('written',len(picks))
