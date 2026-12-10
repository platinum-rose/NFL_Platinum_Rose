# betbig.ai teardown - methods and UI patterns for NFL_Dashboard / NCAA_Dashboard
Claude Team 2, lane BETBIG TEARDOWN (research + design only). Site walked Wed 2026-12-09 ~10:30 PM PT in Andy's Chrome as a signed-out guest. No account, no chat or form input, no paid calls. Their pick lists live in untracked `scratch/betbig-w14-picks-20261210.md`; this report keeps only aggregate comparisons. All descriptions are paraphrased.

## Executive summary
- betbig is a **guest-first player-prop research desk**: four tabs (Today, Odds, My Research, Intel). The free tier shows a ranked over/under shortlist, a 6-tile "weekly card", a full odds grid with 9-13 books, and a browser-local watchlist. Player breakdowns, alternate lines and the Intel chat require a free account.
- **Method.** Their picks are a transparent heuristic, not a model with a track record. Ranking blends (1) same-line, same-book implied-probability movement in percentage points across N books, (2) recent production compared with an "opportunity model" average over the last 3 games, and (3) book coverage. Each pick carries a one-line thesis, two evidence lines (last-5 results + workload trend) and a **"key risk" line**. The site says plainly that ranking is not positive EV. I found **no published record or hit rate**.
- **What it does better than we do: provenance and honesty.** Every number carries a retrieval timestamp. Missing data stays missing. Movement is only claimed against the same line at the same book. Price comparison counts only identical market/side/line, and pick'em payouts are excluded.
- **Top adoptions.** (A1) a 9-13 book same-line price comparison and best-price column, (A2) a same-line movement metric in pp with book counts, (A3) a mandatory "key risk" line on every Props Lab row, (B1) a ranked prop shortlist card with an evidence/risk layout, and (B2) a price-anchored watchlist ("saved at -110, now -125").
- **W14 cross-check.** Of their 25 picks, few overlap with our intel. There is one **direct conflict**: their weekly card has Eli Raridon UNDER 2.5 receptions (MIN@NE), while our article review carries an Action Network Raridon OVER 21.5 receiving yards. Where BKR posts the same line, prices are within about 5 cents on most rows. The exception is Saquon U1.5 receptions, where BKR's price is far worse than their best book, which shows the value of line shopping.

## Site map (what each page does)
| Page | Purpose | Gated? |
|---|---|---|
| Today (/) | Prop shortlist: up to 10 overs + 10 unders, Overs/Unders toggle, card per pick; the 6-tile weekly card; watchlist summary; chat entry with 3 starter prompts | Free |
| Odds (/nfl) | Horizontal game rail (31 games, 2 weeks), matchup hero, Game props / Player props tabs, market sidebar + book-by-book grid with a consensus row; lines load lazily per game ("tap to load") | Grid free; player breakdowns and alternates gated |
| My Research (/nfl/saved) | Saved angles with the original price, notes and monitoring prefs; watch counters | Free (browser storage); cross-device needs account |
| Intel (/intel) | Chat: conversation list on the left, guided "build a parlay" questionnaire, 3 task tiles (full matchup, single prop for/against, compare books), "verify before acting" disclaimer | Account required to ask |
| Methodology | Plain-language rules per signal: prices, movement, history, opportunity, matchups, availability, provenance, storage, coverage | Free |
| Responsible gambling | Not-a-sportsbook statement, limits/warning signs, helpline, self-exclusion pointer, account deactivation | Free |

Endpoints the page itself calls (read once, guest): `/api/intel/prop-picks/nfl` (fields: day, generatedAt, totalGames/pricedGames, injuriesChecked, partialHistory, picks{Over,Under}[player, market, line, matchup, best{book,price,openPrice,openLine}, injuryNote, reason, evidence[2], risk]) and `/api/nfl/research/weekly` (items[score, reasons[2], movementBooks, researchGames, modeledAverage, item{offers[], best, priceGap, movement}]). The W14 snapshot covered 15/15 games priced, with injuries and stats checked. `openPrice 100` appears to be a "no opening quote recorded" placeholder.

