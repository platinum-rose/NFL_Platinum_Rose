# W12 Sun/MNF sides synthesis — roll-up

Built from `data/research-intel/proposed/games-w12/*-sides.json` (11 agents, Sat 11/28 night PT; GAME_SYNTHESIS_SESSION_PROMPT). Inputs: `reports/intel/w12-model/fair-lines-w12.json`, `scratch/w12-game-synthesis-queue-sides.json`. Proposals, not tickets.

| Game | Spread | Total | ML | SU / conf | SC candidate |
|---|---|---|---|---|---|
| ATL@MIN | ATL +7 -115 **LEAN** (+1.1) | Under 41.5 -108 **LEAN** (+0.7) | PASS | MIN 10 | no |
| BAL@HOU | HOU -7 100 **LEAN** (+0.25) | Over 47.5 -105 **LEAN** (+0.5) | PASS | HOU 12 | no |
| CAR@TB | TB -3 -113 **LEAN** (+0.8) | Under 44 -111 **LEAN** (-1.0) | PASS | TB 6 | no |
| LV@CLE | LV +5.5 101 **LEAN** (+0.5) | Under 38.5 -105 **PLAY** (+1.0) | PASS | CLE 9 | no |
| NE@LAC | NE -3 -115 **LEAN** (+0.5) | Under 35.5 -110 **LEAN** (+1.0) | PASS | NE 9 | NE +1.5 **PLAY** (+5.0) |
| NO@CIN | CIN -10 -101 **PLAY** (+2.1) | Under 49 -112 **LEAN** (+0.4) | PASS | CIN 15 | CIN -10 -101 **PLAY** (+2.1) |
| NYG@IND | IND +5.5 -107 **LEAN** (+0.4) | Under 42 -108 **LEAN** (+1.0) | PASS | NYG 10 | IND +7 **LEAN** (+1.9) |
| NYJ@MIA | MIA +5.5 -104 **LEAN** (+1.0) | Under 39.5 -107 **LEAN** (+0.5) | PASS | NYJ 7 | no |
| SEA@SF | SF +2 -112 **PLAY** (+2.9) | Under 42.5 -114 **LEAN** (+1.2) | PASS | SF 2 | SEA +3  **PLAY** (+2.1) |
| TEN@JAX | JAX -14 -108 **LEAN** (+1.5) | Under 48.5 -117 **LEAN** (+0.5) | PASS | JAX 16 | no |
| WAS@ARI | ARI +6.5 -109 **LEAN** (+0.75) | Under 41.5 -108 **LEAN** (+0.5) | PASS | WAS 11 | ARI +7.5  **LEAN** (+1.75) |

## Notes for the card stage
- PLAYs: SF +2 (model-only, BKR stale vs BOL +1.5; Purdy discount is the swing), CIN −10 (model-only, mostly 11-20 DVOA), LV@CLE Under 38.5 (rain + wind 10–11 mph + rookie QB; gust sources disagree).
- SuperContest per agents: NE +1.5 (strongest), SEA +3, CIN −10, IND +7, ARI +7.5. NYJ −3.5 right side but only 1 pt.
- Model fixes for the Sunday-AM rerun: IND QB is Anthony Richardson (first start), not Daniel Jones — ADJ has no QB term; JAX "Travis Hunter OUT" row may be a stale 2025 entry.
- Shared gaps: no AN primer, no weather file (agents used the web), no W12 team dossiers (W11 used), roster_vet BLOCK (Aiyuk only), slate unconfirmed, no W12 podcasts, 0 expert rows in the pull.
- Inactives: 8:30 AM PT (early games), ~11:35 AM (NE@LAC, WAS@ARI, SEA@SF), 3:50 PM (LV@CLE), Mon for CAR@TB.

## Weather review of SuperContest picks (Sun 11/29 ~9:30 AM PT, Claude)
Sources: NWS hourly via mysportsweather/nflweather, Sharp Football weather table (updated 11/28 3:58 AM ET), Yahoo/SFGate, Hawk Blogger (NWS), WKRC via ByteWire. Web-sourced; no weather file in the queue.
- NO@CIN (Paycor, open): rain 90-100% all game, 1/4-1/2 inch, wind S 10-12 mph, gusts 26-31, possible Q4 lightning (delay risk). CIN −10 downgraded PLAY → LEAN / drop from SC: heavy rain compresses margins and the edge is model-only and passing-driven (Burrow). Under 49 now meets the wind 15+ km/h Under rule.
- SEA@SF (Levi's, open): rain likely most of the game, wind 10-17 mph, gusts 22-32. Supports SEA +3 (and the SF +2 book play): lower-scoring game makes a field goal of cushion worth more. Under 42.5 meets the wind rule but the market already dropped from 46.5.
- NE@LAC (SoFi, covered): no weather. NE +1.5 unchanged, still the top SC pick.
- NYG@IND (Lucas Oil, retractable; rain outside) and WAS@ARI (State Farm, retractable, 78°F): no weather. IND +7, ARI +7.5 unchanged.
- Others: NYJ@MIA 79°F, 7 mph (none); TEN@JAX 65°F, 6 mph (none); LV@CLE rain, 14 mph, gusts 28 (confirms the Under 38.5 PLAY; slight help to LV +5.5); CAR@TB 67°F, 5 mph (none); BAL@HOU roof.
