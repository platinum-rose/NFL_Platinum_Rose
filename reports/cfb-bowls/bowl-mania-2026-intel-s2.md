# Bowl Mania 2026 — Session 2 intel (2026-12-10, ~00:15–00:45 PT)

Entry: "Andrew's 1st Entry", Confidence 1–47, id 75add5f0-f46f-11f1-a17c-2bbbf58149aa.
Game slug is `college-football-bowl-mania-2026` (not `college-bowl-mania-2026`).

## Group (ESPN Groups tab, read 00:20 PT)
- The entry is **not in any group**. The Groups tab shows only "Join or create a group" and ESPN's suggested public groups (SportsCenter 57,569 / GameDay 32,417 / First Take 17,068 / PTI 14,370).
- So today the entry competes only on the national Confidence leaderboard: no group size and no group-only scoring. Rolling locks, max 3 entries, tiebreaker = total points in the CFP title game.
- **Open question for Andy:** is there a private/office group to join? Session 3's contrarian logic depends on field size.

## Market vs public (ESPN pick page ML + % picked, 00:20 PT)
Full table: `data/pickem/odds/cfb-bowl-mania-2026-espn-ml-public-20261210-0020pt.json` (47 games, no-vig probabilities).
The largest public-vs-market gaps are where contrarian confidence points are cheapest:

| # | Game | Public side | Public % | Market % (no-vig) | Why the market disagrees |
|---|---|---|---|---|---|
| 16 | Armed Forces | UTSA | 79 | 29 | UTSA HC Traylor left for Baylor; DC Jess Loepp interim |
| 11 | Potato | W. Michigan | 72 | 22 | WMU HC Lance Taylor left for Maryland; Walt Bell interim |
| 12 | Puerto Rico | Miami (OH) | 93 | 44 | Line flipped from MOH -170 (FanDuel open) to DEL -142. **No cause found yet** |
| 13 | Cure | Toledo | 77 | 28 | No 2026 news found; check Toledo coach/QB in S3 |
| 20 | Hawai'i | UNLV | 91 | 55 | Not checked |
| 37 | Texas Bowl | Missouri | 91 | 55 | Mizzou QB Austin Simmons opted out (Zollers starts); Baylor interim Klanderman |
| 18 | Frisco Bowl | New Mexico | 76 | 42 | UNM HC Jason Eck left for TCU; Spence Nowinsky interim |
| 24 | 68 Ventures | Marshall | 86 | 54 | Not checked |
| 4 | Boca Raton | FAU | 73 | 42 | FAU HC Kittley left for UTSA; DC Brett Dewhurst interim |
| 6 | CFP R1 | Indiana | 67 | 45 | Line flipped from IND -148 (DK open, 12/6) to BYU -130; game is in Provo. **No injury found yet** |

## Early locks (lock times PT, from the ESPN page)
- **12/12 09:00 Celebration (indoor, Atlanta)** SC State -391 / PVAMU +290 (public 96/4). Last year's game went to 4 OT. PVAMU QB Tevin Carter is injured and uncertain; Kaeden Smith relieved him in the SWAC title game. No SC State notes. → SC State, moderate-high confidence.
- **12/15 14:30 Salute to Veterans (outdoor, Montgomery)** Tulsa -290 / Kennesaw +235. Tulsa QB Baylor Hayes is out and Dexter Williams II starts. KSU won its last 5 after a 1-6 start. → Tulsa, but trim confidence for the QB change.
- **12/15 18:00 Frisco Football Classic (indoor)** North Texas -440 / Buffalo +340. No player notes found.
- **12/18 08:00 Boca Raton** UConn -155 / FAU +130 (public 27/73). FAU has an interim coach. → UConn is the market side and the public fade.
- **12/18 11:30 Gasparilla** Alabama -520 / Cincy +390. Bama asked for this early bowl ("roster management"). OC Ryan Grubb is gone, WR Ryan Coleman-Williams is expected to sit (On3), and DeBoer is a Michigan target. Cincinnati also has an interim HC (Nic Cardwell). → Bama, but less confidence than -520 implies.
- **12/18 17:00 CFP Indiana @ BYU** See table. Cignetti skipped Sunday's media and called the draw "rigged". The move toward BYU is unexplained. **Re-check Indiana QB Josh Hoover status before the lock.**
- **12/19 09:00 CFP Iowa @ Tennessee** Tenn -198. Tennessee QB Faizon Brandon is out (knee, surgery). Iowa RB Kamari Moulton is out. Line was Iowa +6 at open (AP).
- **12/19 12:30 CFP Boise @ Texas** Texas -1450. Texas is missing LT Goosby, S Black, RB Smothers and TE Townsend; DT Kanu is doubtful. Still a heavy favorite.
- **12/19 16:30 CFP Texas Tech @ Miami** Miami -265 (open TTU +6.5, AP). No player notes found.

## Other notes from the opt-out tracker (SBD, updated 12/09 18:32 ET)
Oregon QB Dante Moore is out (concussion), which matters for the Alamo. UCLA QB Nico Iamaleava is out (Sun). Illinois QB Katin Houser is out (Duke's Mayo). Clemson QB Tait Reynolds is out (Pop-Tarts). Louisville QB Kienholz is out (Gator). Minnesota QB Lindsey has entered the portal (Cactus). OSU QB Mestemaker is undecided (Pop-Tarts). Penn State QB Becht plans to play. USC says it will play (no team opt-out); no USC/Ole Miss player notes yet. Ohio State and Michigan declined bowls.

## Not done this session
- **BKR/BOL capture:** not run, because the computer was offline the whole session.
- **pickem.mjs reuse check:** not run, for the same reason.
- **Line moves vs the 12/10 00:07 PT DK capture:** not computed. The capture file is on the computer, and ESPN's ML (likely the same DK feed) was read only ~13 min later. Session 3 should compare against BKR/BOL instead.
- **Weather:** not pulled (8+ days out). Outdoor early games: Montgomery, Boca, Tampa, Provo (night, 12/18), Knoxville, Austin, Miami. Pull forecasts about 48h before each lock.

## Sources (retrieved 2026-12-10 00:15–00:45 PT)
ESPN Bowl Mania pick page and Groups tab (Chrome, signed in); sportsbettingdime.com 2026 opt-out tracker (updated 12/09 18:32 ET); SBD Indiana-BYU opening odds (DK 12/6); FanDuel Research Puerto Rico Bowl odds; cbs12.com (Kittley/Dewhurst); news4sanantonio/TPR (Traylor/Kittley); newstribune.com (Mizzou-Baylor, Klanderman); wusf.org and On3 via clutchpoints (Alabama); deseret.com and kutv.com (BYU-Indiana); wdbo/AP (CFP opening spreads); local12.com (Miami OH, Bellisari).
