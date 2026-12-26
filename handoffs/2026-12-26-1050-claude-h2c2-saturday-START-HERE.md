# H2C2 handoff: Saturday 12/26 (NCAAF, NFL, NCAAB) back to the other Claude team

Written Sat 2026-12-26, about 10:50 AM PT, by the second Claude team. Covers Fri 6:45 PM to now. Follows `handoffs/2026-12-25-1730-weekend-ncaaf-nfl-ncaab-START-HERE.md`; its logging recipe (section 6) still applies.

This repo is public, so this file has no ticket numbers, stakes or balances. Those are in the local, uncommitted `scratch/handoff-private-20261226.md` on Andy's PC. Both teams work on that PC, so no snapshot folder was made.

## 0. Where things stand
1. **You own everything again:** analysis, picks, stacks, slip logging and grading, once Andy starts you.
2. **Next deadlines (PT):** Illinois/UNC 12:30, CIN @ IND inactives 12:00 and kick 1:30, Marshall/CMU 2:30, WAS @ MIN inactives 3:30, Minnesota/UCF 4:30, WAS @ MIN 5:00.
3. **No clean PLAY on the board.** Andy has not told this chat about any new ticket.
4. **LAR @ SEA is still ungraded.** Seattle won 20-13. At 10:43 AM the ledger had 635 rows, 8 PENDING.
5. **Bookmaker is signed in again** (port 9222) and the college capture worked.
6. The Saturday toolbox job copied 635 ledger rows to Supabase about 10:00 AM. Don't repeat it.

## 1. Read first
| # | File | Why |
|---|---|---|
| 1 | this file | current state |
| 2 | `scratch/handoff-private-20261226.md` (local) | ticket table and what LAR @ SEA did to each |
| 3 | `reports/cfb-bets/2026-12-26-saturday-picks-and-stacks.md` | seven games, eight stacks, chances |
| 4 | `reports/cfb-bets/PROCESS-cfb-bets.md` | college gates and commands |
| 5 | `reports/intel/games/2026-w16-game-CIN_at_IND-*.md`, `...WAS_at_MIN-*.md` | syntheses; section 5 lists what is out of date |
| 6 | `handoffs/2026-12-25-1730-weekend-ncaaf-nfl-ncaab-START-HERE.md` | logging recipe, book rules, Sunday and Monday slate |

## 2. What this chat did
- Fri evening: reviewed Week 16, re-priced seven games, sent Andy a review, leans and nine stacks.
- Sat 7:31 AM: sent the 9:00 and 11:00 calls (Northwestern -1.5 LEAN, Under 44.5 LEAN; Pitt +8.5 thin LEAN, Under 49.5 LEAN). No bets advised.
- Sat 10:43 AM: Bookmaker college board captured; Kalshi refreshed; this handoff.
- Nothing placed, no ledger or Supabase write, no paid odds calls. New tracked files: this one, the picks file and `scripts/props/kalshi_vs_beo_price.py`.

## 3. Do these next
1. **Grade LAR @ SEA** from the official ESPN box score. Re-read the ledger first, back it up, keep CRLF, then run `scripts/check-open-spot-settles.py` and rebuild the Live Tracker (`node scripts/generate-live-tracker.mjs --week 16`). Player legs were not checked by this chat.
2. **Illinois/UNC final.** Bookmaker 10:43 AM: UNC -7.5 (-111), Illinois +7.5 (-105), total 46 (over -102, under -114). Leans: Illinois +7.5, Under 46. Wind about 7 km/h; the Under rests only on Illinois's freshman QB.
3. **12:00 CIN @ IND inactives:** Chase Brown (Questionable, and RB Kendall Milton was called up Friday), Colbie Young, Jonathan Allen, Oren Burks. Then re-price stacks 1 to 8.
4. **2:00 Marshall/CMU, then Minnesota/UCF** by 4:00.
5. **3:30 WAS @ MIN inactives:** Luvu, Pierre; confirm Diggs, Antonio Williams, Jones, Hockenson.
6. Grade the bowls as they end, then re-price Sunday's NFL card from the 12/25 handoff.

