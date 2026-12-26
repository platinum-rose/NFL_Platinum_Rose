# STATE: CFB Bowl Mania 2026 (Claude Team 2), rewritten 2026-12-25 20:15 PT
Entry: "Fat Lazy Andy" · Confidence 1-47 · id 75add5f0-f46f-11f1-a17c-2bbbf58149aa
Group: "RIP Super Spreadsheet 2026" id 890119e5-b05a-414c-aa76-a0d96b60bf79, field 33.
Tiebreaker = CFP final total, currently 48; editable until Mon 1/25 4:30 PM PT. Set at the 1/14-1/15 reviews.

## STANDING (12/24 11:59 PM PT): 5th of 33, 421 pts; Siddflippy 460, Kachalia 458, Matt in AZ 456, Lane Kiffin 436.
Refresh: `node scripts/pickem/rip-field-capture.mjs` in WINDOWS node (VM proxy blocks gambit-api) -> reports/cfb-bowls/rip-field-latest.md.
Results #1-#20: see review-20261223.md and rip-field-latest.md (17 of first 20 graded games tracked there).

## CURRENT CARD
- As entered (last confirmed): S4e. **Proposed and current: S5c**, data/pickem/cfb-bowl-mania-2026-card-s5c.json.
- 12/25 20:00 checkpoint (review-20261225.md): 0 pivots, NO CHANGES. Window picks to have set:
  #21 Pinstripe Virginia 4 · #22 Fenway JMU 24 · #23 Duke's Mayo UNC 33 · #24 68 Ventures Marshall 19 ·
  #25 Cactus UCF 22 · #26 Military Army 10 · #27 Holiday Arizona 21.
- Flyers kept: Virginia 4, Army 10, Baylor (#37), Clemson 16 (#29, now market fav).
- Do not use the monitor's CFP rows (#33, 38-40, 45-47): it skips their live lines and uses 12/7 title odds.

## Open items
- Fix cfb-bowl-line-monitor.mjs / cfb-bowl-card.mjs for quarterfinal lines and current title odds; --field 33.
- Recheck: Military/Holiday news (12/28 locks); Clemson QB (12/29); Memphis QB (1/2); Baylor flyer after Texas Bowl line move (Baylor 29.5% -> 41.7%).
- Confirm with Andy whether S5c was entered (STATE still lists S4e as entered).

## Monitor command
`node scripts/pickem/cfb-bowl-line-monitor.mjs --card data/pickem/cfb-bowl-mania-2026-card-s5c.json` -> reports/cfb-bowls/line-monitor-latest.md

## Lane rules
No ESPN submissions (Andy enters picks) · no paid calls · no Supabase writes · free sources, log source + timestamp · commit named paths only (temp index) · rewrite this file each session.