## (A) Adoptable methods - ranked by value / effort
| # | Method | What they do | Our gap | Where it fits | Value | Effort |
|---|---|---|---|---|---|---|
| A1 | **Same-line multi-book price table** | For each player/market/side/line, all books' prices, with the best by decimal payout; alt lines are kept separate; pick'em excluded | We price props vs BKR + BOL (+DK lines). No book-count or best-of-N | Props Lab rows; Odds Center player view; NCAA odds | High | M (needs a feed: OddsRelay trial or similar; we already parse BKR/BOL) |
| A2 | **Movement in pp, same book + same line only** | Opening vs current implied prob at the same line per book, aggregated with "N comparable books"; no inferred move from alt lines | Our steam/line-move tools work on game lines; props capture is snapshot-only | Props capture diff (BKR 6:10 PM vs Thu AM); SteamMoveTracker props mode | High | S-M (two BKR/BOL snapshots already exist; diff script) |
| A3 | **Mandatory "key risk" line per pick** | One sentence naming the specific way the pick loses | Props Lab rules require stated failed checks, but there is no single loss-path line | Props Lab rows, GTMH, parlay legs, Master Intel | High | S (template + report field) |
| A4 | **Two-line evidence block** | Last-5 results (most recent first) + workload trend (last 3 vs previous 5) | We have FTN W13 usage tables but don't show the trend split | Props Lab + team dossiers | Med-High | S (FTN context already has the inputs) |
| A5 | **Opportunity model vs production** | Expected output from role (targets, carries, snaps, air yards) compared with actual, vs the line | FTN/dossiers have shares; no explicit "expected vs actual" | Props Lab ranking input (tiebreaker, like hit rates) | Med | M |
| A6 | **Coverage + freshness disclosure** | "N of N games priced", snapshot time, "absent from injury report does not mean active", missing data shown as missing | Partly present (generated_at, gate notes) | Every report header + dashboard footers | Med | S |
| A7 | **Shortlist scoring ladder** | Rank = movement + modeled outcome + coverage, capped score, top-6 card | Our cards are AI/analyst-led; no mechanical prefilter | Pre-screen for Props Lab (input only, never a proposal) | Med | M |
| A8 | Red-zone / inside-5 usage from dated PBP | Cited as a research field | RB1/goal-line ATD check (Props Lab rule 6) needs exactly this | Rule 6 gate | Med | M (nflverse PBP) |

Things they do **not** do that we already do better: roster-vet gate, alignment/coverage-shell/blitz matchup rules (Props Lab 3a), named-expert provenance, and grading of official tickets. Their opponent history is a position-group aggregate with no strength adjustment, and they have no weather or travel model.

## W14 comparison (aggregate; full list in scratch)
- **Their picks.** 9 overs / 10 unders (heavy on low-line volume/TD props: INT 0.5, TD 0.5, rush yds 1.5-7.5, receptions 1.5-3.5) + 6 weekly-card tiles (5 receptions overs, 1 under).
- **Direct conflict (1).** Eli Raridon (MIN@NE TNF): their UNDER 2.5 receptions (12 books, 4.0 pp move toward the under) vs our article review's Action Network OVER 21.5 receiving yards (-115 DK). This is worth a look before Thu re-capture. No BKR receptions line was captured for him.
- **Tension (1).** Cam Ward: their UNDER 36.5 pass attempts vs an article pick of Ward OVER 1.5 pass TDs. These are not contradictory (volume vs efficiency).
- **BKR same-line price check (12/9 6:10 PM capture).** Jeanty O27.5 rec yds (BKR -107 vs their best -108); Godwin O2.5 rec (-131 vs -135); Vele O2.5 rec (-136 vs -132); Egbuka O3.5 rec (+101 vs -106, BKR better); Herbert pass TD 1.5 roughly in line. RJ Harvey: BKR's line is 22.5 vs their 21.5. **Saquon U1.5 rec: BKR -230 vs their best -147**, the clearest case for A1.
- **Not on our boards.** No BKR/BOL row matched for Mack Hollins, Blake Corum, Croskey-Merritt (attempts/receptions), McCaffrey attempts, Josh Allen INTs, Cam Ward attempts, Treylon Burks or Mumpfield receptions. BKR does not post those markets, or our capture missed them. Name matching was last-name only, so treat this as approximate.
- **Our intel coverage of their names is thin.** Most have 0-10 article mentions, and almost none are explicit prop picks. The overlap with our 4 actual article picks + 273 market leads is close to nil.
- **Signals we lack.** Book count and best-of-N price, same-line pp movement, opening price per book, last-3 vs previous-5 workload split shown on the row, and opportunity-model averages.
- **Roster note.** Several of their player/team pairings could not be checked against our roster map in this lane. Per the roster rule, none of them were judged from memory.

## (B) UI patterns - ranked by value / effort
Current views mapped: NFL `Header.jsx` (18 tabs), `Dashboard.jsx`/`MatchupCard.jsx`, `odds/OddsCenter.jsx` (sub-views LiveOdds, LineMovement, Steam, Arbitrage, BetValue, PM converter), `intel/UnifiedIntelHub.jsx`, `props` tab = `PropsAgentChat` (chat-only), `MyCardModal`, `futures/FuturesWatchList.jsx` (localStorage watchlist + price targets), Master Intel HTML Props Lab. NCAA: `CommandCenter.jsx`, `dashboard/ConsensusCard.jsx`, `layout/CardSidebar.jsx`, `MyCardModal`, `PicksTracker`, `AgentMonitorPanel`, `docs/mockups/*`.

