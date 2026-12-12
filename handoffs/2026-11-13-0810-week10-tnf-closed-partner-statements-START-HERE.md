# Handoff 2026-11-13 8:10 AM PT: Week 10 TNF closed, partner account statements (START HERE)

Repo `E:\dev\projects\NFL_Dashboard` (device_bash `$HOME/mnt/dev/projects/NFL_Dashboard`). This session's work is committed to `main` (temp-index commit on top of 4d1919b0) and pushed; the checkout is still on `claude/w5-prop-cards-2026-10-11`.
Previous: `handoffs/2026-11-11-1900-week10-thursday-tnf-START-HERE.md`.

## Next task: Amanda's account statement (low priority; may be months away)
Build Amanda's version of `reports/settlements/2026-w10/Week10-Balance-Alejandro.html`: the same three tabs (Balance, Ticket breakdown, Leg analysis) and layout. Use the resume prompt at the bottom.

## Done this session
- **TNF (WAS @ NYG) settled.** Every real and paper ticket was graded from the ESPN final (`data/fantasy/boxscores/espn-401873052.json`).
  - Real money: 6 tickets, 1 won (FDP SGC4, $21.94). Net -$32.99; official bankroll -$10 (the BEO ticket only).
  - Paper: 15 AI tickets, $125 out, about $239.41 back. S2, S4, Styles 8+ and Daniels U37.5 won.
  - Live Tracker regenerated (`--week 10`). `generate-live-tracker.mjs` has a new alias (`cameron skattebo` -> `cam skattebo`).
- **Not synced to Supabase.** The settled TNF results still need Andy's OK. `scripts/sync-placed-wagers-to-bankroll.mjs` upserts to Supabase, so run it only with approval.
- **Capture tools (new):**
  - `scripts/props/bol-propshop-ladders.mjs` + `runbolladders.cmd`: BetOnline Prop Shop ladders, fully automated. Documented in the README.
  - `scripts/props/cron-bkr-futures-scrape.mjs` + `runbkrfutures.cmd`: Bookmaker futures, new UI.
  - `scripts/intel/an-expert-picks-capture.mjs` + `runanpicks.cmd`: Action Network expert picks feed. The first output is in `data/research-intel/action-network-picks/`.
- **Futures captured:** Bookmaker and BetOnline (11/12). SuperContest Week 10 lines are in `data/supercontest/week-10-lines.json`, and `latest.json` now points at Week 10.
- **Bookmaker.eu relabeled Bookmaker** (34 tickets, in the ledger and Supabase).
- **Alejandro running balance:** `reports/settlements/2026-w10/Week10-Balance-Alejandro.html` (PR-2026-W10-AL), **+$3.06 in his favor**.
  - Statement chain: 2025 carry (he owed $115.00) -> PR-2026-W08-AL (Andy owes $18.06) -> PR-2026-W09-AL (Andy owes $3.06) -> no TNF splits.
  - He keeps a running balance through the Super Bowl; every status starts from the last issued statement.
  - Tab 2/3 builders: `scripts/settlements/alejandro_ticket_tab.py` and `alejandro_leg_tab.py`. Run them in order against a Balance-tab-only base file.
  - Text summary: `reports/bets/alejandro-invoice-w09-2026-11-12.md`.

## Open for Friday 11/13 / the weekend
1. Master Intel + SuperContest reports for Friday night. Builder: `scripts/master-intel/build.py`; W9 outputs `reports/intel/master-pitches-2026-w09.json` and `supercontest-pitches-2026-w09.json`. Format: analytics first, experts as dissent.
   SC fair-line gaps: CAR +2.5 (4.3), JAX (2.6), BAL (2.3, the models disagree), SF (2.0).
2. Pass 2a veracity check for the other 5 episodes (only the Fezzik quote has been checked).
3. Mid-season post-mortem (`reports/analysis/midseason-2026/`), due Fri/Sat. Add a note on DKP long-combo pricing.
4. Is the DKP 6-pick `bet_20261112_dkp_6pick_tnf_s4_passing_variant_andy_solo` solo or split? It's flagged needs-confirmation.
5. Duma 7-10 leverage decision (WAS at the 16 slot) is now moot for TNF; the Sunday picks are still open.
6. Cleanup (delete isn't permitted from the bridge): `reports/settlements/2026-w10/_to_delete/`, `data/research-intel/action-network-picks/_to_delete/`, and the `.bak-claude-*` files.

## Resume prompt (Amanda statement)
```
Resume from handoffs/2026-11-13-0810-week10-tnf-closed-partner-statements-START-HERE.md in E:\dev\projects\NFL_Dashboard
(device_bash: $HOME/mnt/dev/projects/NFL_Dashboard).

Task: build an account statement for Amanda (Amanda Rose), the same report as
reports/settlements/2026-w10/Week10-Balance-Alejandro.html: three tabs (Balance, Ticket breakdown, Leg analysis), same CSS and layout.
Name it reports/settlements/<current week folder>/Week<N>-Balance-Amanda.html, with statement No. PR-2026-W<N>-AM.

Inputs:
- Last issued statement: reports/settlements/2026-w08/Week8-Settlement-Amanda.pdf (PR-2026-W08-AM): Andy owed Amanda $193.06
  (1/3 of the $609 A-A-A DK 6-pick = $203, less her $5 stake, less her solo DK 3-pick $4.94 that Andy fronted).
  Read it first and start from it. Ask me whether it was paid before carrying it forward.
- Her tickets: data/official-picks/user-placed-wagers-2026.json. Match "Amanda" in split_partner / split_participants / id.
  So far: bet_20261031_dkp_6pick_aaa_... (3-way with Andy and Alejandro) and bet_20261101_dkp_amanda_solo_3pick_2200.
  Include any newer ones.
- Builders: scripts/settlements/alejandro_ticket_tab.py and alejandro_leg_tab.py. Generalize them to take a partner name
  rather than copying them. A solo ticket Andy fronted for her counts at the full stake (share 1/1).

Rules: Andy fronts every stake; lines show the partner's profit only. Back up any file before editing it
(*.bak-claude-<date>-<tag>). Use git -c core.fsmonitor=false; commit only when I ask. Render-check at desktop and phone widths
with Playwright before sending. Send me the HTML when it's done.
```