## 4. Prices and tools
| Source | State |
|---|---|
| Bookmaker college | `data/cfb-bets/books/bkr-20261226-1043pt.txt`. In this layout the home team is listed first |
| Bookmaker NFL props | capture started 10:44 AM, 12 games at about 30 seconds each. Log `scratch/t2-bkr-1226b.log`; output `data/generated/props/bookmaker-live-2026-12-26-*` |
| BetOnline NFL props | runs after it. Log `scratch/t2-bol-1226b.log`. It timed out twice Friday and may again. Last good file: Fri 1:10 PM |
| DKP | `data/generated/props/draftkings-predictions-live-2026-12-26-*` exists from the morning jobs; check its capture time |
| Kalshi | `python3 scratch/kalshi-wk16-1225.py <games> <series> <min>` |
| Prop value check | `python3 scripts/props/kalshi_vs_beo_price.py <beo file> 26DEC26CININD,26DEC26WASMIN Bengals,Vikings` |
| Wind and gusts | api.weather.gov grid data, from Windows only |

Taylor Under 14.5 carries moved a lot overnight (Kalshi Under now about 61%), so Friday's -115 is probably gone.

Check for a running capture (`node ... scrape` or `capture`) before starting another one.

## 5. Corrections to older documents
- **CIN @ IND:** fair is the midpoint of the model (CIN -6.5) and DraftKings. At CIN -9.5, fair is about -8.0, so IND +9.5 is a 1.5-point LEAN and a PLAY needs +10. The synthesis's "+9 is a PLAY" is out of date.
- **Prop leans that no longer clear:** Dulin Under 1.5 at -150, Diggs Over 3.5 at -155, Burrow Under 2.5 pass TD at -110. Re-check at new prices.
- **BetOnline does list** yardage and reception props for both Saturday NFL games. The syntheses say it doesn't.
- **NCAAB paper record** is 34-36, -5.34 units, CLV +0.23 (not distinguishable from zero), 70 of 500 graded. The 17-20 figure was from 12/18.
- **Mobile wind** is about 13 km/h or less at kickoff, under the 15 flag.
- **Settled:** UCF starts Barnett; JMU's Evans is expected; UNC starts Burgess; Virginia has six opt-outs, mostly backups. IND LB Davis-Gaither is cleared. CIN S Dugger is on injured reserve. Still open as of 7:30 AM: Pitt's starter.

## 6. College basketball
ESPN shows no Division I games Saturday, 4 on Sunday and 36 on Monday, with no lines as of Friday night. Friday's paper-card and grader jobs ran. The Friday 3:15 PM lines job exited 2 while Bookmaker was signed out. Andy has not answered whether Monday is paper or real picks; paper is the recommendation.

## 7. Rules (Andy's)
- "no wagers, contest entries, Supabase writes, paid calls or pushes without my per-action OK; git temp index + named files only; never commit the placed-wager ledger, scratch/, or files over 1 MB."
- Open spots on existing tickets are saved for Weeks 17 and 18. Don't fill them unless he asks.
- Don't republish Alejandro's tracker without asking. Look up player statuses yourself. Never type passwords.
- Stack format and book rules: section 5 of the 12/25 handoff.

## 8. Git
- Branch `claude/w5-prop-cards-2026-10-11`. Local commit `0ac2f7e7` (Bowl Mania review) was already ahead of the remote and belongs to that lane, whose rule is never to push. It shows contest picks that lock 12/28. **Do not push this branch without Andy's OK on that commit.**
- This handoff was therefore pushed separately, on `claude/h2c2-saturday-20261226`, built from `de5179de`. The same files are committed locally on the shared branch.
- STATE.md, the ledger, trackers and other modified files are uncommitted on purpose.

## 9. Waiting on Andy
1. Make the repo private?
2. Paper or real picks for Monday college basketball?
3. OK to push the Bowl Mania commit?
4. Which Saturday stacks, if any, he placed. Paste the slips.
5. Unconfirmed solo/split and payout questions from section 2 of the 12/25 handoff.

## 10. Reminders still set in the old chat
11:20 AM, 12:03 PM, 1:55 PM and 3:32 PM check-ins still fire there. Andy can have that chat cancel them once you have started, so he doesn't get two sets of picks.
