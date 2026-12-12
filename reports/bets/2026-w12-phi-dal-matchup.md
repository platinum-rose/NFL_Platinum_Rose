# W12 Thu PHI@DAL — matchup deep-dive (runbook §3a evidence file)

Built by Claude Team 2, Tue 2026-11-24 ~3:15 PM PT. Proposals only; Andy places; nothing logged. R11-1 active ($60 max cash per game).

**Data window.** `reports/bets/2026-w12-matchup-splits.md` (nflverse PBP thru W11 incl. MNF, FTN charting, FTN Stats IQ 11-24). Slot/outside alignment has no source → **alignment: manual**.

**Line.** Bookmaker 11-24 ML **DAL −429 / PHI +352** (≈ DAL −9 to −9.5; de-vig DAL 78.6%). Spread/total NOT captured — web boards are May openers (DAL −1.5, 49.5) and stale. **Capture the live spread/total before pricing any leg.** Scratch model (opp-adj EPA + form + point diff): DAL 78.5% = market.

## Roster gate (strict) — PASS
`npm run roster:vet -- --week 12 --date 2026-11-24 --fetch --strict --card reports/bets/gates/2026-w12-islands-2-gate.md` → PASS, 0 blocking; ESPN rosters 2026-11-24T03:01Z (2,569). Legs resolved 0 (plain-name gap), so every name below was also team-checked by hand against `espn-full-rosters-latest.json`: all on the stated team, all ESPN-active.

Status inputs (`data/player-availability/latest.json`, 11-23): **Jalen Hurts IR** (blood clots, season). **Joe Milton starts** (QB1 since W9; McKee benched, Q). **Saquon Barkley Q** (neck, limited Mon est.). **Dallas Goedert Q** (shin, limited). **Will Shipley Q**. Wicks, J. Wilson, Bigsby IR. DAL: **Jake Ferguson OUT**, Booker (G) OUT, Mingo OUT, Goodson IR. Dak Prescott active (28/33, 325, 4 TD last week).

## Team context
- Points/game: DAL 30.6 season, **37.0 last 4**; PHI 16.7 season, 15.2 last 4.
- PHI under Milton (2 games, W9+): EPA/dropback −0.226, scramble rate **8.6%**, Milton 35.5 rush yds/g (15 carries, 71 yds).
- Script: DAL ~9-pt favourite → PHI trailing/pass-heavy late; DAL legs are favourite-dependent.

## §3a checks
**1. Alignment — manual.** PHI leaks to WRs (175.3 WR yds/g allowed, rk 2 most). Which DAL WR draws PHI's weak side is unknown.

**2. Coverage shell.** DAL plays man 47.1% (rk 2), single-high 61.5%. PHI: Makai Lemon shell-fit YPRR +18% (FAVOURED), DeVonta Smith +11% (FAVOURED; 2.28 vs season 2.06). PHI plays zone 58% / single-high 63.7%; DAL: **George Pickens +18% (FAVOURED**, 2.34; 2.41 vs zone), CeeDee Lamb +9% (neutral, but 135 targets, 41 last 3), Flournoy −8%.

**3. Low-blitz + scrambling QB — LOOK (PHI).** DAL blitz rank 29/32 (FTN BLZ% 21.6) vs Milton's 8.6% scramble rate → **Milton rush yards over** is the lead. DAL side: no look (PHI blitz rk 26, Dak 5.0%).

**4. TE leak — FAIL both.** DAL TE yds rk 19 / TD rk 16; PHI rk 24 / 18. Goedert is Q anyway; DAL TE room is Spann-Ford (Ferguson OUT) → no TE legs.

**5. Run.** PHI YPC rk 29 (3.38) vs DAL YPC-allowed rk 1 (5.18 — most in NFL) → neutral by rule, but DAL's run D is the softest in the league; Barkley (Q neck) is the price-only candidate if active. DAL YPC rk 14 vs PHI allows rk 20 → neutral.

**6. Goal line.** DAL: **Javonte Williams 24 inside-5** (29 inside-10, 10 TD) — dominant. PHI: Barkley 6 inside-5, Pierce gone from snaps, Shipley 2.

## Prop leads (for the island stacks; Andy places, nothing logged)
| Game | Lead | Basis | Caveat |
|---|---|---|---|
| PHI@DAL | Joe Milton over rush yds | #3 LOOK: DAL blitz rk 29, Milton 8.6% scr, 35.5 ypg | 2-game sample |
| PHI@DAL | George Pickens over rec yds | #2 FAVOURED +18%; PHI allows 175 WR yds/g (rk 2) | alignment: manual |
| PHI@DAL | CeeDee Lamb over rec yds | volume (41 tgts L3); PHI WR leak | shell neutral; alignment: manual |
| PHI@DAL | DeVonta Smith over rec yds | #2 FAVOURED +11%; DAL allows 0.167 EPA/db; trailing script | Milton passing −0.226 EPA/db |
| PHI@DAL | Javonte Williams anytime TD | #6: 24 inside-5 carries | DAL favourite → keep out of Tier 1 (R11-2 if accepted) |
| PHI@DAL | Saquon Barkley rush yds | DAL allows most YPC in NFL | Q (neck) — only if active, price only |

Avoid: TE legs (both sides), Dak rush, PHI team total overs (15.2 ppg L4).

Open before stacks: live spread/total + prop prices; Wed/Thu PHI estimates (Barkley, Goedert); weather n/a (dome).

## Roster-gate rows (every player named above)
| Game | Player | Side |
|---|---|---|
| PHI@DAL | Joe Milton | PHI |
| PHI@DAL | Saquon Barkley | PHI |
| PHI@DAL | Will Shipley | PHI |
| PHI@DAL | Makai Lemon | PHI |
| PHI@DAL | DeVonta Smith | PHI |
| PHI@DAL | Dallas Goedert | PHI |
| PHI@DAL | Dak Prescott | DAL |
| PHI@DAL | Javonte Williams | DAL |
| PHI@DAL | CeeDee Lamb | DAL |
| PHI@DAL | George Pickens | DAL |
| PHI@DAL | Ryan Flournoy | DAL |
| PHI@DAL | Brevyn Spann-Ford | DAL |
