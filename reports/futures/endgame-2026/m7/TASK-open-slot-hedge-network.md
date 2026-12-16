Resume NFL_Dashboard as the FUTURES-ENDGAME track, milestone M7 "open-slot hedge network" (high-effort research + design session; frontier model).
Repo E:\dev\projects\NFL_Dashboard (device_bash: $HOME/mnt/dev/projects/NFL_Dashboard), branch claude/w5-prop-cards-2026-10-11. Other lanes may be committing.

READ, in order: (1) CLAUDE.md "Lean Session Rules" top section; (2) reports/futures/endgame-2026/STATE-futures.md; (3) m6/GB-NOFAULT-HEDGE.md
(Summary + sections 4-5: the GB no-fault ladder is the template for this task); (4) m4/EXACTA-GAPS.md and m5/DEPLOY-2026-12-10.md (head only); (5) git log -3 --oneline.
Do not read the root STATE.md beyond its first 6 lines.

STRATEGY TO GENERALIZE (from M6): a "no-fault" or "bad-break" scenario for a position is defined by specific regular-season results; we hedge it with
cheap compounding ML ladders whose legs are exactly those results (plus the position's own team winning, when the hedge should pay only in bad-luck worlds).
Bookmaker (BKR) parlays can carry max 2 OPEN slots, filled in a later week. That lets one ticket span two weeks, and the slots keep choices open until the branch is known.
Andy wants VERSATILITY for W16-W18: a menu of open-slot tickets and fills he can redirect toward whichever positions need help as results come in.
Example: if GB's path improves, the GB ladder's open slots can be re-aimed at hedges for PIT, CHI, BUF, CIN or others. He will stake some recent profits for this (budget below).

GOAL: a decision-ready W16-W18 hedge network for the WHOLE futures book, not just GB, with week-by-week branches.

1. LIVE BOOK + DEAD LIST. From data/futures-imports/andy-portfolio-ledger-2026.json, positions-reconciled.json, Kalshi positions and
   data/official-picks/legacy-open-spot-parlays.json, build the live position table (stake, face, funding, bankroll-exempt).
   Ignore PHI and BAL positions (out). Flag any other team at < 2% playoffs in the fresh sim as effectively dead; list them, don't hedge them.
   Note teams the book needs but lacks: the M4 holes (SF-JAX, SF-CIN, SF-DEN, CHI-CIN, CHI-DEN, MIN-KC ...), refreshed after the 12/10 SF-KC/SF-BUF adds.
2. SCENARIO MAP (compute, don't assume). Rerun the pipeline if W15 is final: m2_fetch_espn -> m2_check_schedule -> m2_probs -> m2_sim 10000 x4,
   run in the foreground (background jobs die when a bridge call ends). Then extend m4_bracket.py so every sim world carries the full book's return
   (SB winner, exactas, conf, Kalshi), giving E[book] by seed path.
   For every W16-W18 game: E[book | home wins] vs E[book | away wins]. That gives a book-leverage ranking and the hedge side of each game.
   Group the bad worlds into named scenarios (e.g. "SF loses the #1 seed", "BUF drops to a wild card", "CHI loses the North", "KC misses the bye").
   Give each its probability, which positions it hurts, and the defining results (minimal sets, as in m6_analyze.py).
3. LADDER / OPEN-SLOT DESIGN. For each top scenario (enough to cover >= 70% of the book's bad-world loss), propose:
   (a) a ladder or open-slot ticket whose legs define the scenario (team-level ML/spread legs only);
   (b) the fill rules for its OPEN slots: what to fill in each branch, including re-aiming to a different position's hedge when its own scenario dies;
   (c) a direct alternative (Kalshi game/playoff/matchup market, BEO futures) for comparison.
   Show the overlap with the GB ladder (m6) and keep every leg consistent where two hedges share a game; never require both sides of one game.
   Reuse the 4 legacy BKR tickets' open spots: 731536472 $77.01 x2, 731062665 $104.32 x2, 730888303 $312.64 x2, 730737412 $238.90 x2.
   731063264's last spot must be a TOTAL. Decide which legacy ticket backs which scenario.
4. SIZING + MATRIX. Budget (Andy 12/15): NO cap on profit/upside, but TOTAL NEW STAKE < $100 across all recommended rolling parlays and open-slot tickets for W16-W18,
   INCLUDING the m6 GB ladder (Ticket A $2.50 + its conditional opens). Rolled winnings don't count as new stake. Legacy BKR open spots aren't new stake either,
   but list the locked equity each fill puts at risk. Funding: propose per piece (DKP winnings / BKR BetPoints / BEO cash) and show the cash vs off-bankroll split.
   Spread the budget over as many rolling parlays as the scenario coverage justifies. Size each piece to recover that position's stake first and
   protect its payout second. One payoff matrix: rows = pieces, columns = the named scenarios + "book does fine", with cost, P(hit | scenario),
   expected net and bankroll source. Total cash at risk by week.
5. WEEKLY PLAYBOOK. W16 (Christmas games 12/25: place before the first kickoff), W17, W18: what to place, price floors, fill/re-aim/stop triggers, and the
   rerun command chain (m6 staged pattern: STAGE=s1,s2m,s2k,final).

RULES TO RESPECT (flag conflicts; Andy decides): cash tickets max 4 legs, and OPEN slots count as legs; 5-6 legs only on DKP; 7+ promo only.
Max 2 tickets per slate on one game total. BKR: max 2 open slots per parlay, live board has main lines only (fill slots before kickoff), no multi-game props.
Kalshi taker fee ~0.07 x P x (1-P); Kalshi is cash (counts toward the bankroll). DKP winnings, BKR BetPoints, promo and legacy open spots are off the NFL bankroll.
PRICES: read-only. ESPN scoreboard DK lines via curl, the Kalshi public API (save raw to m7/raw/), web search, and the newest files in data/generated/props,
data/futures-imports, reports/intel/w1x-model/dk-lines-*.json. Do NOT open Chrome 9222/9223 or run capture scripts. No TheOddsAPI. Flag every stale or estimated price.

OUTPUTS (reports/futures/endgame-2026/m7/): HEDGE-NETWORK.md (summary first: top scenarios + probabilities, the recommended W16 tickets with their slot
plans, the payoff matrix), hedge-network.json, scripts. Log W16 proposals with python3 reports/bets/season-recap/scripts/ai_record.py add --week 16 --file <json>.
Team-level legs only.
GUARDRAILS: nothing is placed (Andy places). No ledger or Supabase writes. Commit only via a temp git index stored in the repo's scratch\ folder
(the Cowork VM disk under $HOME is full), named files only. Re-read HEAD right before committing and write the ref only if it hasn't moved.
Never rm (mv -n to _to_delete/). Heavy compute in scripts that log to scratch\; keep command output to ~40 lines.
CLOSE: rewrite STATE-futures.md (max 40 lines). Re-read root STATE.md right before editing and add ONE pointer line under "NEEDS ANDY"; change nothing else.
Stop at the milestone or ~60 tool calls, then give Andy a short summary + the next paste-in prompt.
