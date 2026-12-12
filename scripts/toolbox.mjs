#!/usr/bin/env node

/**
 * toolbox.mjs - Unified NFL Dashboard Command Center & Cadence Runner
 *
 * Interactive terminal menu and headless CLI runner for managing the entire
 * NFL weekly operating rhythm, live tracker generation, and portfolio reconciliation.
 *
 * Usage:
 *   node scripts/toolbox.mjs                   # Launches interactive menu
 *   node scripts/toolbox.mjs --cadence <day>   # Runs automated pipeline for a specific day
 *   node scripts/toolbox.mjs --generate-tracker [--week <num>]
 *   node scripts/toolbox.mjs --launch-tracker
 *   node scripts/toolbox.mjs --reconcile [--dry-run] [--force]
 *   node scripts/toolbox.mjs --status
 *   node scripts/toolbox.mjs --help
 */

import { spawn } from 'node:child_process';
import { existsSync, readdirSync, statSync } from 'node:fs';
import { readFile, writeFile } from 'node:fs/promises';
import { createInterface } from 'node:readline/promises';
import { stdin as input, stdout as output } from 'node:process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { getNFLWeekInfo } from '../src/lib/constants.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

const WAGERS_PATH = path.join(ROOT, 'data', 'official-picks', 'user-placed-wagers-2026.json');
const ALEJANDRO_HISTORY_PATH = path.join(ROOT, 'data', 'official-picks', 'alejandro-ledger-history.json');