| # | Pattern | What it does / why it works | Target view | Value | Effort |
|---|---|---|---|---|---|
| B1 | **Four-tab top nav (Today / Odds / Research / Intel) in a centered pill** | Collapses the whole product to four jobs; the active state is obvious | NFL Header (18 tabs → 4-5 groups with sub-tabs); NCAA tab bar | High | M (IA change; Phase 1-4 header work exists) |
| B2 | **Ranked prop shortlist cards with Overs/Unders toggle** | Each card: name + price/book top row, matchup line, colored pick line, thesis, 2 evidence lines, bold "Key risk", optional injury tag; footer shows coverage + snapshot time | NFL new "Today" or Props tab (beside PropsAgentChat); Master Intel Props Lab rows | High | M |
| B3 | **Numbered weekly-card tiles** | Big rank number, player as headline, price as the largest number with book + "N book quotes", 2 reasons, then actions (research, save, ask AI) | NFL Dashboard top strip; NCAA CommandCenter "today's card" | High | S-M |
| B4 | **Price-anchored watchlist desk** | Save a selection → keeps saved price; 3 counters (active watches, changes since review, targets hit); change log per save; started games drop off | Generalize FuturesWatchList to props/sides (NFL); NCAA CardSidebar | High | M (FuturesWatchList already stores targets) |
| B5 | **Contextual "ask AI about this" on every card** | Sparkle button opens chat pre-seeded with that selection; chat landing has 3 task tiles + guided builder | NFL PropsAgentChat/UnifiedIntelHub entry points; NCAA AgentMonitor | Med-High | S (pass selection context into existing chat) |
| B6 | **Odds page: game rail + matchup hero + market sidebar + book grid with consensus row** | One game at a time; lazy-load lines per game; tap a cell for movement/alternates | NFL OddsCenter (consolidates LiveOdds + LineMovement); NCAA odds | Med-High | M-L |
| B7 | **Player props grouped by roster position, ranked by coverage** | Quick scan of who has markets; group-by player vs prop type toggle | Props Lab / odds player view | Med | S |
| B8 | **Freshness line everywhere** ("retrieved 10:29 PM · refreshes while open") | Builds trust; prevents stale-price mistakes | All NFL/NCAA data panels (NCAA has a freshness-bar mockup 02) | Med | S |
| B9 | **Evidence-first methodology page** | One short block per signal: source, meaning, limits | NFL docs → in-app "How this works" for Props Lab / fair lines | Med | S |
| B10 | **Explicit empty/loading states** | "Ranking the week…", "Save a selection to make this desk yours" with a single CTA | NFL/NCAA panels that render blank today; NCAA `EmptyState.jsx` exists | Med | S |
| B11 | **Type system: monospace for numbers/ranks/eyebrows, grotesque sans for names** | Odds read as data; ranks scan fast | Both dashboards' card components | Low-Med | S |

Design cautions (from the subagent's screenshot read): green is the only pick signal (Over and Under look the same), several gray/green small labels look below WCAG AA, icon-only buttons need labels, and the book grid will need horizontal scroll on phones. If we adopt these patterns, use distinct Over/Under markers and keep contrast at AA.

## Do not copy
- Their pick text, theses, risk sentences, section titles/taglines, and microcopy. Write our own.
- Brand assets: wordmark, lime CTA, gold active-tab treatment, cream/sage palette as a set, and the "Intel" / "weekly card" / "intelligence desk" naming.
- Their data via scraping their API into our pipeline (use primary feeds instead). The one-time guest read for this teardown stays in scratch.
- Any implied "picks" framing without our roster gate, matchup rules and grading.

## Gaps in this teardown / open questions for Andy
1. **Gated sections not seen:** player breakdown drawer, alternate lines, Intel chat answers, parlay builder flow. Should I make a free account (you create it and sign in; I won't accept terms myself) for a short follow-up lane?
2. **Mobile capture failed.** The Chrome window is maximized, so resize had no effect. CSS shows breakpoints at 640/768/1024/1280. Un-maximize Chrome if you want a narrow-width pass.
3. Does A1 justify a paid multi-book feed (OddsRelay trial ended 12/4), or should we start with A2 using our own BKR/BOL snapshot diffs?
4. Nav consolidation (B1): OK to scope a 4-5 group IA for NFL (and mirror it in NCAA) as a separate design lane?
5. Raridon conflict (TNF): hand to the betting lane for the Thu AM re-capture?
6. No track record is published. Do we want to paper-track their shortlist for 2-3 weeks (scratch only) before adopting any ranking idea (A7)?
