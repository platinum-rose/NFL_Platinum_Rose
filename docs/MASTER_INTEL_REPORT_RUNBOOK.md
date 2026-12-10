# Weekly Master Betting Intelligence Report — Runbook

**Owner:** any agent (Claude, Codex, Antigravity). **Cadence:** every **Saturday night** before the Sunday slate (after prop boards post), optional Sunday-morning refresh.
**Format:** locked template v2 (picks first; approved 2026-10-02). See `docs/MASTER_INTEL_REPORT_FORMAT.md` for the layout, the plain-English rules, the hand-written inputs and the agent instructions. This runbook covers the build steps.
**Output:** `dist/nfl_week<N>_master_packet/nfl_week<N>_master_betting_intelligence_summary.{html,pdf,docx,md,json}` (gitignored; archive all five to Google Drive, share the html).
**Structure:** Part A What to bet (Our Picks + sections 1–5), Part B Why we like them (Week at a Glance + 6–7), Part C Reference (8–11); see format doc §2, generated from data plus four hand-written inputs (format doc §3).

> **Guardrails.** Everything here is read-only. No bet placement, no bet-slip clicks, no Supabase writes (the pull is SELECT-only), no `git add -A`.
> Sportsbook pages are real-money accounts. Read the rendered page only. DK Predictions and Kalshi prices are contract percentages, not sportsbook odds; never swap one for the other without a fee/spread check.

## 0. Weekly cadence and the Final Gate Check (since 2026-10-30)

The reports are built twice a week, each time only after the Final Gate Check is GREEN:

1. **Friday** — `python3 scripts/master-intel/final_gate_check.py --week <N> --stage friday` → GREEN → run `agents/dev/WEEKLY_INTEL_REPORT_RUN_PROMPT.md` with STAGE=friday (full build of Master Intel + SuperContest Intel).
2. **Late Saturday** — same check with `--stage saturday` (tighter freshness; BEO Sunday props, weather and final injury designations required) → GREEN → STAGE=saturday (delta re-synthesis, full rebuild; Friday outputs snapshotted to `dist/nfl_week<N>_master_packet_friday/`).

The gate writes `reports/intel/gates/w<NN>-final-gate-<stage>.md`/`.json` and exits 1 on any REQUIRED failure. Manual confirmations (news flags, QB status, final injury reports) are recorded in `data/generated/master-intel/w<NN>-gate-manual.json`. **News/QB evidence ladder:** use an official team or league report first; a current RotoWire or Rotoworld item that attributes the update to an official team source, named coach, beat reporter or league report is an acceptable confirmation. Record its URL/source and observed time. Do not clear a gate from a fantasy projection, an unattributed item, "trending toward," or conflicting reports; escalate those cases for a later official/insider confirmation. YouTube/podcast picks, podcast transcripts, article intel, Twitter bookmark intel and the Grok X-thread extraction are REQUIRED every week; the Twitter media queue (`data/twitter/w<NN>-media-extraction-queue.json`: videos, image/chart tweets, threads) and the preferred-expert final cards (`data/expert-tracking/preferred-experts-2026.json`) must be fully accounted for by the Saturday run. The SuperContest official five is never a prerequisite: the SC report comes first.

**Friday provisional release:** Andy may explicitly authorize `--allow-provisional-qb-news` when only `news_flags_resolved` and/or `qb_status_confirmed` remain open. The gate then reports `PROVISIONAL` and permits the Friday report build, but the report must disclose the pending names/statuses and no final Sunday card may rely on them until the normal recheck. This override is unavailable on Saturday and cannot waive injuries, market freshness, roster, or other required inputs.

## 1. Pipeline at a glance