// Color helpers for terminal output
const c = {
  reset: '\x1b[0m',
  bright: '\x1b[1m',
  dim: '\x1b[2m',
  red: '\x1b[31m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  blue: '\x1b[34m',
  magenta: '\x1b[35m',
  cyan: '\x1b[36m',
  white: '\x1b[37m'
};

function printBanner() {
  console.clear();
  console.log(`${c.cyan}${c.bright}
  ===================================================================
    🏈  NFL PLATINUM ROSE DASHBOARD — UNIFIED TOOLBOX & PIPELINE  🏈
  ===================================================================
  ${c.reset}${c.dim}Operating Cadence: Tuesday - Monday | Week 1 Active Slate${c.reset}\n`);
}

/** Python for repo scripts: the repo .venv when present (it has nfl_data_py/pandas),
 *  else python3. Bare `python3` on Windows is a different interpreter without them. */
function repoPython() {
  const win = path.join(ROOT, '.venv', 'Scripts', 'python.exe');
  const nix = path.join(ROOT, '.venv', 'bin', 'python');
  if (process.platform === 'win32' && existsSync(win)) return win;
  if (existsSync(nix)) return nix;
  return 'python3';
}

/** Execute a command asynchronously with stdio inherit */
async function runCmd(command, args = [], cwd = ROOT) {
  console.log(`\n${c.yellow}▶ Running:${c.reset} ${command} ${args.join(' ')}\n`);
  return new Promise((resolve) => {
    const proc = spawn(command, args, {
      cwd,
      stdio: 'inherit',
      env: { ...process.env }
    });
    proc.on('error', (err) => {
      console.log(`\n${c.red}✖ Could not start ${command}: ${err.message}${c.reset}\n`);
      resolve(false);
    });
    proc.on('close', (code) => {
      if (code === 0) {
        console.log(`\n${c.green}✔ Process completed successfully.${c.reset}\n`);
      } else {
        console.log(`\n${c.red}✖ Process exited with code ${code}.${c.reset}\n`);
      }
      resolve(code === 0);
    });
  });
}

/** Launch a file or URL in the default browser (prioritizes Brave) */
async function launchInBrowser(targetPath) {
  const fullPath = targetPath.startsWith('http://') || targetPath.startsWith('https://') 
    ? targetPath 
    : path.resolve(ROOT, targetPath);
  console.log(`${c.cyan}🌐 Launching in browser:${c.reset} ${fullPath}`);
  if (process.platform === 'win32') {
    const braveCandidates = [
      'C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe',
      'C:\\Program Files (x86)\\BraveSoftware\\Brave-Browser\\Application\\brave.exe',
      path.join(process.env.LOCALAPPDATA || '', 'BraveSoftware', 'Brave-Browser', 'Application', 'brave.exe')
    ];
    const brave = braveCandidates.find(p => existsSync(p));
    if (brave) {
      const child = spawn(brave, [fullPath], { detached: true, stdio: 'ignore' });
      child.unref();
    } else {
      spawn('powershell.exe', ['-NoProfile', '-Command', `Start-Process '${fullPath}'`], { detached: true, stdio: 'ignore' });
    }
  } else if (process.platform === 'darwin') {
    spawn('open', [fullPath], { detached: true, stdio: 'ignore' });
  } else {
    spawn('xdg-open', [fullPath], { detached: true, stdio: 'ignore' });
  }
}

/** Display current placed portfolio and Alejandro ledger status */
async function showStatus() {
  console.log(`\n${c.bright}${c.blue}📊 CURRENT PORTFOLIO & LEDGER STATUS:${c.reset}`);
  try {
    const rawWagers = await readFile(WAGERS_PATH, 'utf8');
    const wagers = JSON.parse(rawWagers);

    let cashTotal = 0;
    let promoTotal = 0;
    let payoutTotal = 0;

    for (const b of wagers) {
      const isPromo = b.is_promo_credit || b.funding_type === 'promo_credit';
      if (isPromo) promoTotal += (b.promo_credit_stake_usd ?? b.stake_usd ?? 0);
      else cashTotal += (b.cash_risk_usd ?? b.stake_usd ?? 0);
      payoutTotal += (b.potential_payout_usd ?? 0);
    }

    console.log(`  • Placed Wagers Count: ${c.white}${wagers.length} tickets${c.reset}`);
    console.log(`  • Cash Staked:         ${c.yellow}$${cashTotal.toFixed(2)}${c.reset}`);
    console.log(`  • Promo Credits:       ${c.magenta}$${promoTotal.toFixed(2)}${c.reset}`);
    console.log(`  • Max Portfolio Win:   ${c.green}$${payoutTotal.toFixed(2)}${c.reset}`);

    // Alejandro ledger
    try {
      const rawHist = await readFile(ALEJANDRO_HISTORY_PATH, 'utf8');
      const hist = JSON.parse(rawHist);
      console.log(`\n${c.cyan}🤝 Alejandro Split Ledger:${c.reset}`);
      console.log(`  • Active Split Wagers: ${hist.records?.length || 0}`);
      console.log(`  • Split Stakes (50%):  $${(hist.alejandro_cost_share || 0).toFixed(2)}`);
      console.log(`  • Cashed Share (50%):  $${(hist.alejandro_cashed_share || 0).toFixed(2)}`);
      console.log(`  • Current Balance:     ${c.bright}${hist.summary || '$0.00'}${c.reset}`);
    } catch {
      console.log(`\n${c.dim}🤝 Alejandro Ledger: No active settlement history yet.${c.reset}`);
    }
  } catch (err) {
    console.error(`❌ Could not load wagers:`, err.message);
  }
}

/**
 * BEO futures snapshot (2026-11-06). BetOnline pulls futures during games (TNF), so the weekly snapshot runs Tuesday.
 * The scraper launches the .chrome-bol profile (port 9223) itself. If the hourly line capture holds the shared BOL lock,
 * it exits 0 without writing, so success = a new betonline-futures-*.json; otherwise wait and retry once.
 */
async function runFuturesSnapshot() {
  const dir = path.join(ROOT, 'data', 'generated', 'futures');
  const newest = () => {
    try {
      return readdirSync(dir).filter((f) => /^betonline-futures-.*\.json$/.test(f) && !f.includes('.dry'))
        .map((f) => statSync(path.join(dir, f)).mtimeMs).reduce((a, b) => Math.max(a, b), 0);
    } catch { return 0; }
  };
  for (let attempt = 1; attempt <= 2; attempt++) {
    const before = newest();
    const ok = await runCmd('node', ['scripts/props/cron-bol-futures-scrape.mjs']);
    if (ok && newest() > before) return true;
    if (!ok) return false; // scraper/gate error: raw dump kept, see log
    if (attempt === 1) {
      console.log(`${c.yellow}  No new futures file (BOL lock busy?). Retrying in 3 minutes...${c.reset}`);
      await new Promise((r) => setTimeout(r, 180000));
    }
  }
  console.log(`${c.red}  Futures snapshot not written. Run by hand: npm run futures:bol${c.reset}`);
  return false;
}

/** Week to post-mortem: --week N if given, else the week before the current NFL week (Tuesday reports the new week). */
function postmortemWeek() {
  const i = process.argv.indexOf('--week');
  if (i >= 0 && process.argv[i + 1]) return parseInt(process.argv[i + 1], 10);
  return Math.max(1, getNFLWeekInfo(new Date()).week - 1);
}

/** Automated Cadence Runner */
async function runCadence(day) {
  const d = (day || '').toLowerCase();
  console.log(`\n${c.bright}${c.magenta}=== RUNNING CADENCE: ${d.toUpperCase()} ===${c.reset}\n`);

  // Track per-step success so a crashed/failed sub-task actually fails the
  // composite cadence run instead of always reporting success (runCmd() already
  // resolves false on a non-zero exit, but every call site used to discard that).
  const results = [];
  const run = async (...runArgs) => { results.push(await runCmd(...runArgs)); };

  switch (d) {
    case 'tuesday':
      console.log(`${c.cyan}1. Ingesting Weekly Schedule (ESPN; writes local schedule caches and Supabase games; no TheOddsAPI calls)...${c.reset}`);
      await run('node', ['agents/schedule-ingest.js', '--year', '2026', '--season-type', '2', '--start-week', '1', '--end-week', '18']);
      console.log(`${c.cyan}2. Refreshing Player Stats (nflverse weekly + seasonal)...${c.reset}`);
      await run(repoPython(), ['scripts/fetch_nflverse_data.py', '--datasets', 'player_stats_weekly', 'player_stats_seasonal', '--force']);
      console.log(`${c.cyan}3. Ingesting Player Stats into Supabase...${c.reset}`);
      if (results[results.length - 1]) {
        await run('node', ['agents/player-stats-ingest.js', '--season', '2026']);
      } else {
        // Don't re-upsert last week's CSVs as if they were fresh.
        console.log(`${c.yellow}  Skipped: the nflverse refresh failed, so the local CSVs are stale.${c.reset}`);
      }
      console.log(`${c.cyan}4. Seeding Weekly Usage-Based Starter Locks...${c.reset}`);
      await run('node', ['scripts/build-week-usage-locks.js', '--season', '2026']);
      console.log(`${c.cyan}5. Rebuilding Projected Starters Snapshot...${c.reset}`);
      await run('node', ['scripts/build-projected-starters.js']);
      console.log(`${c.cyan}6. Ingesting Initial Game Odds (TheOddsAPI)...${c.reset}`);
      await run('node', ['agents/game-odds-ingest.js', '--season', '2026']); // live write: dry run reviewed and approved by Andy 2026-10-06
      // 2026-11-03: step 1 writes public/schedule.json from the odds snapshot that existed BEFORE step 6, so the cache was always one
      // ingest behind (W9 JAX@BAL showed 8.5/42.5 after DK moved to 9.5/41.5). Re-write the cache only (--dry-run = no Supabase write, no TheOddsAPI call).
      console.log(`${c.cyan}6b. Refreshing schedule cache with the new odds snapshot (cache only)...${c.reset}`);
      await run('node', ['agents/schedule-ingest.js', '--year', '2026', '--season-type', '2', '--start-week', '1', '--end-week', '18', '--dry-run']);
      console.log(`${c.cyan}7. Running Roster Audit Baseline...${c.reset}`);
      await run('node', ['scripts/audit-all32-rosters.js']);
      // 2026-11-04: weekly post-mortem for the week that just finished (getNFLWeekInfo already reports the new week on Tuesday).
      // Read-only on the wagers/paper ledgers: box scores -> grader cross-check -> leg regrade -> rules check -> scorecard -> page.
      {
        const pmWeek = postmortemWeek();
        console.log(`${c.cyan}8. Post-mortem Week ${pmWeek} (box scores, grader cross-check, scorecard, rules check, season-recap page)...${c.reset}`);
        await run(repoPython(), ['reports/bets/season-recap/scripts/postmortem.py', '--week', String(pmWeek), '--fetch']);
      }
      // 2026-11-06: weekly BEO futures snapshot. Futures came down during W9 TNF before a Friday pull, so it moves to Tuesday.
      console.log(`${c.cyan}9. BetOnline futures snapshot (SB / conference / division / awards / win totals)...${c.reset}`);
      results.push(await runFuturesSnapshot());
      // 2026-11-13 (Andy): team dossiers must be complete every week (Final Gate A2). After step 8, which caches the ESPN box scores:
      // nflverse games/team_stats (append-only) -> team profile snapshots + standings -> dossiers for the new week.
      console.log(`${c.cyan}10. Team-input refresh + team dossiers for the new week (gate A2)...${c.reset}`);
      await run(repoPython(), ['scripts/intel/weekly_team_refresh.py', '--week', String(postmortemWeek())]);
      break;

    case 'futures':
      // Re-run the futures snapshot on its own: node scripts/toolbox.mjs --cadence futures
      console.log(`${c.cyan}1. BetOnline futures snapshot...${c.reset}`);
      results.push(await runFuturesSnapshot());
      break;

    case 'postmortem': {
      // Re-run the post-mortem on its own: node scripts/toolbox.mjs --cadence postmortem [--week 9] [--force] [--no-page]
      const pmWeek = postmortemWeek();
      const extra = ['--force', '--no-page', '--allow-pending'].filter((f) => process.argv.includes(f));
      console.log(`${c.cyan}1. Post-mortem Week ${pmWeek}...${c.reset}`);
      await run(repoPython(), ['reports/bets/season-recap/scripts/postmortem.py', '--week', String(pmWeek), '--fetch', ...extra]);
      break;
    }

    case 'wednesday':
      console.log(`${c.cyan}1. Running Podcast & YouTube Sweep...${c.reset}`);
      await run('node', ['scripts/youtube-podcast-sweep.js', '--lookback-days', '3', '--max-per-run', '5']);
      console.log(`${c.cyan}2. Ingesting Research Intel Articles...${c.reset}`);
      await run('node', ['agents/research-intel-ingest.js']); // live: Andy 2026-10-07 (half-hourly sync already runs live; dedups)
      {
        // Current-week window only: since the most recent Tuesday 00:00 local (post-MNF),
        // so prior-week previews don't leak into week-N synthesis. Read-only Supabase + local files.
        const since = new Date();
        since.setHours(0, 0, 0, 0);
        since.setDate(since.getDate() - ((since.getDay() + 5) % 7));
        console.log(`${c.cyan}3. Rebuilding Article Intel Review (since ${since.toISOString()})...${c.reset}`);
        await run('node', ['scripts/build-article-intel-review.js', '--since', since.toISOString()]);
      }
      console.log(`${c.cyan}4. Processing Twitter/X Bookmarks...${c.reset}`);
      await run('node', ['agents/twitter-bookmarks-agent.js']); // live: Andy 2026-10-07 (bookmark sync already runs live; dedups)
      // 2026-11-13 (Andy): Action Network openers (line-move baseline, Final Gate L3) every Wednesday morning. Read-only; re-running is safe.
      console.log(`${c.cyan}5. Action Network openers (line-move baseline, gate L3)...${c.reset}`);
      await run(repoPython(), ['scripts/master-intel/actionnetwork_openers.py', '--week', String(getNFLWeekInfo(new Date()).week)]);
      break;

    case 'wednesday-pm':
      // 2026-09-23: Wednesday-afternoon refresh for a preliminary weekly synthesis.
      // Run after the first official practice reports post (~1-2 PM PT).
      console.log(`${c.cyan}1. Building Live Player Availability & Practice Injuries...${c.reset}`);
      await run('node', ['scripts/build-player-availability.js', '--live-injuries']);
      console.log(`${c.cyan}2. Rebuilding Projected Starters...${c.reset}`);
      await run('node', ['scripts/build-projected-starters.js']);
      console.log(`${c.cyan}3. Refreshing Kalshi/Polymarket + Market Map + Coherence...${c.reset}`);
      await run('node', ['scripts/build-prediction-markets.js']);
      await run('node', ['scripts/build-prediction-market-map.js']);
      await run('node', ['scripts/build-cross-market-coherence.js']);
      console.log(`${c.cyan}4. Compiling Alpha Data Packet...${c.reset}`);
      await run('node', ['scripts/build-alpha-data-packet.js']);
      break;

    case 'prediction-markets':
      // 2026-09-23: full prediction-market refresh (the Data Source Health "Run Now"
      // button used to run only the first step, leaving map + coherence stale).
      console.log(`${c.cyan}1. Refreshing Kalshi/Polymarket + Market Map + Coherence...${c.reset}`);
      await run('node', ['scripts/build-prediction-markets.js']);
      await run('node', ['scripts/build-prediction-market-map.js']);
      await run('node', ['scripts/build-cross-market-coherence.js']);
      break;

    case 'thursday':
      console.log(`${c.cyan}1. Building Live Player Availability & Practice Injuries...${c.reset}`);
      await run('node', ['scripts/build-player-availability.js', '--live-injuries']);
      console.log(`${c.cyan}2. Syncing Live Market Lines vs SuperContest...${c.reset}`);
      await run('node', ['scripts/sync-live-market-lines.mjs']);
      console.log(`${c.cyan}3. Building TNF Player Props Intel & SGP Cards...${c.reset}`);
      await run('node', ['scripts/build-player-props-intel.js']);
      break;

    case 'friday':
      const currentWeek = getNFLWeekInfo(new Date()).week;
      console.log(`${c.cyan}1. Final Friday Injury Reports & Practice Status...${c.reset}`);
      await run('node', ['scripts/build-player-availability.js', '--live-injuries']);
      console.log(`${c.cyan}2. Building Projected Starters...${c.reset}`);
      await run('node', ['scripts/build-projected-starters.js']);
      console.log(`${c.cyan}3. Secondary Matchup Vulnerability Matrix...${c.reset}`);
      await run('node', ['scripts/build-secondary-matchup-vulnerability.js']);
      console.log(`${c.cyan}4. Generating Sunday SGP Models & Curated Parlays...${c.reset}`);
      await run('node', ['scripts/build-player-props-intel.js']);
      console.log(`${c.cyan}5. Building FTN Stats IQ weekly synthesis context (requires current-week browser CSV exports)...${c.reset}`);
      await run('node', ['scripts/build-ftn-stats-weekly-context.js', '--week', String(currentWeek)]);
      // 2026-09-19: Kalshi/Polymarket were never refreshed by any cadence (feed sat at 09-13).
      // Runs before the Alpha packet, which reads data/prediction-markets/.
      console.log(`${c.cyan}6. Refreshing Kalshi/Polymarket + Market Map + Coherence...${c.reset}`);
      await run('node', ['scripts/build-prediction-markets.js']);
      await run('node', ['scripts/build-prediction-market-map.js']);
      await run('node', ['scripts/build-cross-market-coherence.js']);
      console.log(`${c.cyan}7. Compiling Alpha Data Packet...${c.reset}`);
      await run('node', ['scripts/build-alpha-data-packet.js']);
      break;

    case 'orphans': {
      // 2026-11-29 (Andy): Friday and Saturday nights (Saturday covers holiday/late-season Saturday games). Pending legs on already-busted tickets (e.g. a holiday ticket's Sunday legs)
      // are Andy's reads for the coming slate; surface them before the weekend card is built. Local read of the ledger only.
      const oWeek = getNFLWeekInfo(new Date()).week;
      const oOut = `reports/bets/2026-w${String(oWeek).padStart(2, '0')}-orphan-legs.md`;
      console.log(`${c.cyan}1. Orphaned legs for Week ${oWeek} -> ${oOut}...${c.reset}`);
      await run(repoPython(), ['scripts/analysis/orphan_legs.py', '--week', String(oWeek), '--out', oOut]);
      break;
    }

    case 'saturday':
      // 2026-11-17 (Andy, audit decision 10): refresh article review and props intel BEFORE the Saturday
      // synthesis queue (W10's used an 83-hour-old review). build-game-synthesis-queue.py now refuses
      // weekend builds when either is older than 24 h. Both are free (local files, read-only Supabase, ESPN).
      {
        const since = new Date();
        since.setHours(0, 0, 0, 0);
        since.setDate(since.getDate() - ((since.getDay() + 5) % 7));
        console.log(`${c.cyan}1. Rebuilding Article Intel Review (since ${since.toISOString()})...${c.reset}`);
        await run('node', ['scripts/build-article-intel-review.js', '--since', since.toISOString()]);
      }
      console.log(`${c.cyan}2. Rebuilding Player Props Intel...${c.reset}`);
      await run('node', ['scripts/build-player-props-intel.js']);
      console.log(`${c.cyan}3. Checking Official Pick Inbox...${c.reset}`);
      await run('node', ['scripts/official-pick-ledger.js', 'inbox']);
      console.log(`${c.cyan}4. Final Pre-Sunday Market Lines CLV Check...${c.reset}`);
      await run('node', ['scripts/sync-live-market-lines.mjs']);
      console.log(`${c.cyan}5. Syncing Placed Wagers & Cloud Bankroll...${c.reset}`);
      await run('node', ['scripts/sync-placed-wagers-to-bankroll.mjs']);
      break;

    case 'sunday':
      console.log(`${c.cyan}1. Pre-Game Inactives Check...${c.reset}`);
      await run('node', ['scripts/build-player-availability.js', '--live-injuries']);
      console.log(`${c.cyan}2. Compiling Sunday Multi-Game Live Tracker...${c.reset}`);
      // 2026-09-23: was hardcoded '--week 1'; with no --week the tracker uses
      // getNFLWeekInfo() (src/lib/constants.js) for the current NFL week.
      await run('node', ['scripts/generate-live-tracker.mjs']);
      if (process.argv.includes('--no-launch')) {
        // Scheduled (unattended) runs: build only; don't pop a browser window.
        console.log(`${c.dim}3. Browser launch skipped (--no-launch).${c.reset}`);
      } else {
        console.log(`${c.cyan}3. Launching Live Tracker in Browser...${c.reset}`);
        await launchInBrowser('public/live-tracker-sunday.html');
      }
      break;

    case 'monday':
      console.log(`${c.cyan}1. Previewing current-week completed-game settlement (MNF remains pending until final)...${c.reset}`);
      await run('node', ['scripts/reconcile-settlement.mjs', '--dry-run']);
      break;

    default:
      console.log(`${c.red}Unknown cadence day: ${day}. Use: tuesday, wednesday, wednesday-pm, thursday, friday, saturday, sunday, monday, prediction-markets, postmortem, futures, orphans.${c.reset}`);
  }

  return results.every(Boolean);
}

/** Interactive Menu Loop */
async function interactiveMenu() {
  const rl = createInterface({ input, output });

  while (true) {
    printBanner();
    console.log(`${c.white}${c.bright}MAIN MENU:${c.reset}`);
    console.log(`  [1] 📅  Weekly Cadence Pipeline (Tuesday – Monday automated jobs)`);
    console.log(`  [2] 🏈  Sunday Multi-Game Live Tracker (Compile, preview, launch)`);
    console.log(`  [3] 💰  Bankroll & Alejandro Split Reconciliation (Grade wagers & settle ledger)`);
    console.log(`  [4] 🔍  Diagnostics & System Health (API quotas, smoke tests, portfolio)`);
    console.log(`  [0] 🚪  Exit\n`);

    const choice = await rl.question(`${c.yellow}Select an option [0-4]: ${c.reset}`);

    if (choice === '1') {
      console.log(`\n${c.cyan}${c.bright}--- WEEKLY CADENCE PIPELINE ---${c.reset}`);
      console.log(`  [1] Tuesday: Reset, Schedule & Early Odds Ingestion`);
      console.log(`  [2] Wednesday: Podcasts, Research Intel & Bookmarks`);
      console.log(`  [3] Thursday: TNF Prep, Live Lines Sync & SGP Props`);
      console.log(`  [4] Friday: Final Injuries, Secondary Matrix & Alpha Packet`);
      console.log(`  [5] Saturday: Card Lock, Pick Inbox & Pre-Game CLV`);
      console.log(`  [6] Sunday: Inactives & Multi-Game Live Tracker Launch`);
      console.log(`  [7] Monday: Boxscore Auto-Grading & Settlement`);
      console.log(`  [0] Back to Main Menu\n`);

      const cChoice = await rl.question(`${c.yellow}Select Cadence Day [0-7]: ${c.reset}`);
      const days = ['cancel', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'monday'];
      const day = days[parseInt(cChoice, 10)];
      if (day && day !== 'cancel') {
        await runCadence(day);
        await rl.question(`\nPress ENTER to continue...`);
      }
    } else if (choice === '2') {
      console.log(`\n${c.cyan}${c.bright}--- LIVE MULTI-GAME TRACKER ---${c.reset}`);
      console.log(`  [1] Compile Sunday Multi-Game Tracker HTML`);
      console.log(`  [2] Launch Sunday Tracker in Browser (public/live-tracker-sunday.html)`);
      console.log(`  [3] Test Live ESPN Scoreboard & Boxscore API`);
      console.log(`  [0] Back to Main Menu\n`);

      const tChoice = await rl.question(`${c.yellow}Select Option [0-3]: ${c.reset}`);
      if (tChoice === '1') {
        await runCmd('node', ['scripts/generate-live-tracker.mjs', '--week', '1']);
        await rl.question(`\nPress ENTER to continue...`);
      } else if (tChoice === '2') {
        await launchInBrowser('public/live-tracker-sunday.html');
      } else if (tChoice === '3') {
        await runCmd('node', ['-e', "fetch('https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard').then(r=>r.json()).then(d=>console.log('✅ ESPN Connected: ' + (d.events||[]).length + ' games in feed.'))"]);
        await rl.question(`\nPress ENTER to continue...`);
      }
    } else if (choice === '3') {
      console.log(`\n${c.cyan}${c.bright}--- BANKROLL & SETTLEMENT RECONCILIATION ---${c.reset}`);
      console.log(`  [1] Preview Boxscore Reconciliation (Dry Run)`);
      console.log(`  [2] Force Grade Live In-Progress Stats (Preview)`);
      console.log(`  [3] Commit Final Reconciliation & Update Ledger`);
      console.log(`  [4] Mark Alejandro Ledger as Settled ($0 balance)`);
      console.log(`  [0] Back to Main Menu\n`);

      const rChoice = await rl.question(`${c.yellow}Select Option [0-4]: ${c.reset}`);
      if (rChoice === '1') {
        await runCmd('node', ['scripts/reconcile-settlement.mjs', '--dry-run']);
        await rl.question(`\nPress ENTER to continue...`);
      } else if (rChoice === '2') {
        await runCmd('node', ['scripts/reconcile-settlement.mjs', '--dry-run', '--force']);
        await rl.question(`\nPress ENTER to continue...`);
      } else if (rChoice === '3') {
        const confirm = await rl.question(`${c.red}Are you sure you want to commit boxscore grades to user-placed-wagers-2026.json? [y/N]: ${c.reset}`);
        if (confirm.toLowerCase() === 'y') {
          await runCmd('node', ['scripts/reconcile-settlement.mjs']);
        }
        await rl.question(`\nPress ENTER to continue...`);
      } else if (rChoice === '4') {
        const emptyLedger = {
          updated_at: new Date().toISOString(),
          total_cash_staked: 0,
          alejandro_cost_share: 0,
          alejandro_cashed_share: 0,
          alejandro_net_balance: 0,
          summary: 'All split accounts are settled ($0.00)',
          records: []
        };
        await writeFile(ALEJANDRO_HISTORY_PATH, JSON.stringify(emptyLedger, null, 2), 'utf8');
        console.log(`${c.green}✔ Alejandro ledger marked as settled!${c.reset}`);
        await rl.question(`\nPress ENTER to continue...`);
      }
    } else if (choice === '4') {
      console.log(`\n${c.cyan}${c.bright}--- DIAGNOSTICS & SYSTEM HEALTH ---${c.reset}`);
      await showStatus();
      console.log(`\n  [1] Run Season Readiness Smoke Test (npm run smoke:season)`);
      console.log(`  [2] Check TheOddsAPI Quota & Keys`);
      console.log(`  [0] Back to Main Menu\n`);

      const dChoice = await rl.question(`${c.yellow}Select Option [0-2]: ${c.reset}`);
      if (dChoice === '1') {
        await runCmd('node', ['scripts/season-readiness-smoke.js', '--no-write']);
        await rl.question(`\nPress ENTER to continue...`);
      } else if (dChoice === '2') {
        await runCmd('node', ['scripts/sync-live-market-lines.mjs']);
        await rl.question(`\nPress ENTER to continue...`);
      }
    } else if (choice === '0') {
      console.log(`\n${c.cyan}👋 Exiting NFL Toolbox. Good luck this week!${c.reset}\n`);
      rl.close();
      process.exit(0);
    }
  }
}

// ── CLI Direct Flags ───────────────────────────────────────────────────────────
const args = process.argv.slice(2);
if (args.length > 0) {
  if (args.includes('--help') || args.includes('-h')) {
    console.log(`
NFL Toolbox CLI Runner

Usage:
  node scripts/toolbox.mjs                          # Interactive menu
  node scripts/toolbox.mjs --cadence <day>          # tuesday, wednesday, wednesday-pm, thursday, friday, saturday, sunday, monday, prediction-markets
  node scripts/toolbox.mjs --cadence sunday --no-launch   # build the tracker without opening a browser (scheduled runs)
  node scripts/toolbox.mjs --cadence postmortem [--week 9] [--force] [--no-page]   # weekly post-mortem (also step 8 of tuesday)
  node scripts/toolbox.mjs --cadence futures         # BetOnline futures snapshot (also step 9 of tuesday)
  node scripts/toolbox.mjs --cadence orphans         # orphaned legs (pending legs on busted tickets); scheduled Fri + Sat 21:30
  node scripts/toolbox.mjs --generate-tracker       # Generates public/live-tracker-sunday.html
  node scripts/toolbox.mjs --launch-tracker         # Launches sunday tracker in browser
  node scripts/toolbox.mjs --reconcile [--dry-run]  # Grades wagers and reconciles split ledger
  node scripts/toolbox.mjs --status                 # Shows portfolio and ledger totals
`);
    process.exit(0);
  }

  const cadIdx = args.indexOf('--cadence');
  if (cadIdx >= 0 && args[cadIdx + 1]) {
    const allStepsOk = await runCadence(args[cadIdx + 1]);
    // Non-zero exit on a failed/crashed sub-task -- this used to hardcode exit(0)
    // regardless of what happened above, so the Toolbox UI (and Task Scheduler,
    // if this is ever run unattended) would show a false "completed successfully"
    // even when a step inside the cadence crashed outright.
    process.exit(allStepsOk ? 0 : 1);
  }

  if (args.includes('--generate-tracker')) {
    const weekIdx = args.indexOf('--week');
    const week = weekIdx >= 0 ? parseInt(args[weekIdx + 1], 10) : 1;
    await runCmd('node', ['scripts/generate-live-tracker.mjs', '--week', String(week)]);
    process.exit(0);
  }

  const launchIdx = args.indexOf('--launch-tracker');
  if (launchIdx >= 0) {
    await launchInBrowser('public/live-tracker-sunday.html');
    process.exit(0);
  }

  if (args.includes('--reconcile')) {
    const dryRun = args.includes('--dry-run');
    const force = args.includes('--force');
    const reconcileArgs = ['scripts/reconcile-settlement.mjs'];
    if (dryRun) reconcileArgs.push('--dry-run');
    if (force) reconcileArgs.push('--force');
    await runCmd('node', reconcileArgs);
    process.exit(0);
  }

  if (args.includes('--status')) {
    await showStatus();
    process.exit(0);
  }
} else {
  // Launch interactive menu
  interactiveMenu();
}
