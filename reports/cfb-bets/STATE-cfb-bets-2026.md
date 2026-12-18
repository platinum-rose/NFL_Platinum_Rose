# STATE — CFB bets lane 2026 (Claude Team 2) — rewritten 2026-12-17 18:40 PT
Separate from Bowl Mania (reports/cfb-bowls/STATE-bowl-mania-2026.md): never edit that card or STATE from here.
Repo branch claude/w5-prop-cards-2026-10-11 (shared). Commit named files with a temp index; never push.

## Settings (Andy 12/17 18:05 PT)
- 1u = $10, flat straight bets. Sides + totals only (no props, no parlays for now).
- Books: BKR, BEO, DK, Kalshi (DKP/FDP only if they list CFB).
- Bankroll (CONFIRMED 12/17 18:24 PT): BKR/BEO/DK/Kalshi count against the official 2026 bankroll; DKP/FDP do not.
- Rules ported: S14 (side PLAY = 2+ pt edge vs BKR), S22 (Under = wind 15+ km/h or named QB downgrade), C4 (no totals on shaky-QB game until final availability report), R11-1 ($60/game), S6 (experts/splits context only). Lane add: both ratings (FPI, Massey) must sit on the play's side of the line.

## Process
reports/cfb-bets/PROCESS-cfb-bets.md (monitor -> Massey json -> scripts/cfb-bets/cfb-fair-lines.mjs -> news -> NWS -> gates -> proposals file).

## Window 1: 12/18-12/19 — reports/cfb-bets/2026-12-18-19-cfb-proposals.md (DK lines 12/17 18:04 PT)
- PLAY: Boca Raton UNDER 69.5 (1u; 69+; wind gate; re-check NWS ~7 AM PT Fri).
- CONDITIONAL TTU@MIA at the ~3:00 PM PT Sat availability report: Castellanos out -> UNDER 61.5 (60.5+); Castellanos in -> TTU +8.5 or better.
- LEANS: FAU +1.5 · CIN +16.5 / U54.5 · BYU +1.5 / U43.5 · IOWA +4 / O36.5 · BOISE +18.5 / O51.5.
- Placed: NONE reported yet. Ledger: LOGGED as CFB-1 (Boca Under), CFB-2 (TTU-MIA conditional), CFB-3 (leans) in project doc claude/recommendation-ledger-2026.md + repo mirror docs/claude-project-dev/recommendation-ledger-2026.md (Andy OK 12/17). Future windows: log there without asking again.

## Intel ingestion (set up 12/17 19:15 PT)
- Podcasts: scripts/cfb-bets/cfb-podcast-sweep.mjs + config/cfb-podcast-sources.json (BBOC via Omny RSS + VTT transcripts; TCFE via Apple id, no transcripts -> Antigravity). Data data/podcasts-cfb/; report reports/cfb-bets/podcast-intel-20261217.md (run offline from firecrawl captures; Windows run needs network).
- Antigravity: docs/antigravity/cfb-bowl-podcast-sweep-prompt-2026-12-17.md — NOT started; Andy kicks it off.
- 12/18-19 context added to the proposals file: experts agree on BYU/Under and Iowa side; flag = Iowa-Tenn experts Under vs our model Over lean.

## APPROVED BUILD — Andy 12/17 21:18 PT ("all of it"); do in a FRESH chat (Lean Rule 1)
1. BKR + BEO CFB price capture (port the NFL capture scripts; text extraction, no screenshots) -> per-game best number; S14 edge vs BKR.
2. CollegeFootballData.com: multi-book lines + openers, SP+/Elo as 3rd/4th rating in cfb-fair-lines.mjs, pace/plays for totals, returning production. Key SAVED by Andy 12/17 21:22 PT in repo .env as CFBD_API_KEY (gitignored; never print or commit).
3. Availability: SBD opt-out tracker diff per window + CFP availability reports (~90 min pre-kick) auto-capture.
4. Weather: NWS step (api.weather.gov from Windows) in the monitor; flag outdoor games with wind >= 15 km/h; night-before + morning runs.
5. Kalshi public API: CFP/bowl game markets if listed (free price point; counts against bankroll).
6. CFB expert-pick registry from podcast-intel + Antigravity output (context only, graded over the season).
7. Parlays: read "all of it" as CFB parlays back in play under NFL card rules (S1 max 4 cash legs; S14 LEAN never a cash leg; R13-1 straight first). Confirm with Andy at the start of the fresh chat.
Antigravity sweep started 12/17 ~20:50 PT, still running at 21:22 -> expect reports/cfb-bowls/antigravity-cfb-intel-20261218.md; check it before the 12/19 calls.

## Open items
- Andy: say what he places (then update CFB-n status).
- Optional: schedule the podcast sweep on Windows (like register-bowl-monitor.ps1) — needs Andy's OK.
- Grade 12/18-19 from ESPN finals next session; then window 2 (12/20-12/23 bowls) via PROCESS.
- BKR prices not captured (browser lane); Andy checks BKR vs the thresholds in the proposals file.
- api.weather.gov / open-meteo blocked in VM and cloud shells; NWS pages read via firecrawl.