| Step | Command / action | Produces | Required? |
|---|---|---|---|
| 0 | `node scripts/weekly-synthesis-preflight.mjs` | freshness table (fix STALE rows first) | yes |
| 1 | Bookmaker SGP capture (§2) | `data/generated/props/bookmaker-live-<date>-week<N>.raw.txt` | **yes** |
| 2 | `node scripts/props/bookmaker-sgp-dump-parse.mjs --in <raw.txt> --date <date> --week <N>` | per-game + `bookmaker-live-<date>-week<N>.json` | **yes** |
| 3 | `python3 scripts/props/beo.py docs/Player_Prop_Odds_Weekly/Week<N> data/generated/props/beo-w<NN>.json` | BEO prop boards | optional (tackles+assists section) |
| 4 | Andy saves DK Predictions pages → `python3 scripts/props/dk-predictions-mhtml-parse.py docs/Player_Prop_Odds_Weekly/Week<N>/DK/*.mhtml` | `dk-predictions-<date>-<away>-at-<home>.json` | optional |
| 5 | YouTube: `node scripts/youtube-podcast-sweep.js --lookback-days 3` then Gemini extraction (§4) | `data/podcasts/youtube-extracted-picks-2026-w<NN>.json` | optional |
| 6 | Weekly refreshes: availability → starters → secondary → prediction markets → alpha packet (§5) | `data/player-availability/latest.json` etc. | yes (stale injuries = wrong report) |
| 7 | Synthesis digest + card (agents/dev/WEEKLY_SYNTHESIS_SESSION_PROMPT.md) | `scratch/w<NN>-synthesis-digest-sat.md`, `reports/bets/2026-w<NN>-card.md` | optional (sections 1/4/5/7 are richer with it) |
| 8 | `node scripts/master-intel/pull.mjs --week <N>` | `data/generated/master-intel/w<NN>-pull.json` (signals, articles, expert picks, splits, feed health) | **yes** |
| 8a | `python3 scripts/master-intel/actionnetwork_openers.py --week <N>` (any time after the previous Sunday 5 PM PT; re-running is safe) | `data/odds/actionnetwork-openers-<season>-w<NN>.json` (opening lines = line-movement baseline) + raw history in `data/generated/odds/actionnetwork-history-<season>-w<NN>/` | **yes** (every week) |
| 7b | **Roster gate:** `python3 scripts/nfl-rosters/roster_vet.py --week <N> --date <date> --fetch --strict` (live 2026 ESPN rosters; after the digest + card) | `data/generated/master-intel/w<NN>-roster-vet.json` | **yes: BLOCK = stop and fix** |
| 8b | Write the narratives file (game write-ups, `## TICKETS`, `## SUPERCONTEST`) and `data/survivor/pick-intel-<season>-w<NN>.json` (§8, format doc §3) | `reports/intel/master-intel-narratives-<season>-w<NN>.md` | **yes** |
| 9 | `python3 scripts/master-intel/build.py --week <N> --date <date>` | md + html + docx + json in `dist/nfl_week<N>_master_packet/` | **yes** |
| 9b | `python3 scripts/master-intel/export_pdf.py dist/nfl_week<N>_master_packet/nfl_week<N>_master_betting_intelligence_summary.html` | pdf (all boxes expanded). Needs Playwright + Chromium; if the local machine lacks them, run it wherever they exist | **yes** |
| 9c | Archive the five files to Google Drive (`Platinum Rose / Master Intel / <season> / Week <NN>`) | — | **yes** |
| 10 | QA checklist (§6) | — | **yes** |

**Roster gate (since 2026-09-27):** `build.py` runs `roster_vet.py --fetch --strict` itself and **exits** if any player in the card, digest, narratives, matchup seeds or picks is on the wrong 2026 team, on no roster, on the practice squad, or (for card legs) ruled out. Narratives: every capitalized name must be a 2026 roster player or be listed in `data/nfl-rosters/non-player-names.json` (coaches, analysts, shows). Never write a player's team or role from memory. `--allow-roster-issues` builds anyway only with Andy's explicit OK and prints the issues in the report's gaps. If the matchup seeds fail, run `python3 scripts/nfl-rosters/rebuild_matchup_seeds.py` then `npm run secondary-matchups` (never `scripts/build-manual-secondary-seeds.js`, whose rosters are stale).

