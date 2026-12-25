# STATE: CFB Bowl Mania 2026 (Claude Team 2), rewritten 2026-12-23 18:25 PT
Entry: "Fat Lazy Andy" (was "Andrew's 1st Entry") · Confidence 1-47 · id 75add5f0-f46f-11f1-a17c-2bbbf58149aa
Group: "RIP Super Spreadsheet 2026" id 890119e5-b05a-414c-aa76-a0d96b60bf79, field 33.
Tiebreaker = CFP final total, currently 48; editable until Mon 1/25 4:30 PM PT. Set at the 1/14-1/15 reviews.

## STANDING (12/24 11:59 PM PT): 5th of 33, 421 points; Siddflippy 460, Kachalia 458, Matt in AZ 456, Lane Kiffin 436 (table below is as of 12/23; Stanford 2 WON, Liberty 18 LOST, Tulane 8 LOST, UNLV 12 WON)
Refresh: `node scripts/pickem/rip-field-capture.mjs` in WINDOWS node (the VM proxy blocks gambit-api) -> reports/cfb-bowls/rip-field-latest.md, data/pickem/rip-field/latest.json.

## RESULTS (as locked on ESPN)
| # | Bowl | Pick | Pts | Result | Earned | Score |
|---|---|---|---|---|---|---|
| 1 | Celebration | South Carolina State | 38 | LOST | 0 | Prairie View A&M 51 - South Carolina State 34 |
| 2 | Salute to Veterans | Tulsa | 25 | WON | 25 | Kennesaw State 23 - Tulsa 29 |
| 3 | Frisco Football Classic | North Texas | 43 | WON | 43 | North Texas 44 - Buffalo 35 |
| 4 | Boca Raton | UConn | 13 | WON | 13 | UConn 42 - Florida Atlantic 17 |
| 5 | Gasparilla | Alabama | 41 | WON | 41 | Cincinnati 27 - Alabama 37 |
| 6 | CFP R1 | BYU | 6 | WON | 6 | Indiana 21 - BYU 31 |
| 7 | CFP R1 | Tennessee | 32 | LOST | 0 | Iowa 25 - Tennessee 24 |
| 8 | CFP R1 | Texas | 47 | WON | 47 | Boise State 18 - Texas 44 |
| 9 | CFP R1 | Miami | 36 | WON | 36 | Texas Tech 33 - Miami 35 |
| 10 | Myrtle Beach | App State | 31 | WON | 31 | App State 45 - Middle Tennessee 10 |
| 11 | Famous Idaho Potato | Texas State | 45 | WON | 45 | Western Michigan 17 - Texas State 65 |
| 12 | Puerto Rico | Delaware | 17 | LOST | 0 | Delaware 9 - Miami (OH) 28 |
| 13 | Cure | Georgia Southern | 37 | WON | 37 | Toledo 13 - Georgia Southern 21 |
| 14 | Independence | Washington | 30 | WON | 30 | Arizona State 23 - Washington 41 |
| 15 | New Orleans | Louisiana | 14 | WON | 14 | Louisiana 31 - Jacksonville State 25 |
| 16 | Armed Forces | Air Force | 39 | WON | 39 | UTSA 7 - Air Force 31 |
| 17 | Poinsettia | Stanford | 2 | live | ? |  |
| 18 | Frisco Bowl | Liberty | 18 | live | ? |  |

## CURRENT CARD
- **As entered: S4e** (S4f was never entered: Tennessee locked at 32).
- **Proposed: S5c**, data/pickem/cfb-bowl-mania-2026-card-s5c.json (S5b + Virginia 4, Nebraska 11, Ole Miss 3, Wisconsin 7). UNLV 12 confirmed locked.
- Do not use the monitor's CFP rows (#33, 38-40, 45-47): it skips their live lines and uses 12/7 title odds.

## Open items
- Fix cfb-bowl-line-monitor.mjs / cfb-bowl-card.mjs for quarterfinal lines and current title odds; --field 33.
- Recheck QBs: Northwestern, UCF (12/26); Clemson (12/29); Memphis (1/2).

## Lane rules
No ESPN submissions (Andy enters picks) · no paid calls · no Supabase writes · free sources, log source + timestamp · commit named paths only (temp index) · rewrite this file each session.
