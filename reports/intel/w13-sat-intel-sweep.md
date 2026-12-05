# W13 Saturday intel sweep — articles, X/Twitter, podcasts (Sat 12/5 ~12:50 PM PT, Claude Team 2)

## What ran
| Source | Command | Result |
|---|---|---|
| Articles (9 RSS feeds -> Supabase research_intel_notes) | `node scripts/research-intel-cron.js` | 1 new note (72h lookback; rest already in), 0 new signals |
| Master Intel pull | `node scripts/master-intel/pull.mjs --week 13` | signals 94 -> **141**, notes 767, feeds 11 |
| Action Network expert picks | `node scripts/intel/an-expert-picks-capture.mjs` | **293 picks / 14 games** -> data/research-intel/action-network-picks/ (local only) |
| X bookmarks | `node scripts/twitter-bookmarks-cron.js` | 322 fetched; 22 current-week already in vault, 0 new. **Gemini Vision HTTP 402 (out of credit)**: images not OCR'd |
| X media queue (E9) | hand-built | data/twitter/w13-media-extraction-queue.json: 9 done/1 skipped/3 pending (images/link) |
| Grok threads (E2) | needs Grok paste | packet data/research-intel/grok-thread-prompt-latest.md (4 threads: 1 TNF post-game, 3 zero-signal notes) |
| Podcasts (E6) | Antigravity only | **Pass 2 not landed** (file still Pass 1, Wed 3:19 PM, 112 picks, pending_andy_review) |

## Saturday news that matters
- **SF: Purdy did not travel, Q (personal)** (RotoWire, Fantasy4Casts 12/5). Fair re-run assumed Purdy plays; Mac Jones (Q, ankle) would start -> SF ~-4 to -5 swing. Not in SC five; avoid SF -6.5.
- **CIN: Burrow left Fri practice early, downgraded to limited, Q (ankle)**; Taylor confident. CLE weather: 97% heavy rain, wind 15->21 mph, gusts to 36 -> lower scoring helps the dog. **Live parlay CIN ML leg = highest-risk leg.**
- ATL: Penix Q (back, DNP Fri). JAX@CHI: rain 91% early, wind 10->13 mph, gusts 18->25 (supports the parlay's U44.5; market 43.5). WAS@TEN: storms 98%, gusts 29.

## Market/sharp reads vs the SC five (MIA, JAX, CAR, ARI, PIT)
| Game | Sharp action reported | AN experts (side) | Read |
|---|---|---|---|
| JAX@CHI | JAX +4/+3.5/+3 (Fawkes); Under 49->46 (Caesars) | CHI 5, JAX 1; totals Under 4-1 | sharps with JAX +3.5; public/experts CHI |
| MIA@DEN | — | DEN 3, MIA 2 | split |
| CAR@MIN | **MIN -6/-6.5** (Fawkes) | CAR 3 | sharps against CAR; experts CAR |
| PHI@ARI | **PHI -3.5** (Caesars) | ARI 6 (+4.5 x4) | sharps against ARI; experts ARI |
| HOU@PIT | PIT +3/+2.5 (Fawkes) | PIT 1; totals Under 3-1 | sharps with PIT |
| also | NE +10.5/+10, TEN +6/+5.5, NO +7, DET@ATL Over | CLE 7 (+7 to +9.5), TEN 7, DET 6, NYG 4 | TEN/CLE strong expert lean; most-bet public: DET, CHI, GB, WAS, NYG |