`--date` is the BKR capture date (it's in the capture filenames). Use `--no-export` to skip html/docx while iterating.
Export uses `scripts/master-intel/convert_summary.py` (vendored copy of the Week 1/2 converter; needs `python-docx`).

**Price movement (since 2026-12-10).** `build.py` rebuilds `data/odds/price-movement/<season>-w<NN>.json` (`scripts/odds/price_movement.py --week N`) whenever a BKR/BEO/DKP/Kalshi capture is newer, and prints it in the line-movement section and on Props Lab rows. More capture runs during the week = better movement: BetOnline early-week boards that fail only the 500-row floor are kept as `betonline-movement-*.json`; Kalshi props run on `register-kalshi-cron.ps1` (or `kalshi` by hand).

## 2. Bookmaker SGP capture (step 1)

Bookmaker has no API and it's a real-money account, so capture reads the rendered page in Andy's logged-in browser.

1. Open `https://be.bookmaker.eu/en/sports/football/nfl/game-lines/`. Collect each game URL: links matching `/game-lines/<away>-vs-<home>/`.
2. For each game, open the URL and run `scripts/props/bookmaker-sgp-extract.browser.js` in the page context (paste into DevTools console, or have the browser tool evaluate it). The script waits for markets to render, keeps only **SGP-badged** sections, and appends the game to `sessionStorage.bkrDump`. It never clicks anything.
3. After the last game, run `bkrDownload('bkr-sgp-live-<date>-week<N>.txt')`, then move the file to `data/generated/props/bookmaker-live-<date>-week<N>.raw.txt`.

Gotchas (all hit on 2026-09-26):
- **Stay on `be.bookmaker.eu`.** `sessionStorage` is per origin. An ad click that lands on `www.bookmaker.eu` makes the data "disappear" until you navigate back.
- **Chrome allows one automatic download per site**, then silently blocks the rest until someone clicks "Always allow downloads" in the address bar. If the file doesn't show up, that's why. Queued downloads then all land at once (`(1)`, `(2)` copies).
- **Tool return caps.** Browser-agent JS results are truncated at about 1 KB, and page-text reads at 50 KB. Don't try to read 200 KB of lines back through the tool. Use the download.
- **Alt spread/total expanders (`+ 8`) are not opened.** Main lines only for game markets. Player ladders are complete.
- A player listed with **no odds** means the book pulled that market. The report surfaces these ("Listed without odds at BKR"). Treat it as a status question, not an injury fact.
- Neutral-site games (Rio, London, etc.) title the first section with the city. The parser treats the first section as `game_lines` regardless.
- Claude in Chrome **refuses predictions.draftkings.com** (safety restriction), but not Bookmaker. DK is always Andy-saved (step 4).

Expected result: 15–16 games, about 400–500 lines each, `unparsed=0 unknown=0` in the parser's summary. TD-scorer markets can be missing for late games (MNF) early in the week. That's normal.

## 3. What each section is built from

The section list, the defaults (what's collapsed, what's linked, the plain-English rules) and the data behind each section are in `docs/MASTER_INTEL_REPORT_FORMAT.md` §2. Persisted state: big-money signals keep their first-seen line in `data/generated/master-intel/big-money-flags-<season>-w<NN>.json` (local, gitignored), which is what lets later builds show line drift. Don't delete it mid-week.

The self-contained Master Intel HTML links from **Picks** to **Player prop research** and **Expert picks by matchup**. Props Lab uses the saved game prop write-up and structured pass, verifies the player against the strictly vetted roster, and matches the displayed quote to the original board. Show sportsbook captures as dated evidence and prediction-market percentages as contract references. A reviewed social-source parlay leg retains its posted threshold and source link even when its standalone price is unavailable. For explicit article prop picks, read the original article and record the named analyst, matchup, rostered player, exact pick, publication date, source link, and any published price in `data/intel/articles/<season>-w<NN>/reviewed-prop-picks.json`. Props Lab displays those picks and prices as published. The Experts view uses matchup-verified records, preserves the recorded line and price, and labels outlet records with no named analyst. Keep unverified, mismatched and post-kickoff evidence out of these views. These views have no weekend-card controls.

The research views do not depend on the Platinum Rose recommendation gate. The matchup expert view also shows spreads and totals from the approved weekly podcast and YouTube digest with timestamped source links. When a named analyst's market, side and number match an expert feed row, attach the audio to that row. The existing source policy still treats podcast spreads as context and podcast totals as flags. A local HTML repack from an already built report can surface this saved evidence without refreshing the recommendations or the market snapshot. Full report builds still require the final gate and strict roster vet. For a Friday provisional packet, omit the interactive Props Lab ladder and keep the source research visible.

**Public-source picks pilot.** Review the available article, podcast, and X evidence first and log unavailable sources in the weekly `public-source-coverage.json` alongside the reviewed article picks. Run the strict roster vet, then run `python3 scripts/master-intel/public_source_picks.py --week N --date YYYY-MM-DD --stage friday --as-of <timestamp-with-offset>`. Use the saved report's capture date and a review time at or after its build. This pilot checks a named pick against independent box scores. The sample is up to the last three recorded games for a player and the last three for each team for a game market. At least two observations per applicable sample must support the direction. Conflicting expert directions stay in the evidence view. Then run `build_site.py` on the existing Master Intel summary HTML to add the local research view. The reviewed picks remain conditional when the exact terms or lineup need a check. A displayed sportsbook quote must include both a source timestamp and a capture timestamp. The [task spec](specs/PUBLIC_SOURCE_PICKS_SPEC.md) governs the pilot and its Week 11 review before weekly rollout.

For reviewed publisher audio or transcripts, record the named speaker, source episode, publication timestamp and position of each explicit play in the weekly `reviewed-podcast-picks.json`. Attribute an explicit on-air show recap to the show when an individual speaker cannot be verified. The research HTML reads this alongside the approved weekly digest. Label contest cards, winner predictions, first-half markets, team totals, and ladder-only discussion as source context. Keep program notes, unnamed discussion fragments, parlay legs, and prediction-market references out of standalone podcast picks. Use the existing external-intel parser in dry-run mode to reconcile X extracts with their source posts. A slip image that confirms the same thread adds provenance for that entry.

## 3a. Props Lab matchup rules and RB1 TD coverage check (Andy, 2026-11-23)

Every prop proposal (Props Lab rows, parlay and prop-stack legs, island/MNF stacks, DKP/FDP combos) passes these checks. Hit rates ("over in 9 of 10") are a tiebreaker only, never the reason for a leg. Each check that fails or lacks data is stated on the row, not skipped silently.

1. **Alignment vs defense split (WR/TE).** Record where the receiver lines up (outside vs slot route share) and what the defense allows to that alignment (yards per route / per game to outside vs slot WRs, TE yards and TDs allowed). A receiver aimed at the defense's strong side is cut or flagged "against alignment", whatever his hit rate.
2. **Coverage-shell match.** Note the opponent's most-played coverages (Cover 1 / 2 / 3 / 4 rates) and the player's yards per route run against each. Favour legs where his best shell is one they play often; flag legs where they play his worst shell heavily.
3. **Low-blitz defense + scrambling QB → QB rushing overs.** Check the defense's blitz rate and scramble yards allowed, and the QB's scramble rate and yards per scramble. A low-blitz defense facing a high-scramble QB is a standing look for QB rush-yards and longest-rush overs.
4. **TE-leak defenses → TE TDs.** Pair defenses allowing many TE TDs / TE yards with teams whose TEs get red-zone volume; price the TE anytime TD against WR alternatives.
5. **Run-defense split decides the run game.** Compare yards per designed carry allowed vs the offense's own yards per carry. When both point against the run, fade that team's RB yardage, lean its passing, and build correlated stacks (QB yards + the matched-up receiver).
6. **RB1 / goal-line TD coverage check (hard gate before any card is locked).** List each team's lead back and goal-line back for every game on the card. For each one with no anytime-TD leg anywhere on the slate's real or paper tickets, the card summary must say so in a "Not covered: RB ATD" line with the reason (injury status, price, role). A back carried for yardage but not for a TD is a contradiction and needs an explicit reason. (Origin: W11 MNF, Croskey-Merritt was on two rush-yards legs and no ATD leg, then scored.)

Data: alignment, coverage-shell, blitz and scramble splits are not yet in the repo (nflverse has scramble flags only). Source them from FTN Stats IQ (see the FTN capture runbook) or a cited public breakdown, with the source and date on the row; until then mark rows "matchup data: manual".

## 4. YouTube extraction (step 5)

- `node scripts/youtube-podcast-sweep.js --lookback-days 3 --max-per-run 5` discovers new episodes. It needs the OAuth token. `invalid_grant` means re-run `node scripts/youtube-oauth-setup.js` on Andy's machine (and see TASK_BOARD `B-YT-OAUTH`: publish the Google app so tokens stop expiring every 7 days).
- Extraction: `node scripts/youtube-podcast-sweep.js --run-saved-futures --gemini-scope all --only-ids <ids> --max-per-run 5 --run-gemini` (about $0.03/episode, 1–8 min each). **Run it from a normal terminal**, not a sandbox with a short timeout. Needs `pip install google-genai`.
- Raw Gemini picks need cleaning before use: college games, Week N+1 lookaheads, 1Q/1H lines labelled as full-game, props missing `player`. Write the cleaned list to `data/podcasts/youtube-extracted-picks-2026-w<NN>.json` (`picks[]` with `game` as `AWY@HOM`, `pick`, `price`, `speaker`, `show`, `raw`, `verify`). Andy reviews it before anything is promoted.

## 5. Refresh commands (step 6)

```
node scripts/build-player-availability.js --live-injuries
node scripts/build-projected-starters.js
node scripts/build-secondary-matchup-vulnerability.js
node scripts/build-prediction-markets.js && node scripts/build-prediction-market-map.js && node scripts/build-cross-market-coherence.js
node scripts/build-player-props-intel.js      # drops already-played games (kickoff+4h) as of 5f75399
node scripts/build-alpha-data-packet.js
```
Articles ingest runs on its own (GitHub Actions, twice daily). The Toolbox "Research Intel Ingest" button is a dry-run preview. TheOddsAPI is on a quota floor, so game lines come from the BKR capture, not `game_odds_snapshots`.

## 6. QA checklist (step 10 — do it, don't skip it)

1. Builder output ends with `wrote … (N lines)` and prints every `GAP:`. Each gap must also appear in §11 Known Gaps.
2. §2: spot-check 2 games' spread/total/ML against the BKR page, and one splits row against Action Network.
3. §3: no game shows the same outlet on both sides. If one does, the voting collapse broke.
4. §6: QB names match the week's starters (injury swaps: check projected starters). Any "Listed without odds" player gets a line in the chat summary.
5. Games already played show **FINAL** and contribute nothing to §1–5/7–8.
6. Open the html once. Sections collapse, the filters work, links resolve, logos show, the side menu works, the disclaimer is at the bottom. Confirm the five exports exist.
7. §3a RB1 TD coverage: every team's lead and goal-line back either has an anytime-TD leg on the card or appears in a "Not covered: RB ATD" line with the reason. No silent omissions.
8. Summary to Andy: ≤15 lines. Top clashes, sharp flags, pulled players, known gaps, any "Not covered: RB ATD" backs. Don't paste the report.

## 7. Known limitations

- The article-signal team matcher is keyword-based. Shared-city teams (NYG/NYJ, LAC/LAR) only match on nickname. A news article can still register as a "lean". §3 is a consensus *indicator*; the card's digest is the vetted version.
- Outlet feeds (ESPN NFL, VSiN, BettingPros) aggregate several writers and count as one vote. Podcast shows and their hosts (e.g. "Sharp or Square" and "Simon Hunter") can each appear. Read the names.
- No Monte Carlo. §2 is market-implied only.
- DK and Kalshi percentages are shown raw (pre-fee). Execution-eligibility for Kalshi lives in `src/lib/predictionMarketExecution.js` (dossier futures path), not here.

## 8. Section 7 game narratives and projected scores (dossier) (written step, before the final build)

`build.py` reads `reports/intel/master-intel-narratives-<season>-w<NN>.md`. There is one `## AWAY@HOME` block per remaining game:

```
## TEN@NYG
projection: TEN 19, NYG 16

### Game script
...how the game plays out, citing only evidence in the dossier...
### Why the card leans this way
...consensus, splits, line movement, injuries, secondary tier; name the card tickets...
### What breaks it
...the counter-case and what to re-check before kickoff...
```

- Build a first pass with `--no-export`, then write the narratives from that week's §6 evidence: BKR lines, splits, secondary matchups, injuries, expert/YouTube picks and card leans. Rebuild after.
- Projection method: start at the market-implied score, then move it only for evidence that is cited in the text. It is not a model output, and no edge % is used. If the projection disagrees with a card lean (for example a dog ML that is a price bet, not a predicted win), say so.
- Line movement is automatic. **Baseline (since Week 4, 2026, Andy):** the Action Network opener file `data/odds/actionnetwork-openers-<season>-w<NN>.json` from step 8a. It holds the first line Action Network's "Open" book recorded after the previous Sunday at 5 PM PT, which is when books re-open next week's lines. AN's own "Open" column shows a summer look-ahead line, so it isn't used. Override the time with `--cutoff <ISO UTC>` only if Andy asks. The report labels the source in each game's line-movement box and in the Data inputs table, e.g. "opening line: Action Network open, Sun 9/27 5:00 PM PT → Bookmaker now".
- **Fallback opening line, per game:** if the Action Network opener file or a game is missing, the earliest `data/odds/BKR_Opening_lines_*` snapshot whose plain `GAME LINES - MON DD` header matches the kickoff date is used. Historical `BKR_current_lines_*` files are accepted for this opening-line fallback only; the legacy name does not make them current. New weekly synthesis market inputs must come from a current-week structured Bookmaker capture (`data/generated/props/bookmaker-live-...-week<N>.json`) or a user-supplied current board, never from these archived opener files. Pasted opening boards with Markdown-link headers (`[GAME LINES - OCT 04](…)`) aren't read; save a re-laid-out copy as `BKR_Opening_lines_<MMDD_HHMM>_buildfmt`.
- The opener is an Action Network line, and the "now" side is Bookmaker. A half-point difference can be book-to-book noise, not movement. Mention that in a narrative when it matters.
- Build.py prints the projected margin and total against the market in each box and adds the Projected column to §2. Missing games are listed under Known gaps.
- Rewrite a game's block when the lines, the QB or the card change (for example after tonight's DK saves).
- **Quality bar:** every block must meet the game narrative minimum in `docs/MASTER_INTEL_REPORT_FORMAT.md` §3 (named players and prices, expert split with names, bets-vs-money split, card tickets or why we pass, specific "what breaks it"). Don't write narratives before the card, splits and expert registry exist for the week.
